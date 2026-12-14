"""Generates index.html + compositions/*.html for the C-HR x3 pre-order ad (1080x1920, 30 fps, 30 s)."""
W, H = 1080, 1920

CSS = """
#root{position:absolute;inset:0;color:#F7F5F2;font-family:'Montserrat',sans-serif}
.clip{position:absolute}
.m{display:block;overflow:hidden;padding:0.06em 0.04em 0.14em}
.i{display:block;will-change:transform}
.serif{font-family:'Playfair Display',serif;font-weight:400;line-height:1.02;letter-spacing:-0.01em}
.it{font-style:italic}
.caps{font-weight:600;text-transform:uppercase;letter-spacing:0.34em;font-size:28px;line-height:1.3}
.or{color:#FF5F15}
.ln{height:2px;background:#F7F5F2;transform-origin:0 50%}
.ln.o{background:#FF5F15}
.c{text-align:center;left:0;width:1080px}
"""


class Scene:
    def __init__(self, sid, dur):
        self.id, self.dur, self.html, self.js = sid, dur, [], []

    def text(self, key, t, d, x, y, cls, inner, size=None, center=False, delay_out=0.32, dy=110, ease="expo.out", dur_in=0.8):
        eid = f"{self.id}-{key}"
        pos = f"top:{y}px;" + ("" if center else f"left:{x}px;")
        st = f"font-size:{size}px;" if size else ""
        c = " c" if center else ""
        self.html.append(
            f'<div id="{eid}" class="clip{c}" data-layout-allow-overflow data-start="{t}" data-duration="{d}" data-track-index="1" style="{pos}">'
            f'<span class="m"><span id="{eid}-i" class="i {cls}" style="{st}">{inner}</span></span></div>')
        self.js.append(f'tl.fromTo("#{eid}-i",{{yPercent:{dy}}},{{yPercent:0,duration:{dur_in},ease:"{ease}"}},{t});')
        self.js.append(f'tl.fromTo("#{eid}-i",{{opacity:1}},{{opacity:0,duration:0.24,ease:"power2.in"}},{round(t + d - delay_out, 3)});')

    def line(self, key, t, d, x, y, w, orange=False):
        eid = f"{self.id}-{key}"
        o = " o" if orange else ""
        self.html.append(
            f'<div id="{eid}" class="clip" data-start="{t}" data-duration="{d}" data-track-index="2" style="left:{x}px;top:{y}px;width:{w}px">'
            f'<div id="{eid}-i" class="ln{o}"></div></div>')
        self.js.append(f'tl.fromTo("#{eid}-i",{{scaleX:0}},{{scaleX:1,duration:0.9,ease:"expo.inOut"}},{t});')
        self.js.append(f'tl.fromTo("#{eid}-i",{{opacity:1}},{{opacity:0,duration:0.24}},{round(t + d - 0.32, 3)});')

    def raw(self, html, js=""):
        self.html.append(html)
        if js:
            self.js.append(js)

    def write(self, extra_css=""):
        body = "\n    ".join(self.html)
        js = "\n      ".join(self.js)
        open(f"compositions/{self.id}.html", "w").write(f"""<template>
  <style>{CSS}{extra_css}</style>
  <div id="root" data-composition-id="{self.id}" data-width="{W}" data-height="{H}">
    {body}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {js}
      window.__timelines["{self.id}"] = tl;
    }})();
  </script>
</template>
""")


L = 96  # left margin

# ---------- chrome: scrims + logo watermark (0–27) ----------
ch = Scene("chrome", 27)
ch.raw('<div id="chrome-top" class="clip" data-start="0" data-duration="27" data-track-index="1" data-layout-ignore style="left:0;top:0;width:1080px;height:760px;'
       'background:linear-gradient(180deg,rgba(9,22,42,.78) 0%,rgba(9,22,42,.42) 45%,rgba(9,22,42,0) 100%)"></div>')
ch.raw('<div id="chrome-bot" class="clip" data-start="0" data-duration="27" data-track-index="2" data-layout-ignore style="left:0;top:980px;width:1080px;height:940px;'
       'background:linear-gradient(180deg,rgba(9,22,42,0) 0%,rgba(9,22,42,.62) 38%,rgba(9,22,42,.92) 100%)"></div>')
ch.raw('<div id="chrome-logo" class="clip" data-start="0.2" data-duration="26.8" data-track-index="3" style="left:96px;top:262px;width:150px;height:116px">'
       '<img id="chrome-logo-i" src="assets/logo.png" style="width:150px;display:block;opacity:.6"></div>',
       'tl.fromTo("#chrome-logo-i",{opacity:0},{opacity:.6,duration:0.8},0.2);tl.to("#chrome-logo-i",{opacity:0,duration:0.3},26.6);')
ch.raw('<div id="chrome-tag" class="clip" data-start="0.4" data-duration="26.6" data-track-index="4" data-layout-allow-overflow style="left:500px;top:296px;width:484px;text-align:right">'
       '<span class="m"><span id="chrome-tag-i" class="i caps" style="font-size:28px;letter-spacing:.2em">Pre-order · Jan 2027</span></span></div>',
       'tl.fromTo("#chrome-tag-i",{yPercent:110},{yPercent:0,duration:0.8,ease:"expo.out"},0.4);tl.to("#chrome-tag-i",{opacity:0,duration:0.3},26.6);')
ch.line("rule", 0.3, 26.7, 96, 400, 888)
ch.write(".ln{background:rgba(247,245,242,.35);height:1px}")

# ---------- open (0–4.8) ----------
s = Scene("open", 4.8)
s.text("k", 0.35, 2.05, L, 1190, "caps", "Victoria Park · Western Australia")
s.line("l", 0.45, 1.95, L, 1250, 300, orange=True)
s.text("a", 0.5, 1.9, L, 1272, "serif", "Three are", 116)
s.text("b", 0.66, 1.74, L, 1392, "serif it", "on their way.", 116)
# line-up reveal
s.text("t", 2.5, 2.3, 0, 452, "caps", "Toyota", center=True)
s.text("c", 2.55, 2.25, 0, 486, "serif", "C&#8209;HR", 300, center=True, dur_in=1.0)
s.text("h", 2.85, 1.95, 0, 800, "serif it or", "Hybrid", 92, center=True)
s.text("p", 3.0, 1.8, 0, 940, "caps", "Pre-order from", center=True)
s.text("n", 3.1, 1.7, 0, 972, "serif", "$25,990", 122, center=True)
s.line("pl", 3.2, 1.6, 440, 1122, 200, orange=True)
s.text("d", 3.3, 1.5, 0, 1134, "caps", "+ stamp duty*", center=True)
s.write()

# ---------- cars (4.8–14.4), local 0–9.6 ----------
s = Scene("cars", 9.6)
cars = [("n", "01", "Mode&#8209;Nero", "Black", "101,000 km", "$25,990"),
        ("g", "02", "The G", "Pearl white", "44,000 km", "$28,990"),
        ("b", "03", "Mode&#8209;Bruno", "Brown roof", "106,000 km", "$26,990")]
for k, (key, no, name, col, km, price) in enumerate(cars):
    t = round(k * 2.4, 2)
    s.text(key + "no", t + 0.1, 2.3, L, 1150, "serif it or", f"N&#176; {no}", 52)
    s.text(key + "nm", t + 0.18, 2.22, L, 1212, "serif", name, 128)
    s.line(key + "ln", t + 0.3, 2.1, L, 1388, 888)
    s.text(key + "sp", t + 0.42, 1.98, L, 1414, "caps", f"{col} &nbsp;·&nbsp; {km}")
    s.text(key + "pr", t + 0.5, 1.9, 610, 1136, "serif", f"{price}<span style='font-size:.5em;vertical-align:.6em'>*</span>", 72)
# shared features
s.text("f1k", 7.3, 1.1, L, 1196, "caps", "Every one of them")
s.text("f1a", 7.36, 1.04, L, 1240, "serif", "1.8 Hybrid.", 132)
s.text("f1b", 7.5, 0.9, L, 1384, "serif it or", "Push start.", 92)
s.text("f2a", 8.5, 1.1, L, 1240, "serif", "Half&#8209;leather.", 132)
s.text("f2b", 8.64, 0.96, L, 1384, "serif it or", "Radar cruise.", 92)
s.write(".clip[id$='pr']{text-align:right;width:374px}")

# ---------- buy (14.4–18), local 0–3.6 ----------
s = Scene("buy", 3.6)
s.text("k", 0.15, 3.45, L, 470, "caps", "Yours in three steps")
s.line("l", 0.25, 3.35, L, 526, 888)
steps = [("I", "Choose your C&#8209;HR"), ("II", "A deposit locks your price"), ("III", "Finance available*")]
for k, (r, txt) in enumerate(steps):
    t = round(0.4 + k * 0.8, 2)
    y = 560 + k * 112
    s.text(f"r{k}", t, round(3.6 - t, 2), L, y, "serif it or", r, 60)
    s.text(f"t{k}", round(t + 0.06, 2), round(3.6 - t - 0.06, 2), L + 130, y, "serif", txt, 60)
s.write()

# ---------- import (18–25.2), local 0–7.2 ----------
s = Scene("import", 7.2)
s.text("jk", 0.15, 2.25, 0, 470, "caps", "Sourced in", center=True)
s.text("ja", 0.22, 2.18, 0, 512, "serif it", "Japan", 230, center=True, dur_in=1.0)
s.text("sk", 2.55, 2.25, 0, 1180, "caps", "Japan &nbsp;—&nbsp; Perth", center=True)
s.text("sa", 2.62, 2.18, 0, 1222, "serif", "Arriving", 120, center=True)
s.text("sb", 2.76, 2.04, 0, 1340, "serif it or", "January", 150, center=True)
s.text("hk", 4.95, 2.25, L, 1196, "caps", "Handed over at")
s.text("ha", 5.02, 2.18, L, 1240, "serif", "530 Albany Hwy", 108)
s.line("hl", 5.15, 2.05, L, 1384, 300, orange=True)
s.text("hb", 5.22, 1.98, L, 1408, "caps", "Victoria Park")
s.write()

# ---------- cta (25.2–30), local 0–4.8 ----------
s = Scene("cta", 4.8)
s.text("a", 0.12, 1.68, 0, 470, "serif", "The price rises", 112, center=True)
s.text("b", 0.26, 1.54, 0, 600, "serif it or", "on arrival.", 112, center=True)
s.raw('<div id="cta-bg" class="clip" data-start="1.8" data-duration="3" data-track-index="3" data-layout-ignore style="left:0;top:0;width:1080px;height:1920px">'
      '<div id="cta-bg-i" style="width:1080px;height:1920px;background:radial-gradient(120% 80% at 50% 38%,#16335C 0%,#0F2747 45%,#091A31 100%)"></div></div>',
      'tl.fromTo("#cta-bg-i",{opacity:0},{opacity:1,duration:0.35,ease:"power2.out"},1.8);')
s.raw('<div id="cta-logo" class="clip" data-start="1.9" data-duration="2.9" data-track-index="4" style="left:340px;top:420px;width:400px;height:310px">'
      '<img id="cta-logo-i" src="assets/logo.png" style="width:400px;display:block"></div>',
      'tl.fromTo("#cta-logo-i",{opacity:0,scale:0.94},{opacity:1,scale:1,duration:0.9,ease:"expo.out"},1.9);')
s.text("q", 2.1, 2.7, 0, 800, "serif", "Which one is <span class='it or'>yours?</span>", 96, center=True, delay_out=-1)
s.line("l", 2.25, 2.55, 440, 950, 200, orange=True)
s.text("c", 2.35, 2.45, 0, 986, "caps", "Comment &nbsp;G · Bruno · Nero", center=True, delay_out=-1)
s.text("ph", 2.5, 2.3, 0, 1066, "serif", "0434 137 393", 124, center=True, delay_out=-1)
s.text("ad", 2.65, 2.15, 0, 1236, "caps", "530 Albany Hwy · Victoria Park", center=True, delay_out=-1)
s.raw('<div id="cta-fine" class="clip" data-start="2.8" data-duration="2" data-track-index="5" style="left:120px;top:1340px;width:840px;text-align:center">'
      '<div id="cta-fine-i" style="font-size:28px;line-height:1.45;font-weight:500;color:rgba(247,245,242,.72)">'
      '*Prices + stamp duty. Finance subject to lender approval. Scenes digitally created; cars are our real stock. MD32748</div></div>',
      'tl.fromTo("#cta-fine-i",{opacity:0},{opacity:1,duration:0.6},2.8);')
s.write(".ln{margin:0}")

# ---------- root ----------
cuts = [  # (file, start, dur, media_start)
    ("s01", 0.0, 2.4, 0.9), ("s02", 2.4, 2.4, 0.0), ("s03", 4.8, 1.2, 0.3), ("s04", 6.0, 1.2, 0.4),
    ("s05", 7.2, 1.2, 0.4), ("s06", 8.4, 1.2, 0.4), ("s07", 9.6, 1.2, 0.4), ("s08", 10.8, 1.2, 0.4),
    ("s09", 12.0, 1.2, 0.2), ("s10", 13.2, 1.2, 0.4), ("s11", 14.4, 3.6, 0.3), ("s12", 18.0, 2.4, 0.4),
    ("s13", 20.4, 2.4, 0.4), ("s14", 22.8, 2.4, 0.2), ("s02", 25.2, 1.8, 1.2),
]
vids = ""
for i, (f, st, d, ms) in enumerate(cuts, 1):
    vids += (f'      <video id="v{i:02d}" class="clip" src="assets/clips/{f}.mp4" muted playsinline data-start="{st}" data-duration="{d}" '
             f'data-media-start="{ms}" data-track-index="0" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover;z-index:1"></video>\n')
hosts = ""
for z, (sid, st, d, tr) in enumerate([("chrome", 0, 27, 1), ("open", 0, 4.8, 2), ("cars", 4.8, 9.6, 2), ("buy", 14.4, 3.6, 2), ("import", 18, 7.2, 2), ("cta", 25.2, 4.8, 2)]):
    hosts += (f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" data-duration="{d}" '
              f'data-track-index="{tr}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10 + z}"></div>\n')
open("index.html", "w").write(f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #091A31; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="30" data-width="{W}" data-height="{H}">
{vids}{hosts}      <audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="30" data-track-index="3" data-volume="0.9"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok")
