#!/usr/bin/env python3
"""N5 渲染 HTML（腳本，不用 AI）：用固定模板把 07-script.json 套成 09-deck.html。

- 文字一律來自逐頁稿；模板只加固定的標示文字（💡 標示、名詞解釋、標籤說明、頁碼、參考文獻）。
- 每一段來自逐頁稿的文字都有 data-key，固定文字都有 data-fixed，讓 G5 可以逐一比對。
"""

from __future__ import annotations

import html
import json
import re
import sys

import slides_common as sc

EVIDENCE_LABEL = {
    "🟢[統合分析]": ("green", "🟢 統合分析"),
    "🟡[單一研究]": ("yellow", "🟡 單一研究"),
    "⚪[理論推論]": ("white", "⚪ 理論推論"),
    "🔴[通俗說法]": ("red", "🔴 通俗說法"),
}
WEAKNESS = ["🔴[通俗說法]", "⚪[理論推論]", "🟡[單一研究]", "🟢[統合分析]"]   # 由弱到強
LEGEND = [
    ("green", "🟢 統合分析", "合併很多研究算出來的結果"),
    ("yellow", "🟡 單一研究", "來自一項或少數幾項研究"),
    ("white", "⚪ 理論推論", "作者的主張、定義或推測"),
    ("red", "🔴 通俗說法", "一般說法，沒有研究支持"),
]
DESIGN_LEGEND = [
    ("相關", "兩件事一起出現，不代表其中一件造成另一件"),
    ("縱貫相關", "先測一件事，過一段時間再測另一件；仍然不能說是因果"),
    ("實驗", "研究者安排條件、隨機分組，比較不同條件的差異"),
    ("描述", "描述有多少人、多少比例"),
    ("設計未載明", "原文沒有寫出研究設計"),
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def inline(s: str) -> str:
    """逐頁稿文字 → HTML：只處理 **粗體**；其他字元一律跳脫。"""
    out = esc(s)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    return out.replace("\n", "<br>")


def plain(s: str) -> str:
    """G5 比對用：和 inline() 對應的純文字。"""
    return re.sub(r"\*\*(.+?)\*\*", r"\1", s)


def bibliography() -> dict[str, str]:
    out = {}
    for p in (sc.ROOT / "wiki" / "sources").glob("*.md"):
        lines = p.read_text(encoding="utf-8").split("\n")
        fm, _ = sc.parse_frontmatter(lines)
        for i, ln in enumerate(lines):
            if ln.strip() == "## 書目":
                ref = next((x.strip() for x in lines[i + 1:] if x.strip()), "")
                out[fm.get("cite", p.stem)] = ref
                break
    return out


def ref_html(ref: str) -> str:
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", esc(ref))


def tag_chip(evidence: str | None, design: str | None) -> str:
    parts = []
    if evidence in EVIDENCE_LABEL:
        cls, label = EVIDENCE_LABEL[evidence]
        parts.append(f'<span class="tag t-{cls}" data-fixed>{esc(label)}</span>')
    if design:
        parts.append(f'<span class="tag t-design" data-fixed>{esc(design.strip("()"))}</span>')
    return "".join(parts)


def render(script: dict, cards: dict, outline: dict) -> str:
    style = outline.get("tag_style", "A")
    slides = script["slides"]
    total = len(slides)
    bib = bibliography()
    used_cites = []
    for s in slides:
        for c in s.get("footer_cites", []):
            if c not in used_cites:
                used_cites.append(c)
    body = []
    for s in slides:
        n = s["slide"]
        k = s.get("kind", "content")
        parts = [f'<section class="slide k-{k}" data-n="{n}">']
        parts.append(f'<div class="head region"><div class="kicker" data-key="s{n}.section">{esc(s.get("section", ""))}</div>'
                     f'<h2 data-key="s{n}.title">{inline(s["title"])}</h2>')
        if s.get("prompt"):
            parts.append(f'<p class="prompt" data-key="s{n}.prompt">{inline(s["prompt"])}</p>')
        parts.append("</div>")

        blocks = s.get("blocks", [])
        claims = [cards[b["card"]] for b in blocks if cards[b["card"]]["kind"] == "claim"]

        def block_html(i: int, b: dict) -> str:
            c = cards[b["card"]]
            key = f"s{n}.b{i}"
            if c["kind"] == "idea":
                return (f'<div class="block idea region"><span class="label" data-fixed>💡 教學用例子，非研究內容</span>'
                        f'<p data-key="{key}">{inline(b["text"])}</p></div>')
            if c["kind"] == "debate-frame":
                return f'<div class="block frame region"><p data-key="{key}">{inline(b["text"])}</p></div>'
            chip = tag_chip(c.get("evidence"), c.get("design")) if (style == "A" and b.get("show_tag", True)) else ""
            extra = ""
            if b.get("stat"):
                extra += f'<p class="stat"><span data-fixed>數據：</span><span data-key="{key}.stat">{esc("；".join(b["stat"]))}</span></p>'
            if b.get("strength"):
                extra += f'<p class="stat"><span data-fixed>作者的形容：</span><span data-key="{key}.strength">{esc(b["strength"])}</span></p>'
            return f'<div class="block claim region"><p data-key="{key}">{inline(b["text"])}</p>{extra}{chip and f"<div class=chips>{chip}</div>"}</div>'

        if k == "guide":
            rows = "".join(f'<div class="lg"><span class="tag t-{c}" data-fixed>{esc(l)}</span><span data-fixed>{esc(t)}</span></div>' for c, l, t in LEGEND)
            drows = "".join(f'<div class="lg"><span class="tag t-design" data-fixed>{esc(l)}</span><span data-fixed>{esc(t)}</span></div>' for l, t in DESIGN_LEGEND)
            parts.append(f'<div class="body cols region"><div class="card"><h3 data-fixed>證據的標籤</h3>{rows}</div>'
                         f'<div class="card"><h3 data-fixed>研究設計的標籤</h3>{drows}</div></div>')
            parts.append('<p class="note region" data-fixed>💡 教學用例子是為了好懂而編的情境，不是研究內容。</p>')
        elif k == "references":
            items = "".join(f'<li data-key="ref.{i}">{ref_html(bib.get(c, c))}</li>' for i, c in enumerate(sorted(used_cites, key=lambda c: bib.get(c, c))))
            parts.append(f'<ul class="refs region">{items}</ul>')
        elif k == "debate":
            left = [(i, b) for i, b in enumerate(blocks) if (cards[b["card"]].get("debate") or "").endswith(":A")]
            right = [(i, b) for i, b in enumerate(blocks) if (cards[b["card"]].get("debate") or "").endswith(":B")]
            rest = [(i, b) for i, b in enumerate(blocks) if (i, b) not in left and (i, b) not in right]
            parts.append('<div class="body vs region">'
                         f'<div class="side">{"".join(block_html(i, b) for i, b in left)}</div>'
                         '<div class="mid" data-fixed>並列</div>'
                         f'<div class="side">{"".join(block_html(i, b) for i, b in right)}</div></div>')
            parts.append(f'<div class="body region">{"".join(block_html(i, b) for i, b in rest)}</div>')
        else:
            main = [(i, b) for i, b in enumerate(blocks) if cards[b["card"]]["kind"] != "idea"]
            ideas = [(i, b) for i, b in enumerate(blocks) if cards[b["card"]]["kind"] == "idea"]
            if ideas and main:
                parts.append(f'<div class="body cols region"><div>{"".join(block_html(i, b) for i, b in main)}</div>'
                             f'<div>{"".join(block_html(i, b) for i, b in ideas)}</div></div>')
            else:
                parts.append(f'<div class="body region">{"".join(block_html(i, b) for i, b in main + ideas)}</div>')

        if style == "B" and claims:
            weakest = min((c.get("evidence") for c in claims if c.get("evidence") in WEAKNESS), key=WEAKNESS.index, default=None)
            if weakest:
                parts.append(f'<div class="slide-tag region"><span data-fixed>本頁最弱的證據：</span>{tag_chip(weakest, None)}</div>')

        terms = s.get("terms", [])
        if terms:
            items = "".join(
                f'<div class="term"><b data-key="s{n}.t{j}.name">{esc(cards[t]["term_zh"])}（{esc(cards[t]["term_en"])}）</b>'
                f'<span data-key="s{n}.t{j}.def">{esc(cards[t]["definition"])}</span></div>'
                for j, t in enumerate(terms))
            parts.append(f'<div class="terms region"><span class="label" data-fixed>名詞解釋</span>{items}</div>')
        if s.get("transition"):
            parts.append(f'<p class="transition region" data-key="s{n}.transition">{inline(s["transition"])}</p>')

        cites = "；".join(sc.cite_display(c) for c in s.get("footer_cites", []))
        foot_src = f'<span class="src"><span data-fixed>出處：</span><span data-key="s{n}.foot">{esc(cites)}</span></span>' if cites else "<span></span>"
        parts.append(f'<div class="foot region">{foot_src}<span class="pg" data-fixed>{n} / {total}</span></div>')
        parts.append("</section>")
        body.append("".join(parts))

    expected = {"tag_style": style}
    return TEMPLATE.replace("{{TITLE}}", esc(slides[0]["title"] if slides else "簡報")).replace("{{SLIDES}}", "\n".join(body)).replace(
        "{{META}}", esc(json.dumps(expected, ensure_ascii=False)))


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="scripts/slides_render.py" data-meta="{{META}}">
<title>{{TITLE}}</title>
<style>
  :root { --bg:#f6f3ee; --paper:#fffdf9; --ink:#22252b; --muted:#5d6470; --line:#e2ddd3; --accent:#c8553d; --accent-soft:#f6e3dc;
          --green:#2f7d4f; --green-bg:#e3f1e8; --yellow:#8a6100; --yellow-bg:#fbf0d4; --white:#4b5563; --white-bg:#eceef1;
          --red:#b3261e; --red-bg:#fbe3e1; --idea:#3d5a9e; --idea-bg:#e6ecf8; --bar:44px; }
  * { box-sizing:border-box; margin:0; padding:0; }
  html, body { height:100%; background:#2b2d31; }
  body { font-family:"PingFang TC","Noto Sans TC","Microsoft JhengHei","Heiti TC",sans-serif; color:var(--ink);
         display:flex; flex-direction:column; align-items:center; justify-content:flex-start; overflow:hidden; }
  .deck { position:relative; width:min(100vw, calc((100vh - var(--bar)) * 16 / 9)); aspect-ratio:16/9; container-type:inline-size; flex:none; }
  .slide { position:absolute; inset:0; background:var(--bg); padding:4.5% 6% 7.5%; display:none; flex-direction:column; gap:.7em;
           font-size:1.45cqw; line-height:1.6; overflow:hidden; }
  .slide.active { display:flex; }
  .kicker { color:var(--accent); font-weight:700; letter-spacing:.08em; font-size:.75em; }
  h2 { font-size:1.65em; line-height:1.3; }
  h3 { font-size:1em; margin-bottom:.4em; }
  .prompt { color:var(--idea); font-weight:600; margin-top:.3em; }
  .transition { color:var(--muted); font-style:italic; }
  .body { display:flex; flex-direction:column; gap:.6em; min-height:0; }
  .cols { display:grid; grid-template-columns:1.4fr 1fr; gap:1.2em; align-items:start; }
  .cols > div { display:flex; flex-direction:column; gap:.6em; }
  .vs { display:grid; grid-template-columns:1fr auto 1fr; gap:1em; align-items:stretch; }
  .vs .side { display:flex; flex-direction:column; gap:.6em; }
  .vs .mid { align-self:center; color:var(--muted); font-weight:700; font-size:.85em; }
  .block { background:var(--paper); border:1px solid var(--line); border-radius:.6em; padding:.65em .9em; }
  .claim p { margin-bottom:.25em; }
  .stat { font-size:.82em; color:var(--muted); }
  .stat span[data-fixed] { font-weight:700; }
  .chips { display:flex; gap:.4em; flex-wrap:wrap; }
  .tag { display:inline-block; font-size:.72em; font-weight:700; padding:.05em .55em; border-radius:999px; white-space:nowrap; }
  .t-green{color:var(--green);background:var(--green-bg)} .t-yellow{color:var(--yellow);background:var(--yellow-bg)}
  .t-white{color:var(--white);background:var(--white-bg)} .t-red{color:var(--red);background:var(--red-bg)}
  .t-design{color:var(--muted);border:1px solid var(--line);background:transparent}
  .idea { background:var(--idea-bg); border:1px dashed var(--idea); }
  .idea .label, .terms .label { display:block; color:var(--idea); font-weight:700; font-size:.78em; margin-bottom:.2em; }
  .frame { background:transparent; border:0; border-left:.3em solid var(--yellow); border-radius:0; font-size:.9em; color:var(--muted); }
  .terms { background:var(--paper); border:1px solid var(--line); border-radius:.6em; padding:.5em .9em; font-size:.85em; }
  .terms .term { display:flex; gap:.6em; }
  .slide-tag { font-size:.8em; color:var(--muted); display:flex; gap:.5em; align-items:center; }
  .lg { display:flex; gap:.8em; align-items:center; margin:.35em 0; font-size:.92em; }
  .card { background:var(--paper); border:1px solid var(--line); border-radius:.6em; padding:.8em 1em; }
  .note { color:var(--muted); font-size:.9em; }
  .refs { list-style:none; display:grid; gap:.7em; font-size:.8em; }
  .refs li { padding-left:2em; text-indent:-2em; }
  .k-cover { justify-content:center; background:linear-gradient(135deg,#f6f3ee 0%,#f0e2d8 100%); }
  .k-cover h2 { font-size:2.5em; }
  .foot { position:absolute; left:6%; right:6%; bottom:2.8%; display:flex; justify-content:space-between; gap:2em;
          font-size:.62em; color:var(--muted); border-top:1px solid var(--line); padding-top:.45em; }
  .foot .src span[data-fixed] { font-weight:700; }
  .nav { flex:none; height:var(--bar); display:flex; gap:8px; align-items:center; justify-content:center; color:#cfd2d8;
         font:13px/1 -apple-system,"PingFang TC",sans-serif; }
  .nav button { background:#44474e; color:#fff; border:0; border-radius:6px; padding:7px 11px; cursor:pointer; font-size:13px; }
  .progress { position:absolute; left:0; bottom:0; height:.35%; background:var(--accent); }
  @media print {
    @page { size:1280px 720px; margin:0; }
    html, body { background:#fff; height:auto; overflow:visible; display:block; }
    .deck { width:1280px; aspect-ratio:auto; }
    .slide { position:relative; display:flex !important; width:1280px; height:720px; page-break-after:always; break-after:page; }
    .nav, .progress { display:none; }
  }
</style>
</head>
<body>
<div class="deck" id="deck">
{{SLIDES}}
<div class="progress" id="progress"></div>
</div>
<nav class="nav" id="nav"><button id="prev" aria-label="上一頁">←</button><span id="count"></span><button id="next" aria-label="下一頁">→</button></nav>
<script>
  const slides = Array.from(document.querySelectorAll('.slide'));
  let i = Math.max(0, Math.min(slides.length - 1, (parseInt(location.hash.slice(1), 10) || 1) - 1));
  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((s, k) => s.classList.toggle('active', k === i));
    document.getElementById('count').textContent = (i + 1) + ' / ' + slides.length;
    document.getElementById('progress').style.width = ((i + 1) / slides.length * 100) + '%';
    history.replaceState(null, '', '#' + (i + 1));
  }
  document.getElementById('prev').onclick = () => show(i - 1);
  document.getElementById('next').onclick = () => show(i + 1);
  document.addEventListener('keydown', e => {
    if (['ArrowRight','PageDown',' ','Enter'].includes(e.key)) { e.preventDefault(); show(i + 1); }
    if (['ArrowLeft','PageUp','Backspace'].includes(e.key)) { e.preventDefault(); show(i - 1); }
    if (e.key === 'Home') show(0);
    if (e.key === 'End') show(slides.length - 1);
  });
  show(i);
</script>
</body>
</html>
"""


def main() -> int:
    d = sc.slides_dir_arg()
    sc.check_run(d)
    cards = {c["id"]: c for c in sc.load_cards(d)}
    outline = sc.json_block(d / "06-outline-approved.md")
    script = sc.read_json(d / "07-script.json")
    (d / "09-deck.html").write_text(render(script, cards, outline), encoding="utf-8")
    sc.append_report(d, "N5 渲染 HTML", "腳本", "完成", [f"{len(script['slides'])} 頁，標籤呈現方式 {outline.get('tag_style')}"], ["09-deck.html"])
    print("N5 完成：09-deck.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
