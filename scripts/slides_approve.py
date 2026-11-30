#!/usr/bin/env python3
"""H1 人工確認：使用者確認大綱後，產生 06-outline-approved.md。

只有在 G3 對「目前這一份」05-outline.md 通過時才能執行。
使用者的決定（標籤呈現方式、頁數分配、其他修改）用參數記錄。

用法：
  python3 scripts/slides_approve.py --tag-style B --by 使用者 \
      --decision "四大問題都涵蓋" --decision "第 7 頁標題改為……"
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys

import slides_common as sc


def main() -> int:
    ap = argparse.ArgumentParser(description="H1 人工確認大綱")
    ap.add_argument("--dir", type=sc.Path, default=sc.DEFAULT_DIR)
    ap.add_argument("--tag-style", required=True, choices=["A", "B", "C"], help="標籤的呈現方式")
    ap.add_argument("--by", required=True, help="確認者")
    ap.add_argument("--decision", action="append", default=[], help="使用者的決定或修改，可重複")
    a = ap.parse_args()
    d = a.dir.resolve()
    sc.check_run(d)

    outline_path = d / "05-outline.md"
    sha = sc.sha256(outline_path)
    check = (d / "05-outline-check.md").read_text(encoding="utf-8") if (d / "05-outline-check.md").is_file() else ""
    if sha not in check or not re.search(r"結果：\*\*通過", check):
        print("⛔ G3 還沒有對目前的 05-outline.md 通過；請先跑 slides_check_outline.py", file=sys.stderr)
        return 2

    outline = sc.json_block(outline_path)
    outline["tag_style"] = a.tag_style
    approval = {
        "approved_by": a.by,
        "approved_at": dt.datetime.now().isoformat(timespec="seconds"),
        "outline_sha256": sha,
        "tag_style": a.tag_style,
        "page_plan": {q: sum(1 for s in outline["slides"] if s.get("section") == q) for q in sc.QUESTIONS},
        "decisions": a.decision,
    }
    # json_block() 讀第一個 ```json 區塊，所以大綱放在確認紀錄前面
    md = ["# 確認後的大綱（H1）", "", "## 大綱", "", "```json", json.dumps(outline, ensure_ascii=False, indent=2), "```", "",
          "## 確認紀錄", "", "```json", json.dumps(approval, ensure_ascii=False, indent=2), "```", ""]
    (d / "06-outline-approved.md").write_text("\n".join(md), encoding="utf-8")
    sc.append_report(d, "H1 人工確認", "人工", "通過", [f"確認者：{a.by}", f"標籤呈現方式：{a.tag_style}",
                     "頁數分配：" + "、".join(f"{q} {n} 頁" for q, n in approval["page_plan"].items())]
                     + [f"決定：{x}" for x in a.decision], ["06-outline-approved.md"])
    print("H1 完成：06-outline-approved.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
