#!/usr/bin/env python3
"""G4 忠實度檢查（腳本部分）。通過後才做 AI 審查（prompts/faithfulness-review.md）。

結束碼：0 通過；1 退回 N4。
"""

from __future__ import annotations

import sys

import slides_common as sc

CONNECTOR_FIELDS = ("title", "prompt", "transition")


def source_cites() -> set[str]:
    out = set()
    for p in (sc.ROOT / "wiki" / "sources").glob("*.md"):
        fm, _ = sc.parse_frontmatter(p.read_text(encoding="utf-8").split("\n"))
        if fm.get("cite"):
            out.add(fm["cite"])
    return out


def main() -> int:
    d = sc.slides_dir_arg()
    sc.check_run(d)
    cards = {c["id"]: c for c in sc.load_cards(d)}
    outline = sc.json_block(d / "06-outline-approved.md")
    script = sc.read_json(d / "07-script.json")
    res = sc.Result("G4 忠實度檢查", "08-faithfulness-check.md", "N4")
    known_cites = source_cites()

    o_slides = outline["slides"]
    s_slides = script.get("slides", [])
    if len(o_slides) != len(s_slides):
        res.add("全部", f"逐頁稿 {len(s_slides)} 頁，確認後的大綱 {len(o_slides)} 頁")

    for o, s in zip(o_slides, s_slides):
        w = f"第 {o['n']} 頁"
        if s.get("slide") != o["n"] or s.get("section") != o.get("section") or s.get("kind") != o.get("kind"):
            res.add(w, "頁碼、section 或 kind 和大綱不一致")
        # 3、3a 連接文字
        for f in CONNECTOR_FIELDS:
            if (s.get(f) or None) != (o.get(f) or None):
                res.add(w, f"{f} 和確認後的大綱不是逐字相同")
            if s.get(f):
                for p in sc.connector_problems(s[f], f):
                    res.add(w, f"{f}「{s[f]}」{p}")
        # 2. 卡片和順序
        blocks = s.get("blocks", [])
        if [b.get("card") for b in blocks] != o.get("cards", []):
            res.add(w, "使用的卡片或順序和大綱不一致")
        # 5a. 名詞解釋
        terms = s.get("terms", [])
        for t in terms:
            if t not in cards or cards[t]["kind"] != "term":
                res.add(w, f"terms 裡的 `{t}` 不是 term 卡")
        for t in o.get("terms", []):
            if t not in terms:
                res.add(w, f"大綱列出的 term 卡 `{t}` 沒有出現")

        want_cites = []
        for b in blocks:
            cid = b.get("card")
            c = cards.get(cid)
            bw = f"{w}・卡片 {cid}"
            if not c:
                res.add(bw, "卡片不存在")
                continue
            text = b.get("text", "")
            # 1. 逐字相同
            allowed = {c.get("claim_zh")} | ({c["display"]} if c.get("display") else set())
            if text not in allowed:
                res.add(bw, "text 不是卡片的 display 或 claim_zh（逐字）")
            # 1a. stat、strength 只能用卡片上的
            for st in b.get("stat") or []:
                if st not in (c.get("stat") or []):
                    res.add(bw, f"stat「{st}」不是這張卡片的 stat")
            if b.get("strength") and b["strength"] != c.get("strength"):
                res.add(bw, "strength 和卡片不同")
            # 4. 🟡 用語
            if c.get("evidence") == "🟡[單一研究]" and "［原始研究" in (c.get("relay") or "") and not any(m in text for m in sc.YELLOW_MARKERS):
                res.add(bw, "🟡 卡片的文字沒有「一項／兩項／有研究」等用語")
            # 5. 💡 數字規則
            if c["kind"] == "idea":
                for p in sc.idea_number_problems(text):
                    res.add(bw, f"💡 區塊{p}")
            # 6. 數字都能在卡片的 wiki_text 找到
            if c["kind"] in ("claim", "debate-frame"):
                src = sc.signed_text(c.get("wiki_text", ""))
                for n in sc.NUM_RE.findall(sc.signed_text(" ".join([text] + list(b.get("stat") or [])))):
                    n = n.rstrip(".,")
                    if n and not sc.number_in(n, src):
                        res.add(bw, f"數字 `{n}` 在卡片的 wiki_text 裡找不到")
            if c["kind"] == "claim" and c.get("cite") and c["cite"] not in want_cites:
                want_cites.append(c["cite"])
        # 7. 頁尾出處
        if s.get("footer_cites", []) != want_cites:
            res.add(w, f"footer_cites 應為 {want_cites}")
        for cite in want_cites:
            if cite not in known_cites:
                res.add(w, f"出處 `{cite}` 沒有對應的來源頁，無法產生參考文獻")
        # 8. 內部字串
        all_text = " ".join([s.get(f) or "" for f in CONNECTOR_FIELDS] + [b.get("text", "") for b in blocks]
                            + [x for b in blocks for x in (b.get("stat") or [])] + [b.get("strength") or "" for b in blocks])
        for bad in sc.internal_string_problems(all_text):
            res.add(w, f"出現內部字串 `{bad}`")
    return sc.finish(res, d)


if __name__ == "__main__":
    sys.exit(main())
