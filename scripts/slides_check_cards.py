#!/usr/bin/env python3
"""G2 卡片檢查（腳本部分）。通過後才做 AI 審查（prompts/card-review.md）。

結束碼：0 通過；1 退回 N2；2 ⛔ 停止（wiki 本身違反規則）。
"""

from __future__ import annotations

import re
import sys

import slides_common as sc

PUNCT = "，；：。、？！,;:"
BULLET_RE = re.compile(r"^(\s*)(?:[-*]\s+|>\s*)")


def indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def child_lines(lines: list[str], idx: int) -> list[tuple[int, str]]:
    """第 idx 行（0-based）底下縮排更深的連續子項目。"""
    base = indent(lines[idx])
    out = []
    j = idx + 1
    while j < len(lines):
        ln = lines[j]
        if not ln.strip() or indent(ln) <= base:
            break
        out.append((j + 1, ln))
        j += 1
    return out


def claim_text(line: str) -> str:
    """出處前面的中文說法：去掉項目符號，取到第一個證據標記為止。"""
    body = BULLET_RE.sub("", line, count=1).strip()
    cut = min([body.find(t) for t in sc.EVIDENCE_TAGS if t in body] or [len(body)])
    return body[:cut].strip()


def parse_meta(line: str) -> dict:
    masked, cites = sc.find_citations(line)
    head = masked[: cites[0].start()] if cites else masked
    evid = [t for t in sc.EVIDENCE_TAGS if t in head]
    design = [t for t in sc.DESIGN_TAGS if t in head]
    meta = {"evidence": evid[0] if len(evid) == 1 else None, "design": design[0] if len(design) == 1 else None,
            "cite": None, "location": None, "relay": None}
    if cites:
        c = cites[0]
        meta["cite"] = f"{c.group('author')}, {c.group('year')}"
        inner = c.group(0)[1:-1]
        prefix = meta["cite"] + ", "
        meta["location"] = inner[len(prefix):] if inner.startswith(prefix) else None
    relays = re.findall(r"［[^］]*］", line)
    meta["relay"] = " ".join(relays) if relays else None
    return meta


def expected_speaker(line: str) -> str:
    if "［轉述：" in line:
        return "作者轉述論點"
    if "［原始研究：" in line:
        return "轉述研究發現"
    return "作者主張"


def table_cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def main() -> int:
    d = sc.slides_dir_arg()
    run = sc.check_run(d)
    th = run["thresholds"]
    retrieved = {p["file"] for p in sc.read_json(d / "01-retrieval.json")["pages"]}
    cards = sc.load_cards(d)
    res = sc.Result("G2 卡片檢查", "04-card-check.md", "N2")
    seen = set()
    per_q = {q: 0 for q in run["questions"]}
    debate_sides: dict[str, set] = {s: set() for s in run["core_debates"]}

    for c in cards:
        cid = c.get("id", "?")
        w = f"卡片 {cid}"
        if cid in seen:
            res.add(w, "id 重複")
        seen.add(cid)
        kind = c.get("kind")
        if kind not in sc.CARD_KINDS:
            res.add(w, f"kind `{kind}` 不合法")
            continue
        q = c.get("question")
        if q is not None and q not in run["questions"]:
            res.add(w, f"question `{q}` 不是四大問題之一")
        rel = c.get("wiki_file", "")
        if rel not in retrieved:
            res.add(w, f"`{rel}` 不在 01-retrieval.json 裡")
            continue
        lines = sc.wiki_lines(rel)
        ln = c.get("line")
        if not isinstance(ln, int) or not 1 <= ln <= len(lines):
            res.add(w, f"行號 {ln} 超出 `{rel}` 的範圍")
            continue
        idx = ln - 1

        # 1. wiki_text 逐字相同
        if kind == "idea":
            end = c.get("line_end", ln)
            actual = "\n".join(lines[idx:end])
            if not lines[idx].lstrip().startswith("> 💡[教學用例子"):
                res.add(w, "idea 卡的第一行不是 💡 區塊的開頭")
            if end < len(lines) and lines[end].lstrip().startswith(">"):
                res.add(w, "idea 卡沒有包含整個 💡 區塊（line_end 之後還有 > 開頭的行）")
        else:
            actual = lines[idx]
        if c.get("wiki_text") != actual:
            res.add(w, f"wiki_text 和 `{rel}` 第 {ln} 行不是逐字相同")
            continue

        if kind == "claim":
            # 2. notes 包含所有子項目
            want = child_lines(lines, idx)
            got = [(n.get("line"), n.get("text")) for n in c.get("notes", [])]
            if got != want:
                missing = [n for n, _ in want if n not in [g[0] for g in got]]
                res.add(w, f"notes 和 wiki 的子項目不一致（應該是第 {', '.join(map(str, [n for n, _ in want])) or '無'} 行；缺 {missing or '無'}，或文字不同）")
            # 3. claim_zh
            if c.get("claim_zh") != claim_text(actual):
                res.add(w, "claim_zh 不是 wiki_text 中出處前的文字")
            # 7. 一定有出處
            meta = parse_meta(actual)
            if not meta["cite"]:
                res.add(w, "claim 卡的 wiki_text 沒有出處，不能做成主要卡片")
                continue
            # 5. 標記一致
            for key in ("evidence", "design", "cite", "location", "relay"):
                if (c.get(key) or None) != meta[key]:
                    res.add(w, f"{key} 應為 `{meta[key]}`，卡片寫 `{c.get(key)}`")
            # 6. 說話者
            sp = expected_speaker(actual)
            if c.get("speaker") != sp:
                res.add(w, f"speaker 應為「{sp}」，卡片寫「{c.get('speaker')}」")
            # 4. display
            disp = c.get("display")
            cz = c.get("claim_zh") or ""
            if disp:
                if not cz.startswith(disp):
                    res.add(w, "display 不是 claim_zh 的開頭部分")
                else:
                    rest = cz[len(disp):]
                    if rest and not (disp[-1] in PUNCT or rest[0] in PUNCT):
                        res.add(w, "display 沒有在標點處截斷")
                    first = min([cz.find(p) for p in PUNCT if p in cz] or [len(cz)])
                    if len(disp) < first:
                        res.add(w, "display 截掉了第一個子句（說話者用語）")
            # 10. stat、strength
            stats = c.get("stat") or []
            if not isinstance(stats, list):
                res.add(w, "stat 必須是字串的清單")
                stats = []
            for st in stats:
                prob = sc.stat_problem(st, actual)
                if prob:
                    res.add(w, prob)
            if c.get("strength"):
                prob = sc.strength_problem(c["strength"], actual)
                if prob:
                    res.add(w, prob)
            if c.get("evidence") == "🟡[單一研究]" and "［原始研究" in (c.get("relay") or ""):
                text = disp or cz
                if not any(m in text for m in sc.YELLOW_MARKERS):
                    res.add(w, "轉述研究發現的 🟡 卡片，文字沒有「一項／兩項／有研究」等用語（display 截掉了說話者，或 wiki 本身少寫）")
            if q in per_q:
                per_q[q] += 1
            deb = c.get("debate")
            if deb:
                slug, _, side = deb.partition(":")
                if slug in debate_sides and side in ("A", "B"):
                    debate_sides[slug].add(side)
                else:
                    res.add(w, f"debate `{deb}` 格式應為 `爭議頁:A` 或 `爭議頁:B`")
        elif kind == "idea":
            for p in sc.idea_number_problems(actual):
                res.halt(w, f"wiki 的 💡 區塊本身違反 💡 數字規則（{p}）；請修 wiki，不能改寫卡片")
            if c.get("claim_zh") != "\n".join(BULLET_RE.sub("", l, count=1) for l in actual.split("\n")[1:]).strip():
                res.add(w, "idea 卡的 claim_zh 應為 💡 區塊第二行起的內文（去掉行首的 >）")
        elif kind == "term":
            if rel != "wiki/glossary.md" or not actual.startswith("|") or set(actual.replace("|", "").strip()) <= {"-", " "}:
                res.add(w, "term 卡必須是 wiki/glossary.md 表格的一列")
                continue
            cells = table_cells(actual)
            if len(cells) < 3 or cells[0] == "中文":
                res.add(w, "term 卡不能是表頭")
                continue
            for key, val in (("term_zh", cells[0]), ("term_en", cells[1]), ("definition", cells[2])):
                if c.get(key) != val:
                    res.add(w, f"{key} 應為 `{val}`")
            if not cells[2]:
                res.add(w, "glossary 這一列沒有說明，不能做成 term 卡")
        elif kind == "debate-frame":
            if not rel.startswith("wiki/debates/"):
                res.add(w, "debate-frame 卡必須來自 wiki/debates/")
            if c.get("claim_zh") != BULLET_RE.sub("", actual, count=1).strip():
                res.add(w, "debate-frame 卡的 claim_zh 應為該行去掉項目符號後的全文")

    # 9. 卡片層級的覆蓋率
    for q, n in per_q.items():
        if n < th["g2_cards_per_question"]:
            res.add(q, f"claim 卡只有 {n} 張，低於 {th['g2_cards_per_question']} 張")
    for slug, sides in debate_sides.items():
        if sides != {"A", "B"}:
            res.add(slug, f"核心爭議頁兩方的卡片不齊（目前：{'、'.join(sorted(sides)) or '無'}）")
    res.notes.append("claim 卡數：" + "、".join(f"{q} {n} 張" for q, n in per_q.items()) + f"；全部卡片 {len(cards)} 張")
    return sc.finish(res, d)


if __name__ == "__main__":
    sys.exit(main())
