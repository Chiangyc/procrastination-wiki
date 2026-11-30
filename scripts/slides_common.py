"""topic-slides workflow 的共用函式（.agents/workflows/topic-slides.md）。

- 正規化、數字比對、出處解析，直接沿用 scripts/lint.py。
- 每個檢查腳本都用 Result 收集問題，最後呼叫 finish() 寫報告、寫 report.md、決定結束碼。
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import lint  # noqa: E402

normalize = lint.normalize
signed_text = lint.signed_text
number_in = lint.number_in
NUM_RE = lint.NUM_RE
CITE_RE = lint.CITE_RE
LINK_RE = lint.LINK_RE
EVIDENCE_TAGS = lint.EVIDENCE_TAGS
DESIGN_TAGS = lint.DESIGN_TAGS
mask_line = lint.mask_line
find_citations = lint.find_citations
parse_frontmatter = lint.parse_frontmatter

DEFAULT_DIR = ROOT / "slides" / "procrastination"

QUESTIONS = {
    "是什麼": "what-is-procrastination",
    "為什麼": "why-we-procrastinate",
    "影響": "consequences-of-procrastination",
    "怎麼改善": "improving-procrastination",
}
CORE_DEBATES = ["tmt-vs-mood-regulation", "procrastination-performance-link", "procrastination-treatment-rcts"]
CARD_KINDS = {"claim", "idea", "debate-frame", "term"}
SPEAKERS = {"作者主張", "作者轉述論點", "轉述研究發現"}

DEFAULT_THRESHOLDS = {
    "g1_lines_per_question": 8,
    "g2_cards_per_question": 6,
    "pages_min": 12,
    "pages_max": 16,
    "pages_per_question_min": 2,
    "content_ratio_warn": 0.5,
}

# ---------------------------------------------------------------------------
# 數字規則
# ---------------------------------------------------------------------------

ASCII_DIGIT_RE = re.compile(r"[0-9０-９]")
CN_NUM = "[一二三四五六七八九十兩百千萬零〇半幾]+"
# 💡 的數字規則：中文數字＋統計單位
IDEA_STAT_RE = re.compile(CN_NUM + r"\s*(?:%|％|成|倍|分之)")
# 連接文字的數字規則：中文數字＋單位（和 lint.CN_NUM_RE 相同的單位，再加 %）
CONNECTOR_CN_NUM_RE = re.compile(CN_NUM + r"\s*(?:年|個月|週|天|倍|成|分之|％|%)")


def idea_number_problems(text: str) -> list[str]:
    out = []
    if ASCII_DIGIT_RE.search(text):
        out.append("有阿拉伯數字：" + "、".join(sorted(set(ASCII_DIGIT_RE.findall(text)))))
    m = IDEA_STAT_RE.findall(text)
    if m:
        out.append("有中文數字＋統計單位：" + "、".join(sorted(set(m))))
    return out


# ---------------------------------------------------------------------------
# 連接文字的詞表（N3 第 3 點；G3、G4 共用）
# ---------------------------------------------------------------------------

CONCLUSION_WORDS = ["證實", "顯示", "發現", "證明", "有效", "無效", "研究者認為", "學界", "共識", "通常", "大多數", "都"]
SPEAKER_WORDS = ["研究發現", "作者主張", "作者認為", "一項研究", "兩項研究", "有研究", "統合分析", "轉述"]
CAUSAL_WORDS = ["導致", "造成", "引起", "使得", "害得", "所以", "因此"]
CAUSAL_PATTERNS = [re.compile(r"讓.{0,8}變得")]


def connector_problems(text: str, kind: str) -> list[str]:
    out = []
    if ASCII_DIGIT_RE.search(text) or CONNECTOR_CN_NUM_RE.search(text):
        out.append("有數字")
    for label, words in (("研究結論用語", CONCLUSION_WORDS), ("說話者用語", SPEAKER_WORDS), ("因果字眼", CAUSAL_WORDS)):
        hit = [w for w in words if w in text]
        if hit:
            out.append(f"有{label}：" + "、".join(hit))
    for pat in CAUSAL_PATTERNS:
        if pat.search(text):
            out.append("有因果字眼：讓……變得")
    if kind == "prompt" and not text.rstrip().endswith(("？", "?")):
        out.append("引導問句沒有以問號結尾")
    return out


# 頁面上不能出現的內部字串（baseline C2）
INTERNAL_STRINGS = [".md", "wiki/", "wiki〈", "[[", "]]", "raw/", "PDF p.", "PDF pp."]


def internal_string_problems(text: str) -> list[str]:
    return [s for s in INTERNAL_STRINGS if s in text]


# 🟡 卡片的文字必須保留的說話者用語（baseline B3）
YELLOW_MARKERS = ["一項", "兩項", "有研究", "有些研究", "另一項", "另外兩項", "研究發現", "研究估計", "研究中", "調查"]


# ---------------------------------------------------------------------------
# 讀寫
# ---------------------------------------------------------------------------

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def wiki_lines(rel: str) -> list[str]:
    return (ROOT / rel).read_text(encoding="utf-8").split("\n")


def json_block(md_path: Path) -> dict:
    """從 markdown 檔案取出第一個 ```json 區塊（大綱、確認後的大綱使用這個格式）。"""
    text = md_path.read_text(encoding="utf-8")
    m = re.search(r"```json\s*\n(.*?)\n```", text, re.S)
    if not m:
        raise ValueError(f"{md_path} 裡找不到 ```json 區塊")
    return json.loads(m.group(1))


def load_cards(slides_dir: Path) -> list[dict]:
    data = read_json(slides_dir / "03-cards.json")
    return data["cards"] if isinstance(data, dict) else data


STRENGTH_NOTE_RE = "」?\\s*[（(]作者原文用語[）)]"


def quote_parts(wiki_text: str) -> tuple[str | None, str]:
    """卡片 wiki_text 的英文原句，以及原句後面的剩餘文字（表格出處的「列：…；數字」在這裡）。"""
    masked, cites = find_citations(wiki_text)
    if not cites:
        return None, ""
    return lint.quote_after(wiki_text, cites[0].group(0))


def stat_problem(stat: str, wiki_text: str) -> str | None:
    """stat 必須逐字出現在英文原句裡；表格出處則可以出現在「列：…；」後面的數字部分。"""
    quote, rest = quote_parts(wiki_text)
    if quote and stat in quote:
        return None
    if "列：" in rest and stat in rest.split("；", 1)[-1]:
        return None
    return f"stat「{stat}」沒有逐字出現在英文原句（或表格數字）裡"


def strength_problem(strength: str, wiki_text: str) -> str | None:
    """強弱的形容只能用 wiki 標明「作者原文用語」的詞。"""
    claim_part = mask_line(wiki_text)
    if re.search(re.escape(strength) + STRENGTH_NOTE_RE, claim_part):
        return None
    return f"strength「{strength}」不是 wiki 標明（作者原文用語）的詞"


def cite_display(cite: str) -> str:
    """'Steel, 2007' → 'Steel (2007)'；'Rozental et al., 2018' → 'Rozental et al. (2018)'。"""
    m = re.match(r"^(.*), (\d{4}[a-z]?)$", cite.strip())
    return f"{m.group(1)} ({m.group(2)})" if m else cite


# ---------------------------------------------------------------------------
# wiki 版本
# ---------------------------------------------------------------------------

def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def wiki_matches_tag(tag: str) -> tuple[bool, str]:
    commit = git("rev-parse", f"{tag}^{{commit}}")
    if commit.returncode:
        return False, f"找不到 tag {tag}"
    diff = git("diff", "--quiet", tag, "--", "wiki/")
    untracked = git("ls-files", "--others", "--exclude-standard", "wiki/").stdout.strip()
    if diff.returncode or untracked:
        return False, f"工作區的 wiki/ 和 {tag} 不同"
    return True, commit.stdout.strip()


def check_run(slides_dir: Path) -> dict:
    run = read_json(slides_dir / "00-run.json")
    ok, msg = wiki_matches_tag(run["tag"])
    if not ok or msg != run["commit"]:
        print(f"⛔ wiki 版本和 00-run.json 不一致：{msg}", file=sys.stderr)
        sys.exit(2)
    return run


# ---------------------------------------------------------------------------
# 報告和 report.md
# ---------------------------------------------------------------------------

@dataclass
class Result:
    node: str              # 例如 "G2 卡片檢查"
    report_file: str       # 例如 "04-card-check.md"
    back_to: str           # 失敗時退回的節點，例如 "N2"
    problems: list[tuple[str, str]] = field(default_factory=list)   # (位置, 問題)
    warnings: list[tuple[str, str]] = field(default_factory=list)
    stop: list[tuple[str, str]] = field(default_factory=list)       # 需要停止 run 的問題
    back_override: str | None = None
    notes: list[str] = field(default_factory=list)

    def add(self, where: str, msg: str) -> None:
        self.problems.append((where, msg))

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append((where, msg))

    def halt(self, where: str, msg: str) -> None:
        self.stop.append((where, msg))

    @property
    def verdict(self) -> str:
        if self.stop:
            return "⛔ 停止"
        if self.problems:
            return f"退回 {self.back_override or self.back_to}"
        if self.warnings:
            return "通過（有警告）"
        return "通過"


def _table(rows: list[tuple[str, str]]) -> list[str]:
    out = ["| # | 位置 | 問題 |", "|---|---|---|"]
    for i, (w, m) in enumerate(rows, 1):
        out.append(f"| {i} | {w.replace('|', '¦')} | {m.replace('|', '¦')} |")
    return out


def round_of(slides_dir: Path, node: str) -> int:
    report = slides_dir / "report.md"
    if not report.is_file():
        return 1
    code = node.split()[0]
    return 1 + len(re.findall(rf"^## .*\| {re.escape(code)} ", report.read_text(encoding="utf-8"), re.M))


def append_report(slides_dir: Path, node: str, kind: str, result: str, details: list[str], files: list[str], round_no: int | None = None) -> None:
    report = slides_dir / "report.md"
    if not report.is_file():
        report.write_text("# topic-slides 執行紀錄\n\n> 依時間順序往下加，不覆蓋。格式見 `.agents/workflows/topic-slides.md` §8。\n", encoding="utf-8")
    rnd = round_no or round_of(slides_dir, node)
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [f"\n## {now} | {node} | 第 {rnd} 輪\n", f"- 類型：{kind}", f"- 結果：{result}"]
    lines += [f"- {d}" for d in details]
    if files:
        lines.append("- 報告：" + "、".join(files))
    with report.open("a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def finish(res: Result, slides_dir: Path, kind: str = "腳本", extra_md: list[str] | None = None) -> int:
    rnd = round_of(slides_dir, res.node)
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    md = [f"# {res.node}（第 {rnd} 輪）", "", f"- 時間：{now}", f"- 結果：**{res.verdict}**", ""]
    md += res.notes and (["## 說明", ""] + [f"- {n}" for n in res.notes] + [""]) or []
    if res.stop:
        md += ["## ⛔ 需要停止的問題", ""] + _table(res.stop) + [""]
    if res.problems:
        md += ["## 問題", ""] + _table(res.problems) + [""]
    if res.warnings:
        md += ["## 警告（不算失敗）", ""] + _table(res.warnings) + [""]
    if extra_md:
        md += extra_md
    if not (res.stop or res.problems or res.warnings):
        md += ["沒有問題。", ""]
    (slides_dir / res.report_file).write_text("\n".join(md), encoding="utf-8")

    details = []
    if res.stop:
        details.append(f"停止原因 {len(res.stop)} 項，例如：{res.stop[0][0]}：{res.stop[0][1]}")
    if res.problems:
        details.append(f"問題 {len(res.problems)} 項，例如：{res.problems[0][0]}：{res.problems[0][1]}")
    if res.warnings:
        details.append(f"警告 {len(res.warnings)} 項")
    append_report(slides_dir, res.node, kind, res.verdict, details, [res.report_file], rnd)

    print(f"{res.node}：{res.verdict}（問題 {len(res.problems)}、停止 {len(res.stop)}、警告 {len(res.warnings)}）→ {res.report_file}")
    for w, m in (res.stop + res.problems)[:15]:
        print(f"  - {w}：{m}")
    return 2 if res.stop else (1 if res.problems else 0)


def slides_dir_arg(argv: list[str] | None = None) -> Path:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", type=Path, default=DEFAULT_DIR, help="中間產物的資料夾")
    args, _ = ap.parse_known_args(argv)
    return args.dir.resolve()
