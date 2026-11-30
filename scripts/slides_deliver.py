#!/usr/bin/env python3
"""N6 交件：確認所有關卡都通過後，複製到 final/ 並寫 MANIFEST.md。不做 git commit。

--accept-known-issues：只在 run 的停止條件允許時使用（例如 Run 4）。AI 審查第 2 輪沒通過的關卡改列為「已知問題」，腳本關卡仍然必須通過。
"""

from __future__ import annotations

import re
import shutil
import sys

import slides_common as sc

REQUIRED = [
    ("02-coverage-report.md", "G1"),
    ("04-card-check.md", "G2 腳本"),
    ("04-card-review-ai.md", "G2 AI"),
    ("05-outline-check.md", "G3"),
    ("06-outline-approved.md", "H1"),
    ("08-faithfulness-check.md", "G4 腳本"),
    ("08-faithfulness-review-ai.md", "G4 AI"),
    ("10-render-check.md", "G5 腳本"),
    ("10-render-review-ai.md", "G5 AI"),
    ("11-beginner-review-ai.md", "G6 AI"),
]


def verdict(path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"結果：\*\*(.+?)\*\*", text)
    return m.group(1) if m else ""


def main() -> int:
    accept_known = "--accept-known-issues" in sys.argv
    if accept_known:
        sys.argv.remove("--accept-known-issues")
    d = sc.slides_dir_arg()
    run = sc.check_run(d)
    missing, failed, warnings, known = [], [], [], []
    for name, label in REQUIRED:
        p = d / name
        if not p.is_file():
            missing.append(f"{label}（{name}）")
            continue
        if label == "H1":
            continue
        v = verdict(p)
        if not v.startswith("通過") and accept_known and label.endswith("AI"):
            known.append(f"{label}（{name}）：第 2 輪結果「{v}」，內容見該檔和 report.md")
        elif not v.startswith("通過"):
            failed.append(f"{label}（{name}）：{v or '找不到結果'}")
        elif "警告" in v:
            warnings.append(f"{label}（{name}）")
    if missing or failed:
        print("⛔ 不能交件：", file=sys.stderr)
        for x in missing:
            print(f"  - 缺少 {x}", file=sys.stderr)
        for x in failed:
            print(f"  - 未通過 {x}", file=sys.stderr)
        return 1

    final = d / "final"
    final.mkdir(exist_ok=True)
    shutil.copy2(d / "09-deck.html", final / "deck.html")
    cards = {c["id"]: c for c in sc.load_cards(d)}
    script = sc.read_json(d / "07-script.json")
    md = ["# 交件清單", "", f"- wiki：{run['tag']}（{run['commit']}）", f"- 卡片：{len(cards)} 張",
          f"- 頁數：{len(script['slides'])} 頁", f"- 簡報：`final/deck.html`（sha256 {sc.sha256(final / 'deck.html')[:16]}…）", "",
          "## 每頁使用的卡片", "", "| 頁 | 段落 | 標題 | 卡片 |", "|---|---|---|---|"]
    for s in script["slides"]:
        md.append(f"| {s['slide']} | {s.get('section', '')} | {s['title']} | {'、'.join(b['card'] for b in s.get('blocks', []))} |")
    md += ["", "## 檢查報告", ""] + [f"- {label}：`{name}`" for name, label in REQUIRED]
    md += ["", "## 未解決的警告", ""] + ([f"- {w}" for w in warnings] or ["- 無"])
    md += ["", "## 已知問題（AI 審查第 2 輪沒有通過，依本 run 的停止條件繼續）", ""] + ([f"- {k}" for k in known] or ["- 無"])
    md += ["", "完整的輪次和結果見 `report.md`。", ""]
    (final / "MANIFEST.md").write_text("\n".join(md), encoding="utf-8")
    sc.append_report(d, "N6 交件", "腳本", "完成", [f"警告 {len(warnings)} 項；已知問題 {len(known)} 項"], ["final/deck.html", "final/MANIFEST.md"])
    print("N6 完成：final/deck.html、final/MANIFEST.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
