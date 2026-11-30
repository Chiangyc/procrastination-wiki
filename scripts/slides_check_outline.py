#!/usr/bin/env python3
"""G3 大綱結構檢查（腳本）。

大綱格式：05-outline.md 裡的第一個 ```json 區塊，欄位見 .agents/workflows/topic-slides.md §3 N3。
結束碼：0 通過；1 退回 N3。
"""

from __future__ import annotations

import sys

import slides_common as sc

SECTIONS = ["開場", "是什麼", "為什麼", "影響", "怎麼改善", "結尾"]
SLIDE_KINDS = {"cover", "guide", "content", "debate", "summary", "references"}
CONNECTOR_FIELDS = ("title", "prompt", "transition")


def check_outline(outline: dict, cards: dict, run: dict, res: sc.Result) -> None:
    th = run["thresholds"]
    slides = outline.get("slides", [])
    # 5. 頁數
    if not th["pages_min"] <= len(slides) <= th["pages_max"]:
        res.add("全部", f"總頁數 {len(slides)} 頁，不在 {th['pages_min']}–{th['pages_max']} 頁之間")
    nums = [s.get("n") for s in slides]
    if nums != list(range(1, len(slides) + 1)):
        res.add("全部", "頁碼 n 必須從 1 開始連續編號")
    refs = [s for s in slides if s.get("kind") == "references"]
    if len(refs) != 1 or slides[-1].get("kind") != "references":
        res.add("全部", "必須有一頁、而且只有一頁參考文獻（kind: references），放在最後")

    # 1. 四大問題各至少 N 頁，依序排列
    order = []
    for s in slides:
        sec = s.get("section")
        if sec not in SECTIONS:
            res.add(f"第 {s.get('n')} 頁", f"section `{sec}` 不合法（只能是 {'、'.join(SECTIONS)}）")
        elif not order or order[-1] != sec:
            order.append(sec)
    if [x for x in order if x in sc.QUESTIONS] != list(sc.QUESTIONS):
        res.add("全部", f"四大問題的段落順序應為 是什麼 → 為什麼 → 影響 → 怎麼改善，且每段連續（目前：{' → '.join(order)}）")
    for q in sc.QUESTIONS:
        n = sum(1 for s in slides if s.get("section") == q)
        if n < th["pages_per_question_min"]:
            res.add(q, f"只有 {n} 頁，至少要 {th['pages_per_question_min']} 頁")
    plan = outline.get("page_plan", {})
    for q in sc.QUESTIONS:
        n = sum(1 for s in slides if s.get("section") == q)
        if plan.get(q) is not None and plan.get(q) != n:
            res.add(q, f"page_plan 寫 {plan.get(q)} 頁，實際 {n} 頁")

    used: dict[str, int] = {}
    for s in slides:
        w = f"第 {s.get('n')} 頁"
        if s.get("kind") not in SLIDE_KINDS:
            res.add(w, f"kind `{s.get('kind')}` 不合法")
        # 4. 連接文字
        if not s.get("title"):
            res.add(w, "沒有頁標題")
        for f in CONNECTOR_FIELDS:
            v = s.get(f)
            if v:
                for p in sc.connector_problems(v, f):
                    res.add(w, f"{f}「{v}」{p}")
        # 2. 卡片存在、種類正確
        for cid in s.get("cards", []):
            c = cards.get(cid)
            if not c:
                res.add(w, f"卡片 `{cid}` 不存在")
            elif c["kind"] not in ("claim", "idea", "debate-frame"):
                res.add(w, f"卡片 `{cid}` 是 {c['kind']}，不能放在 cards（term 卡放在 terms）")
            used[cid] = used.get(cid, 0) + 1
        for cid in s.get("terms", []):
            c = cards.get(cid)
            if not c or c["kind"] != "term":
                res.add(w, f"terms 裡的 `{cid}` 不是 term 卡")
        if s.get("kind") in ("content", "debate") and not s.get("cards"):
            res.add(w, "內容頁沒有任何卡片")
    for cid, n in used.items():
        if n > 1:
            res.warn(f"卡片 {cid}", f"在 {n} 頁重複使用")

    # 3. 核心爭議
    for slug in run["core_debates"]:
        pages = [s for s in slides if s.get("debate") == slug]
        if not pages:
            res.add(slug, "沒有爭議並列頁（debate 欄位）")
            continue
        ok = False
        for s in pages:
            ids = [cards[c] for c in s.get("cards", []) if c in cards]
            sides = {(c.get("debate") or "").partition(":")[2] for c in ids if (c.get("debate") or "").startswith(slug + ":")}
            frame = any(c["kind"] == "debate-frame" and c["wiki_file"].endswith(f"/{slug}.md") for c in ids)
            if sides >= {"A", "B"} and frame:
                ok = True
        if not ok:
            res.add(slug, "爭議並列頁必須在同一頁放兩方的卡片，以及至少一張該爭議頁的 debate-frame 卡")


def main() -> int:
    d = sc.slides_dir_arg()
    run = sc.check_run(d)
    cards = {c["id"]: c for c in sc.load_cards(d)}
    res = sc.Result("G3 大綱結構檢查", "05-outline-check.md", "N3")
    try:
        outline = sc.json_block(d / "05-outline.md")
    except Exception as e:  # noqa: BLE001
        res.add("05-outline.md", f"無法讀取大綱：{e}")
        return sc.finish(res, d)
    check_outline(outline, cards, run, res)
    res.notes.append(f"05-outline.md sha256：{sc.sha256(d / '05-outline.md')}")
    return sc.finish(res, d)


if __name__ == "__main__":
    sys.exit(main())
