#!/usr/bin/env python3
"""MMOM carousel v2: warmer, more designed than the all-type template. Builds HTML then calls skills/carousel/scripts/render.py."""
import html, pathlib, subprocess, sys, json
HERE = pathlib.Path(__file__).parent
REPO = HERE.parents[2]
BIRO = pathlib.Path.home() / "Library/Fonts/Biro_Script_reduced.otf"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,600;1,500&family=DM+Sans:wght@400;500;700&display=block');
@font-face{font-family:'BiroHand';src:url('__BIRO__')}
:root{--cream:#f9f6f1;--cream2:#f0ebe3;--ink:#1c1814;--body:#5d5249;--peach:#b8644b;--peachtint:#f3e1d9;--navy:#16214a}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#999}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--cream);color:var(--ink);font-family:'DM Sans',sans-serif;padding:120px 96px 130px}
.slide+.slide{margin-top:40px}
.grain{position:absolute;inset:0;opacity:.35;mix-blend-mode:multiply;pointer-events:none}
.mark{position:absolute;top:70px;left:96px;font:700 20px/1 'DM Sans';letter-spacing:.18em;text-transform:uppercase;color:var(--body)}
.mark:before{content:'';display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--peach);margin-right:14px}
.foot{position:absolute;left:96px;right:96px;bottom:64px;display:flex;justify-content:space-between;font:500 24px/1 'DM Sans';color:var(--body)}
.foot b{font:600 28px/1 'Lora';color:var(--peach)}
.big{position:absolute;right:-30px;top:40px;font:600 620px/1 'Lora';color:var(--peachtint);z-index:0}
.in{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:center}
.kicker{font:700 24px/1.3 'DM Sans';letter-spacing:.16em;text-transform:uppercase;color:var(--peach);margin-bottom:34px}
h1{font:600 84px/1.08 'Lora';letter-spacing:-.012em}
h2{font:600 68px/1.12 'Lora';letter-spacing:-.008em}
.sub{font:400 36px/1.5 'DM Sans';color:var(--body);margin-top:40px;max-width:820px}
.ul{position:relative;display:inline}
.ul svg{position:absolute;left:0;bottom:-18px;width:100%;height:26px;overflow:visible}
.swipe{margin-top:60px;font:italic 500 40px/1 'Lora';color:var(--peach)}
.dark{background:#1c1814;color:var(--cream)}
.dark .mark,.dark .foot{color:#cdbfae}.dark .sub{color:#d8cdc0}.dark h1,.dark h2{color:var(--cream)}
.peachbg{background:var(--peach);color:var(--cream)}
.peachbg .mark,.peachbg .foot,.peachbg .foot b{color:var(--cream)}.peachbg .mark:before{background:var(--cream)}
.card{position:relative;background:#fffdf8;border-radius:6px;padding:64px 60px;box-shadow:0 2px 0 rgba(0,0,0,.04),0 24px 50px rgba(60,40,20,.18);rotate:-1.6deg;margin-top:56px;
  font:400 62px/1.25 'BiroHand','Caveat',cursive;color:var(--navy)}
.card:before{content:'';position:absolute;top:-22px;left:50%;width:170px;height:44px;margin-left:-85px;background:rgba(184,100,75,.28);rotate:2deg}
.list{margin-top:48px;display:flex;flex-direction:column;gap:22px}
.item{display:flex;gap:30px;align-items:flex-start;background:#fffdf8;border-radius:10px;padding:34px 38px;box-shadow:0 12px 30px rgba(60,40,20,.10);font:500 38px/1.35 'DM Sans';color:var(--ink)}
.item i{font:600 64px/1 'Lora';font-style:normal;color:var(--peach);min-width:56px}
.strike{color:var(--body);font:400 40px/1.5 'DM Sans'}
.facts{margin-top:44px;display:flex;flex-direction:column;gap:16px}
.facts div{font:500 42px/1.3 'DM Sans';color:var(--ink);padding-left:34px;border-left:8px solid var(--peach)}
.price{font:600 150px/1 'Lora';color:var(--peach);margin:30px 0 10px}
.small{font:500 30px/1.5 'DM Sans';color:var(--body)}
body.solo{background:none}body.solo .slide{display:none;margin:0}body.solo .slide.on{display:block}
""".replace("__BIRO__", BIRO.as_uri())

GRAIN = """<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .27 0 0 0 .45 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>"""
WOB = '<svg viewBox="0 0 400 26" preserveAspectRatio="none"><path d="M2 14 C60 4,110 22,170 12 S300 6,398 15" fill="none" stroke="#b8644b" stroke-width="7" stroke-linecap="round"/></svg>'

def e(s): return html.escape(s, quote=False)
def ul(s): return f'<span class="ul">{e(s)}{WOB}</span>'

def slide(kind, n, total, body, big=None):
    cls = {"cover": "dark", "cta": "peachbg"}.get(kind, "")
    bigd = f'<div class="big">{big}</div>' if big else ""
    pg = f'<b>{n:02d} / {total:02d}</b>'
    return f'<section class="slide {cls}">{GRAIN}{bigd}<div class="mark">Me &amp; My Old Man</div><div class="in">{body}</div><div class="foot"><span>{"Swipe" if n < total else "meandmyoldman.co.uk"}</span>{pg}</div></section>'

def build(spec, name):
    total = len(spec)
    secs = []
    for i, s in enumerate(spec, 1):
        k = s["k"]
        if k == "cover":
            b = f'<div class="kicker">{e(s["kicker"])}</div><h1>{e(s["h"][0])}{ul(s["h"][1]) if len(s["h"])>1 else ""}{e(s["h"][2]) if len(s["h"])>2 else ""}</h1><div class="sub">{e(s["sub"])}</div><div class="swipe">Swipe &rarr;</div>'
        elif k == "list":
            items = "".join(f'<div class="item"><i>{j}</i><span>{e(t)}</span></div>' for j, t in enumerate(s["items"], 1))
            b = f'<h2>{e(s["h"])}</h2><div class="list">{items}</div>' + (f'<div class="sub">{e(s["sub"])}</div>' if s.get("sub") else "")
        elif k == "strike":
            lines = "".join(f'<div class="strike">{e(t)}</div>' for t in s["lines"])
            b = f'<h2>{e(s["h"])}</h2><div style="margin-top:44px;display:flex;flex-direction:column;gap:14px">{lines}</div><div class="sub">{e(s["sub"])}</div>'
        elif k == "card":
            b = f'<div class="kicker">{e(s["kicker"])}</div><h2>{e(s["h"])}</h2><div class="card">{e(s["card"])}</div>' + (f'<div class="sub">{e(s["sub"])}</div>' if s.get("sub") else "")
        elif k == "facts":
            fs = "".join(f"<div>{e(t)}</div>" for t in s["facts"])
            b = f'<h2>{e(s["h"])}</h2><div class="facts">{fs}</div>' + (f'<div class="sub">{e(s["sub"])}</div>' if s.get("sub") else "")
        elif k == "offer":
            b = f'<div class="kicker">{e(s["kicker"])}</div><h2>{e(s["h"])}</h2><div class="price">{e(s["price"])}</div><div class="sub" style="margin-top:10px">{e(s["sub"])}</div>' + (f'<div class="small" style="margin-top:34px">{e(s["small"])}</div>' if s.get("small") else "")
        elif k == "cta":
            b = f'<h1>{e(s["h"])}</h1><div class="sub" style="color:#fbe9e1">{e(s["sub"])}</div>'
        secs.append(slide(k, i, total, b, s.get("big")))
    doc = f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}</style></head><body>{"".join(secs)}<script>var m=location.search.match(/s=(\\d+)/);if(m){{document.body.className="solo";document.querySelectorAll(".slide")[m[1]-1].classList.add("on")}}</script></body></html>'
    out = HERE / f"{name}.html"; out.write_text(doc)
    return out

SPECS = json.loads((HERE / "specs.json").read_text())
if __name__ == "__main__":
    names = sys.argv[1:] or list(SPECS)
    outdir = HERE.parent
    for n in names:
        f = build(SPECS[n], n)
        subprocess.run([sys.executable, str(REPO / "skills/carousel/scripts/render.py"), str(f), str(outdir), n], check=True)
