import re, sys
SRC = sys.argv[1]; OUT = sys.argv[2]; MODE = sys.argv[3] if len(sys.argv) > 3 else "generic"; VIDSRC = sys.argv[4] if len(sys.argv) > 4 else "embed"
src = open(SRC, encoding="utf-8").read()
start = src.index('<section data-label="Title"')
end = src.index('</deck-stage>')
head, tail = src[:start], src[end:]
testi = re.search(r'<section data-label="Testimonial.*?</section>', src, re.S).group(0)
testi = testi.replace('<span class="num">11</span>', '<span class="num">10</span>')

head = head.replace('<title>Henry Sturgess &mdash; Me &amp; My Old Man</title>',
                    '<title>Discovery Proposal &mdash; Me &amp; My Old Man</title>')
css = """
/* ----- Discovery deck additions (Oct 2026) ----- */
.flow { grid-template-columns: 450px minmax(0,1fr) 150px 326px !important; }
.core__in { justify-content: center; }
.kcirc { position: relative; width: 104px; height: 104px; border-radius: 50%; border: 1.5px solid var(--peach);
  background: var(--bg); display: flex; align-items: flex-end; justify-content: center; overflow: visible; }
.kcirc svg[style] { margin-bottom: 4px; }
.kcirc--lg { width: 190px; height: 190px; gap: 0; }
.kcirc--lg svg[style] { margin: 0 -6px 18px; }
.kcirc .badge { position: absolute; top: -17px; left: 50%; transform: translateX(-50%); background: var(--bg); padding: 0 4px; line-height: 0; }
.kcirc .badge svg { margin: 0 !important; opacity: 1 !important; }
.bens li { font-size: 17px !important; padding-top: 8px !important; padding-bottom: 8px !important; }
.vids { display: flex; gap: 18px; margin-top: 18px; }
.vid { position: relative; width: 250px; height: 250px; border-radius: 12px; overflow: hidden; cursor: pointer;
  border: 1.5px solid var(--hair-strong); background: #f3efe2; }
.vid video { width: 100%; height: 100%; object-fit: cover; display: block; }
.vid__play { position: absolute; left: 50%; bottom: 22px; transform: translateX(-50%); width: 54px; height: 54px; border-radius: 50%;
  background: var(--peach); display: flex; align-items: center; justify-content: center; box-shadow: 0 6px 20px rgba(0,0,0,.18); }
.vid__play svg { width: 28px; height: 28px; margin-left: 4px; }
.vid.on .vid__play { display: none; }
.sum-all { margin-top: 26px; padding-top: 18px; border-top: 1px solid var(--hair-strong); font-family: var(--sans); font-size: 21px; font-weight: 400; color: var(--cream); }
.gviz { display: flex; flex-direction: column; align-items: center; gap: 22px; border-left: 2px solid var(--hair-peach); padding-left: 48px; }
.gkids { display: flex; gap: 34px; }
.gkid { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.vn { border: 1.4px solid var(--peach); border-radius: 999px; padding: 6px 12px; background: var(--bg); line-height: 0; }
.garrow { font-family: var(--sans); font-size: 12px; font-weight: 600; letter-spacing: .18em; text-transform: uppercase; color: var(--peach); }
.garrow::before { content: "↓"; display: block; text-align: center; font-size: 26px; letter-spacing: 0; margin-bottom: 6px; }
.gpar { display: flex; gap: 26px; }
.sumcol--fade { opacity: .32; }
.sumcol__tag { font-family: var(--sans); font-size: 11px; font-weight: 600; letter-spacing: .2em; text-transform: uppercase; color: var(--peach); margin-bottom: 6px; }
.addons-h { display: grid; grid-template-columns: 1.25fr 1fr; gap: 44px; flex: 1; align-items: stretch; margin-top: 18px; }
.addons-h .bonus-grid { grid-template-columns: 1fr !important; gap: 18px; margin: 0; }
.addons-h .vid { width: 130px; height: 130px; }
.addons-h .vid__play { width: 40px; height: 40px; bottom: 12px; }
.addons-h .vids { margin-top: 10px; }
.addons-h .bcard { position: relative; overflow: hidden; }
.sash { position: absolute; top: 46%; left: -10%; width: 120%; transform: rotate(-9deg); background: var(--peach); color: #fff; text-align: center;
  font-family: var(--sans); font-size: 20px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; padding: 12px 0; box-shadow: 0 8px 24px rgba(0,0,0,.14); pointer-events: none; }
.tot { border: 1.5px solid var(--peach); border-radius: 22px; padding: 34px 38px; display: flex; flex-direction: column; justify-content: center; gap: 26px; }
.tot__h { font-family: var(--sans); font-size: 12px; font-weight: 600; letter-spacing: .24em; text-transform: uppercase; color: var(--peach); }
.tot__l { font-family: var(--sans); font-size: 17px; font-weight: 400; color: var(--muted-soft); margin-bottom: 4px; }
.tot__p { font-family: var(--serif); font-size: 76px; line-height: 1; }
.tot__or { font-family: var(--italic); font-style: italic; font-size: 26px; color: var(--muted-soft); }
.tot__pay { display: inline-block; margin-top: 12px; background: var(--peach); color: #fff; text-decoration: none; font-family: var(--sans); font-size: 15px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; padding: 12px 22px; border-radius: 999px; }
.tot__inv { margin-top: 10px; font-family: var(--sans); font-size: 13px; letter-spacing: .1em; text-transform: uppercase; color: var(--muted-soft); }
.tot__note { font-family: var(--sans); font-size: 16px; color: var(--peach); font-weight: 500; }
.kstack { display: flex; flex-direction: column; gap: 26px; }
.krow { display: flex; align-items: center; }
.krow .lnk { width: 18px; flex: 0 0 18px; }
.lead { display: flex; align-items: center; justify-content: flex-end; }
.lead > .lnk { width: 22px; flex: 0 0 22px; }
.rbox { border: 1.5px solid var(--peach); border-radius: 18px; background: var(--bg);
  padding: 18px 16px 14px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
.rbox .refl__icons { gap: 8px; }
.attach { width: 22px; height: 1.5px; background: var(--hair-peach); flex: 0 0 22px; }
.stage { display: flex; flex-direction: column; align-items: center; gap: 10px; width: 112px; flex: 0 0 112px; }
.stage__ico { display: flex; align-items: flex-end; gap: 4px; }
.abc { display: flex; flex-direction: column; gap: 64px; }
.why3 { display: grid; grid-template-columns: 1.15fr 1fr; gap: 90px; flex: 1; align-items: center; }
.why3__h { font-family: var(--serif); font-size: 64px; line-height: 1.04; margin-bottom: 30px; }
.why3__h .em, .imag .em { font-family: var(--italic); font-style: italic; font-weight: 300; color: var(--peach); }
.why3 ul { list-style: none; }
.why3 li { font-family: var(--sans); font-weight: 300; font-size: 21px; line-height: 1.4; padding: 11px 0 11px 26px;
  border-bottom: 1px solid var(--hair-strong); position: relative; }
.why3 li::before { content: ""; position: absolute; left: 0; top: 22px; width: 8px; height: 8px; border-radius: 50%; background: var(--peach); }
.why3 li:last-child { border-bottom: none; }
.why3 li b { font-weight: 500; }
.why3 .who { font-size: 15px; letter-spacing: 0.04em; color: var(--muted-soft); }
.imag { border-left: 2px solid var(--hair-peach); padding-left: 48px; }
.imag p { font-family: var(--italic); font-style: italic; font-weight: 300; font-size: 38px; line-height: 1.3; margin-bottom: 30px; }
.imag .gift { font-family: var(--serif); font-style: normal; font-size: 64px; color: var(--peach); margin: 10px 0 0; }
.ph { border: 2px dashed var(--hair-strong); border-radius: 26px; flex: 1; display: flex; align-items: center; justify-content: center;
  font-family: var(--sans); font-size: 22px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted-soft); margin-top: 30px; }
</style>"""
i = head.rindex('</style>')
head = head[:i] + css + head[i+len('</style>'):]

DAD = '''<svg class="fig" viewBox="0 0 80 92" aria-hidden="true">
              <path d="M40 43c-3.6 0-6.2 3.6-6.2 8.7 0 4.1-1.2 6.2-4.3 7.4C14.8 64.6 6 76 6 99h68c0-23-8.8-34.4-23.5-39.9-3.1-1.2-4.3-3.3-4.3-7.4C46.2 46.6 43.6 43 40 43z" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.6" stroke-linejoin="round"/>
              <circle cx="40" cy="27" r="17.6" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.6"/>
              <path d="M23.2 31.5c-.5-5.4.6-9.8 3.2-13.1M56.8 31.5c.5-5.4-.6-9.8-3.2-13.1" fill="none" stroke="#b8674e" stroke-width="2.2" stroke-linecap="round"/>
              <circle cx="33.8" cy="28.4" r="4.7" fill="none" stroke="#b8674e" stroke-width="1.3"/>
              <circle cx="46.2" cy="28.4" r="4.7" fill="none" stroke="#b8674e" stroke-width="1.3"/>
              <path d="M38.5 28.4h3M29.1 27.6c-1.7-.3-3.3-.8-4.6-1.5M50.9 27.6c1.7-.3 3.3-.8 4.6-1.5" fill="none" stroke="#b8674e" stroke-width="1.3" stroke-linecap="round"/>
            </svg>'''
MUM = '''<svg class="fig" viewBox="0 0 80 92" aria-hidden="true">
              <path d="M40 43c-3.6 0-6.2 3.6-6.2 8.7 0 4.1-1.2 6.2-4.3 7.4C14.8 64.6 6 76 6 99h68c0-23-8.8-34.4-23.5-39.9-3.1-1.2-4.3-3.3-4.3-7.4C46.2 46.6 43.6 43 40 43z" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.6" stroke-linejoin="round"/>
              <path d="M17.6 30.5C17.6 16.3 27.6 6.5 40 6.5s22.4 9.8 22.4 24c0 8.8-.6 16.4-1.7 22.4a4.6 4.6 0 0 1-9.1 0c-.7-3.9-1.1-7.8-1.1-11.6-3.6 3.2-6.6 4.4-10.5 4.4s-6.9-1.2-10.5-4.4c0 3.8-.4 7.7-1.1 11.6a4.6 4.6 0 0 1-9.1 0c-1.1-6-1.7-13.6-1.7-22.4z" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.6" stroke-linejoin="round"/>
              <circle cx="40" cy="28.5" r="15.2" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.6"/>
            </svg>'''
BUBS = '<div class="bubs"><span class="bub">2<small>hrs</small></span><i class="lnk"></i><span class="bub">2<small>hrs</small></span><i class="lnk"></i><span class="bub">2<small>hrs</small></span></div>'
CORE = f'''<div class="flow__cell"><div class="core">
          <div class="core__tag">The part that never changes</div>
          <div class="core__in">
            <div class="strands">
              <div class="strand">{DAD}{BUBS}</div>
              <div class="strand">{MUM}{BUBS}</div>
            </div>
          </div>
        </div></div>'''
ICONS = '''<div class="refl__icons">
                <div class="refl__i" title="Chart"><svg viewBox="0 0 40 20" width="66" height="33" aria-hidden="true"><g stroke="#b8674e" stroke-width="1.2" fill="none"><rect x="2.5" y="2.5" width="35" height="15" rx="2"/><path d="M2.5 8h35M14 2.5v15M26 2.5v15"/></g></svg></div>
                <div class="refl__i" title="Guide"><svg viewBox="0 0 40 20" width="66" height="33" aria-hidden="true"><g stroke="#b8674e" stroke-width="1.2" fill="none" stroke-linecap="round"><path d="M13 3.2h11.5L28 6.7V17H13z"/><path d="M24.2 3.4v3.4h3.4M16 10h9M16 13.4h6.5"/></g></svg></div>
                <div class="refl__i" title="Audio"><svg viewBox="0 0 40 20" width="66" height="33" aria-hidden="true"><g stroke="#b8674e" stroke-width="1.2" fill="none" stroke-linecap="round"><path d="M13 14V5.4l9-1.8V12"/><circle cx="11" cy="14.4" r="2.2"/><circle cx="24" cy="12.4" r="2.2"/></g></svg></div>
              </div>'''
RBOX = f'<div class="rbox">{ICONS}<div class="refl__lab">Reflection<br>guides</div></div><i class="attach"></i>'
# younger figure: smaller head and shoulders, side-swept fringe, no glasses
KIDFIG = '''<svg viewBox="0 0 60 80" width="52" height="70" aria-hidden="true">
              <path d="M30 44c-2.8 0-4.6 2.6-4.6 6.2 0 2.9-.9 4.3-3.2 5.2C12 59.5 6 67 6 82h48c0-15-6-22.5-16.2-26.6-2.3-.9-3.2-2.3-3.2-5.2 0-3.6-1.8-6.2-4.6-6.2z" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.5" stroke-linejoin="round"/>
              <circle cx="30" cy="31" r="13" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.5"/>
              <path d="M17.6 28c3-6.5 9.5-9.5 16-8.5 4.5.7 7.6 3.2 8.8 7-4.8-2.4-10-2.6-15.2-.6-3.4 1.3-6.6 1.9-9.6 2.1z" fill="#b8674e" opacity="0.85"/>
              <circle cx="25.4" cy="33" r="1.2" fill="#b8674e"/><circle cx="34.6" cy="33" r="1.2" fill="#b8674e"/>
              <path d="M26.5 37.6c2.1 1.5 4.9 1.5 7 0" fill="none" stroke="#b8674e" stroke-width="1.3" stroke-linecap="round"/>
            </svg>'''
DOC = '''<svg viewBox="0 0 34 44" width="36" height="46" aria-hidden="true"><g stroke="#b8674e" stroke-width="1.5" fill="#f5e8e3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3h19l9 9v29H3z"/><path d="M22 3v9h9" fill="none"/><path d="M9 20h16M9 26h16M9 32h10" fill="none"/></g></svg>'''
STAGE = f'<div class="stage"><div class="stage__ico">{DOC}{KIDFIG}</div><div class="refl__lab">Child<br>briefing</div></div><i class="attach"></i>'
ABC_JOINT = '<div class="node"><div class="kids-bub"><span class="kid kid--p">A</span><span class="kid kid--p">B</span><span class="kid kid--p">C</span></div><div class="node__lab">Together</div></div><i class="attach"></i>'
ROW = '<div class="siderow"><div class="siderow-group hxy-stack"><span class="bub bub--p bub--sm">A</span><span class="bub bub--p bub--sm">B</span><span class="bub bub--p bub--sm">C</span></div><i class="lnk"></i></div>'
ABC_SEP = f'<div class="abc">{ROW}{ROW}</div>'
def sm(svg,w): return svg.replace('class="fig" viewBox="0 0 80 92"', f'viewBox="0 0 80 100" width="{w}" height="{int(w*1.25)}"')
PAR = sm(DAD,48) + sm(MUM,48)
def k2(w,op): return KIDFIG.replace('width="52" height="70"', f'width="{w}" height="{int(w*80/60)}" style="opacity:{op}"')
KS = k2(32,.35) + k2(40,1) + k2(32,.35)
WRAP = f'''<div class="flow__cell flow__cell--post"><div class="node">
        <div class="all-sq" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:10px">
          <div style="display:flex;gap:2px">{PAR}</div>
          <div style="display:flex;align-items:flex-end">{KS}</div>
        </div>
        <div class="node__lab">Family wrap-up</div>
        <div class="node__sub">All of you,<br>once you've listened.</div>
      </div></div>'''
EMPTY_POST = '<div class="flow__cell flow__cell--post"></div>'

B1 = "<b>For your parents</b>, the gift of being asked to share their story."
B2 = "<b>For you</b>, your mum and/or dad's stories, in their voice, forever."
B3 = "<b>For everyone</b>, feeling closer in 12 weeks than you have in 12 years."
def bens(was, new):
    li = "".join(f'<li class="was">{w}</li>' for w in was) + "".join(f'<li class="is-new">{n}</li>' for n in new)
    return f'<div class="bens"><div class="bens__h">What that means</div><ul>{li}</ul></div>'

def head_(crumb):
    return f'''<div class="dhead">
      <div class="dhead__brand"><span class="dot"></span><span class="name">Me &amp; My Old Man</span></div>
      <div>{crumb}</div>
    </div>'''
def page(label, crumb, body, foot, n):
    return f'''<section data-label="{label}">
  <div class="page-d">
    {head_(crumb)}
    {body}
    <div class="dfoot"><span>{foot}</span><span class="num">{n:02d}</span></div>
  </div>
</section>
'''
def divider(label, num, word, sub, n):
    return f'''<section data-label="{label}" class="is-divider">
  <div class="divider">
    <div class="divider__num">{num}</div>
    <h2 class="divider__word">{word}</h2>
    <div class="divider__rule"></div>
    <p class="divider__sub">{sub}</p>
    <div class="divider__foot"><span>Me &amp; My Old Man</span><span>{n:02d}</span></div>
  </div>
</section>
'''
def flow(label, crumb, title, opt, pre, post, b, n):
    body = f'''<div class="flow-h">
      <h2 class="flow-h__t">{title}</h2>
      <div class="flow-h__opt">{opt}</div>
    </div>
    <div class="flow">
      <div class="flow__cell flow__cell--pre"><div class="lead">{pre}</div></div>
      {CORE}
      {post}
    {b}
    </div>'''
    return page(label, crumb, body, "Approach", n)

HALO = "<b>The halo effect.</b> Calls to siblings and old school friends, photo albums out on the kitchen table. The remembering starts weeks before the first recording."
def kid(w, op=1): return KIDFIG.replace('width="52" height="70"', f'width="{w}" height="{int(w*80/60)}" style="opacity:{op}"')
BADGE = '<span class="badge">' + DOC.replace('width="36" height="46"','width="24" height="31"') + '</span>'
TOGETHER = f'<div class="node"><div class="kcirc kcirc--lg">{BADGE}{kid(54,.35)}{kid(74)}{kid(54,.35)}</div><div class="node__lab">Child(ren)<br>interview(s) together</div></div><i class="attach"></i>'
def one(op): return f'<div class="krow" style="opacity:{op}"><div class="kcirc">{BADGE}{kid(46)}</div><i class="lnk"></i></div>'
SEPARATE = f'<div class="node"><div class="kstack">{one(.4)}{one(1)}{one(.4)}</div><div class="node__lab">Individual children<br>interviews</div></div><i class="attach"></i>'
import base64
def b64(f): return base64.b64encode(open(f,"rb").read()).decode()
def VID(n):
    return (f'<div class="vid" onclick="var v=this.querySelector(\'video\');this.classList.add(\'on\');v.controls=true;v.play();event.stopPropagation()">'
            f'<video preload="none" playsinline poster="data:image/jpeg;base64,{b64("m/"+n+".jpg")}" src="data:video/mp4;base64,{b64("m/"+n+".mp4")}"></video>'
            '<span class="vid__play"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="#fff"/></svg></span></div>')
HAY = '''<div class="why3">
      <div>
        <h2 class="why3__h">Why we're <span class="em">here.</span></h2>
        <ul>
          <li><b>Dad (Richard):</b> fifty years an electrician, &ldquo;the world's most understated man&rdquo;, and you want to hear about him as a young man. &ldquo;It'll be harder to crack Dad, but once you crack him, you'll get an absolute river.&rdquo; <span class="who">Dan</span></li>
          <li><b>Mum:</b> lost her dad young, then went from being told she could be a hairdresser or a PA to trade unionist and equalities officer. &ldquo;She's my hero.&rdquo; <span class="who">Dan</span></li>
          <li>Between them they <b>changed your stars</b>, and broke ten generations of working-class Bristolians. In very different ways.</li>
          <li>Dad likes to talk, he just needs the time. And none of you can give him that right now: kids, work, life.</li>
        </ul>
      </div>
      <div class="imag">
        <p>&ldquo;It just feels like an action rather than a kind of wishful thought.&rdquo;</p>
        <p>&ldquo;Having a platform to just gush about them would be wonderful.&rdquo;</p>
        <p class="who" style="font-family:var(--sans);font-style:normal;font-size:15px;letter-spacing:.04em">Sophie, on the call</p>
      </div>
    </div>'''
H = MODE == "hayward"
NOTE = '<span class="vn"><svg viewBox="0 0 64 20" width="64" height="20" aria-hidden="true"><path d="M7 5v10l8-5z" fill="#b8674e"/><g fill="#b8674e"><rect x="22" y="8" width="2.4" height="4" rx="1"/><rect x="27" y="5" width="2.4" height="10" rx="1"/><rect x="32" y="2" width="2.4" height="16" rx="1"/><rect x="37" y="6" width="2.4" height="8" rx="1"/><rect x="42" y="4" width="2.4" height="12" rx="1"/><rect x="47" y="7" width="2.4" height="6" rx="1"/><rect x="52" y="9" width="2.4" height="2" rx="1"/></g></svg></span>'
GKID = KIDFIG.replace('width="52" height="70"', 'width="64" height="85"')
GRAND = f'''<div class="why3">
      <div>
        <h2 class="why3__h">And the <span class="em">grandchildren.</span></h2>
        <ul>
          <li>Before I sit down with Mum and Dad, you send me <b>voice notes from the grandchildren</b>: the weird and wonderful questions, in their own little voices.</li>
          <li>I play them <b>live</b> in the session, unannounced. Mum and Dad answer on the spot.</li>
          <li>&ldquo;Do you prefer a lizard or a dinosaur with seven legs?&rdquo; The reactions are often the funniest moments in the whole documentary.</li>
          <li>It's a joyful thing. And one day the grandchildren get to hear the answers.</li>
        </ul>
      </div>
      <div class="gviz">
        <div class="gkids">{"".join(f'<div class="gkid">{NOTE}{GKID}</div>' for _ in range(3))}</div>
        <div class="garrow">Played live, answered on the spot</div>
        <div class="gpar">{sm(DAD,70)}{sm(MUM,70)}</div>
      </div>
    </div>'''
S = []
S.append('''<section data-label="Title" class="is-title">
  <div class="page-d">
    <div class="tdhead">
      <div class="tdhead__brand"><span class="dot"></span><span class="name">Me &amp; My Old Man</span></div>
      <div></div>
    </div>
    <div class="cover-q">
      <h1 class="cover-q__text">The Gift to <span class="em">Tell Their Stories</span></h1>
      <div class="cover-q__rule"></div>
      <p class="cover-q__sub">Your family's stories, in their own voices.</p>
    </div>
    <div class="tdfoot"><span></span><span>01</span></div>
  </div>
</section>
''')
S.append(page("Agenda", "Agenda", '''<div class="agenda">
      <div>
        <h2 class="agenda__h">Stories that matter.<br><span class="em">With people you&nbsp;love.</span></h2>
      </div>
      <ul class="agenda__list">
        <li class="agenda__item"><span class="agenda__n">01</span><span class="agenda__t">Why</span><span class="agenda__d">Why this matters</span></li>
        <li class="agenda__item"><span class="agenda__n">02</span><span class="agenda__t">Approach</span><span class="agenda__d">How it works</span></li>
        <li class="agenda__item"><span class="agenda__n">03</span><span class="agenda__t">Pricing</span><span class="agenda__d">Your options</span></li>
        <li class="agenda__item"><span class="agenda__n">04</span><span class="agenda__t">Decision</span><span class="agenda__d">What happens next</span></li>
      </ul>
    </div>''', "Agenda", 2))
S.append(divider("Divider &mdash; Why", "Section One", "Why", "Why this matters.", 3))
S.append(page("Why", "Why &middot; Why this matters", '''<div class="why3">
      <div>
        <h2 class="why3__h">Why this <span class="em">matters.</span></h2>
        <ul>
          <li><b>Born from my painful lived experience:</b> not capturing my dad's stories, in his voice.</li>
          <li><b>Grown into an experience of celebration:</b> &ldquo;It re-centres you as a family.&rdquo; <span class="who">Jane Frith, Family #17</span></li>
          <li><b>Enables you to make time</b> for what's important, and connect deeply with the people you love most.</li>
          <li><b>How:</b> an experience to reflect, share, listen and savour, with me as your guide after 400+ hours of doing this.</li>
          <li><b>Brings your family closer in 12 weeks than you've felt in 12 years.</b> &ldquo;It definitely brought the siblings closer.&rdquo; <span class="who">Leah Johansson, Family #11</span></li>
        </ul>
      </div>
      <div class="imag">
        <p>Imagine your children saying they want to sit down and capture your family's stories together.</p>
        <p>Imagine being 75, and your children asking you to share your story.</p>
        <p class="gift">What a gift.</p>
      </div>
    </div>''', "Why", 4))
S.append(divider("Divider &mdash; Approach", "Section Two", "Approach", "One core experience. Built around your family.", 5))
S.append(flow("The core", "Approach &middot; The core", 'This part <span class="em">never changes.</span>', "Hero Story" if H else "Every option contains this",
              "", EMPTY_POST, bens([], [B1, B2, B3] + (["On its own, it misses your views and perspectives."] if H else [])), 6))
S.append(flow("Reflection guides", "Approach &middot; Reflection guides", 'Nobody walks in <span class="em">cold.</span>', "Before anyone speaks to me",
              RBOX, EMPTY_POST, bens([B1, B2, B3], ["Nobody is put on the spot. Everyone arrives having already remembered.", HALO]), 7))
B7 = [B1, B2, B3, "Nobody is put on the spot. Everyone arrives having already remembered.", HALO]
S.append(flow("Child briefing &mdash; together", "Approach &middot; The children", 'And here&rsquo;s where it gets <span class="em">interesting.</span>', "Family Documentary &middot; where we landed" if H else "Family Documentary",
              TOGETHER + RBOX, WRAP, bens(B7, ["Your parents hear how their children see their lives."] + (["The gooey bit: your views, your happy memories, and a platform to &ldquo;just gush about them&rdquo;, as Sophie put it."] if H else [])), 8))
S.append(flow("Child briefing &mdash; separately", "Approach &middot; The children", '&hellip;and even <span class="em">richer.</span>', "Full Chorus &middot; also on the table" if H else "Full Chorus",
              SEPARATE + RBOX, WRAP, bens(B7, ["A private hour each. Nobody shaping what they say around a sibling, and you find out how differently you all remember the same childhood."]), 9))
if H:
    S.append(page("Grandchildren", "Approach &middot; The grandchildren", GRAND, "Approach", 10))
S.append(divider("Divider &mdash; Pricing", "Section Three", "Pricing", "Built around the size of your family.", 11))
S.append(page("Pricing &mdash; 2P 3C", "Pricing &middot; Your options", '''<div class="flow-h">
      <h2 class="flow-h__t">Your <span class="em">options.</span></h2>
      <div class="flow-h__opt">Both parents &middot; three children</div>
    </div>
    <div class="sum3">
      <div class="sumcol''' + (' sumcol--fade' if H else '') + '''">
        <div class="sumcol__n">Hero Story</div>
        <div class="sumcol__t">Their story, in their voices</div>
        <div class="sumcol__price">&pound;4,700</div>
        <div class="sumcol__per">6 chapters per parent</div>
        <ul class="sumcol__list">
          <li>Both parents' stories, in their own voices</li>
          <li>No children interviewed: it's just your parents and me</li>
          <li>The simplest way to begin</li>
        </ul>
        <div class="sumcol__foot">Your parents, telling it their way.</div>
      </div>
      <div class="sumcol">
        ''' + ('<div class="sumcol__tag">Where we landed</div>' if H else '') + '''<div class="sumcol__n">Family Documentary</div>
        <div class="sumcol__t">All three of you, together</div>
        <div class="sumcol__price">&pound;6,600</div>
        <div class="sumcol__per">~8 chapters per parent</div>
        <ul class="sumcol__list">
          <li>One session with all three children</li>
          <li>Three childhoods, one room</li>
          <li>The smallest ask of a busy family</li>
          <li>Plus family album artwork and a Family Wrap Up chapter</li>
        </ul>
        <div class="sumcol__foot">&ldquo;It definitely brought the siblings closer together.&rdquo;<span class="sumcol__attrib">Leah, daughter</span></div>
      </div>
      <div class="sumcol''' + (' sumcol--fade' if H else '') + '''">
        <div class="sumcol__n">Full Chorus</div>
        <div class="sumcol__t">Each of you, on your own</div>
        <div class="sumcol__price">&pound;8,400</div>
        <div class="sumcol__per">~10 chapters per parent</div>
        <ul class="sumcol__list">
          <li>A private hour each, for all three of you</li>
          <li>Unbridled space for every sibling's perspective, in full depth, without interruption</li>
          <li>The fullest version there is</li>
          <li>Plus family album artwork and a Family Wrap Up chapter</li>
        </ul>
        <div class="sumcol__foot">&ldquo;We've earned a connection that wasn't existing.&rdquo;<span class="sumcol__attrib">Axel, son</span></div>
      </div>
    </div>
    <div class="sum-all"><b>Every option</b> includes personalised music and stings, in 45 to 60 minute chapters.</div>''', "Pricing", 12))
S.append(page("Add-ons", "Pricing &middot; Add-ons", '''<div class="flow-h">
      <h2 class="flow-h__t">What you can <span class="em">add.</span></h2>
      <div class="flow-h__opt">Any option</div>
    </div>
    <div class="bonus-grid">
      <div class="bcard">
        <div class="bcard__ico"><svg viewBox="0 0 118 37" aria-hidden="true"><g fill="#f5e8e3" stroke="#b8674e" stroke-width="4" stroke-linejoin="round"><g transform="translate(0 0) scale(0.42)"><path d="M40 43c-3.6 0-6.2 3.6-6.2 8.7 0 4.1-1.2 6.2-4.3 7.4C14.8 64.6 6 76 6 99h68c0-23-8.8-34.4-23.5-39.9-3.1-1.2-4.3-3.3-4.3-7.4C46.2 46.6 43.6 43 40 43z"/><circle cx="40" cy="27" r="17.6"/></g><g transform="translate(40 0) scale(0.42)"><path d="M40 43c-3.6 0-6.2 3.6-6.2 8.7 0 4.1-1.2 6.2-4.3 7.4C14.8 64.6 6 76 6 99h68c0-23-8.8-34.4-23.5-39.9-3.1-1.2-4.3-3.3-4.3-7.4C46.2 46.6 43.6 43 40 43z"/><circle cx="40" cy="27" r="17.6"/></g><g transform="translate(80 0) scale(0.42)"><path d="M40 43c-3.6 0-6.2 3.6-6.2 8.7 0 4.1-1.2 6.2-4.3 7.4C14.8 64.6 6 76 6 99h68c0-23-8.8-34.4-23.5-39.9-3.1-1.2-4.3-3.3-4.3-7.4C46.2 46.6 43.6 43 40 43z"/><circle cx="40" cy="27" r="17.6"/></g></g></svg></div>
        <div class="bcard__body">
          <div class="bcard__n">Grandchildren</div>
          <p class="bcard__d">Voice notes from all the grandchildren, sent in before the parent sessions: up to about 20 minutes of raw clips between them. I play them live, unannounced, and the answers come on the spot.</p>
          <div class="bcard__price"><span class="now">&pound;249</span><span class="was" style="text-decoration:none">for all the grandchildren</span></div>
        </div>
      </div>
      <div class="bcard">
        <div class="bcard__ico"><svg viewBox="0 0 132 96" aria-hidden="true">
              <rect x="8" y="10" width="70" height="56" rx="4" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.8" transform="rotate(-6 43 38)"/>
              <rect x="20" y="18" width="70" height="56" rx="4" fill="#f5e8e3" stroke="#b8674e" stroke-width="1.8"/>
              <circle cx="36" cy="34" r="7" fill="none" stroke="#b8674e" stroke-width="1.6"/>
              <path d="M22 66l16-16 12 10 12-14 18 20" fill="none" stroke="#b8674e" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
            </svg></div>
        <div class="bcard__body">
          <div class="bcard__n">Mementos Package</div>
          <p class="bcard__d">3 audio clips, plus 1 video memento: their voice, overlaid on family photos. Per parent.</p>
          <div class="bcard__price">''' + ('<span class="now">Free</span><span class="was">&pound;229</span>' if H else '<span class="now">&pound;229</span>') + '''</div>''' + ('<p class="bcard__d" style="color:var(--peach);font-weight:500">Yours free if you book by midnight tonight, Thursday 29 October.</p>' if H else '') + '''
          <div class="vids">''' + VID('date') + VID('lend') + '''</div>
        </div>
      </div>
    </div>''', "Pricing", 13))
if H:
    LINK_FD, LINK_FDG = "https://in.xero.com/mgLCcuU8Hc8UO1576cKvR2QBB0hsYQjtPwdjGjkS", "https://in.xero.com/OZYo46SA0iSLbmBZ0HS3BZv1dzxb8IKd4uVrN9WQ"
    def pay(link, inv): return f'<a class="tot__pay" href="{link}" target="_blank">Pay now &rarr;</a>' if link else f'<div class="tot__inv">Invoice {inv}</div>'
    _old = S[-1]
    _i = _old.index('<div class="bonus-grid">'); _j = _old.index('<div class="dfoot">')
    _grid = _old[_i:_j].rstrip()
    _grid = _grid.replace('<div class="bcard__n">Mementos Package</div>', '<div class="bcard__n">Mementos Package</div>', 1)
    _grid = _grid.replace('<p class="bcard__d" style="color:var(--peach);font-weight:500">Yours free if you book by midnight tonight, Thursday 29 October.</p>', '')
    _k = _grid.rindex('</div>\n    </div>')
    _grid = _grid[:_k] + '<div class="sash">Free if you book before midnight today</div></div>\n    </div>'
    TOT = f'''<div class="tot">
        <div class="tot__h">Your total</div>
        <div><div class="tot__l">Family Documentary</div><div class="tot__p">&pound;6,600</div>{pay(LINK_FD, "INV-0064")}</div>
        <div class="tot__or">or</div>
        <div><div class="tot__l">Family Documentary + Grandchildren</div><div class="tot__p">&pound;6,849</div>{pay(LINK_FDG, "INV-0063")}</div>
        <div class="tot__note">Mementos package included free, if you book before midnight today.</div>
      </div>'''
    S[-1] = _old[:_i] + '<div class="addons-h">' + _grid + TOT + '</div>\n    ' + _old[_j:]
S.append(page("Guarantee", "Pricing &middot; You're protected", '''<div class="guar">
      <div class="guar__stat">
        <div class="guar__num">37<span>/</span>0</div>
        <div class="guar__lab">Families &middot; guarantees invoked</div>
      </div>
      <div class="guar__body">
        <h2 class="guar__h">You are <span class="em">completely protected.</span></h2>
        <p class="guar__p">If after your first recording this doesn't feel right for any reason, a full refund is issued immediately. No questions asked.</p>
        <p class="guar__p2">In 37 families, that guarantee has never once been invoked. But it's there.</p>
      </div>
    </div>''', "Pricing", 14))
S.append(page("Availability", "One thing worth knowing", '''<div class="scarcity">
      <div class="d-kicker">Availability</div>
      <h2 class="scarcity__h">I take on <span class="em">five family projects</span> a month.</h2>
      <div class="scarcity__slots" aria-hidden="true">
        <div class="slot taken">01</div><div class="slot taken">02</div><div class="slot taken">03</div><div class="slot open">04</div><div class="slot open">05</div>
      </div>
      <div class="scarcity__stat">Right now, <span class="peach">two slots are open @@SLOTS@@.</span></div>
      <div class="scarcity__body">
        <p>Beyond that, my attention needs to go to families who are ready to start now.</p>
      </div>
    </div>''', "Availability", 15))
S.append(page("Decision", "Decision &middot; What happens next", '''<div class="dec">
      <div>
        <h2 class="dec__h">What happens <span class="em">next.</span></h2>
        <p class="dec__q">&ldquo;Imagine being 75, and your children asking you to share your&nbsp;story.&rdquo;</p>
      </div>
      <ul class="steps2">
        <li class="step2"><span class="step2__n">01</span><span class="step2__t">Decide your path and make payment.<span>Choose the option that fits your family, plus any add-ons.</span></span></li>
        <li class="step2"><span class="step2__n">02</span><span class="step2__t">Family 1hr kick-off.<span>Meet the full family, Q&amp;A, schedule the whole project. Admin done.</span></span></li>
        <li class="step2"><span class="step2__n">03</span><span class="step2__t">24hrs later, you receive your reflection guides.<span>Chart, written guide and audio to your parents. Your briefing form comes to you.</span></span></li>
        <li class="step2"><span class="step2__n">04</span><span class="step2__t">Sessions start as soon as next week.<span>Twelve weeks start to finish, and the album lands with all of you at once.</span></span></li>
      </ul>
    </div>''', "Decision", 16))
S.append('''<section data-label="Close" class="is-divider">
  <div class="divider" style="align-items:flex-start">
    <h2 class="divider__word" style="font-size:104px">Stories That&nbsp;Matter.<br>With People You&nbsp;Love.</h2>
    <div class="divider__rule"></div>
    <div class="divider__foot"><span>Me &amp; My Old Man</span><span>17</span></div>
  </div>
</section>
''')
if MODE == "hayward":
    S[0] = S[0].replace("<div></div>", "<div>For the Hayward family</div>", 1)
    S[3] = page("Why we're here", "Why &middot; What I heard", HAY, "Why", 4)
import re as _re
_n = iter(range(1, 100))
html = "\n".join(S).replace("@@SLOTS@@", "in November" if MODE == "hayward" else "this month")
html = _re.sub(r'(<span class="num">|<span>)(\d\d)(</span>\s*</div>)', lambda m: m.group(1) + "%02d" % next(_n) + m.group(3), html)
if VIDSRC == "files":
    _v = iter(["m/date.mp4", "m/lend.mp4"])
    html = _re.sub(r'src="data:video/mp4;base64,[^"]+"', lambda m: 'src="' + next(_v) + '"', html)
open(OUT, "w", encoding="utf-8").write(head + html + "\n" + tail)
print("ok", len(S))
