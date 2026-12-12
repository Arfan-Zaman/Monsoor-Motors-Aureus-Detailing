"""Car Smarts E05: writes the HyperFrames project in ./video from the narration's word timings.

Run after build_audio.py (which writes video/assets/words.json):
    /opt/miniconda3/bin/python -I build_video.py
Then in ./video:  node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs check / render
Every reveal is anchored to the spoken word, so a re-recorded line re-times the whole film.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, "video")
W, H, FPS = 1080, 1920, 30
NAVY, ORANGE, WARM = "#0F2747", "#FF5F15", "#F7F5F2"

WORDS = json.load(open(os.path.join(V, "assets", "words.json")))


def clean(s):
    return re.sub(r"[^a-z0-9.]", "", s.lower()).strip(".")


def w(word, after=0.0, end=False):
    """Absolute start (or end) time of the first spoken `word` at or after `after`."""
    for a, b, t in WORDS:
        if a >= after - 0.15 and clean(t) == clean(word):
            return b if end else a
    raise KeyError(f"{word!r} after {after}")


# ---------------------------------------------------------------- scenes (absolute seconds)
LINES = json.load(open(os.path.join(V, "assets", "lines.json")))
TIMING = json.load(open(os.path.join(V, "assets", "timing.json")))
TOTAL = TIMING["film"]


def L(n):
    """Start of narration line n (1-11)."""
    return LINES[n - 1]["start"]


def LE(n):
    return LINES[n - 1]["end"]


_b = [0.0] + [round(L(n) - 0.22, 3) for n in (3, 4, 5, 6, 7, 8, 9, 11)] + [TOTAL]
SCENES = [(name, _b[i], _b[i + 1]) for i, name in
          enumerate(["hook", "intro", "grade", "odo", "chassis", "map", "notes", "story", "end"])]
START = {n: s for n, s, e in SCENES}
SFX = []  # (abs time, file, volume)


def sfx(t, f, vol):
    SFX.append((round(t, 3), f, vol))


# ---------------------------------------------------------------- tween helpers (scene-local time)
class TL:
    def __init__(self, scene):
        self.s, self.lines = START[scene], []

    def L(self, t):
        return round(max(0.0, t - self.s), 3)

    def add(self, js):
        self.lines.append(js)

    def inn(self, sel, t, y=36, dur=0.42, x=0, scale=None, ease="power3.out"):
        a = f"opacity:0,y:{y},x:{x}" + (f",scale:{scale}" if scale else "")
        b = f"opacity:1,y:0,x:0,duration:{dur},ease:'{ease}'" + (",scale:1" if scale else "")
        self.add(f"tl.fromTo('{sel}',{{{a}}},{{{b}}},{self.L(t)});")

    def pop(self, sel, t, dur=0.38):
        self.add(f"tl.fromTo('{sel}',{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:{dur},ease:'back.out(2.2)'}},{self.L(t)});")

    def out(self, sel, t, y=-30, dur=0.3):
        self.add(f"tl.to('{sel}',{{opacity:0,y:{y},duration:{dur},ease:'power2.in'}},{self.L(t)});")

    def to(self, sel, t, props, dur=0.4, ease="power2.inOut"):
        self.add(f"tl.to('{sel}',{{{props},duration:{dur},ease:'{ease}'}},{self.L(t)});")

    def set(self, sel, t, props):
        self.add(f"tl.set('{sel}',{{{props}}},{self.L(t)});")

    def draw(self, sel, t, dur=0.45):
        self.add(f"tl.fromTo('{sel}',{{strokeDashoffset:1,opacity:1}},{{strokeDashoffset:0,duration:{dur},ease:'power2.out'}},{self.L(t)});")

    def count(self, sel, t, a, b, dur, fmt=True):
        self.add("(function(){var o={v:%d};var el=document.querySelector('%s');tl.to(o,{v:%d,duration:%s,ease:'power2.out',"
                 "onUpdate:function(){el.textContent=Math.round(o.v).toLocaleString('en-AU');}},%s);})();"
                 % (a, sel, b, dur, self.L(t)))


# ---------------------------------------------------------------- the example auction sheet (1000 x 1300)
SHEET_W, SHEET_H = 1000, 1300


def cell(x, y, w_, h, jp, en, val, size=40, cls="", vid=""):
    vid_attr = f' id="{vid}"' if vid else ""
    return (f'<div class="cell {cls}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h}px">'
            f'<div class="lab"><span class="jp">{jp}</span> {en}</div>'
            f'<div class="val"{vid_attr} style="font-size:{size}px">{val}</div></div>')


CAR_MAP = """
<svg class="carmap" viewBox="0 0 1000 1300" width="1000" height="1300">
 <g fill="none" stroke="#0F2747" stroke-width="3.5" stroke-linejoin="round" opacity=".85">
  <rect x="352" y="660" width="296" height="590" rx="112"/>
  <path d="M372 835 Q500 815 628 835 L600 925 Q500 912 400 925 Z"/>
  <rect x="400" y="925" width="200" height="215" rx="22"/>
  <path d="M400 1140 Q500 1150 600 1140 L622 1195 Q500 1212 378 1195 Z"/>
  <line x1="372" y1="770" x2="628" y2="770"/>
  <rect x="168" y="670" width="118" height="570" rx="52"/>
  <line x1="168" y1="875" x2="286" y2="875"/><line x1="168" y1="1035" x2="286" y2="1035"/>
  <path d="M168 735 A40 40 0 0 1 168 815"/><path d="M168 1100 A40 40 0 0 1 168 1180"/>
  <rect x="714" y="670" width="118" height="570" rx="52"/>
  <line x1="714" y1="875" x2="832" y2="875"/><line x1="714" y1="1035" x2="832" y2="1035"/>
  <path d="M832 735 A40 40 0 0 0 832 815"/><path d="M832 1100 A40 40 0 0 0 832 1180"/>
 </g>
 <text x="500" y="642" text-anchor="middle" class="svgsmall">FRONT ▲</text>
 <text x="227" y="985" text-anchor="middle" class="pen">A1</text>
 <text x="500" y="895" text-anchor="middle" class="pen">G</text>
</svg>"""

# regions of the sheet, (x0, y0, x1, y1) in sheet px
R = dict(grade=(640, 70, 1000, 330), gradeval=(650, 80, 862, 320), extint=(862, 70, 1000, 330),
         odo=(0, 250, 330, 330), use=(330, 250, 490, 330), rowc=(0, 240, 660, 340), chassis=(0, 330, 640, 410),
         notes=(0, 410, 1000, 560), map=(140, 600, 860, 1270), a1=(180, 930, 275, 1010), g=(455, 845, 545, 915),
         top=(0, 0, 1000, 560), all=(0, 0, 1000, 1300))


def ring(rid, reg, pad=14, rot=-2):
    x0, y0, x1, y1 = reg
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad
    return (f'<ellipse id="{rid}" class="ring" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" pathLength="1" '
            f'transform="rotate({rot} {cx} {cy})"/>')


def sheet(p, rings=()):
    """The example sheet; `p` prefixes ids, `rings` = [(id, region_key)]."""
    ring_svg = "".join(ring(f"{p}-{rid}", R[key]) for rid, key in rings)
    return f"""
<div class="sheet" id="{p}-sheet">
 <div class="shead"><span class="jp">出品票</span> AUCTION INSPECTION SHEET <span class="extag">EXAMPLE</span></div>
 {cell(0, 70, 180, 100, '出品番号', 'LOT', '4821')}
 {cell(180, 70, 150, 100, '年式', 'YEAR', 'R1')}
 {cell(330, 70, 310, 100, '車名', 'MODEL', 'TOYOTA C-HR', 34)}
 <div class="cell gradebox" style="left:640px;top:70px;width:222px;height:260px">
   <div class="lab"><span class="jp">評価点</span> GRADE</div><div class="val big">4.5</div></div>
 {cell(862, 70, 138, 130, '外装', 'EXT', 'B', 58)}
 {cell(862, 200, 138, 130, '内装', 'INT', 'B', 58)}
 {cell(0, 170, 330, 80, '型式', 'TYPE', '6AA-ZYX10', 34)}
 {cell(330, 170, 310, 80, '色', 'COLOUR', 'パール', 32, 'jpv')}
 {cell(0, 250, 330, 80, '走行', 'KM', '13,354 km', 38)}
 {cell(330, 250, 160, 80, '用途', 'USE', 'レンタ', 36, 'jpv')}
 {cell(490, 250, 70, 80, '', 'AT', 'FA', 26)}
 {cell(560, 250, 80, 80, '', 'CC', '1800', 24)}
 {cell(0, 330, 640, 80, '車台番号', 'CHASSIS NO.', 'ZYX10-2104417', 40)}
 {cell(640, 330, 360, 80, '装備', 'EQUIP', 'AAC · PS · PW', 28)}
 <div class="cell notes" style="left:0;top:410px;width:1000px;height:150px">
   <div class="lab"><span class="jp">検査員報告</span> INSPECTOR'S NOTES</div>
   <div class="pen notesline">内装汚れ少 ・ 外装小キズ有</div></div>
 <div class="cell" style="left:0;top:560px;width:1000px;height:740px">
   <div class="lab"><span class="jp">展開図</span> CAR MAP</div></div>
 {CAR_MAP}
 <svg class="rings" viewBox="0 0 1000 1300" width="1000" height="1300">{ring_svg}</svg>
</div>"""


def framing(reg, vw, vh, fill=0.86, max_scale=2.2):
    x0, y0, x1, y1 = reg
    s = min(vw * fill / (x1 - x0), vh * fill / (y1 - y0), max_scale)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return round(vw / 2 - s * cx, 1), round(vh / 2 - s * cy, 1), round(s, 4)


def pan(tl, sel, t, reg, vw, vh, dur=0.75, fill=0.86, max_scale=2.2, set_=False):
    x, y, s = framing(reg, vw, vh, fill, max_scale)
    props = f"x:{x},y:{y},scale:{s},transformOrigin:'0 0'"
    if set_:
        tl.set(sel, t, props)
    else:
        tl.to(sel, t, props, dur, "power3.inOut")
        sfx(t, "whoosh1.mp3", 0.22)


# ---------------------------------------------------------------- shared CSS (inside every scene)
CSS = f"""
#root{{position:absolute;inset:0;font-family:Montserrat,sans-serif;color:{NAVY}}}
.jp,.jpv .val{{font-family:'Noto Sans JP',sans-serif}}
.card{{position:absolute;background:#fff;border-radius:34px;box-shadow:0 22px 50px rgba(15,39,71,.13),0 2px 6px rgba(15,39,71,.06)}}
.head{{position:absolute;left:150px;top:300px;width:780px}}
.prog{{display:flex;gap:10px}}
.seg{{flex:1;height:9px;border-radius:9px;background:rgba(15,39,71,.12);overflow:hidden}}
.seg i{{display:block;height:100%;width:100%;background:{NAVY};transform-origin:0 50%}}
.seg.now i{{background:{ORANGE}}}
.kick{{margin-top:22px;font-size:25px;font-weight:800;letter-spacing:.18em;color:{ORANGE}}}
.title{{font-size:62px;font-weight:800;letter-spacing:-.02em;line-height:1.02;margin-top:6px}}
.vp{{position:absolute;left:150px;width:780px;border-radius:30px;overflow:hidden;background:#E9ECF0;
     box-shadow:0 22px 50px rgba(15,39,71,.14),0 2px 6px rgba(15,39,71,.06)}}
.sheet{{position:absolute;left:0;top:0;width:{SHEET_W}px;height:{SHEET_H}px;background:#fff;box-shadow:0 0 0 2px rgba(15,39,71,.12),0 10px 30px rgba(15,39,71,.12)}}
.shead{{position:absolute;left:0;top:0;width:1000px;height:70px;background:rgba(15,39,71,.07);
        font-size:26px;font-weight:800;letter-spacing:.08em;padding:20px 24px;border-bottom:2px solid rgba(15,39,71,.35)}}
.extag{{position:absolute;right:20px;top:15px;font-size:20px;letter-spacing:.14em;color:{ORANGE};
        border:2.5px solid {ORANGE};border-radius:10px;padding:5px 12px}}
.cell{{position:absolute;border-right:2px solid rgba(15,39,71,.28);border-bottom:2px solid rgba(15,39,71,.28);padding:9px 12px}}
.lab{{font-size:15px;font-weight:700;letter-spacing:.06em;color:rgba(15,39,71,.55)}}
.lab .jp{{font-weight:700;margin-right:4px}}
.val{{font-weight:700;margin-top:4px;white-space:nowrap}}
.val.big{{font-size:150px;font-weight:800;line-height:1;margin-top:28px;letter-spacing:-.04em;text-align:center}}
.pen{{font-family:'Noto Sans JP',sans-serif;font-weight:700;fill:#1d3a7a;color:#1d3a7a}}
text.pen{{font-family:Montserrat,sans-serif;font-style:italic;font-size:40px}}
.notesline{{font-size:40px;margin-top:26px;letter-spacing:.04em}}
.svgsmall{{font-size:20px;font-weight:700;fill:rgba(15,39,71,.5);letter-spacing:.12em}}
.carmap,.rings{{position:absolute;left:0;top:0}}
.ring{{fill:none;stroke:{ORANGE};stroke-width:7;stroke-linecap:butt;stroke-dasharray:1;stroke-dashoffset:1;opacity:0}}
.chip{{position:absolute;background:#fff;border-radius:22px;box-shadow:0 12px 30px rgba(15,39,71,.12);
       display:flex;align-items:center;gap:16px;padding:0 22px;font-size:30px;font-weight:700}}
.code{{min-width:64px;height:52px;border-radius:14px;background:{NAVY};color:#fff;font-size:28px;font-weight:800;
       display:flex;align-items:center;justify-content:center;padding:0 10px}}
.code.o{{background:{ORANGE}}}
.muted{{color:rgba(15,39,71,.5);font-weight:600;font-size:22px}}
.big{{font-weight:800;letter-spacing:-.03em}}
.tag{{display:inline-block;background:{ORANGE};color:#fff;font-weight:800;border-radius:16px;padding:10px 20px}}
.ntag{{display:inline-block;background:{NAVY};color:#fff;font-weight:800;border-radius:16px;padding:10px 20px}}
"""


def header(p, n, kicker, title):
    segs = "".join(f'<div class="seg{" now" if i == n else ""}"><i id="{p}-seg{i}"></i></div>' for i in range(1, 6))
    return (f'<div class="head" id="{p}-head"><div class="prog">{segs}</div>'
            f'<div class="kick">CHECK {n} OF 5</div><div class="title" id="{p}-title">{title}</div></div>')


def header_tl(tl, p, n, t0):
    for i in range(1, 6):
        tl.set(f"#{p}-seg{i}", t0, f"scaleX:{1 if i < n else 0}")
    tl.inn(f"#{p}-head", t0 + 0.05, y=-24, dur=0.4)
    tl.add(f"tl.fromTo('#{p}-seg{n}',{{scaleX:0}},{{scaleX:1,duration:0.9,ease:'power2.out'}},{tl.L(t0 + 0.25)});")
    sfx(t0 + 0.1, "whoosh2.mp3", 0.3)


def scene_file(name, body, tl):
    js = "\n".join(tl.lines)
    return f"""<template>
<style>{CSS}</style>
<div id="root" data-composition-id="{name}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{body}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["{name}"] = tl;
</script>
</template>
"""


# ================================================================= odometer wheels for the hook
ODO_FROM, ODO_TO, ODO_LH = "04994", "13354", 150


def _wheel(i):
    cells = "".join(f'<div style="height:{ODO_LH}px;line-height:{ODO_LH}px">{"&nbsp;" if (i == 0 and k == 0) else k % 10}</div>'
                    for k in range(40))
    return (f'<div style="height:{ODO_LH}px;overflow:hidden;display:inline-block;width:86px;text-align:center">'
            f'<div id="hk-w{i}">{cells}</div></div>')


ODO = ('<div class="big" style="font-size:136px;display:flex;align-items:flex-end;justify-content:center;'
       f'-webkit-mask-image:linear-gradient(transparent,#000 22%,#000 78%,transparent)">'
       + _wheel(0) + _wheel(1) + f'<div style="height:{ODO_LH}px;line-height:{ODO_LH}px;width:34px">,</div>'
       + _wheel(2) + _wheel(3) + _wheel(4) + '</div>')


# ================================================================= S1 hook
def s_hook():
    tl, p = TL("hook"), "hk"
    t_wrong, t_check = w("Wrong."), w("Check")
    body = f"""
<div class="title" id="hk-q" style="position:absolute;left:150px;top:300px;width:780px;font-size:66px">
  Low km = <span id="hk-good">good car?</span>
  <svg style="position:absolute;left:250px;top:44px;overflow:visible" width="450" height="20">
    <line id="hk-strike" x1="0" y1="10" x2="440" y2="10" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1"/></svg></div>
<div class="card" id="hk-car" style="left:150px;top:420px;width:780px;height:640px;overflow:hidden">
  <img src="assets/car.jpg" style="position:absolute;left:0;top:0;width:780px;height:640px;object-fit:cover"/>
  <div class="ntag" style="position:absolute;left:24px;top:24px;font-size:20px;letter-spacing:.14em;background:rgba(15,39,71,.78)">EXAMPLE</div>
</div>
<div id="hk-km" style="position:absolute;left:150px;top:1110px;width:780px;display:flex;justify-content:center;align-items:flex-end">
  {ODO}<span class="big" style="font-size:52px;margin-left:14px;margin-bottom:22px">km</span></div>
<div id="hk-stamp" style="position:absolute;left:300px;top:640px;width:480px;text-align:center;transform-origin:50% 50%">
  <span style="display:inline-block;border:10px solid {ORANGE};color:{ORANGE};border-radius:26px;font-size:118px;font-weight:900;
   letter-spacing:.06em;padding:4px 34px;background:rgba(255,255,255,.88);transform:rotate(-9deg)">WRONG</span></div>
<div id="hk-sheetwrap" style="position:absolute;left:225px;top:420px;width:630px;height:819px;border-radius:18px;overflow:hidden;
  box-shadow:0 30px 60px rgba(15,39,71,.22)"><div id="hk-sheetscale">{sheet(p)}</div></div>
"""
    tl.set("#hk-sheetscale", 0, "scale:0.63,transformOrigin:'0 0'")
    tl.set("#hk-q", 0, "opacity:1")
    tl.add(f"tl.fromTo('#hk-car',{{y:0}},{{y:-10,duration:3.2,ease:'sine.inOut'}},0.2);")
    # odometer roll 04,994 -> 13,354: each wheel turns, lower wheels spin more, like a real odometer
    for i, (a, b) in enumerate(zip(ODO_FROM, ODO_TO)):
        spins = [0, 1, 2, 2, 3][i]
        ya, yb = -ODO_LH * int(a), -ODO_LH * (int(b) + 10 * spins)
        tl.add(f"tl.fromTo('#hk-w{i}',{{y:{ya}}},{{y:{yb},duration:{1.2 + 0.06 * i:.2f},ease:'power3.out'}},0.25);")
    sfx(0.3, "whoosh3.mp3", 0.2)
    # WRONG
    tl.add(f"tl.fromTo('#hk-stamp',{{opacity:0,scale:1.9}},{{opacity:1,scale:1,duration:0.22,ease:'power4.in'}},{tl.L(t_wrong - 0.12)});")
    sfx(t_wrong - 0.02, "stamp.mp3", 0.9)
    tl.add(f"tl.fromTo('#hk-car',{{x:0}},{{keyframes:[{{x:-10}},{{x:8}},{{x:-4}},{{x:0}}],duration:0.28}},{tl.L(t_wrong + 0.1)});")
    tl.draw("#hk-strike", t_wrong + 0.05, 0.3)
    tl.to("#hk-good", t_wrong + 0.05, "color:'rgba(15,39,71,.35)'", 0.3)
    # the sheet replaces the car
    tl.to("#hk-car,#hk-km,#hk-stamp", t_check - 0.05, "opacity:0,y:70", 0.35, "power2.in")
    tl.add(f"tl.fromTo('#hk-sheetwrap',{{opacity:0,y:700,rotation:7}},{{opacity:1,y:0,rotation:-2,duration:0.6,ease:'power3.out'}},{tl.L(t_check + 0.05)});")
    sfx(t_check + 0.05, "paper.mp3", 0.6)
    tl.add(f"tl.to('#hk-q',{{opacity:0,y:-20,duration:0.25}},{tl.L(t_check)});")
    tl.add(f"tl.to('#hk-sheetwrap',{{rotation:0,scale:1.04,duration:1.2,ease:'sine.inOut'}},{tl.L(t_check + 0.65)});")
    tl.out("#hk-sheetwrap", 5.15 - 0.28, y=-40, dur=0.26)
    return body, tl



# ================================================================= flags (vector, official proportions)
import math


def _star(cx, cy, r, n=7, inner=4 / 9, rot=-90):
    pts = []
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * inner
        a = math.radians(rot + k * 180 / n)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="#fff"/>'


def _flag_jp(cx, cy, w_=150):
    h = w_ * 2 / 3
    x, y = cx - w_ / 2, cy - h / 2
    return (f'<g id="in-fjp"><rect x="{x - 6}" y="{y - 6}" width="{w_ + 12}" height="{h + 12}" rx="12" fill="#fff" '
            f'style="filter:drop-shadow(0 10px 18px rgba(15,39,71,.22))"/>'
            f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="5" fill="#fff" stroke="rgba(15,39,71,.12)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{h * 0.3:.2f}" fill="#BC002D"/></g>')


def _flag_au(cx, cy, w_=180):
    h = w_ / 2
    x, y = cx - w_ / 2, cy - h / 2
    u = w_ / 120  # flag drawn in a 120 x 60 grid
    uj = ('<clipPath id="in-ujs"><rect x="0" y="0" width="60" height="30"/></clipPath>'
          '<clipPath id="in-ujt"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath>'
          '<g clip-path="url(#in-ujs)"><rect width="60" height="30" fill="#012169"/>'
          '<path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/>'
          '<path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#in-ujt)" stroke="#C8102E" stroke-width="4"/>'
          '<path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/>'
          '<path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></g>')
    stars = (_star(30, 45, 9) + _star(90, 50, 4.5) + _star(76, 28.5, 4.5) + _star(90, 9.5, 4.5)
             + _star(102.5, 23.5, 4.5) + _star(96, 33, 2.4, n=5, inner=0.4))
    return (f'<g id="in-fau"><rect x="{x - 6}" y="{y - 6}" width="{w_ + 12}" height="{h + 12}" rx="12" fill="#fff" '
            f'style="filter:drop-shadow(0 10px 18px rgba(15,39,71,.22))"/>'
            f'<g transform="translate({x},{y}) scale({u})"><clipPath id="in-auc"><rect width="120" height="60" rx="{5 / u:.2f}"/></clipPath>'
            f'<g clip-path="url(#in-auc)"><rect width="120" height="60" fill="#012169"/>{uj}{stars}</g></g></g>')


FLAG_JP = _flag_jp(120, 70)
FLAG_AU = _flag_au(640, 370)


# ================================================================= the car that drives Japan -> Perth
ROUTE = ((120, 70), (420, 40), (620, 160), (640, 360))   # same cubic as #in-path (svg units)


def _bez(t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = ROUTE
    m = 1 - t
    x = m ** 3 * x0 + 3 * m * m * t * x1 + 3 * m * t * t * x2 + t ** 3 * x3
    y = m ** 3 * y0 + 3 * m * m * t * y1 + 3 * m * t * t * y2 + t ** 3 * y3
    return x, y


def _car_keys(n=40):
    dense = [_bez(i / 2000) for i in range(2001)]
    cum = [0.0]
    for (ax, ay), (bx, by) in zip(dense, dense[1:]):
        cum.append(cum[-1] + math.hypot(bx - ax, by - ay))
    total = cum[-1]

    def at(frac):                     # point and heading at a fraction of the arc length
        target, j = frac * total, 0
        while j < len(cum) - 2 and cum[j + 1] < target:
            j += 1
        (ax, ay), (bx, by) = dense[j], dense[min(j + 1, len(dense) - 1)]
        k = 0 if cum[j + 1] == cum[j] else (target - cum[j]) / (cum[j + 1] - cum[j])
        return (ax + (bx - ax) * k, ay + (by - ay) * k, math.degrees(math.atan2(by - ay, bx - ax)),
                (j + k) / 2000)

    ease = lambda u: 2 * u * u if u < 0.5 else 1 - (-2 * u + 2) ** 2 / 2      # GSAP power2.inOut
    keys, ds = [], []
    for i in range(n + 1):
        x, y, r, tb = at(ease(i / n))
        ds.append(_split_d(tb))
        sc = 780 / 700                       # svg viewBox "40 0 700 500" drawn 780 px wide
        keys.append(f"x:{(x - 40) * sc - 55:.2f},y:{y * sc - 32:.2f},rotation:{r:.2f}")
    return keys, ds


def _split_d(t):
    """The route's cubic cut at t (de Casteljau), as an SVG path with the same command shape."""
    p0, p1, p2, p3 = ROUTE
    lerp = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    a, b, c = lerp(p0, p1), lerp(p1, p2), lerp(p2, p3)
    d_, e = lerp(a, b), lerp(b, c)
    f = lerp(d_, e)
    return f"M{p0[0]} {p0[1]} C{a[0]:.2f} {a[1]:.2f} {d_[0]:.2f} {d_[1]:.2f} {f[0]:.2f} {f[1]:.2f}"


CAR_KEYS, ROUTE_D = _car_keys()
CAR_ICON = f"""<div id="in-car" style="position:absolute;left:0;top:0;width:110px;height:64px;opacity:0;transform-origin:55px 32px"><svg width="110" height="64" viewBox="-55 -32 110 64" style="overflow:visible"><g transform="scale(1.45)">
  <ellipse cx="2" cy="4" rx="34" ry="16" fill="rgba(15,39,71,.18)"/>
  <rect x="-23" y="-17" width="10" height="5" rx="2" fill="{NAVY}"/><rect x="13" y="-17" width="10" height="5" rx="2" fill="{NAVY}"/>
  <rect x="-23" y="12" width="10" height="5" rx="2" fill="{NAVY}"/><rect x="13" y="12" width="10" height="5" rx="2" fill="{NAVY}"/>
  <rect x="-32" y="-14" width="64" height="28" rx="11" fill="{NAVY}"/>
  <path d="M6 -11 L16 -9 Q19 0 16 9 L6 11 Q8 0 6 -11 Z" fill="#DCE6F2"/>
  <path d="M-18 -10 L-10 -11 Q-12 0 -10 11 L-18 10 Q-20 0 -18 -10 Z" fill="#DCE6F2"/>
  <rect x="-9" y="-11" width="14" height="22" rx="3" fill="#1d3a66"/>
  <rect x="28" y="-11" width="4" height="6" rx="2" fill="#FFF4C2"/><rect x="28" y="5" width="4" height="6" rx="2" fill="#FFF4C2"/>
  <rect x="-32" y="-11" width="3" height="6" rx="1.5" fill="{ORANGE}"/><rect x="-32" y="5" width="3" height="6" rx="1.5" fill="{ORANGE}"/>
</g></svg></div>"""

# ================================================================= S2 intro
def s_intro():
    tl = TL("intro")
    t_buy, t_every, t_auc, t_insp, t_sheet, t_real = (w("Buying"), w("Every"), w("auction", L(3)), w("inspected."),
                                                       w("sheet", L(3)), w("real", L(3)))
    body = f"""
<div class="title" id="in-q" style="position:absolute;left:150px;top:300px;width:780px">Buying a<br/>Japanese import?</div>
<svg id="in-route" style="position:absolute;left:150px;top:520px;overflow:visible;transform-origin:0 0" width="780" height="560" viewBox="40 0 700 500">
  <path id="in-path" d="{ROUTE_D[0]}" fill="none" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/>
  {FLAG_JP}{FLAG_AU}
  <text x="120" y="170" text-anchor="middle" font-size="34" font-weight="800" fill="{NAVY}">JAPAN</text>
  <text x="120" y="203" text-anchor="middle" font-size="22" font-weight="600" fill="rgba(15,39,71,.55)">auction</text>
  <text x="640" y="455" text-anchor="middle" font-size="34" font-weight="800" fill="{NAVY}">PERTH, WA</text>
  <text x="640" y="488" text-anchor="middle" font-size="22" font-weight="600" fill="rgba(15,39,71,.55)">your driveway</text>
</svg>
<div id="in-carlayer" style="position:absolute;left:150px;top:520px;width:780px;height:560px;pointer-events:none">{CAR_ICON}</div>
<div id="in-steps" style="position:absolute;left:150px;top:520px;width:780px">
  <div class="card" id="in-s1" style="position:relative;height:150px;display:flex;align-items:center;gap:26px;padding:0 34px;margin-bottom:26px">
    <div class="code" style="width:74px;height:74px;font-size:34px">1</div>
    <div><div style="font-size:40px;font-weight:800">Japanese auction</div><div class="muted">thousands of cars a week</div></div></div>
  <div class="card" id="in-s2" style="position:relative;height:150px;display:flex;align-items:center;gap:26px;padding:0 34px;margin-bottom:26px">
    <div class="code" style="width:74px;height:74px;font-size:34px">2</div>
    <div><div style="font-size:40px;font-weight:800">Every car inspected</div><div class="muted">by the auction's own inspector</div></div></div>
  <div class="card" id="in-s3" style="position:relative;height:150px;display:flex;align-items:center;gap:26px;padding:0 34px">
    <div class="code o" style="width:74px;height:74px;font-size:34px">3</div>
    <div><div style="font-size:40px;font-weight:800">The auction sheet</div><div class="muted" id="in-real">records its <b style="color:{ORANGE}">real condition</b></div></div></div>
</div>
"""
    tl.inn("#in-q", t_buy - 0.1, y=30)
    tl.add(f"tl.fromTo('#in-route',{{opacity:0}},{{opacity:1,duration:0.3}},{tl.L(t_buy)});")
    tl.add(f"tl.fromTo('#in-fjp',{{opacity:0,scale:0.5,transformOrigin:'50% 50%'}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(2.2)'}},{tl.L(t_buy + 0.05)});")
    # the car drives Japan -> Perth; the line draws behind it (same arc-length timing, so its tip stays under the car)
    d0 = t_buy + 0.35
    drive = max(1.3, min(2.4, (t_auc - 0.75) - d0))
    tl.add(f"tl.fromTo('#in-car',{{opacity:0}},{{opacity:1,duration:0.2}},{tl.L(d0 - 0.1)});")
    tl.set("#in-car", d0 - 0.1, CAR_KEYS[0])
    tl.set("#in-path", d0 - 0.1, f"attr:{{d:'{ROUTE_D[0]}'}}")
    pk = ",".join("{attr:{d:'" + d_ + "'}" + f",duration:{drive / (len(ROUTE_D) - 1):.4f},ease:'none'" + "}" for d_ in ROUTE_D[1:])
    tl.add(f"tl.to('#in-path',{{keyframes:[{pk}]}},{tl.L(d0)});")
    kf = ",".join("{" + k + f",duration:{drive / (len(CAR_KEYS) - 1):.4f},ease:'none'" + "}" for k in CAR_KEYS[1:])
    tl.add(f"tl.to('#in-car',{{keyframes:[{kf}]}},{tl.L(d0)});")
    sfx(d0, "whoosh3.mp3", 0.25)
    t_arr = d0 + drive
    tl.add(f"tl.fromTo('#in-fau',{{opacity:0,scale:0.5,transformOrigin:'50% 50%'}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(2.2)'}},{tl.L(t_arr - 0.15)});")
    sfx(t_arr - 0.1, "pop2.mp3", 0.45)
    tl.to("#in-car", t_arr - 0.05, "scale:0.0001,opacity:0", 0.25, "power2.in")
    tl.to("#in-route", t_auc - 0.35, "opacity:0,y:-40", 0.3)
    for sel, t in (("#in-s1", t_auc), ("#in-s2", t_insp - 0.15), ("#in-s3", t_sheet - 0.1)):
        tl.inn(sel, t, y=50, dur=0.4)
        sfx(t + 0.02, "pop1.mp3", 0.35)
    tl.add(f"tl.fromTo('#in-real',{{opacity:0}},{{opacity:1,duration:0.3}},{tl.L(t_real - 0.1)});")
    tl.to("#in-s3", t_real, "scale:1.04", 0.35, "back.out(2)")
    tl.out("#in-q,#in-steps", START["grade"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= viewport scene builder
def vp_block(p, top, vh, rings):
    return (f'<div class="vp" id="{p}-vp" style="top:{top}px;height:{vh}px">'
            f'<div id="{p}-cam">{sheet(p, rings)}</div></div>')


def vp_in(tl, p, t):
    tl.add(f"tl.fromTo('#{p}-vp',{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.5,ease:'power3.out'}},{tl.L(t)});")
    # a slow, human push-in so the frame is never dead still
    tl.add(f"tl.fromTo('#{p}-vp',{{scale:1}},{{scale:1.015,duration:6,ease:'sine.inOut'}},{tl.L(t + 0.5)});")


# ================================================================= S3 grade
def s_grade():
    tl, p, VH = TL("grade"), "gr", 560
    t0 = START["grade"]
    t_grade, t_45, t_good, t_light = w("grade", L(4)), w("4.5"), w("good", L(4)), w("light")
    t_ext, t_b1, t_b2, t_tidy = w("exterior"), w("B", L(4)), max(w("B", L(4)) + 0.45, w("Tidy") - 0.35), w("Tidy")
    body = header(p, 1, "", "The grade") + vp_block(p, 450, VH, [("r1", "gradeval"), ("r2", "extint")]) + f"""
<div class="card" id="gr-c1" style="left:150px;top:1050px;width:780px;height:220px;display:flex;align-items:center;gap:34px;padding:0 40px">
  <div class="big" style="font-size:140px;color:{ORANGE};line-height:1">4.5</div>
  <div><div style="font-size:40px;font-weight:800">Very good</div><div class="muted" id="gr-light" style="font-size:28px">just light marks</div></div></div>
<div id="gr-c2" style="position:absolute;left:150px;top:1050px;width:780px;height:220px;display:flex;gap:24px">
  <div class="card" id="gr-ext" style="position:relative;flex:1;height:220px;text-align:center;padding-top:26px">
    <div class="muted" style="font-size:24px;letter-spacing:.12em">EXTERIOR</div><div class="big" style="font-size:110px;line-height:1.1">B</div></div>
  <div class="card" id="gr-int" style="position:relative;flex:1;height:220px;text-align:center;padding-top:26px">
    <div class="muted" style="font-size:24px;letter-spacing:.12em">INTERIOR</div><div class="big" style="font-size:110px;line-height:1.1">B</div></div>
</div>
<div id="gr-tidy" style="position:absolute;left:150px;top:1300px;width:780px;text-align:center"><span class="tag" style="font-size:32px">Tidy inside and out</span></div>
"""
    header_tl(tl, p, 1, t0)
    pan(tl, f"#{p}-cam", t0, R["top"], 780, VH, set_=True, fill=0.98)
    vp_in(tl, p, t0 + 0.15)
    pan(tl, f"#{p}-cam", t_grade - 0.35, R["grade"], 780, VH, fill=0.8)
    tl.draw(f"#{p}-r1", t_grade + 0.1); sfx(t_grade + 0.1, "marker.mp3", 0.4)
    tl.inn("#gr-c1", t_45 - 0.05, y=50); sfx(t_45, "pop1.mp3", 0.35)
    tl.add(f"tl.fromTo('#gr-light',{{opacity:0}},{{opacity:1,duration:0.3}},{tl.L(t_light - 0.1)});")
    tl.out("#gr-c1", t_ext - 0.3, y=-20, dur=0.25)
    tl.to(f"#{p}-r1", t_ext - 0.3, "opacity:0", 0.2)
    pan(tl, f"#{p}-cam", t_ext - 0.3, (700, 70, 1000, 330), 780, VH, fill=0.9, max_scale=1.6)
    tl.draw(f"#{p}-r2", t_ext + 0.3); sfx(t_ext + 0.3, "marker.mp3", 0.4)
    tl.set("#gr-c2", t0, "opacity:1")
    tl.inn("#gr-ext", t_b1 - 0.05, y=50); sfx(t_b1, "pop2.mp3", 0.5)
    tl.inn("#gr-int", t_b2 - 0.05, y=50); sfx(t_b2, "pop2.mp3", 0.5)
    tl.pop("#gr-tidy", t_tidy - 0.05)
    tl.out(f"#{p}-head,#{p}-vp,#gr-c2,#gr-tidy", START["odo"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= S4 odometer + rental
def s_odo():
    tl, p, VH = TL("odo"), "od", 560
    t0 = START["odo"]
    t_read, t_low, t_see, t_renta, t_rental = w("reading."), w("Low"), w("See"), w("renta."), w("rental")
    t_today, t_same, t_higher, t_never = w("today"), w("same", L(5)), w("higher."), w("Never")
    body = header(p, 2, "", "The odometer") + vp_block(p, 450, VH, [("r1", "odo"), ("r2", "use")]) + f"""
<div class="card" id="od-c1" style="left:150px;top:1050px;width:780px;height:220px;padding:34px 40px">
  <div class="big" style="font-size:84px;line-height:1">13,354 km</div>
  <div style="font-size:32px;font-weight:700;margin-top:18px;color:{ORANGE}" id="od-warn">Low km alone isn't enough</div></div>
<div class="card" id="od-c2" style="left:150px;top:1050px;width:780px;height:220px;display:flex;align-items:center;gap:34px;padding:0 40px">
  <div style="font-family:'Noto Sans JP',sans-serif;font-size:96px;font-weight:700">レンタ</div>
  <div><div style="font-size:30px;font-weight:600" class="muted">means</div>
  <div class="big" style="font-size:58px;color:{ORANGE};line-height:1.05">RENTAL</div>
  <div style="font-size:26px;font-weight:700" id="od-ex">ex-rental in Japan</div></div></div>
<div id="od-c3" style="position:absolute;left:150px;top:1040px;width:780px">
  <div class="card" style="position:relative;height:110px;display:flex;align-items:center;justify-content:space-between;padding:0 36px">
    <span class="muted" style="font-size:26px;letter-spacing:.1em">ON THE SHEET</span><span class="big" style="font-size:48px">13,354 km</span></div>
  <div style="display:flex;gap:16px;margin-top:16px">
    <div class="card" id="od-same" style="position:relative;flex:1;height:120px;text-align:center;padding-top:20px">
      <div class="muted" style="font-size:20px;letter-spacing:.1em">TODAY</div><div style="font-size:32px;font-weight:800">✓ Same</div></div>
    <div class="card" id="od-high" style="position:relative;flex:1;height:120px;text-align:center;padding-top:20px">
      <div class="muted" style="font-size:20px;letter-spacing:.1em">TODAY</div><div style="font-size:32px;font-weight:800">✓ A bit higher</div></div>
    <div class="card" id="od-low" style="position:relative;flex:1;height:120px;text-align:center;padding-top:20px;background:{ORANGE};color:#fff">
      <div style="font-size:20px;letter-spacing:.1em;font-weight:700;opacity:.85">TODAY</div><div style="font-size:32px;font-weight:800">✕ Lower</div></div>
  </div></div>
"""
    header_tl(tl, p, 2, t0)
    pan(tl, f"#{p}-cam", t0, R["top"], 780, VH, set_=True, fill=0.98)
    vp_in(tl, p, t0 + 0.15)
    pan(tl, f"#{p}-cam", t_read - 0.6, R["rowc"], 780, VH, fill=0.92)
    tl.draw(f"#{p}-r1", t_read - 0.05); sfx(t_read, "marker.mp3", 0.4)
    tl.inn("#od-c1", t_read + 0.15, y=50)
    tl.add(f"tl.fromTo('#od-warn',{{opacity:0,x:-20}},{{opacity:1,x:0,duration:0.3}},{tl.L(t_low - 0.05)});")
    sfx(t_low, "pop2.mp3", 0.45)
    pan(tl, f"#{p}-cam", t_see - 0.1, R["use"], 780, VH, fill=0.6, max_scale=1.9)
    tl.to(f"#{p}-r1", t_see - 0.1, "opacity:0", 0.2)
    tl.draw(f"#{p}-r2", t_see + 0.55); sfx(t_see + 0.55, "marker.mp3", 0.45)
    tl.out("#od-c1", t_renta - 0.35, y=-20, dur=0.22)
    tl.inn("#od-c2", t_renta - 0.1, y=50); sfx(t_renta, "pop1.mp3", 0.35)
    tl.add(f"tl.fromTo('#od-ex',{{opacity:0}},{{opacity:1,duration:0.3}},{tl.L(t_rental - 0.05)});")
    # odometer today
    tl.out("#od-c2", t_today - 0.55, y=-20, dur=0.22)
    tl.to(f"#{p}-r2", t_today - 0.55, "opacity:0", 0.2)
    pan(tl, f"#{p}-cam", t_today - 0.55, R["odo"], 780, VH, fill=0.7, max_scale=2.0)
    tl.set("#od-c3", t0, "opacity:1")
    tl.inn("#od-c3 > .card", t_today - 0.25, y=40)
    tl.pop("#od-same", t_same - 0.05); sfx(t_same, "pop2.mp3", 0.45)
    tl.pop("#od-high", t_higher - 0.05); sfx(t_higher, "pop2.mp3", 0.45)
    tl.pop("#od-low", t_never - 0.05); sfx(t_never, "stamp.mp3", 0.5)
    tl.out(f"#{p}-head,#{p}-vp,#od-c3", START["chassis"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= S5 chassis
def s_chassis():
    tl, p, VH = TL("chassis"), "ch", 520
    t0 = START["chassis"]
    t_num, t_sheet, t_match, t_exact, t_one, t_stop = (w("number", L(6)), w("sheet", L(6)), w("match", L(6)),
                                                         w("Exactly."), w("One", L(6)), w("Stop."))
    body = header(p, 3, "", "The chassis number") + vp_block(p, 450, VH, [("r1", "chassis")]) + f"""
<div id="ch-cards" style="position:absolute;left:150px;top:1015px;width:780px">
  <div class="card" id="ch-a" style="position:relative;height:118px;display:flex;align-items:center;justify-content:space-between;padding:0 32px">
    <span class="muted" style="font-size:24px;letter-spacing:.1em">SHEET</span>
    <span style="font-size:44px;font-weight:800;letter-spacing:.02em">ZYX10-2104417</span><span class="code" id="ch-ta" style="min-width:52px;height:52px">✓</span></div>
  <div class="card" id="ch-b" style="position:relative;height:118px;display:flex;align-items:center;justify-content:space-between;padding:0 32px;margin-top:18px">
    <span class="muted" style="font-size:24px;letter-spacing:.1em">CAR</span>
    <span style="font-size:44px;font-weight:800;letter-spacing:.02em">ZYX10-210441<span style="position:relative;display:inline-block;width:30px">
      <span id="ch-d7" style="display:inline-block">7</span><span id="ch-d8" style="position:absolute;left:0;top:0;color:{ORANGE};opacity:0">8</span></span></span>
    <span style="position:relative;display:inline-block"><span class="code" id="ch-tb" style="min-width:52px;height:52px">✓</span>
      <span class="code o" id="ch-tbx" style="position:absolute;left:0;top:0;min-width:52px;height:52px;opacity:0">✕</span></span></div>
</div>
<div id="ch-stop" style="position:absolute;left:640px;top:1260px;width:280px;text-align:center">
  <span style="display:inline-block;background:{ORANGE};color:#fff;font-size:64px;font-weight:900;letter-spacing:.06em;
  padding:14px 30px;border-radius:24px;box-shadow:0 16px 36px rgba(255,95,21,.35);transform:rotate(-6deg)">STOP</span></div>
"""
    header_tl(tl, p, 3, t0)
    pan(tl, f"#{p}-cam", t0, R["top"], 780, VH, set_=True, fill=0.98)
    vp_in(tl, p, t0 + 0.15)
    pan(tl, f"#{p}-cam", t_num - 0.6, R["chassis"], 780, VH, fill=0.92)
    tl.draw(f"#{p}-r1", t_num); sfx(t_num, "marker.mp3", 0.4)
    tl.inn("#ch-a", t_sheet - 0.1, y=40); sfx(t_sheet, "pop1.mp3", 0.3)
    tl.inn("#ch-b", t_sheet + 0.35, y=40)
    tl.pop("#ch-ta", t_match - 0.05); tl.pop("#ch-tb", t_match + 0.05); sfx(t_match, "pop2.mp3", 0.5)
    tl.to("#ch-cards", t_exact, "scale:1.03", 0.25, "back.out(3)")
    tl.to("#ch-cards", t_exact + 0.3, "scale:1", 0.3)
    # one character off: the last digit flips 7 -> 8, the tick turns into a cross (stacked layers, no callbacks)
    tl.add(f"tl.fromTo('#ch-d7',{{rotationX:0,opacity:1}},{{rotationX:90,opacity:0,duration:0.13,ease:'power2.in'}},{tl.L(t_one + 0.15)});")
    tl.add(f"tl.fromTo('#ch-d8',{{rotationX:-90,opacity:0}},{{rotationX:0,opacity:1,duration:0.15,ease:'power2.out'}},{tl.L(t_one + 0.28)});")
    tl.add(f"tl.fromTo('#ch-tbx',{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.25,ease:'back.out(2.5)'}},{tl.L(t_one + 0.32)});")
    tl.add(f"tl.fromTo('#ch-b',{{x:0}},{{keyframes:[{{x:-12}},{{x:10}},{{x:-6}},{{x:0}}],duration:0.3}},{tl.L(t_one + 0.35)});")
    tl.add(f"tl.fromTo('#ch-stop',{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.2,ease:'power4.in'}},{tl.L(t_stop - 0.12)});")
    sfx(t_stop - 0.02, "stamp.mp3", 0.9)
    tl.out(f"#{p}-head,#{p}-vp,#ch-cards,#ch-stop", START["map"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= S6 car map
def s_map():
    tl, p, VH = TL("map"), "mp", 590
    t0 = START["map"]
    t_a, t_one, t_g, t_w, t_x, t_xx = (w("A", L(7)), w("one", w("A", L(7))), w("G"), w("W"), w("X", L(7)), w("Double"))
    chips = [("mp-ca", "A1", "Scratch · 1 = small, 3 = big", False), ("mp-cg", "G", "Chip in the windscreen", False),
             ("mp-cw", "W", "Repair mark / wavy panel", True), ("mp-cx", "X", "Part needs replacing", True),
             ("mp-cxx", "XX", "Already replaced", True)]
    rows = ""
    for i, (cid, code, txt, none) in enumerate(chips):
        top = 1062 + i * 64
        note = '<span class="muted" style="margin-left:auto;font-size:19px">not on this car</span>' if none else ""
        rows += (f'<div class="chip" id="{cid}" style="left:150px;top:{top}px;width:780px;height:58px;font-size:27px">'
                 f'<span class="code{" o" if not none else ""}" style="height:42px;min-width:62px;font-size:24px">{code}</span>{txt}{note}</div>')
    body = header(p, 4, "", "The car map") + vp_block(p, 450, VH, [("r1", "a1"), ("r2", "g")]) + rows
    header_tl(tl, p, 4, t0)
    pan(tl, f"#{p}-cam", t0, R["all"], 780, VH, set_=True, fill=0.98)
    vp_in(tl, p, t0 + 0.15)
    pan(tl, f"#{p}-cam", t0 + 0.9, R["map"], 780, VH, fill=0.98)
    pan(tl, f"#{p}-cam", t_a - 0.45, (130, 840, 600, 1110), 780, VH, fill=0.95)
    tl.draw(f"#{p}-r1", t_a); sfx(t_a, "marker.mp3", 0.45)
    tl.inn("#mp-ca", t_a + 0.05, y=30, dur=0.35); sfx(t_a + 0.1, "pop1.mp3", 0.3)
    tl.to("#mp-ca", t_one, "scale:1.03", 0.2, "back.out(3)"); tl.to("#mp-ca", t_one + 0.25, "scale:1", 0.25)
    tl.draw(f"#{p}-r2", t_g - 0.05); sfx(t_g, "marker.mp3", 0.45)
    tl.inn("#mp-cg", t_g, y=30, dur=0.35); sfx(t_g + 0.05, "pop1.mp3", 0.3)
    pan(tl, f"#{p}-cam", t_w - 0.4, R["map"], 780, VH, fill=0.98)
    for sel, t in (("#mp-cw", t_w), ("#mp-cx", t_x), ("#mp-cxx", t_xx)):
        tl.inn(sel, t - 0.05, y=30, dur=0.35); sfx(t, "pop2.mp3", 0.45)
    tl.out(f"#{p}-head,#{p}-vp,#mp-ca,#mp-cg,#mp-cw,#mp-cx,#mp-cxx", START["notes"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= S7 inspector's notes
def s_notes():
    tl, p, VH = TL("notes"), "nt", 560
    t0 = START["notes"]
    t_notes, t_dirty, t_scr, t_thats, t_a1 = w("notes."), w("Slightly"), w("small", L(8)), w("That's"), w("A1")
    body = header(p, 5, "", "The inspector's notes") + vp_block(p, 450, VH, [("r1", "notes"), ("r2", "a1")]) + f"""
<div class="chip" id="nt-c1" style="left:150px;top:1040px;width:780px;height:78px">
  <span style="font-family:'Noto Sans JP',sans-serif;font-size:32px">内装汚れ少</span><span style="color:{ORANGE}">→</span>Inside: slightly dirty</div>
<div class="chip" id="nt-c2" style="left:150px;top:1134px;width:780px;height:78px">
  <span style="font-family:'Noto Sans JP',sans-serif;font-size:32px">外装小キズ有</span><span style="color:{ORANGE}">→</span>Outside: small scratch</div>
<div id="nt-match" style="position:absolute;left:150px;top:1250px;width:780px;text-align:center"><span class="tag" style="font-size:34px">= the A1 on the map ✓</span></div>
"""
    header_tl(tl, p, 5, t0)
    pan(tl, f"#{p}-cam", t0, R["top"], 780, VH, set_=True, fill=0.98)
    vp_in(tl, p, t0 + 0.15)
    pan(tl, f"#{p}-cam", t_notes - 0.6, R["notes"], 780, VH, fill=0.95)
    tl.draw(f"#{p}-r1", t_notes); sfx(t_notes, "marker.mp3", 0.4)
    tl.inn("#nt-c1", t_dirty - 0.05, y=30); sfx(t_dirty, "pop1.mp3", 0.3)
    tl.inn("#nt-c2", t_scr - 0.05, y=30); sfx(t_scr, "pop1.mp3", 0.3)
    tl.to(f"#{p}-r1", t_thats - 0.2, "opacity:0", 0.2)
    pan(tl, f"#{p}-cam", t_thats - 0.25, (100, 820, 640, 1140), 780, VH, fill=0.95, dur=0.9)
    tl.draw(f"#{p}-r2", t_a1 - 0.1); sfx(t_a1 - 0.05, "marker.mp3", 0.45)
    tl.to("#nt-c1", t_a1 - 0.1, "opacity:0.35", 0.25)
    tl.to("#nt-c2", t_a1, f"boxShadow:'0 0 0 5px {ORANGE}, 0 12px 30px rgba(15,39,71,.12)'", 0.25)
    tl.pop("#nt-match", t_a1 + 0.1); sfx(t_a1 + 0.12, "pop2.mp3", 0.55)
    tl.out(f"#{p}-head,#{p}-vp,#nt-c1,#nt-c2,#nt-match", START["story"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= S8 same story + Monsoor + recap
def s_story():
    tl, p = TL("story"), "st"
    t_sheet, t_car, t_tell, t_pre, t_see, t_bid = (w("sheet", L(9)), w("car", L(9)), w("tell"), w("Pre-ordering"),
                                                     w("see", L(10)), w("bid."))
    items = ["The grade", "The odometer (and レンタ)", "The chassis number", "The car map", "The inspector's notes"]
    lis = "".join(f'<div class="chip" id="st-i{i}" style="position:relative;left:0;top:0;height:86px;margin-bottom:16px;font-size:34px">'
                  f'<span class="code" style="height:46px;min-width:46px;font-size:24px">{i + 1}</span>{t}'
                  f'<span id="st-t{i}" style="margin-left:auto;color:{ORANGE};font-size:34px;font-weight:900">✓</span></div>'
                  for i, t in enumerate(items))
    body = f"""
<div id="st-eq" style="position:absolute;left:150px;top:520px;width:780px;height:760px">
  <div id="st-sh" style="position:absolute;left:0;top:60px;width:350px;height:455px;border-radius:16px;overflow:hidden;box-shadow:0 22px 50px rgba(15,39,71,.18)">
    <div id="st-shs">{sheet(p)}</div></div>
  <div id="st-eqs" class="big" style="position:absolute;left:350px;top:210px;width:100px;text-align:center;font-size:110px;color:{ORANGE}">=</div>
  <div class="card" id="st-car" style="left:450px;top:100px;width:330px;height:380px;overflow:hidden">
    <img src="assets/car.jpg" style="position:absolute;left:-110px;top:0;width:510px;height:380px;object-fit:cover"/></div>
  <div class="title" id="st-tt" style="position:absolute;left:0;top:-110px;width:780px;text-align:center">Same story</div>
</div>
<div id="st-list" style="position:absolute;left:150px;top:300px;width:780px">
  <div class="title" style="font-size:54px;margin-bottom:26px">Before you buy, check:</div>{lis}</div>
<div class="card" id="st-mm" style="left:150px;top:1150px;width:780px;height:150px;display:flex;align-items:center;gap:22px;padding:0 30px;background:{NAVY};color:#fff">
  <img src="assets/icon-navy.png" style="width:84px;height:84px;filter:brightness(0) invert(1)"/>
  <div style="font-size:36px;font-weight:700;line-height:1.25">Pre-order with Monsoor:<br/><span style="color:{ORANGE}">see the sheet before we bid</span></div></div>
"""
    tl.set("#st-shs", 0, "scale:0.35,transformOrigin:'0 0'")
    tl.add(f"tl.fromTo('#st-sh',{{opacity:0,x:-80,rotation:-4}},{{opacity:1,x:0,rotation:-2,duration:0.5,ease:'power3.out'}},{tl.L(t_sheet - 0.15)});")
    sfx(t_sheet - 0.1, "paper.mp3", 0.5)
    tl.add(f"tl.fromTo('#st-car',{{opacity:0,x:80,rotation:4}},{{opacity:1,x:0,rotation:2,duration:0.5,ease:'power3.out'}},{tl.L(t_car - 0.1)});")
    tl.pop("#st-eqs", t_tell - 0.1); sfx(t_tell, "pop2.mp3", 0.5)
    tl.inn("#st-tt", t_tell, y=20)
    tl.out("#st-eq", t_pre - 0.3, y=-40, dur=0.28)
    tl.inn("#st-list .title", t_pre - 0.1, y=30)
    for i in range(5):
        tl.inn(f"#st-i{i}", t_pre + 0.05 + i * 0.12, y=30, dur=0.3)
    for i in range(5):
        tl.pop(f"#st-t{i}", t_see - 0.55 + i * 0.13, 0.25)
    sfx(t_see - 0.5, "pop1.mp3", 0.3)
    tl.inn("#st-mm", t_see - 0.05, y=40); sfx(t_see, "whoosh2.mp3", 0.25)
    tl.to("#st-mm", t_bid, "scale:1.03", 0.2, "back.out(3)"); tl.to("#st-mm", t_bid + 0.25, "scale:1", 0.25)
    tl.out("#st-list,#st-mm", START["end"] - 0.28, dur=0.25)
    return body, tl


# ================================================================= S9 save / send + end card
def s_end():
    tl = TL("end")
    t_save, t_send = w("Save"), w("send", L(11))
    t_card = LE(11) + 0.25
    body = f"""
<div id="en-btns" style="position:absolute;left:150px;top:760px;width:780px;display:flex;gap:26px">
  <div class="card" id="en-save" style="position:relative;flex:1;height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">
    <svg width="54" height="64" viewBox="0 0 54 64"><path d="M6 4h42v56L27 46 6 60z" fill="{NAVY}"/></svg>
    <div style="font-size:36px;font-weight:800">Save</div></div>
  <div class="card" id="en-send" style="position:relative;flex:1;height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;background:{ORANGE};color:#fff">
    <svg width="64" height="60" viewBox="0 0 64 60"><path d="M2 28 62 2 44 58 30 36z" fill="#fff"/></svg>
    <div style="font-size:36px;font-weight:800">Send to a mate</div></div></div>
<div id="en-card" style="position:absolute;left:150px;top:420px;width:780px;text-align:center">
  <img id="en-logo" src="assets/logo-navy.png" style="width:600px"/>
  <div style="font-size:30px;font-weight:800;letter-spacing:.16em;color:{ORANGE};margin-top:26px">CAR SMARTS</div>
  <div class="big" style="font-size:66px;margin-top:30px">0434 137 393</div>
  <div style="font-size:34px;font-weight:700;margin-top:10px">monsoormotors.com.au</div>
  <div class="muted" style="font-size:26px;margin-top:10px">530 Albany Hwy, Victoria Park WA · MD32748</div>
  <div class="muted" style="font-size:19px;margin-top:40px;line-height:1.4">Example sheet for teaching. Layouts and grade rules<br/>vary between auction houses.</div></div>
"""
    tl.pop("#en-save", t_save - 0.05); sfx(t_save, "pop2.mp3", 0.5)
    tl.pop("#en-send", t_send - 0.05); sfx(t_send, "pop1.mp3", 0.35)
    tl.add(f"tl.to('#en-send',{{y:-8,duration:0.5,yoyo:true,repeat:1,ease:'sine.inOut'}},{tl.L(t_send + 0.4)});")
    tl.out("#en-btns", t_card - 0.35, y=-40, dur=0.3)
    tl.add(f"tl.fromTo('#en-card',{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.6,ease:'power3.out'}},{tl.L(t_card)});")
    tl.add(f"tl.fromTo('#en-logo',{{scale:0.94}},{{scale:1,duration:2.8,ease:'sine.out'}},{tl.L(t_card)});")
    sfx(t_card, "whoosh3.mp3", 0.3)
    return body, tl


# ================================================================= background + captions
def s_bg():
    body = f"""
<div style="position:absolute;inset:0;background:{WARM}"></div>
<div id="bg-a" style="position:absolute;left:-380px;top:-300px;width:1300px;height:1300px;border-radius:50%;
  background:radial-gradient(closest-side,rgba(15,39,71,.10),rgba(15,39,71,0))"></div>
<div id="bg-b" style="position:absolute;left:300px;top:1050px;width:1200px;height:1200px;border-radius:50%;
  background:radial-gradient(closest-side,rgba(255,95,21,.09),rgba(255,95,21,0))"></div>
<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(15,39,71,.07) 1.6px,transparent 1.6px);background-size:36px 36px"></div>
"""
    tl = TL("hook")
    tl.add(f"tl.fromTo('#bg-a',{{x:0,y:0}},{{x:160,y:120,duration:{TOTAL},ease:'sine.inOut'}},0);")
    tl.add(f"tl.fromTo('#bg-b',{{x:0,y:0}},{{x:-200,y:-160,duration:{TOTAL},ease:'sine.inOut'}},0);")
    return body, tl


FIX = {"kilometers.": "kilometres.", "kilometers,": "kilometres,", "Monsur.": "Monsoor.", "Mansoor,": "Monsoor?",
       "Monsur,": "Monsoor?", "renta.": "“renta”.", "Wrong,": "Wrong."}


def s_captions():
    words = [(a, b, FIX.get(t, t)) for a, b, t in WORDS if a < LE(11) + 0.1]
    chunks, cur = [], []
    for i, (a, b, t) in enumerate(words):
        cur.append((a, b, t))
        nxt = words[i + 1][0] if i + 1 < len(words) else None
        if len(cur) >= 4 or t[-1] in ".,?!:" or (nxt is not None and nxt - b > 0.35) or nxt is None:
            chunks.append(cur); cur = []
    html, js = "", []
    for ci, ch in enumerate(chunks):
        a = ch[0][0]
        b = chunks[ci + 1][0][0] if ci + 1 < len(chunks) else ch[-1][1] + 0.3
        b = min(b, ch[-1][1] + 0.6)
        spans = " ".join(f'<span id="cw{ci}_{k}">{t}</span>' for k, (_, _, t) in enumerate(ch))
        html += (f'<div class="cap clip" id="cap{ci}" data-start="{a:.3f}" data-duration="{max(0.2, b - a):.3f}" data-track-index="0">'
                 f'<div class="pill" id="cp{ci}">{spans}</div></div>\n')
        js.append(f"tl.fromTo('#cp{ci}',{{opacity:0,y:14,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.14,ease:'power2.out'}},{a:.3f});")
        for k, (wa, wb, _) in enumerate(ch):
            js.append(f"tl.set('#cw{ci}_{k}',{{color:'{ORANGE}'}},{wa:.3f});")
            js.append(f"tl.set('#cw{ci}_{k}',{{color:'{NAVY}'}},{wb + 0.04:.3f});")
    css = f"""#root{{position:absolute;inset:0;font-family:Montserrat,sans-serif}}
.cap{{position:absolute;left:150px;top:1400px;width:780px;height:96px;display:flex;justify-content:center;align-items:center}}
.pill{{background:rgba(255,255,255,.94);color:{NAVY};font-size:42px;font-weight:800;letter-spacing:-.01em;padding:14px 28px;
      border-radius:24px;box-shadow:0 10px 28px rgba(15,39,71,.14);white-space:nowrap}}"""
    return f"""<template>
<style>{css}</style>
<div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
{html}</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["captions"] = tl;
</script>
</template>
"""


# ================================================================= write the project
def main():
    comp = os.path.join(V, "compositions")
    os.makedirs(comp, exist_ok=True)
    builders = dict(hook=s_hook, intro=s_intro, grade=s_grade, odo=s_odo, chassis=s_chassis, map=s_map,
                    notes=s_notes, story=s_story, end=s_end)
    hosts = []
    body, tl = s_bg()
    tl.s = 0
    open(os.path.join(comp, "bg.html"), "w").write(scene_file("bg", body, tl))
    hosts.append(f'<div id="bg" data-composition-id="bg" data-composition-src="compositions/bg.html" data-start="0" '
                 f'data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>')
    for name, s, e in SCENES:
        body, tl = builders[name]()
        open(os.path.join(comp, f"{name}.html"), "w").write(scene_file(name, body, tl))
        hosts.append(f'<div id="{name}" data-composition-id="{name}" data-composition-src="compositions/{name}.html" '
                     f'data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}" style="z-index:2"></div>')
    open(os.path.join(comp, "captions.html"), "w").write(s_captions())
    hosts.append(f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" '
                 f'data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions" '
                 f'data-width="{W}" data-height="{H}" style="z-index:3"></div>')
    audio = [f'<audio id="vo" class="clip" src="assets/vo.wav" data-start="0" data-duration="{TIMING['narration']}" data-track-index="10" data-volume="1"></audio>',
             f'<audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="1"></audio>']
    # sound effects: alternate lanes so overlapping hits never share one
    dur = {"marker.mp3": 0.55, "paper.mp3": 0.82, "pop1.mp3": 0.67, "pop2.mp3": 0.64, "stamp.mp3": 0.22,
           "whoosh1.mp3": 0.83, "whoosh2.mp3": 1.55, "whoosh3.mp3": 2.48}
    lane_end = {}
    for i, (t, f, vol) in enumerate(sorted(SFX)):
        lane = next((l for l in sorted(lane_end) if lane_end[l] <= t), 12 + len(lane_end))
        lane_end[lane] = t + dur[f] + 0.02
        audio.append(f'<audio id="sfx{i}" class="clip" src="assets/sfx/{f}" data-start="{t:.3f}" data-duration="{dur[f]}" data-track-index="{lane}" data-volume="{vol}"></audio>')
    index = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<title>Car Smarts E05 · 5 checks on an auction sheet</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:{WARM}; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
{chr(10).join(hosts)}
{chr(10).join(audio)}
</div>
<script>
window.__timelines["main"] = gsap.timeline({{ paused: true }});
</script>
</body>
</html>
"""
    open(os.path.join(V, "index.html"), "w").write(index)
    for f in ("hyperframes.json",):
        src = os.path.join("/private/tmp/claude-501/s/934667626739/scratchpad/hfinit", f)
        if os.path.exists(src) and not os.path.exists(os.path.join(V, f)):
            open(os.path.join(V, f), "w").write(open(src).read())
    print(f"scenes {len(SCENES)}, sfx {len(SFX)}, words {len(WORDS)}")


if __name__ == "__main__":
    main()
