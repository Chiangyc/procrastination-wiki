#!/usr/bin/env python3
"""N0 設定 run：記下 wiki 版本和門檻，寫 00-run.json。

用法：python3 scripts/slides_init.py [--dir slides/procrastination] [--tag wiki-v1]
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys

import slides_common as sc


def main() -> int:
    ap = argparse.ArgumentParser(description="N0 設定 run")
    ap.add_argument("--dir", type=sc.Path, default=sc.DEFAULT_DIR)
    ap.add_argument("--tag", default="wiki-v1")
    args = ap.parse_args()
    d = args.dir.resolve()

    ok, commit = sc.wiki_matches_tag(args.tag)
    if not ok:
        print(f"⛔ 不能開始：{commit}", file=sys.stderr)
        return 2
    if (d / "00-run.json").exists():
        print(f"⛔ {d / '00-run.json'} 已存在；要開新的 run，請先把舊資料夾改名", file=sys.stderr)
        return 2
    d.mkdir(parents=True, exist_ok=True)
    run = {
        "tag": args.tag,
        "commit": commit,
        "created": dt.datetime.now().isoformat(timespec="seconds"),
        "questions": sc.QUESTIONS,
        "core_debates": sc.CORE_DEBATES,
        "thresholds": sc.DEFAULT_THRESHOLDS,
    }
    sc.write_json(d / "00-run.json", run)
    sc.append_report(d, "N0 設定 run", "腳本", "完成", [f"wiki：{args.tag}（{commit[:10]}）"], ["00-run.json"], 1)
    print(f"N0 完成：{d / '00-run.json'}（{args.tag} = {commit[:10]}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
