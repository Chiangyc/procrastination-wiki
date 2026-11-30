#!/usr/bin/env python3
"""G1 覆蓋率關卡（腳本）。

結束碼：0 通過；1 退回 N1；2 ⛔ 停止（wiki 資料不足）。
"""

from __future__ import annotations

import sys

import slides_common as sc


def citable_lines(rel: str) -> int:
    lines = sc.wiki_lines(rel)
    _, end = sc.parse_frontmatter(lines)
    n = 0
    for line in lines[end:]:
        _, cites = sc.find_citations(line)
        if cites:
            n += 1
    return n


def main() -> int:
    d = sc.slides_dir_arg()
    run = sc.check_run(d)
    th = run["thresholds"]
    ret = sc.read_json(d / "01-retrieval.json")["pages"]
    by_slug = {p["slug"]: p for p in ret}
    res = sc.Result("G1 覆蓋率關卡", "02-coverage-report.md", "N1")
    wiki = sc.ROOT / "wiki"

    # 1. 主題頁
    for q, topic in run["questions"].items():
        if topic not in by_slug:
            res.add(topic, f"主題頁（{q}）沒有被檢索到")
    # 2. 來源頁
    for p in sorted((wiki / "sources").glob("*.md")):
        if p.stem not in by_slug:
            res.add(p.stem, "來源頁沒有被檢索到")
    # 3. 核心爭議頁
    for slug in run["core_debates"]:
        if slug not in by_slug:
            res.add(slug, "核心爭議頁沒有被檢索到")
    # 4. 主題頁連到的頁
    for q, topic in run["questions"].items():
        text = (wiki / "topics" / f"{topic}.md").read_text(encoding="utf-8")
        for t in sc.LINK_RE.findall(text):
            t = t.strip()
            if t not in by_slug:
                res.add(topic, f"主題頁連到的 `{t}` 沒有被檢索到")
    # 5. 每個問題可做卡片的行數
    counts = {q: 0 for q in run["questions"]}
    for p in ret:
        if p["type"] not in ("concept", "strategy", "myth", "debate"):
            continue                     # 主題頁、來源頁、meta 不算（來源頁的重點都已整理進概念頁）
        n = citable_lines(p["file"])
        for q in p["questions"]:
            counts[q] += n
    for q, n in counts.items():
        if n < th["g1_lines_per_question"]:
            res.halt(q, f"可做卡片的行只有 {n} 行，低於 {th['g1_lines_per_question']} 行（wiki 資料不足）")
    res.notes.append("可做卡片的行（主題頁直接連到的概念、策略、迷思、爭議頁中，有出處的行）：" + "、".join(f"{q} {n} 行" for q, n in counts.items()))
    return sc.finish(res, d)


if __name__ == "__main__":
    sys.exit(main())
