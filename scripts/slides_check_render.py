#!/usr/bin/env python3
"""G5 渲染檢查（腳本部分）：用 Playwright 的無頭 Chromium，在 1280×720 逐頁截圖和量測。

通過後才做 AI 看截圖（prompts/render-review.md）。
結束碼：0 通過（可能有警告）；1 退回 N5（模板問題）或 N3（內容量問題）。
"""

from __future__ import annotations

import re
import sys

import slides_common as sc
from slides_render import plain

W, H, BAR = 1280, 720, 44

MEASURE_JS = r"""
(n) => {
  show(n);
  const s = document.querySelectorAll('.slide')[n];
  const sr = s.getBoundingClientRect();
  const foot = s.querySelector('.foot').getBoundingClientRect();
  const nav = document.getElementById('nav').getBoundingClientRect();
  const rect = el => { const r = el.getBoundingClientRect(); return {x:r.left, y:r.top, w:r.width, h:r.height, r:r.right, b:r.bottom}; };
  const regions = Array.from(s.querySelectorAll(':scope > .region')).filter(e => e.offsetParent !== null)
                       .map(e => ({cls: e.className, ...rect(e)}));
  const inner = Array.from(s.querySelectorAll('.region, .block')).filter(e => e.offsetParent !== null && !e.closest('.foot'))
                       .map(e => ({cls: e.className, ...rect(e)}));
  const clipped = Array.from(s.querySelectorAll('.region, .block, [data-key]'))
                       .filter(e => e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2)
                       .map(e => e.getAttribute('data-key') || e.className);
  const keys = {};
  s.querySelectorAll('[data-key]').forEach(e => { keys[e.getAttribute('data-key')] = e.innerText; });
  const stray = [];
  const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const t = walker.currentNode;
    if (!t.textContent.trim()) continue;
    if (!t.parentElement.closest('[data-key],[data-fixed]')) stray.push(t.textContent.trim());
  }
  return {slide: rect(s), foot: rect(s.querySelector('.foot')), nav: rect(document.getElementById('nav')),
          regions, inner, clipped, keys, stray, text: s.innerText};
}
"""


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def expected_keys(script: dict, cards: dict, cites_order: list[str], bib: dict) -> dict[int, dict]:
    out = {}
    for s in script["slides"]:
        n = s["slide"]
        e = {f"s{n}.section": s.get("section", ""), f"s{n}.title": plain(s["title"])}
        for f in ("prompt", "transition"):
            if s.get(f):
                e[f"s{n}.{f}"] = plain(s[f])
        for i, b in enumerate(s.get("blocks", [])):
            e[f"s{n}.b{i}"] = plain(b["text"])
            if cards[b["card"]]["kind"] == "claim" and cards[b["card"]].get("cite"):
                e[f"s{n}.b{i}.cite"] = sc.cite_display(cards[b["card"]]["cite"])
            if b.get("stat"):
                e[f"s{n}.b{i}.stat"] = "；".join(b["stat"])
            if b.get("strength"):
                e[f"s{n}.b{i}.strength"] = b["strength"]
        for j, t in enumerate(s.get("terms", [])):
            e[f"s{n}.t{j}.name"] = f"{cards[t]['term_zh']}（{cards[t]['term_en']}）"
            e[f"s{n}.t{j}.def"] = cards[t]["definition"]
        if s.get("footer_cites"):
            e[f"s{n}.foot"] = "；".join(sc.cite_display(c) for c in s["footer_cites"])
        if s.get("kind") == "references":
            for i, c in enumerate(sorted(cites_order, key=lambda c: bib.get(c, c))):
                e[f"ref.{i}"] = re.sub(r"\*(.+?)\*", r"\1", bib.get(c, c))
        out[n] = e
    return out


def overlap(a: dict, b: dict) -> float:
    w = min(a["r"], b["r"]) - max(a["x"], b["x"])
    h = min(a["b"], b["b"]) - max(a["y"], b["y"])
    return w * h if w > 0 and h > 0 else 0.0


def main() -> int:
    from playwright.sync_api import sync_playwright
    from slides_render import bibliography

    d = sc.slides_dir_arg()
    run = sc.check_run(d)
    ratio_warn = run["thresholds"]["content_ratio_warn"]
    cards = {c["id"]: c for c in sc.load_cards(d)}
    script = sc.read_json(d / "07-script.json")
    cites = []
    for s in script["slides"]:
        for c in s.get("footer_cites", []):
            if c not in cites:
                cites.append(c)
    exp = expected_keys(script, cards, cites, bibliography())
    shots = d / "10-screenshots"
    shots.mkdir(exist_ok=True)
    res = sc.Result("G5 渲染檢查", "10-render-check.md", "N5")
    content_issue = False
    content_count = 0
    rows = ["## 每頁量測", "", "| 頁 | 內容比例 | 截圖 |", "|---|---|---|"]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H + BAR})
        page.goto((d / "09-deck.html").resolve().as_uri())
        n_slides = page.evaluate("document.querySelectorAll('.slide').length")
        if n_slides != len(script["slides"]):
            res.add("全部", f"渲染出 {n_slides} 頁，逐頁稿 {len(script['slides'])} 頁")
        for idx in range(n_slides):
            n = idx + 1
            w = f"第 {n} 頁"
            m = page.evaluate(MEASURE_JS, idx)
            shot = shots / f"slide-{n:02d}.png"
            page.locator(".slide.active").screenshot(path=str(shot))
            sl, foot, nav = m["slide"], m["foot"], m["nav"]
            if abs(sl["w"] - W) > 2 or abs(sl["h"] - H) > 2:
                res.add(w, f"頁面大小是 {sl['w']:.0f}×{sl['h']:.0f}，不是 {W}×{H}")
            # 1. 溢出、被頁尾蓋住
            content = [r for r in m["regions"] if "foot" not in r["cls"]]
            for r in m["inner"]:
                if r["b"] > foot["y"] + 1 or r["r"] > sl["r"] + 1 or r["x"] < sl["x"] - 1:
                    res.add(w, f"內容區塊（{r['cls']}）超出可用範圍或被頁尾蓋住")
                    content_issue = True
                    content_count += 1
            for c in m["clipped"]:
                res.add(w, f"文字被裁切：{c}")
                content_issue = True
                content_count += 1
            # 2. 重疊（含導覽列）
            boxes = m["regions"] + [{"cls": "nav", **nav}]
            for i in range(len(boxes)):
                for j in range(i + 1, len(boxes)):
                    if overlap(boxes[i], boxes[j]) > 4:
                        res.add(w, f"元素重疊：{boxes[i]['cls']} 和 {boxes[j]['cls']}")
            if overlap(nav, sl) > 0:
                res.add(w, "導覽列和頁面重疊")
            # 3. 文字和逐頁稿一致
            want = exp.get(n, {})
            got = m["keys"]
            for k, v in want.items():
                if k not in got:
                    res.add(w, f"缺少文字 {k}")
                elif norm(got[k]) != norm(v):
                    res.add(w, f"{k} 的文字和逐頁稿不同")
            for k in got:
                if k not in want:
                    res.add(w, f"多出文字 {k}")
            for t in m["stray"]:
                res.add(w, f"有不屬於逐頁稿或模板的文字：「{t[:30]}」")
            # 4. 內部字串
            for bad in sc.internal_string_problems(m["text"]):
                res.add(w, f"畫面上出現內部字串 `{bad}`")
            # 5. 內容比例（警告）
            kind = script["slides"][idx].get("kind") if idx < len(script["slides"]) else None
            ratio = None
            if content and kind not in ("cover", "references"):
                top = min(r["y"] for r in content)
                bottom = max(r["b"] for r in content)
                avail = foot["y"] - top
                ratio = (bottom - top) / avail if avail > 0 else 1
                if ratio < ratio_warn:
                    res.warn(w, f"內容只佔可用高度的 {ratio:.0%}（版面待審）")
            rows.append(f"| {n} | {'—' if ratio is None else f'{ratio:.0%}'} | `10-screenshots/{shot.name}` |")
        browser.close()

    template_issue = len(res.problems) > content_count
    if content_issue and template_issue:
        res.back_override = "N5（模板問題）；內容量問題另外退回 N3（之後要重新經過 H1）"
    elif content_issue:
        res.back_override = "N3（內容量問題；之後要重新經過 H1）"
    return sc.finish(res, d, extra_md=rows + [""])


if __name__ == "__main__":
    sys.exit(main())
