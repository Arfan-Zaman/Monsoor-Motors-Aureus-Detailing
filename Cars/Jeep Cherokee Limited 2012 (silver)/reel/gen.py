#!/opt/miniconda3/bin/python -I
"""Jeep Cherokee Limited 2012 carousel reel (HyperFrames). 1080x1920, ~19.1 s.
Seven slides from the typography carousel, re-laid for 9:16 (type inside the Reels safe zone),
swiping on the beat of "Exhilarate" (Kevin MacLeod, CC BY 4.0, 170 bpm), with Openverse/Freesound
effects (CC0 / CC BY, credits in assets/sfx/CREDITS.md). Writes index.html + compositions/sNN.html."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
BEAT = 0.3536                      # 170 bpm, from `hyperframes beats` (first beat at 0.735 s in the track)
MUSIC_IN = 0.735                   # enter the track on its first beat so beat k sits at k*BEAT
K = [0, 10, 17, 24, 32, 38, 45, 58]  # cut beats: slide lengths 10,7,7,8,6,7,13 beats (varied, not metronomic)
C = [round(k * BEAT, 3) for k in K]  # cut times
TOTAL = C[-1]
SW = 0.42                          # swipe length, centred on the cut
F1 = 0.033                         # one frame: a sound lands one frame after its picture
PRICE, PHONE = "8,980", "0434 137 393"

FONT = """@font-face{font-family:M;src:url("assets/fonts/Montserrat-Variable.ttf");font-weight:100 900}"""
CSS = FONT + """
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;background:transparent}
.wrap{position:absolute;inset:0;overflow:hidden;background:#F7F5F2}
.plate{position:absolute;inset:0;background-size:cover;background-position:center}
.a{position:absolute;white-space:nowrap}
.sp{position:absolute}
.gn{background:linear-gradient(178deg,#3A6AAE 0%,#1B3D6E 38%,#0F2747 62%,#081528 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.go{background:linear-gradient(178deg,#FFB27A 0%,#FF8A3D 26%,#FF5F15 58%,#D9480A 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.gw{background:linear-gradient(178deg,#FFFFFF 0%,#F7F5F2 45%,#C8CED8 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.sh{filter:drop-shadow(0 6px 14px rgba(8,21,40,.5))}
.mega{font-weight:900;letter-spacing:-.07em;line-height:.84;padding-right:.14em;margin-right:-.14em}
.kick{font-size:26px;font-weight:800;letter-spacing:.3em}
.line{font-size:28px;font-weight:800;letter-spacing:.14em}
.line i{font-style:normal;color:#FF5F15;margin:0 12px}
.gn i{color:#0F2747}
.fine{font-size:26px;font-weight:600;letter-spacing:.01em}
.m{display:block;overflow:hidden;padding:.06em .18em .1em 0;margin:-.06em -.18em -.1em 0}
"""


def sp(i, n, x, y, w, h, rot):
    return f'<img class="sp" id="{i}" src="assets/img/splash{n}.png" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'


DOLLAR = '<span style="font-size:.42em;vertical-align:.95em;letter-spacing:0">$</span>'

# ---- scenes: markup + local animation (seconds from the scene host's start) ----
# host start = cut - SW/2 (the swipe straddles the beat); slide 1 starts at 0.
S = {}

S[1] = dict(body=f"""
<div class="plate" id="s1-pl" style="background-image:url(assets/img/plate-a.jpg)"></div>
<div class="a kick gw sh" id="s1-k" style="left:72px;top:588px" data-layout-allow-overlap>2012 · JEEP · LIMITED 4X4</div>
<div class="a" style="left:72px;right:72px;top:654px;text-align:center" data-layout-allow-overlap><span class="mega gn" id="s1-big" style="display:inline-block;font-size:172px;padding-left:.07em">CHEROKEE</span></div>
<div class="plate" id="s1-car" style="background-image:url(assets/img/plate-a-car.png);pointer-events:none" data-layout-allow-overlap data-layout-allow-occlusion></div>
<img class="a" id="s1-logo" src="assets/img/Monsoor-Logo-Horizontal-Navy.png" style="left:72px;top:318px;height:66px">
{sp('s1-sp', 1, 360, 258, 790, 318, -4)}
<div class="a mega gn" id="s1-pr" style="right:72px;top:322px;font-size:142px;text-align:right;opacity:0">{DOLLAR}{PRICE}</div>
<div class="a kick gn" id="s1-sd" style="right:76px;top:462px;opacity:0">+ STAMP DUTY</div>
<div class="a fine gn" id="s1-fp" style="right:76px;top:512px;opacity:0"><b>MD32748</b> · Concept image of the actual car</div>
""", js="""
tl.fromTo("#s1-pl",{scale:1.0},{scale:1.045,duration:3.9,ease:"power1.inOut"},0);
tl.fromTo("#s1-car",{scale:1.0},{scale:1.045,duration:3.9,ease:"power1.inOut"},0);
// the clay bursts: a short decaying camera jolt
[[0.31,-9,6],[0.36,8,-7],[0.41,-6,4],[0.47,4,-3],[0.53,-2,2],[0.6,0,0]].forEach(([t,x,y],i,a)=>tl.to("#s1-w",{x:x,y:y,duration:(i? t-a[i-1][0]:0.05),ease:"none"},i? a[i-1][0]:0.26));
// CHEROKEE is on screen from frame 0 (the thumbnail); it punches with the burst
tl.fromTo("#s1-big",{scale:1.0},{scale:1.07,duration:0.05,ease:"none"},0.29);
tl.to("#s1-big",{scale:1.0,duration:0.4,ease:"power3.out"},0.34);
tl.fromTo("#s1-sp",{opacity:0,scale:0.25,rotation:-14},{opacity:1,scale:1,rotation:-4,duration:0.22,ease:"back.out(2.2)"},0.97);
tl.fromTo("#s1-pr",{opacity:0,scale:1.45,filter:"blur(10px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.26,ease:"power4.out",transformOrigin:"100% 60%"},1.06);
tl.fromTo("#s1-sd",{opacity:0,y:10},{opacity:1,y:0,duration:0.35,ease:"power3.out"},1.34);
tl.fromTo("#s1-fp",{opacity:0},{opacity:1,duration:0.4},1.3);
""")

S[2] = dict(body=f"""
<div class="plate" id="s2-pl" style="background-image:url(assets/img/plate-b.jpg)"></div>
<div class="a" style="left:72px;right:72px;top:318px;text-align:center"><span class="mega gn" id="s2-big" style="display:inline-block;font-size:204px;padding-left:.07em;opacity:0">LIMITED</span></div>
{sp('s2-sp', 2, 290, 470, 840, 290, 3)}
<div class="a mega gn" id="s2-km" style="right:72px;top:516px;font-size:100px;text-align:right;opacity:0"><span id="s2-n">141,900</span><span style="font-size:.5em;letter-spacing:-.02em"> KM</span></div>
<div class="a line gn" id="s2-ln" style="right:76px;top:626px;text-align:right;opacity:0">AUTOMATIC<i>·</i>PETROL<i>·</i>4X4</div>
<div class="a fine gn" style="right:76px;top:668px">Concept image of the actual car</div>
""", js=f"""
tl.fromTo("#s2-pl",{{scale:1.0}},{{scale:1.035,duration:2.8,ease:"power1.inOut"}},0);
tl.fromTo("#s2-big",{{opacity:0,scale:1.35,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.24,ease:"power4.out"}},{SW/2 + BEAT:.3f});
tl.fromTo("#s2-sp",{{opacity:0,scale:0.25,rotation:-10}},{{opacity:1,scale:1,rotation:3,duration:0.22,ease:"back.out(2.2)"}},{SW/2 + 2*BEAT:.3f});
tl.fromTo("#s2-km",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{SW/2 + 2*BEAT + 0.04:.3f});
(function(){{const o={{v:0}};const el=document.querySelector("#s2-n");tl.fromTo(o,{{v:0}},{{v:141900,duration:0.62,ease:"expo.out",onUpdate:()=>{{el.textContent=Math.round(o.v/100)*100>=141900?"141,900":(Math.round(o.v/100)*100).toLocaleString("en-AU");}}}},{SW/2 + 2*BEAT + 0.04:.3f});}})();
tl.fromTo("#s2-ln",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{SW/2 + 2*BEAT + 0.25:.3f});
""")

S[3] = dict(body=f"""
<div class="plate" id="s3-pl" style="background-image:url(assets/img/plate-c.jpg)"></div>
{sp('s3-sp', 4, 290, 890, 840, 380, -3)}
<div class="a mega gn" id="s3-big" style="right:72px;top:906px;font-size:270px;opacity:0">4X4</div>
<div class="a line gn" id="s3-ln" style="right:76px;top:1166px;text-align:right;opacity:0">FOUR-WHEEL DRIVE<i>·</i>AUTOMATIC</div>
<div class="a fine gn" style="left:72px;top:1206px">Concept image of the actual car</div>
""", js=f"""
tl.fromTo("#s3-pl",{{scale:1.0}},{{scale:1.04,duration:2.8,ease:"power1.inOut"}},0);
tl.fromTo("#s3-sp",{{opacity:0,scale:0.2,rotation:-16}},{{opacity:1,scale:1,rotation:-3,duration:0.24,ease:"back.out(2.4)"}},{SW/2 + BEAT:.3f});
tl.fromTo("#s3-big",{{opacity:0,scale:1.6,rotation:-5,filter:"blur(14px)"}},{{opacity:1,scale:1,rotation:0,filter:"blur(0px)",duration:0.26,ease:"power4.out",transformOrigin:"70% 60%"}},{SW/2 + 2*BEAT:.3f});
tl.fromTo("#s3-ln",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{SW/2 + 2*BEAT + 0.2:.3f});
""")

S[4] = dict(body=f"""
<div class="plate" id="s4-pl" style="background-image:url(assets/img/plate-d.jpg)"></div>
{sp('s4-sp', 3, -70, 824, 1260, 284, 3)}
<div class="a" id="s4-big" style="left:66px;top:892px;font-size:176px">""" + "".join(f'<span class="mega gn ch" style="display:inline-block;opacity:0">{c}</span>' for c in "CARPLAY") + f"""</div>
<div class="a line gw sh" id="s4-l1" style="left:72px;top:1090px;opacity:0">ANDROID AUTO<i>·</i>REVERSE CAMERA</div>
<div class="a line gw sh" id="s4-l2" style="left:72px;top:1132px;opacity:0">BLUETOOTH<i>·</i>ELECTRIC LEATHER SEATS</div>
<div class="a fine gw sh" style="left:72px;top:1186px">Real interior photo · view through the glass is a concept</div>
""", js=f"""
tl.fromTo("#s4-pl",{{scale:1.0}},{{scale:1.04,duration:3.4,ease:"power1.inOut"}},0);
tl.fromTo("#s4-sp",{{opacity:0,scale:0.25,rotation:-8}},{{opacity:1,scale:1,rotation:3,duration:0.22,ease:"back.out(2.2)"}},{SW/2 + BEAT:.3f});
tl.fromTo("#s4-big .ch",{{opacity:0,yPercent:45,filter:"blur(10px)"}},{{opacity:1,yPercent:0,filter:"blur(0px)",duration:0.3,ease:"power4.out",stagger:0.035}},{SW/2 + BEAT + 0.08:.3f});
tl.fromTo("#s4-l1",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{SW/2 + 3*BEAT:.3f});
tl.fromTo("#s4-l2",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{SW/2 + 3*BEAT + 0.18:.3f});
""")

S[5] = dict(body=f"""
<div class="plate" id="s5-pl" style="background-image:url(assets/img/plate-f.jpg)"></div>
{sp('s5-sp', 1, 170, 280, 960, 400, 6)}
<div class="a kick gn" id="s5-k" style="right:76px;top:354px;opacity:0">FULL</div>
<div class="a mega gn" id="s5-a" style="right:72px;top:394px;font-size:142px;opacity:0">SERVICE</div>
<div class="a mega gn" id="s5-b" style="right:72px;top:516px;font-size:142px;opacity:0">HISTORY</div>
<div class="a fine gn" style="right:76px;top:650px">Concept image of the actual car</div>
""", js=f"""
tl.fromTo("#s5-pl",{{scale:1.0}},{{scale:1.035,duration:2.8,ease:"power1.inOut"}},0);
tl.fromTo("#s5-sp",{{opacity:0,scale:0.25,rotation:-6}},{{opacity:1,scale:1,rotation:6,duration:0.22,ease:"back.out(2.2)"}},{SW/2 + BEAT:.3f});
tl.fromTo("#s5-k",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{SW/2 + BEAT + 0.08:.3f});
tl.fromTo("#s5-a",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.16,ease:"power4.in",transformOrigin:"80% 50%"}},{SW/2 + 2*BEAT - 0.16:.3f});
tl.fromTo("#s5-b",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.16,ease:"power4.in",transformOrigin:"80% 50%"}},{SW/2 + 3*BEAT - 0.16:.3f});
""")

S[6] = dict(body=f"""
<div class="plate" id="s6-pl" style="background-image:url(assets/img/plate-h.jpg)"></div>
{sp('s6-sp', 2, -30, 238, 1130, 272, -3)}
<div class="a" style="left:72px;right:72px;top:312px;text-align:center"><span class="mega gn" id="s6-big" style="display:inline-block;font-size:184px;padding-left:.07em;opacity:0">TOWBAR</span></div>
<div class="a line gn" id="s6-ln" style="left:72px;right:72px;top:490px;text-align:center;opacity:0">READY TO TOW<i>·</i>4X4<i>·</i>AUTOMATIC</div>
<div class="a fine gn" style="left:72px;top:604px;line-height:1.3">Concept image<br>of the actual car</div>
""", js=f"""
tl.fromTo("#s6-pl",{{scale:1.0}},{{scale:1.035,duration:2.8,ease:"power1.inOut"}},0);
tl.fromTo("#s6-sp",{{opacity:0,scale:0.25,rotation:-12}},{{opacity:1,scale:1,rotation:-3,duration:0.22,ease:"back.out(2.2)"}},{SW/2 + BEAT:.3f});
tl.fromTo("#s6-big",{{opacity:0,scale:1.4,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.24,ease:"power4.out"}},{SW/2 + 2*BEAT:.3f});
tl.fromTo("#s6-ln",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{SW/2 + 2*BEAT + 0.2:.3f});
""")

S[7] = dict(body=f"""
<img class="a" id="s7-logo" src="assets/img/Monsoor-Logo-Horizontal-Navy.png" style="left:72px;top:300px;height:78px">
<div class="a kick gn" id="s7-k" style="left:74px;top:432px">2012 · JEEP CHEROKEE · LIMITED 4X4</div>
{sp('s7-sp', 3, -70, 470, 1220, 380, -3)}
<div class="a mega gn" id="s7-pr" style="left:74px;top:516px;font-size:262px;opacity:0">{DOLLAR}{PRICE}</div>
<div class="a kick gn" id="s7-sd" style="left:78px;top:790px;opacity:0">+ STAMP DUTY</div>
<div class="a line gn" id="s7-f1" style="left:74px;top:862px;opacity:0">AUTOMATIC<i>·</i>PETROL<i>·</i>141,900 KM</div>
<div class="a line gn" id="s7-f2" style="left:74px;top:906px;opacity:0">FULL SERVICE HISTORY<i>·</i>TOWBAR</div>
<div class="a kick gn" id="s7-c" style="left:74px;top:990px;opacity:0">CALL OR TEXT</div>
<div class="a mega go" id="s7-ph" style="left:66px;top:1030px;font-size:106px;letter-spacing:-.04em;opacity:0">{PHONE}</div>
<div class="a fine gn" id="s7-fp" style="left:74px;top:1150px;line-height:1.5;opacity:0"><b style="font-weight:800">530 Albany Hwy, Victoria Park · MD32748</b><br>Concept images of the actual car</div>
""", js=f"""
tl.fromTo("#s7-sp",{{opacity:0,scale:0.2,rotation:-12}},{{opacity:1,scale:1,rotation:-3,duration:0.24,ease:"back.out(2.2)"}},{SW/2 + BEAT:.3f});
tl.fromTo("#s7-pr",{{opacity:0,scale:1.5,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.26,ease:"power4.out",transformOrigin:"40% 60%"}},{SW/2 + 2*BEAT:.3f});
[["#s7-sd",0.25],["#s7-f1",0.4],["#s7-f2",0.5],["#s7-c",0.65],["#s7-ph",0.75],["#s7-fp",0.7]].forEach(([s,d])=>tl.fromTo(s,{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{SW/2 + 2*BEAT:.3f}+d));
""")


def host_window(i):
    start = 0.0 if i == 1 else C[i - 1] - SW / 2
    end = TOTAL if i == 7 else C[i] + SW / 2
    return round(start, 3), round(end - start, 3)


def scene_html(i):
    s = S[i]
    start, dur = host_window(i)
    enter = "" if i == 1 else f'tl.fromTo("#s{i}-w",{{xPercent:100}},{{xPercent:0,duration:{SW},ease:"expo.inOut"}},0);'
    exit_ = "" if i == 7 else f'tl.to("#s{i}-w",{{xPercent:-100,duration:{SW},ease:"expo.inOut"}},{dur - SW:.3f});'
    return f"""<template>
<style>{CSS}</style>
<div id="root" data-composition-id="s{i}" data-width="1080" data-height="1920">
  <div class="wrap" id="s{i}-w" data-layout-allow-overflow data-layout-allow-overlap>
{s['body']}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {enter}
{s['js']}
      {exit_}
      window.__timelines["s{i}"] = tl;
    }})();
  </script>
</div>
</template>
"""


# ---- sound: (id, file, picture time, the file's hit offset, volume) ----
# peaks measured with `hyperframes audio --json`; each sound starts so its hit lands one frame after the picture
def at(t, peak):
    return round(max(0.0, t + F1 - peak), 3)


SFX_LEN = {"boom": 2.31, "debris": 4.27, "splat-a": 0.45, "splat-b": 0.91, "whoosh-deep": 3.16, "whoosh-swoosh": 4.61,
           "whoosh-air": 0.83, "stamp": 0.58, "clank": 0.21, "slam": 2.04, "punch": 0.76, "mud": 1.3}
PEAK = {"boom": 0.018, "debris": 0.346, "splat-a": 0.076, "splat-b": 0.635, "whoosh-deep": 0.649, "whoosh-swoosh": 0.897,
        "whoosh-air": 0.48, "stamp": 0.087, "clank": 0.007, "slam": 0.895, "punch": 0.107, "mud": 0.125}
TAIL = {"boom": 1.233, "debris": 2.2, "splat-a": 0.432, "splat-b": 0.885, "whoosh-deep": 1.851, "whoosh-swoosh": 2.2,
        "whoosh-air": 0.827, "stamp": 0.489, "clank": 0.177, "slam": 1.6, "punch": 0.314, "mud": 0.923}
h = [host_window(i)[0] for i in range(1, 8)]
o = SW / 2
CUES = [
    ("boom", 0.31, 0.75), ("debris", 0.40, 0.55),                       # clay bursts (camera jolt)
    ("splat-a", 0.97, 0.6), ("slam", 1.06, 1.6),                        # cover splash + price
    ("whoosh-air", C[1], 0.6), ("punch", h[1] + o + BEAT, 0.8),         # LIMITED
    ("splat-b", h[1] + o + 2 * BEAT, 1.3),
    ("whoosh-deep", C[2], 0.5), ("mud", h[2] + o + BEAT, 0.8),          # 4X4
    ("slam", h[2] + o + 2 * BEAT, 0.85),
    ("whoosh-air", C[3], 0.6), ("splat-a", h[3] + o + BEAT, 0.7),       # CARPLAY
    ("punch", h[3] + o + BEAT + 0.08 + 6 * 0.035 + 0.3, 0.6),
    ("whoosh-deep", C[4], 0.5), ("splat-b", h[4] + o + BEAT, 1.1),      # SERVICE HISTORY
    ("stamp", h[4] + o + 2 * BEAT, 2.0), ("stamp", h[4] + o + 3 * BEAT, 2.0),
    ("whoosh-air", C[5], 0.6), ("splat-a", h[5] + o + BEAT, 0.7),       # TOWBAR
    ("punch", h[5] + o + 2 * BEAT, 1.4), ("clank", h[5] + o + 2 * BEAT, 2.2),
    ("whoosh-swoosh", C[6], 0.55), ("splat-b", h[6] + o + BEAT, 0.7),   # end card
    ("boom", h[6] + o + 2 * BEAT, 1.3), ("debris", h[6] + o + 2 * BEAT + 0.08, 0.5),
]  # volumes balanced from a measured render: every hit 3-6 dB over the music bed


def index_html():
    hosts = []
    for i in range(1, 8):
        start, dur = host_window(i)
        hosts.append(f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{start}" '
                     f'data-duration="{dur}" data-track-index="{1 + (i % 2)}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:{10 + i}"></div>')
    aud = [f'      <audio id="music" class="clip" src="assets/Exhilarate.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="{MUSIC_IN}" '
           f'data-track-index="3" data-volume="0.36" data-fade-out="1.1"></audio>']
    lanes = []
    placed = sorted(((at(t, PEAK[name]), name, vol) for name, t, vol in CUES))
    for n, (st, name, vol) in enumerate(placed):
        d = round(min(SFX_LEN[name], TAIL[name] + 0.15, TOTAL - st), 3)
        ln = next((k for k, end in enumerate(lanes) if end <= st), None)
        if ln is None: lanes.append(0.0); ln = len(lanes) - 1
        lanes[ln] = st + d
        aud.append(f'      <audio id="fx{n:02d}-{name}" class="clip" src="assets/sfx/{name}.wav" data-start="{st}" data-duration="{d}" '
                   f'data-track-index="{4 + ln}" data-volume="{vol}" data-fade-out="0.12"></audio>')
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #F7F5F2; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(hosts)}
{chr(10).join(aud)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


if __name__ == "__main__":
    (HERE / "compositions").mkdir(exist_ok=True)
    for i in range(1, 8):
        (HERE / "compositions" / f"s{i}.html").write_text(scene_html(i))
    (HERE / "index.html").write_text(index_html())
    print("cuts", C, "total", TOTAL)
