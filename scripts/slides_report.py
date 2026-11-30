#!/usr/bin/env python3
"""在 report.md 新增一筆紀錄，給 AI 節點、AI 審查和人工確認（H1）使用。

腳本關卡會自己寫 report.md，不需要用這支。

用法：
  python3 scripts/slides_report.py --node "G2 卡片檢查" --kind "AI 審查" --result "退回 N2" \
      --detail "失敗 3 項，例如 why-tmt-03：display 講大" \
      --model claude-opus-5-5 --attached "prompts/card-review.md、03-cards.json" \
      --file 04-card-review-ai.md
"""

from __future__ import annotations

import argparse
import sys

import slides_common as sc


def main() -> int:
    ap = argparse.ArgumentParser(description="在 report.md 新增一筆紀錄")
    ap.add_argument("--dir", type=sc.Path, default=sc.DEFAULT_DIR)
    ap.add_argument("--node", required=True, help="例如「N2 證據卡」「G2 卡片檢查」「H1 人工確認」")
    ap.add_argument("--kind", required=True, help="例如「AI」「AI 審查」「人工」")
    ap.add_argument("--result", required=True, help="通過／退回 N2／⛔ 停止／完成")
    ap.add_argument("--detail", action="append", default=[])
    ap.add_argument("--model", help="AI 使用的模型")
    ap.add_argument("--attached", help="AI 審查附上的檔案")
    ap.add_argument("--file", action="append", default=[], help="這一步產生的檔案")
    ap.add_argument("--round", type=int, help="第幾輪（不填則自動計算）")
    a = ap.parse_args()
    details = list(a.detail)
    if a.model:
        details.append(f"模型：{a.model}")
    if a.attached:
        details.append(f"對話：新對話，附 {a.attached}")
    sc.append_report(a.dir.resolve(), a.node, a.kind, a.result, details, a.file, a.round)
    print("已寫入 report.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
