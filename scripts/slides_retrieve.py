#!/usr/bin/env python3
"""N1 檢索 wiki：從四個主題頁沿著連結往外找兩層，加上所有爭議、迷思、策略、來源頁。

結果可重現，不用 AI。輸出 01-retrieval.json、01-retrieval.md。
"""

from __future__ import annotations

import sys

import slides_common as sc

ALWAYS_DIRS = ["debates", "myths", "strategies", "sources"]
DEPTH = 2


def main() -> int:
    d = sc.slides_dir_arg()
    sc.check_run(d)
    wiki = sc.ROOT / "wiki"
    pages = {p.stem: p for p in wiki.rglob("*.md") if p.name not in ("index.md", "log.md")}

    def links(slug: str) -> list[str]:
        text = pages[slug].read_text(encoding="utf-8")
        return [t.strip() for t in sc.LINK_RE.findall(text) if t.strip() in pages]

    found: dict[str, dict] = {}

    def add(slug: str, question: str | None, via: str, depth: int) -> None:
        rec = found.setdefault(slug, {"slug": slug, "questions": set(), "reach": set(), "via": set(), "depth": depth})
        if question and depth <= 1:
            rec["questions"].add(question)      # 主題頁直接連到：屬於這個問題
        if question:
            rec["reach"].add(question)          # 兩層內連得到
        rec["via"].add(via)
        rec["depth"] = min(rec["depth"], depth)

    for q, topic in sc.QUESTIONS.items():
        add(topic, q, "主題頁", 0)
        frontier = [topic]
        for depth in range(1, DEPTH + 1):
            nxt = []
            for s in frontier:
                for t in links(s):
                    if t in ("glossary",):
                        continue
                    first = t not in found or q not in found[t]["questions"]
                    add(t, q, s, depth)
                    if first:
                        nxt.append(t)
            frontier = nxt
    for sub in ALWAYS_DIRS:
        for p in sorted((wiki / sub).glob("*.md")):
            add(p.stem, None, f"一定納入（{sub}/）", 99)
    add("glossary", None, "術語卡來源", 99)

    out = []
    for slug, rec in sorted(found.items()):
        path = pages[slug]
        fm, _ = sc.parse_frontmatter(path.read_text(encoding="utf-8").split("\n"))
        out.append({
            "slug": slug,
            "file": str(path.relative_to(sc.ROOT)),
            "type": fm.get("type", ""),
            "questions": sorted(rec["questions"], key=list(sc.QUESTIONS).index),
            "reach": sorted(rec["reach"], key=list(sc.QUESTIONS).index),
            "via": sorted(rec["via"]),
            "depth": rec["depth"],
        })
    sc.write_json(d / "01-retrieval.json", {"depth": DEPTH, "pages": out})

    md = ["# N1 檢索結果", "", f"共 {len(out)} 頁（從主題頁往外 {DEPTH} 層，加上所有 {'、'.join(ALWAYS_DIRS)} 頁和 glossary）。", "",
          "「屬於的問題」＝主題頁直接連到；「兩層內連得到」＝從主題頁往外兩層。", "",
          "| 頁面 | type | 屬於的問題 | 兩層內連得到 | 被誰連到 |", "|---|---|---|---|---|"]
    for r in out:
        md.append(f"| `{r['file']}` | {r['type']} | {'、'.join(r['questions']) or '—'} | {'、'.join(r['reach']) or '—'} | {'、'.join(r['via'])} |")
    (d / "01-retrieval.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    sc.append_report(d, "N1 檢索 wiki", "腳本", "完成", [f"檢索到 {len(out)} 頁"], ["01-retrieval.json", "01-retrieval.md"])
    print(f"N1 完成：{len(out)} 頁 → 01-retrieval.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
