#!/usr/bin/env python3
"""拖延研究 LLM Wiki 的腳本檢查。

規格：docs/lint-spec.md §1
用法：python3 scripts/lint.py [--root 專案根目錄] [--no-report]

- 只讀取 wiki/ 和 raw/，不修改任何檔案；唯一會寫入的是 lint-report.md。
- lint-report.md 裡既有的「🧑‍⚖️ AI 審查」段落會被保留。
- 需要 poppler 的 pdftotext 和 pdfinfo（逐頁抽取 PDF 文字，預設模式，不用 -layout）。
- 有問題時結束碼為 1，沒有問題為 0，執行環境錯誤為 2。
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import shutil
import subprocess
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

# ---------------------------------------------------------------------------
# 規格常數
# ---------------------------------------------------------------------------

VALID_TYPES = {"source", "concept", "topic", "strategy", "debate", "myth", "query", "meta"}
META_FILES = {"index.md", "log.md", "glossary.md"}
REQUIRED_FIELDS = ["title", "aliases", "type", "tags", "sources", "updated"]
META_REQUIRED = ["title", "type", "updated"]
SOURCE_EXTRA = ["cite", "empirical"]

EVIDENCE_TAGS = {
    "🟢[統合分析]": "green",
    "🟡[單一研究]": "yellow",
    "⚪[理論推論]": "white",
    "🔴[通俗說法]": "red",
}
DESIGN_TAGS = ["(相關)", "(縱貫相關)", "(實驗)", "(描述)", "(設計未載明)"]
NON_CAUSAL_DESIGNS = {"(相關)", "(縱貫相關)", "(描述)", "(設計未載明)"}
CAUSAL_WORDS = ["導致", "造成", "引起", "使得", "害得"]

# 1.2 第 1 步：PDF 符號字元還原；第 2–4 步：連字、引號、減號
CHAR_MAP = {
    "\u2afa": "-", "\u2afd": "=", "\u2b0d": "<", "\u2b0e": ">", "\u2afe": "±",
    "\u2afb": "×", "\u2433": "ρ", "\u2434": "σ", "\u232b": "Γ", "\u232c": "Δ",
    "\u17ee": "", "\u0304": "",
    "ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st",
    "“": '"', "”": '"', "„": '"', "″": '"',
    "‘": "'", "’": "'", "‚": "'", "′": "'",
    "−": "-", "–": "-", "—": "-", "‐": "-", "‑": "-", "‒": "-",
}

CATEGORY = {
    "#1": "格式", "#2": "格式", "#3a": "格式", "#3b": "格式", "#3c": "內容",
    "#4": "內容", "#5": "格式", "#6": "格式", "#7": "內容", "#8": "內容",
    "#9": "格式", "#10": "內容", "#11": "內容", "#11b": "內容", "#12": "格式",
    "#13": "內容", "#14": "格式", "#15": "格式", "#16": "內容", "#17": "內容", "#18": "內容",
}
CHECK_NAME = {
    "#1": "frontmatter", "#2": "證據標記", "#3a": "缺研究設計", "#3b": "多餘研究設計",
    "#3c": "非實證來源標 🟢🟡", "#4": "數字缺出處或原句", "#5": "連結", "#6": "檔名重複",
    "#7": "💡 區塊", "#8": "因果用詞", "#9": "index 同步", "#10": "raw 缺來源頁",
    "#11": "原句比對", "#11b": "表格出處", "#12": "sources 檔名", "#13": "raw 被修改",
    "#14": "log 紀錄", "#15": "引用鍵", "#16": "引用 query 頁", "#17": "說話者", "#18": "說話者（警告）",
}

# 出處：(作者, 年份, PDF p. N) / (作者, 年份, PDF pp. N–M) / (作者, 年份, §"小節")，可接 , Table X
CITE_RE = re.compile(
    r"\((?P<author>[^()（）\[\]［］]+?), (?P<year>\d{4}[a-z]?)"
    r"(?:, (?:PDF (?P<pp>pp?)\. (?P<p1>\d+)(?:\s*[–-]\s*(?P<p2>\d+))?|(?P<sec>§「[^」]*」)))?"
    r"(?:, Table (?P<table>[\w.]+))?\)"
)
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]")
NUM_RE = re.compile(r"-?\d[\d,]*\.?\d*|-?\.\d+")
# 中文數字＋單位（docs/lint-spec.md #4）：只抓「十年」「三成」這類，不抓單獨的「一項」「一致」
CN_NUM_RE = re.compile(r"[一二三四五六七八九十兩百千萬]+(?:年|個月|週|天|倍|成|分之|％|%)")


# ---------------------------------------------------------------------------
# 正規化（docs/lint-spec.md §1.2）
# ---------------------------------------------------------------------------

def number_in(num: str, text: str) -> bool:
    """數字是否以相同正負號、完整的形式出現在（不刪連字號的）正規化文字裡。

    例如 `.19` 不會被 `-.19` 或 `1.19` 滿足，`93` 不會被 `1993` 滿足。
    """
    if num.startswith("-"):
        pat = r"(?<![\d.])" + re.escape(num) + r"(?![\d])"
    else:
        pat = r"(?<![\d.\-])" + re.escape(num) + r"(?![\d])"
    return re.search(pat, text) is not None


def signed_text(text: str) -> str:
    """數字檢查用的文字：不刪連字號，但把數字之間的連字號（範圍，例如 0.09-0.17）換成「~」，不當作負號。"""
    return re.sub(r"(?<=\d)-(?=\.?\d)", " ~ ", normalize(text, strip_hyphens=False))


def normalize(text: str, strip_hyphens: bool = True) -> str:
    text = unicodedata.normalize("NFC", text)                    # 第 0 步
    text = "".join(CHAR_MAP.get(c, c) for c in text)              # 第 1–4 步
    text = re.sub(r"-[ \t]*\n\s*", "-", text)                    # 行尾的連字號或破折號：接回下一行，不留空白
    if strip_hyphens:
        text = text.replace("-", "")                              # 第 5 步
    text = re.sub(r"\s+", " ", text).strip()                      # 第 6 步
    return text.lower()                                           # 第 7 步


# ---------------------------------------------------------------------------
# 資料結構
# ---------------------------------------------------------------------------

@dataclass
class Issue:
    check: str
    location: str
    problem: str
    fix: str
    level: str = "錯誤"      # "錯誤" 影響結束碼；"警告" 只列在報告裡

    @property
    def category(self) -> str:
        return CATEGORY.get(self.check, "內容")


@dataclass
class Page:
    path: Path
    rel: str
    slug: str
    fm: dict
    fm_end: int          # frontmatter 結束的行號（1-based），沒有 frontmatter 為 0
    lines: list[str]

    @property
    def type(self) -> str:
        return str(self.fm.get("type", ""))

    @property
    def is_meta(self) -> bool:
        return self.path.name in META_FILES or self.type == "meta"


class SourceText:
    """raw/ 檔案文字的快取，PDF 逐頁抽取。"""

    def __init__(self, raw_dir: Path):
        self.raw_dir = raw_dir
        self.cache: dict[str, list[str]] = {}

    def pages(self, filename: str) -> list[str] | None:
        if filename in self.cache:
            return self.cache[filename]
        path = self.raw_dir / filename
        if not path.is_file():
            return None
        if path.suffix.lower() == ".pdf":
            info = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True)
            m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
            count = int(m.group(1)) if m else 0
            pages = []
            for i in range(1, count + 1):
                out = subprocess.run(
                    ["pdftotext", "-f", str(i), "-l", str(i), "-enc", "UTF-8", str(path), "-"],
                    capture_output=True, text=True,
                )
                pages.append(out.stdout)
        else:
            raw = path.read_text(encoding="utf-8", errors="replace")
            if path.suffix.lower() in {".html", ".htm"}:
                raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
            pages = [raw]
        self.cache[filename] = pages
        return pages


# ---------------------------------------------------------------------------
# 解析
# ---------------------------------------------------------------------------

def parse_frontmatter(lines: list[str]) -> tuple[dict, int]:
    if not lines or lines[0].strip() != "---":
        return {}, 0
    fm: dict = {}
    for i in range(1, len(lines)):
        line = lines[i]
        if line.strip() == "---":
            return fm, i + 1
        m = re.match(r"^([A-Za-z_]+):\s*(.*?)\s*(?:#.*)?$", line)
        if not m:
            continue
        key, value = m.group(1), m.group(2)
        if value.startswith("[") and value.endswith("]"):
            items = [v.strip().strip('"').strip("'") for v in value[1:-1].split(",")]
            fm[key] = [v for v in items if v]
        else:
            fm[key] = value.strip('"').strip("'")
    return fm, 0


def load_pages(wiki: Path, root: Path) -> list[Page]:
    pages = []
    for path in sorted(wiki.rglob("*.md")):
        lines = path.read_text(encoding="utf-8").split("\n")
        fm, end = parse_frontmatter(lines)
        pages.append(Page(path, str(path.relative_to(root)), path.stem, fm, end, lines))
    return pages


def mask_line(line: str) -> str:
    """去掉英文原句、表格標題和［原始研究：...］、［轉述：...］，只留下 wiki 自己的文字和出處。"""
    line = re.sub(r'§"([^"]*)"', r"§「\1」", line)       # 先保護網頁出處的小節名稱
    line = re.sub(r"［[^］]*］", " ", line)
    line = re.sub(r'"[^"]*"', ' "" ', line)
    return line


def has_bare_number(line: str) -> bool:
    """#4(a)：排除頁碼、年份、出處、連結等格式後，這一行是否還有數字（docs/lint-spec.md #4）。"""
    t = mask_line(line)                                              # 英文原句、表格標題、［…］
    t = re.sub(r"\[\[[^\]]*\]\]", " ", t)                              # [[連結]]
    t = re.sub(r"https?://\S+", " ", t)                                 # 網址
    t = CITE_RE.sub(" ", t)                                            # 出處本身
    t = re.sub(r"\bPDF pp?\. ?\d+(?:\s*[–-]\s*\d+)?", " ", t)            # PDF p. N / PDF pp. N–M
    t = re.sub(r"\bpp?\. ?\d+(?:\s*[–-]\s*\d+)?", " ", t)                # p. N
    t = re.sub(r"第\s*\d+(?:\s*[–-]\s*\d+)?\s*頁", " ", t)                # 第 N 頁、第 N–M 頁
    t = re.sub(r"共\s*\d+\s*頁", " ", t)                                 # 共 N 頁
    t = re.sub(r"(?<![\d.])(?:19|20)\d{2}[a-z]?(?![\d.])", " ", t)         # 年份
    t = re.sub(r"\b(?:Table|Figure)\s+\d+\w*", " ", t)                     # Table N、Figure N
    t = re.sub(r"^\s*(?:>\s*)?(?:#+\s*)?\d+\.\s", " ", t)                   # 有序清單、標題編號
    return re.search(r"\d", t) is not None or CN_NUM_RE.search(t) is not None


# #18 說話者警告的詞表（只看出處前面的 wiki 文字，不看英文原句）
AUTHOR_STATEMENT_WORDS = ["形容", "寫道", "認為", "主張", "結論", "詮釋", "推測", "提醒", "建議"]
OTHER_VIEW_WORDS = ["審稿人", "不是作者自己"]
REBUTTAL_PATTERNS = [r"而不是上面", r"而不是.{0,20}寫的", r"反駁"]


def speaker_warnings(line: str, head: str) -> list[tuple[str, str, str]]:
    """#18：用詞表判斷說話者標記和內容可能不一致。只產生警告。"""
    out = []
    has_src = "［原始研究：" in line
    has_relay = "［轉述：" in line
    if has_src:
        # 「被認為」「認為自己」「94% 認為」是受訪者或一般人的看法，不是作者陳述
        h = re.sub(r"被認為|(?:[人%％]|人們)\s*認為|認為自己", "", head)
        hit = [w for w in AUTHOR_STATEMENT_WORDS if w in h]
        if hit:
            out.append(("18a", f"［原始研究］的行出現作者陳述用詞：{'、'.join(hit)}",
                        "作者自己的形容、詮釋或文獻現況陳述不用［原始研究］（§1.2b）；兼含兩者時拆成兩行"))
    if not has_relay:
        hit = [w for w in OTHER_VIEW_WORDS if w in head]
        if hit:
            out.append(("18b", f"出現轉述別人看法的用詞（{'、'.join(hit)}），但沒有［轉述：…］",
                        "轉述別人的論點或看法要寫「作者轉述 X 的論點」並加［轉述：…］（§1.2c）"))
    for pat in REBUTTAL_PATTERNS:
        m = re.search(pat, head)
        if m:
            out.append(("18c", f"措辭暗示兩篇互相反駁：「{m.group(0)}」",
                        "原文沒有提到另一篇時，不要寫成反駁；比較交給並列說明或爭議頁"))
            break
    if not has_src and re.search(r"(一項|兩項|有|另一項)研究(發現|指出|顯示)", head) and "作者" not in head[:4]:
        out.append(("18d", "措辭是「研究發現」，但沒有［原始研究：…］",
                    "轉述研究發現要加［原始研究：…］；如果是來源自己的研究結果，改用不暗示轉述的寫法"))
    return out


def find_citations(line: str):
    masked = mask_line(line)
    return masked, list(CITE_RE.finditer(masked))


def quote_after(line: str, cite_text: str) -> tuple[str | None, str]:
    """回傳出處後面的英文原句，以及原句後面的剩餘文字（表格用）。"""
    protected = re.sub(r'§"([^"]*)"', r"§「\1」", line)
    idx = protected.find(cite_text)
    if idx < 0:
        return None, ""
    rest = protected[idx + len(cite_text):]
    rest = re.sub(r"^(?:\s*［[^］]*］)+", "", rest)   # 可以連續多個，例如［轉述：…］［原始研究：…］
    m = re.match(r'\s*"([^"]*)"(.*)$', rest)
    if not m:
        return None, rest
    return m.group(1), m.group(2)


# ---------------------------------------------------------------------------
# 檢查
# ---------------------------------------------------------------------------

def run_checks(root: Path) -> list[Issue]:
    wiki, raw_dir = root / "wiki", root / "raw"
    issues: list[Issue] = []
    add = lambda c, loc, p, f: issues.append(Issue(c, loc, p, f))
    warn = lambda c, loc, p, f: issues.append(Issue(c, loc, p, f, "警告"))

    pages = load_pages(wiki, root)
    by_slug: dict[str, list[Page]] = {}
    for p in pages:
        by_slug.setdefault(p.slug, []).append(p)
    raw_files = sorted(f.name for f in raw_dir.iterdir() if f.is_file() and not f.name.startswith(".")) if raw_dir.is_dir() else []
    sources = SourceText(raw_dir)

    source_pages = [p for p in pages if p.type == "source"]
    cite_map: dict[str, Page] = {}
    for p in source_pages:
        cite = str(p.fm.get("cite", "")).strip()
        if cite:
            cite_map[cite] = p
    query_slugs = {p.slug for p in pages if p.type == "query"}

    # #6 檔名重複
    for slug, ps in by_slug.items():
        if len(ps) > 1:
            add("#6", ", ".join(p.rel for p in ps), f"檔名 `{slug}.md` 重複", "改成全 wiki 唯一的檔名，並更新所有連結")

    # #1 frontmatter、#12 sources 檔名
    for p in pages:
        loc = f"{p.rel}:1"
        if not p.fm_end:
            add("#1", loc, "沒有 frontmatter", "依 docs/page-templates.md 補上 frontmatter")
            continue
        required = META_REQUIRED if p.is_meta else REQUIRED_FIELDS
        for key in required:
            if key not in p.fm or p.fm[key] in ("", []):
                add("#1", loc, f"缺少或空白的欄位 `{key}`", f"補上 `{key}`")
        if p.type and p.type not in VALID_TYPES:
            add("#1", loc, f"`type: {p.type}` 不是合法值", "改成 " + " / ".join(sorted(VALID_TYPES)))
        if p.path.name in META_FILES and p.type != "meta":
            add("#1", loc, f"{p.path.name} 的 type 應為 meta", "改成 `type: meta`")
        upd = str(p.fm.get("updated", ""))
        if upd and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", upd):
            add("#1", loc, f"`updated: {upd}` 不是 YYYY-MM-DD", "改成 YYYY-MM-DD")
        if p.type == "source":
            for key in SOURCE_EXTRA:
                if key not in p.fm or p.fm[key] == "":
                    add("#1", loc, f"source 頁缺少 `{key}`", f"補上 `{key}`")
            if str(p.fm.get("empirical", "")).lower() not in ("true", "false"):
                add("#1", loc, "`empirical` 必須是 true 或 false", "改成 true 或 false")
        srcs = p.fm.get("sources", [])
        if isinstance(srcs, str):
            srcs = [srcs] if srcs else []
        for s in srcs:
            if s not in raw_files:
                add("#12", loc, f"`sources` 裡的 `{s}` 不在 raw/", "改成 raw/ 當下的實際檔名")

    # #10 raw 每個檔案都有 source 頁
    covered = set()
    for p in source_pages:
        s = p.fm.get("sources", [])
        covered.update(s if isinstance(s, list) else [s])
    for f in raw_files:
        if f not in covered:
            add("#10", f"raw/{f}", "沒有對應的 source 頁", "ingest 這篇資料，建立 source 頁")

    # #5 連結與孤兒、#9 index
    linked_from_others: set[str] = set()
    index_links: set[str] = set()
    for p in pages:
        for i, line in enumerate(p.lines, 1):
            for target in LINK_RE.findall(line):
                target = target.strip()
                if target not in by_slug:
                    add("#5", f"{p.rel}:{i}", f"連結 `[[{target}]]` 沒有對應的檔案", "修正檔名，或建立該頁")
                    continue
                if p.path.name == "index.md":
                    index_links.add(target)
                elif target != p.slug:
                    linked_from_others.add(target)
    for p in pages:
        if p.path.name in ("index.md", "log.md"):
            continue
        if p.slug not in linked_from_others and p.path.name not in META_FILES:
            add("#5", f"{p.rel}:1", "孤兒頁面：沒有被 index.md 以外的頁面連到", "從相關的主題頁或概念頁連到這頁")
    if (wiki / "index.md").is_file():
        for p in pages:
            if not p.is_meta and p.slug not in index_links:
                add("#9", "wiki/index.md", f"缺少 `[[{p.slug}]]`", "把這頁加進 index.md 對應的分類")
        for t in index_links:
            if t in by_slug and all(q.is_meta for q in by_slug[t]):
                add("#9", "wiki/index.md", f"index 連到 meta 頁 `[[{t}]]`", "index 只列內容頁")
    else:
        add("#9", "wiki/index.md", "找不到 index.md", "建立 wiki/index.md")

    # #14 log 紀錄
    log_path = wiki / "log.md"
    ingest_text = ""
    if log_path.is_file():
        sections = re.split(r"^## ", log_path.read_text(encoding="utf-8"), flags=re.M)
        ingest_text = "\n".join(s for s in sections if re.match(r"[^\n]*\bingest\b", s))
    for p in source_pages:
        srcs = p.fm.get("sources", [])
        srcs = srcs if isinstance(srcs, list) else [srcs]
        if f"[[{p.slug}" not in ingest_text and not any(s and s in ingest_text for s in srcs):
            add("#14", f"{p.rel}:1", "log.md 沒有這篇的 ingest 紀錄", "在 log.md 補上 ingest 紀錄")

    # 逐行檢查：#2 #3 #4 #7 #8 #11 #11b #15 #16
    for p in pages:
        if p.is_meta:
            continue
        in_idea = False
        in_code = False
        section = ""
        for i, line in enumerate(p.lines, 1):
            if i <= p.fm_end:
                continue
            loc = f"{p.rel}:{i}"
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("## "):
                section = line[3:].strip()

            # #7 💡 區塊
            if line.startswith("> 💡"):
                in_idea = True
                continue
            if in_idea and line.startswith(">"):
                body = mask_line(line)
                if re.search(r"\d", line):
                    add("#7", loc, "💡 區塊裡有數字", "改成不含數字的情境描述")
                if CITE_RE.search(body) or any(t in line for t in EVIDENCE_TAGS):
                    add("#7", loc, "💡 區塊裡有引用或證據標記", "移除引用和標記；研究內容寫在區塊外")
                continue
            in_idea = False

            # #17 說話者：「作者主張」只能用在作者自己的論點，不能和［轉述：…］同一行
            if "作者主張" in line and "［轉述：" in line:
                add("#17", loc, "同一行同時有「作者主張」和［轉述：…］",
                    "轉述別人的論點寫成「作者轉述 X 的論點」；作者自己的論點拿掉［轉述］，或拆成兩行")

            masked, cites = find_citations(line)

            # #18 說話者標記和內容可能不一致（警告，不影響結果；docs/lint-spec.md #18）
            if cites:
                for code, prob, fix in speaker_warnings(line, masked[: cites[0].start()]):
                    warn("#18", loc, prob, fix)

            if not cites:
                # #4(a) 含數字的行都要有出處
                if not (p.type == "source" and section == "書目") and has_bare_number(line):
                    add("#4", loc, "含數字的行沒有出處", "附上出處和英文原句；數字不是研究內容時，改寫成不含數字的說法")
                continue
            head = masked[: cites[0].start()]
            evs = [EVIDENCE_TAGS[t] for t in EVIDENCE_TAGS if t in masked]
            designs = [d for d in DESIGN_TAGS if d in masked]

            # #2
            if len(evs) != 1:
                add("#2", loc, "沒有證據強度標記" if not evs else "有多個證據強度標記",
                    "加上一個證據強度標記；說法證據不同時拆成多行")
            ev = evs[0] if len(evs) == 1 else None

            # #3a #3b
            if ev in ("green", "yellow"):
                if len(designs) != 1:
                    add("#3a", loc, "🟢/🟡 的行需要恰好一個研究設計標記" if designs else "🟢/🟡 的行缺研究設計標記",
                        "依原文明確寫出的設計加上標記；原文沒寫就標 (設計未載明)")
                if "(設計未載明)" in designs and ev != "yellow":
                    add("#3a", loc, "(設計未載明) 只能和 🟡 一起出現", "改用其他研究設計標記，或改證據強度")
            elif ev in ("white", "red") and designs:
                add("#3b", loc, "⚪/🔴 的行不可以有研究設計標記", "移除研究設計標記")

            # #8 因果用詞
            if (set(designs) & NON_CAUSAL_DESIGNS) and "(實驗)" not in designs and not line.startswith("> 迷思："):
                found = [w for w in CAUSAL_WORDS if w in head]
                if found:
                    add("#8", loc, f"非實驗研究使用因果用詞：{'、'.join(found)}", "改寫成「和……有關」或描述性的寫法")

            # #4 數字需要原句
            for c in cites:
                key = f"{c.group('author')}, {c.group('year')}"
                cite_text = c.group(0)
                quote, rest = quote_after(line, cite_text)

                # #15 引用鍵
                src_page = cite_map.get(key)
                if src_page is None:
                    add("#15", loc, f"引用鍵 `({key}` 沒有對應的 source 頁 `cite`", "修正作者和年份，或先 ingest 該來源")
                # #16 query 頁
                if key in cite_map and cite_map[key].type == "query":
                    add("#16", loc, "把 query 頁當作出處", "改引用來源頁和 raw/")
                # #3c
                if src_page is not None and ev in ("green", "yellow") and str(src_page.fm.get("empirical", "")).lower() != "true":
                    add("#3c", loc, f"`{key}` 是 empirical: false，不能標 🟢/🟡", "改標 ⚪ 或 🔴")

                if (re.search(r"\d", head) or CN_NUM_RE.search(head)) and quote is None:
                    add("#4", loc, "有數字的引用行沒有附英文原句", "附上該頁的英文原句，或改用表格出處格式")

                if src_page is None:
                    continue
                srcs = src_page.fm.get("sources", [])
                srcs = srcs if isinstance(srcs, list) else [srcs]
                if not srcs:
                    continue
                src_pages = sources.pages(srcs[0])
                if src_pages is None:
                    continue  # #12 會報
                if c.group("p1"):
                    a, b = int(c.group("p1")), int(c.group("p2") or c.group("p1"))
                    if a < 1 or b > len(src_pages) or a > b:
                        add("#11", loc, f"頁碼 PDF p. {a}–{b} 超出範圍（共 {len(src_pages)} 頁）", "修正 PDF 頁碼")
                        continue
                    page_text = "\n".join(src_pages[a - 1:b])
                elif c.group("sec"):
                    page_text = "\n".join(src_pages)
                else:
                    add("#11", loc, "出處缺少 PDF 頁碼或小節定位", "補上 `PDF p. N` 或 `§\"小節\"`")
                    continue

                # #11b 表格
                if c.group("table"):
                    if quote is None:
                        add("#11b", loc, "表格出處後面缺少表格標題", '補上 "表格標題" 列：變項名稱')
                        continue
                    m = re.match(r"\s*列：([^；]+)(?:；(.*))?$", rest)
                    if not m:
                        add("#11b", loc, "表格出處缺少「列：變項名稱」", "補上 列：變項名稱")
                        continue
                    np_ = normalize(page_text)
                    npk = signed_text(page_text)
                    if normalize(quote) not in np_:
                        add("#11b", loc, f"表格標題不在 PDF p. {a}：{quote[:50]}", "照原文抄表格標題")
                    row = m.group(1).strip()
                    if normalize(row) not in np_:
                        add("#11b", loc, f"變項名稱 `{row}` 不在 PDF p. {a}", "照原文抄變項名稱")
                    values = signed_text(m.group(2) or "")
                    for num in NUM_RE.findall(values):
                        num = num.rstrip(".,")
                        if num and not number_in(num, npk):
                            add("#11b", loc, f"數字 `{num}` 不在 PDF p. {a}（或正負號不符）", "照表格抄數字和正負號")
                    continue

                # #11 原句
                if quote is None:
                    continue
                if "..." in quote or "…" in quote:
                    add("#11", loc, "原句用了省略號", "改取一段連續的原文")
                    continue
                if normalize(quote) not in normalize(page_text):
                    where = f"PDF p. {c.group('p1')}" if c.group("p1") else "原文"
                    add("#11", loc, f"原句不在{where}：{quote[:60]}", "核對頁碼和原文；被頁碼、頁首或表格打斷時改取單頁連續片段")
                    continue
                npk = signed_text(page_text)
                for num in NUM_RE.findall(signed_text(quote)):
                    num = num.rstrip(".,")
                    if num and not number_in(num, npk):
                        add("#11", loc, f"原句的數字 `{num}` 和 PDF 不符（正負號或位數）", "核對數字和正負號")

    # #16：以連結的方式把 query 頁當出處
    for p in pages:
        if p.is_meta or p.type == "query":
            continue
        for i, line in enumerate(p.lines, 1):
            if i <= p.fm_end:
                continue
            _, cites = find_citations(line)
            if cites and any(t in query_slugs for t in LINK_RE.findall(line)):
                add("#16", f"{p.rel}:{i}", "引用行連到 query 頁", "出處改用來源頁和 raw/；query 頁只能當延伸閱讀")

    # #13 raw 沒有被修改
    if shutil.which("git"):
        diff = subprocess.run(["git", "diff", "--stat", "HEAD", "--", "raw/"], cwd=root, capture_output=True, text=True)
        status = subprocess.run(["git", "status", "--porcelain", "raw/"], cwd=root, capture_output=True, text=True)
        if diff.returncode or status.returncode:
            add("#13", "raw/", "無法執行 git 檢查", "確認專案是 git repository")
        else:
            changed = [l for l in (diff.stdout + status.stdout).splitlines()
                       if l.strip() and not re.search(r"(^|/)\.[^/\s]+\s*$", l.split("|")[0].strip())
                       and "files changed" not in l and "file changed" not in l]
            for l in changed:
                add("#13", "raw/", f"raw/ 有變動：{l.strip()}", "還原 raw/；raw/ 是唯讀的")
    else:
        add("#13", "raw/", "找不到 git，無法檢查", "安裝 git")

    return issues


# ---------------------------------------------------------------------------
# 報告
# ---------------------------------------------------------------------------

def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def write_report(root: Path, issues: list[Issue]) -> str:
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    warnings = [x for x in issues if x.level == "警告"]
    issues = [x for x in issues if x.level != "警告"]
    fmt = sum(1 for x in issues if x.category == "格式")
    lines = [
        f"# Lint 報告：{now}",
        "",
        "## 摘要",
        f"- 🧮 腳本檢查：{len(issues)} 個問題（格式類 {fmt}、內容類 {len(issues) - fmt}）；另有 {len(warnings)} 個警告（不影響結果）",
        "",
        "## 問題列表",
    ]
    if issues:
        lines += ["| # | 檢查項目 | 類別 | 位置 | 問題 | 建議修法 |", "|---|---|---|---|---|---|"]
        for n, x in enumerate(issues, 1):
            lines.append(f"| {n} | {x.check} {CHECK_NAME.get(x.check, '')} | {x.category} | {cell(x.location)} | {cell(x.problem)} | {cell(x.fix)} |")
    else:
        lines.append("（沒有問題）")
    if warnings:
        lines += ["", "## 警告（不影響結果，需要人工判斷）", "",
                  "| # | 檢查項目 | 位置 | 可能的問題 | 建議 |", "|---|---|---|---|---|"]
        for n, x in enumerate(warnings, 1):
            lines.append(f"| {n} | {x.check} {CHECK_NAME.get(x.check, '')} | {cell(x.location)} | {cell(x.problem)} | {cell(x.fix)} |")

    report = root / "lint-report.md"
    ai = "## 🧑‍⚖️ AI 審查\n\n（尚未執行）\n"
    if report.is_file():
        old = report.read_text(encoding="utf-8")
        m = re.search(r"^## 🧑‍⚖️ AI 審查.*", old, re.M | re.S)
        if m:
            ai = m.group(0).rstrip() + "\n"
    text = "\n".join(lines) + "\n\n" + ai
    report.write_text(text, encoding="utf-8")
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description="拖延研究 LLM Wiki 的腳本檢查（docs/lint-spec.md）")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="專案根目錄")
    ap.add_argument("--no-report", action="store_true", help="只印出結果，不寫 lint-report.md")
    args = ap.parse_args()
    root = args.root.resolve()

    for tool in ("pdftotext", "pdfinfo"):
        if not shutil.which(tool):
            print(f"錯誤：找不到 {tool}，請先安裝 poppler（macOS：brew install poppler）", file=sys.stderr)
            return 2
    if not (root / "wiki").is_dir():
        print(f"錯誤：{root} 底下沒有 wiki/", file=sys.stderr)
        return 2

    allx = run_checks(root)
    issues = [x for x in allx if x.level != "警告"]
    warnings = [x for x in allx if x.level == "警告"]
    fmt = sum(1 for x in issues if x.category == "格式")
    for x in issues:
        print(f"[{x.check} {x.category}] {x.location}  {x.problem}")
    for x in warnings:
        print(f"[{x.check} 警告] {x.location}  {x.problem}")
    print(f"共 {len(issues)} 個問題（格式類 {fmt}、內容類 {len(issues) - fmt}）；警告 {len(warnings)} 個")
    if not args.no_report:
        write_report(root, allx)
        print("已寫入 lint-report.md")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
