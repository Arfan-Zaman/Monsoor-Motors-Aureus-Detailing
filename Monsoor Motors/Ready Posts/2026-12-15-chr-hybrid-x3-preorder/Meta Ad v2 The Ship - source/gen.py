"""C-HR x3 pre-order ad v2, "The ship": 1080x1920, 30 fps, 24 s. Writes index.html + compositions/*.html."""
W, H, DUR = 1080, 1920, 24
L = 96

CSS = """
#root{position:absolute;inset:0;color:#F7F5F2;font-family:'Montserrat',sans-serif}
.clip{position:absolute}
.m{display:block;overflow:hidden;padding:0.06em 0.04em 0.16em}
.i{display:block;white-space:nowrap}
.serif{font-family:'Playfair Display',serif;font-weight:400;line-height:1.04;letter-spacing:-0.012em}
.it{font-style:italic}
.caps{font-weight:600;text-transform:uppercase;letter-spacing:0.34em;font-size:28px;line-height:1.3}
.or{color:#FF5F15}.nv{color:#0F2747}
.ch,.wd{display:inline-block;white-space:pre}
.ln{height:2px;background:#F7F5F2;transform-origin:0 50%}
.ln.o{background:#FF5F15}
.c{text-align:center;left:0;width:1080px}
"""


def spans(text, cls):
    if cls == "ch":
        return "".join(f'<span class="ch">{c}</span>' for c in text)
    out = ""
    for w in text.split(" "):
        c = "wd it or" if w.startswith("~") else "wd"
        out += f'<span class="{c}">{w.lstrip("~")} </span>'
    return out


class Scene:
    def __init__(self, sid):
        self.id, self.html, self.js = sid, [], []

    def _box(self, key, t, d, x, y, center, inner, track=1):
        eid = f"{self.id}-{key}"
        pos = f"top:{y}px;" + ("" if center else f"left:{x}px;")
        self.html.append(f'<div id="{eid}" class="clip{" c" if center else ""}" data-layout-allow-overflow data-start="{t}" data-duration="{d}" '
                         f'data-track-index="{track}" style="{pos}">{inner}</div>')
        return eid

    def _out(self, eid, t, d, hold=False):
        if not hold:
            self.js.append(f'tl.fromTo("#{eid}-i",{{opacity:1,filter:"blur(0px)"}},{{opacity:0,filter:"blur(8px)",duration:0.18,ease:"power2.in",immediateRender:false}},{round(t + d - 0.22, 3)});')

    def rise(self, key, t, d, x, y, cls, text, size=None, center=False, hold=False):
        st = f' style="font-size:{size}px"' if size else ""
        eid = self._box(key, t, d, x, y, center, f'<span class="m"><span id="{self.id}-{key}-i" class="i {cls}"{st}>{text}</span></span>')
        self.js.append(f'tl.fromTo("#{eid}-i",{{yPercent:112}},{{yPercent:0,duration:0.7,ease:"expo.out"}},{t});')
        self._out(eid, t, d, hold)

    def words(self, key, t, d, x, y, cls, text, size, center=False, hold=False, stagger=0.075):
        eid = self._box(key, t, d, x, y, center, f'<span id="{self.id}-{key}-i" class="i {cls}" style="font-size:{size}px">{spans(text, "wd")}</span>')
        self.js.append(f'tl.fromTo("#{eid}-i .wd",{{opacity:0,filter:"blur(10px)"}},{{opacity:1,filter:"blur(0px)",duration:0.3,ease:"power3.out",stagger:{stagger}}},{t});')
        self._out(eid, t, d, hold)

    def letters(self, key, t, d, x, y, cls, text, size, center=False, hold=False):
        eid = self._box(key, t, d, x, y, center, f'<span id="{self.id}-{key}-i" class="i {cls}" style="font-size:{size}px">{spans(text, "ch")}</span>')
        self.js.append(f'tl.fromTo("#{eid}-i .ch",{{opacity:0,filter:"blur(12px)",yPercent:28}},{{opacity:1,filter:"blur(0px)",yPercent:0,duration:0.5,ease:"power4.out",stagger:0.034}},{t});')
        self._out(eid, t, d, hold)

    def line(self, key, t, d, x, y, w, orange=False, hold=False):
        eid = f"{self.id}-{key}"
        self.html.append(f'<div id="{eid}" class="clip" data-start="{t}" data-duration="{d}" data-track-index="2" style="left:{x}px;top:{y}px;width:{w}px">'
                         f'<div id="{eid}-i" class="ln{" o" if orange else ""}"></div></div>')
        self.js.append(f'tl.fromTo("#{eid}-i",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"expo.inOut"}},{t});')
        self._out(eid, t, d, hold)

    def raw(self, html, js=""):
        self.html.append(html)
        if js:
            self.js.append(js)

    def write(self, extra=""):
        open(f"compositions/{self.id}.html", "w").write(f"""<template>
  <style>{CSS}{extra}</style>
  <div id="root" data-composition-id="{self.id}" data-width="{W}" data-height="{H}">
    {chr(10).join('    ' + h for h in self.html)}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join('      ' + j for j in self.js)}
      window.__timelines["{self.id}"] = tl;
    }})();
  </script>
</template>
""")


# ---------- scrims over footage (0–17.6) ----------
s = Scene("scrim")
s.raw('<div id="scrim-top" class="clip" data-start="0" data-duration="17.6" data-track-index="1" data-layout-ignore style="left:0;top:0;width:1080px;height:700px;'
      'background:linear-gradient(180deg,rgba(9,22,42,.80) 0%,rgba(9,22,42,.40) 50%,rgba(9,22,42,0) 100%)"></div>')
s.raw('<div id="scrim-bot" class="clip" data-start="0" data-duration="17.6" data-track-index="2" data-layout-ignore style="left:0;top:960px;width:1080px;height:960px;'
      'background:linear-gradient(180deg,rgba(9,22,42,0) 0%,rgba(9,22,42,.66) 36%,rgba(9,22,42,.94) 100%)"></div>')
s.write()

# ---------- open (0–3.6): the stake ----------
s = Scene("open")
s.rise("k", 0.25, 1.95, L, 1196, "caps", "Somewhere off the coast")
s.words("a", 0.4, 1.8, L, 1244, "serif", "This ship lands", 124, stagger=0.11)
s.letters("b", 0.95, 1.25, L, 1380, "serif it or", "in January.", 124)
s.rise("k2", 2.3, 1.3, L, 470, "caps", "On board")
s.words("c", 2.36, 1.24, L, 516, "serif", "Three C&#8209;HR Hybrids.", 92, stagger=0.09)
s.line("l", 2.5, 1.1, L, 650, 888)
s.rise("p", 2.6, 1.0, L, 676, "caps", "From &nbsp;<span class='or'>$25,990</span>&nbsp; + stamp duty*")
s.write()

# ---------- cars (3.6–12.6), local 0–9.0 ----------
s = Scene("cars")
cars = [("n", 0.0, "Mode&#8209;Nero", "Mode‑Nero", "Black · 101,000 km", "Doesn't say much. Doesn't need to.", 50),
        ("g", 2.6, "The G", "The G", "Pearl white · 44,000 km", "44,000 km. Just getting started.", 54),
        ("b", 5.2, "Mode&#8209;Bruno", "Mode‑Bruno", "106,000 km", "Brown roof. On purpose.", 58)]
for key, t, _, name, spec, quip, qs in cars:
    s.rise(key + "sp", round(t + 0.1, 2), 2.5, L, 1176, "caps", spec)
    s.letters(key + "nm", round(t + 0.16, 2), 2.44, L, 1214, "serif", name, 132)
    s.words(key + "q", round(t + 0.85, 2), 1.75, L, 1382, "serif it or", quip, qs, stagger=0.07)
s.rise("fk", 7.9, 1.1, L, 1176, "caps", "All three")
s.words("fa", 7.95, 1.05, L, 1214, "serif", "1.8 Hybrid.", 132)
s.words("fb", 8.15, 0.85, L, 1382, "serif it or", "Half-leather. Radar cruise.", 58, stagger=0.06)
s.write()

# ---------- price tag (3.6–17.6), local 0–14 ; lock at local 9.8 (global 13.4) ----------
s = Scene("tag")
LOCK = 9.8
s.raw(f'<div id="tag-box" class="clip" data-start="0" data-duration="14" data-track-index="1" data-layout-allow-overflow style="left:{L}px;top:270px;width:470px;height:196px">'
      '<div id="tag-box-i" style="position:absolute;inset:0;border:1.5px solid rgba(247,245,242,.55);background:rgba(9,22,42,.55)"></div>'
      '<div id="tag-box-o" style="position:absolute;inset:0;border:3px solid #FF5F15;background:rgba(255,95,21,.14);opacity:0"></div></div>',
      'tl.fromTo("#tag-box-i",{opacity:0,scaleX:0.7},{opacity:1,scaleX:1,duration:0.5,ease:"expo.out",transformOrigin:"0 50%"},0);'
      f'tl.fromTo("#tag-box-o",{{opacity:0,scale:1.18}},{{opacity:1,scale:1,duration:0.32,ease:"back.out(2.2)"}},{LOCK});'
      'tl.to("#tag-box-i,#tag-box-o",{opacity:0,duration:0.2},13.76);')
s.rise("la", 0.15, round(LOCK - 0.15, 2), L + 28, 288, "caps", "Until it docks")
s.rise("lb", LOCK, round(14 - LOCK, 2), L + 28, 288, "caps or", "Price locked")
for key, t, d, price in [("p1", 0.2, 2.4, "$25,990"), ("p2", 2.6, 2.6, "$28,990"), ("p3", 5.2, 2.6, "$26,990"), ("p4", 7.8, 6.2, "$25,990")]:
    s.rise(key, t, d, L + 28, 330, "serif", f"{price}<span style='font-size:.36em;letter-spacing:.12em;font-family:Montserrat;font-weight:600;vertical-align:.9em'>&nbsp;+ DUTY*</span>", 78)
# draining line: time running out, freezes at the lock
s.raw(f'<div id="tag-dr" class="clip" data-start="0.2" data-duration="13.8" data-track-index="3" style="left:{L + 28}px;top:438px;width:414px">'
      '<div id="tag-dr-i" class="ln o" style="height:3px"></div></div>',
      f'tl.fromTo("#tag-dr-i",{{scaleX:1}},{{scaleX:0.12,duration:{LOCK - 0.2},ease:"none"}},0.2);tl.to("#tag-dr-i",{{opacity:0,duration:0.2}},13.76);')
s.write()

# ---------- lock + handover (12.6–17.6), local 0–5 ----------
s = Scene("lock")
s.words("a", 0.12, 1.84, L, 1230, "serif", "A deposit", 138)
s.letters("b", 0.78, 1.18, L, 1380, "serif it or", "locks it.", 138)
s.rise("hk", 2.2, 2.8, L, 1176, "caps", "January · Victoria Park")
s.words("ha", 2.3, 2.7, L, 1214, "serif", "Then it's yours.", 132, stagger=0.1)
s.line("hl", 2.6, 2.4, L, 1374, 300, orange=True)
s.rise("hb", 2.7, 2.3, L, 1398, "caps", "530 Albany Hwy")
s.write()

# ---------- consequence + end card (17.6–24), local 0–6.4 ----------
s = Scene("end")
s.raw('<div id="end-or" class="clip" data-start="0" data-duration="1.9" data-track-index="1" data-layout-ignore style="left:0;top:0;width:1080px;height:1920px">'
      '<div id="end-or-i" style="width:1080px;height:1920px;background:#FF5F15;transform-origin:50% 100%"></div></div>',
      'tl.fromTo("#end-or-i",{scaleY:0},{scaleY:1,duration:0.42,ease:"power3.inOut"},0);')
s.words("w1", 0.3, 1.5, 0, 700, "serif nv", "Wait for the ship", 112, center=True, stagger=0.09)
s.words("w2", 0.7, 1.1, 0, 836, "serif it nv", "and it costs more.", 112, center=True, stagger=0.09)
s.rise("w3", 0.95, 0.85, 0, 1010, "caps nv", "The price rises on arrival", center=True)
s.raw('<div id="end-nv" class="clip" data-start="1.8" data-duration="4.6" data-track-index="2" data-layout-ignore style="left:0;top:0;width:1080px;height:1920px">'
      '<div id="end-nv-i" style="width:1080px;height:1920px;background:radial-gradient(120% 80% at 50% 38%,#16335C 0%,#0F2747 45%,#091A31 100%);transform-origin:50% 100%"></div></div>',
      'tl.fromTo("#end-nv-i",{scaleY:0},{scaleY:1,duration:0.42,ease:"power3.inOut"},1.8);')
s.raw('<div id="end-ring" class="clip" data-start="2.0" data-duration="4.4" data-track-index="3" data-layout-ignore style="left:270px;top:295px;width:540px;height:540px">'
      '<div id="end-ring-i" style="width:540px;height:540px;border-radius:50%;border:1.5px solid rgba(255,95,21,.55)"></div></div>',
      'tl.fromTo("#end-ring-i",{opacity:0,scale:0.72},{opacity:1,scale:1,duration:1.2,ease:"expo.out"},2.0);')
s.raw('<div id="end-logo" class="clip" data-start="2.0" data-duration="4.4" data-track-index="4" style="left:340px;top:420px;width:400px;height:310px">'
      '<img id="end-logo-i" src="assets/logo.png" style="width:400px;display:block"></div>',
      'tl.fromTo("#end-logo-i",{opacity:0,scale:0.92},{opacity:1,scale:1,duration:0.8,ease:"expo.out"},2.05);')
s.words("q", 2.3, 4.1, 0, 800, "serif", "Which one's ~yours?", 100, center=True, hold=True, stagger=0.1)
s.line("l", 2.6, 3.8, 440, 954, 200, orange=True, hold=True)
s.rise("c", 2.7, 3.7, 0, 990, "caps", "Comment &nbsp;G · Bruno · Nero", center=True, hold=True)
s.letters("ph", 2.85, 3.55, 0, 1066, "serif", "0434 137 393", 124, center=True, hold=True)
s.rise("ad", 3.2, 3.2, 0, 1236, "caps", "530 Albany Hwy · Victoria Park", center=True, hold=True)
s.raw('<div id="end-fine" class="clip" data-start="3.3" data-duration="3.1" data-track-index="5" style="left:120px;top:1340px;width:840px;text-align:center">'
      '<div id="end-fine-i" style="font-size:28px;line-height:1.45;font-weight:500;color:rgba(247,245,242,.72)">'
      '*Prices + stamp duty. Finance subject to lender approval. Scenes digitally created; cars are our real stock. MD32748</div></div>',
      'tl.fromTo("#end-fine-i",{opacity:0},{opacity:1,duration:0.5},3.3);')
s.write()

# ---------- root ----------
cuts = [("s13", 0.0, 2.2, 0.5), ("s02", 2.2, 1.4, 0.8),
        ("s03", 3.6, 1.0, 0.5), ("s04", 4.6, 1.6, 0.3),
        ("s05", 6.2, 1.6, 0.2), ("s06", 7.8, 1.0, 0.6),
        ("s07", 8.8, 1.0, 0.6), ("s08", 9.8, 1.6, 0.3),
        ("s10", 11.4, 1.2, 0.5), ("s09", 12.6, 2.0, 0.0), ("s14", 14.6, 3.0, 0.3)]
vids = "".join(
    f'      <video id="v{i:02d}" class="clip" src="assets/clips/{f}.mp4" muted playsinline data-start="{st}" data-duration="{d}" data-media-start="{ms}" '
    f'data-track-index="0" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover;z-index:1"></video>\n'
    for i, (f, st, d, ms) in enumerate(cuts, 1))
hosts = "".join(
    f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" data-duration="{d}" '
    f'data-track-index="{tr}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{z}"></div>\n'
    for sid, st, d, tr, z in [("scrim", 0, 17.6, 1, 5), ("open", 0, 3.6, 2, 10), ("cars", 3.6, 9.0, 2, 10), ("lock", 12.6, 5.0, 2, 10),
                              ("tag", 3.6, 14.0, 3, 12), ("end", 17.6, 6.4, 2, 14)])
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{vids}{hosts}      <audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{DUR}" data-track-index="4" data-volume="0.9"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok")
