"""Animated carousel reel (clean design). 1080x1920, 30 fps. 10 slides that swipe in like a carousel.
Writes index.html + compositions/s01..s10.html."""
W, H = 1080, 1920
STEP = 2.4                     # one bar at 100 BPM
OVER = 0.55                    # swipe overlap
N = 10
TOTAL = round(STEP * 9 + 3.6, 2)

CSS = """
#root{position:absolute;inset:0;font-family:'Montserrat',sans-serif;color:#F7F5F2}
.clip{position:absolute}
.wrap{position:absolute;inset:0;background:radial-gradient(110% 70% at 50% 30%,#16335C 0%,#0F2747 48%,#0A1B33 100%);overflow:hidden}
.glow{position:absolute;left:180px;top:620px;width:720px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(255,95,21,.22),rgba(255,95,21,0) 70%)}
.logo{position:absolute;left:96px;top:270px;height:78px}
.pill{position:absolute;right:96px;top:284px;background:linear-gradient(135deg,#FF8A3D,#FF5F15 50%,#E24E0C);color:#0A1B33;font-size:18px;font-weight:800;letter-spacing:.3em;padding:13px 18px 13px 24px;border-radius:40px;box-shadow:0 12px 30px rgba(255,95,21,.35)}
.k{position:absolute;left:96px;top:410px;font-size:20px;font-weight:600;letter-spacing:.58em;white-space:nowrap}
.m{display:block;overflow:hidden;padding:0 0 .08em}
.h{position:absolute;left:90px;top:440px;font-weight:800;letter-spacing:-.05em;line-height:1.02;white-space:nowrap}
.h .ch{display:inline-block}
.h i{font-style:normal;font-weight:200;letter-spacing:-.02em;margin-left:16px;display:inline-block}
.rib{position:absolute;left:96px;top:628px;display:flex;align-items:center;gap:18px;font-size:30px;font-weight:300;white-space:nowrap}
.rib b{font-weight:800;color:#FF5F15}
.rl{width:72px;height:4px;background:#FF5F15;transform-origin:0 50%}
.card{position:absolute;left:96px;top:700px;width:888px;height:600px;border-radius:22px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.card .im{position:absolute;inset:0;background-size:cover;background-position:center}
.tiles{position:absolute;left:96px;top:700px;width:888px;height:600px;display:grid;gap:16px}
.tile{position:relative;border-radius:18px;overflow:hidden;background-size:cover;background-position:center;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.tile span{position:absolute;left:12px;top:12px;font-size:14px;font-weight:800;letter-spacing:.24em;background:rgba(10,27,51,.85);padding:7px 11px 7px 13px;border-radius:7px;white-space:nowrap}
.blk{position:absolute;left:96px;top:1336px;width:888px;height:186px;border-radius:22px;background:linear-gradient(135deg,#FF8A3D 0,#FF5F15 40%,#E24E0C 100%);box-shadow:0 20px 48px rgba(255,95,21,.34);display:flex;align-items:center;justify-content:space-between;padding:0 36px 0 40px;color:#0A1B33}
.blk .f{font-size:14px;font-weight:800;letter-spacing:.44em}
.blk .v{font-size:104px;font-weight:800;letter-spacing:-.045em;line-height:1;margin-top:2px;white-space:nowrap}
.blk .v.t{font-size:70px;letter-spacing:-.03em;margin:8px 0 4px}
.blk .v sup{font-size:.42em;vertical-align:.98em;margin-right:4px}
.blk .s{font-size:15px;font-weight:700;letter-spacing:.1em;margin-top:4px}
.blk .r{text-align:right;border-left:2px solid rgba(10,27,51,.28);padding-left:30px}
.blk .r small{display:block;font-size:13px;font-weight:800;letter-spacing:.36em}
.blk .r b{display:block;font-size:34px;font-weight:800;margin-top:4px;white-space:nowrap}
.dots{position:absolute;left:0;right:0;top:1562px;display:flex;justify-content:center;gap:9px}
.dots i{width:9px;height:9px;border-radius:50%;background:rgba(247,245,242,.3)}
.dots i.on{background:#FF5F15;width:30px;border-radius:5px}
.steps{position:absolute;left:96px;top:700px;width:888px}
.steps div{display:flex;align-items:baseline;gap:22px;padding:13px 0;border-top:1px solid rgba(247,245,242,.22);font-size:32px;font-weight:300}
.steps div b{font-size:36px;font-weight:800;color:#FF5F15;width:46px}
"""

SLIDES = [
    dict(k="TOYOTA · THREE ON THE WAY", b="C-HR", l="Hybrid", hs=170, rib="Arriving <b>January</b>", img="cover",
         blk=("PRE-BOOK FROM", 25990, "+ STAMP DUTY*", "CALL OR TEXT", "0434 137 393")),
    dict(k="N° 01 OF 03 · BLACK", b="Mode", l="Nero", hs=160, rib="<b>101,000 km</b>", img="nero",
         blk=("PRE-BOOK PRICE", 25990, "+ STAMP DUTY*", "COMMENT", "“NERO”")),
    dict(k="N° 02 OF 03 · PEARL WHITE", b="The G", l="Pearl", hs=150, rib="<b>44,000 km</b> · lowest of the three", img="g",
         blk=("PRE-BOOK PRICE", 28990, "+ STAMP DUTY*", "COMMENT", "“G”")),
    dict(k="N° 03 OF 03 · BROWN ROOF", b="Mode", l="Bruno", hs=140, rib="<b>106,000 km</b>", img="bruno",
         blk=("PRE-BOOK PRICE", 26990, "+ STAMP DUTY*", "COMMENT", "“BRUNO”")),
    dict(k="FROM JAPAN · ALL THREE", b="Auction", l="photos", hs=118, rib="As photographed <b>at the auction</b>",
         tiles=("1fr 1fr", "1fr 1fr", [("a_nero", "MODE-NERO · 101,000 KM"), ("a_g", "THE G · 44,000 KM"), ("a_bruno", "MODE-BRUNO · 106,000 KM"), (None, "")]),
         blk=("PRE-BOOK FROM", 25990, "+ STAMP DUTY*", "CALL OR TEXT", "0434 137 393")),
    dict(k="INSIDE · ALL THREE", b="1.8", l="Hybrid", hs=170, rib="Push start · <b>half-leather</b> · radar cruise",
         tiles=("1fr 1fr", "1fr", [("seat", "HALF-LEATHER"), ("start", "PUSH START")]),
         blk=("PRE-BOOK FROM", 25990, "+ STAMP DUTY*", "CALL OR TEXT", "0434 137 393")),
    dict(k="HOW PRE-BOOKING WORKS", b="Three", l="steps", hs=170, rib="Lock it in <b>before they land</b>", img="lineup", steps=True,
         blk=("PRE-BOOK FROM", 25990, "+ STAMP DUTY*", "CALL OR TEXT", "0434 137 393")),
    dict(k="SOURCED IN JAPAN", b="Japan", l="→ Perth", hs=124, rib="Arriving <b>January</b>",
         tiles=("1fr 1fr", "1fr", [("japan", "AUCTION YARD, JAPAN"), ("ship", "ON THE WATER")]),
         blk=("PRICE RISES", "On arrival", "PRE-BOOK NOW TO LOCK YOURS", "PRE-BOOK FROM", "$25,990*")),
    dict(k="JANUARY · VICTORIA PARK", b="Then", l="it's yours", hs=128, rib="Handed over at <b>530 Albany Hwy</b>", img="hand",
         blk=("PRE-BOOK FROM", 25990, "+ STAMP DUTY*", "CALL OR TEXT", "0434 137 393")),
    dict(k="THREE ON THE WAY", b="Which", l="one's yours?", hs=96, rib="Comment <b>G · Bruno · Nero</b>", end=True,
         blk=("PRE-BOOK FROM", 25990, "+ STAMP DUTY*", "CALL OR TEXT", "0434 137 393")),
]


def scene(i, s):
    sid = f"s{i:02d}"
    dur = round((3.6 if i == N else STEP) + OVER, 2)
    js, html = [], []
    A = lambda x: js.append(x)
    P = f"#{sid}-"
    # carousel swipe in, then slide away left when the next one lands
    if i > 1:
        A(f'tl.fromTo("{P}wrap",{{xPercent:100}},{{xPercent:0,duration:0.62,ease:"expo.inOut"}},0);')
    if i < N:
        A(f'tl.to("{P}wrap",{{xPercent:-32,opacity:0.35,duration:0.62,ease:"expo.inOut"}},{round(dur - OVER, 2)});')
    html.append(f'<div class="glow" id="{sid}-glow"></div>')
    html.append(f'<img class="logo" src="assets/logo.png" id="{sid}-logo"><div class="pill" id="{sid}-pill">● PRE-BOOKING OPEN</div>')
    html.append(f'<div class="k"><span class="m"><span class="i" id="{sid}-k" style="display:block">{s["k"]}</span></span></div>')
    A(f'tl.fromTo("{P}k",{{yPercent:110}},{{yPercent:0,duration:0.6,ease:"expo.out"}},0.32);')
    chars = "".join(f'<span class="ch">{c if c != " " else "&nbsp;"}</span>' for c in s["b"])
    html.append(f'<div class="h" id="{sid}-h" style="font-size:{s["hs"]}px">{chars}<i id="{sid}-l">{s["l"]}</i></div>')
    A(f'tl.fromTo("{P}h .ch",{{opacity:0,yPercent:40,filter:"blur(14px)"}},{{opacity:1,yPercent:0,filter:"blur(0px)",duration:0.5,ease:"power4.out",stagger:0.045}},0.38);')
    A(f'tl.fromTo("{P}l",{{opacity:0,xPercent:-6,filter:"blur(10px)"}},{{opacity:1,xPercent:0,filter:"blur(0px)",duration:0.6,ease:"power3.out"}},0.62);')
    html.append(f'<div class="rib"><div class="rl" id="{sid}-rl"></div><span class="m"><span id="{sid}-rt" style="display:block">{s["rib"]}</span></span></div>')
    A(f'tl.fromTo("{P}rl",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"expo.inOut"}},0.7);')
    A(f'tl.fromTo("{P}rt",{{yPercent:110}},{{yPercent:0,duration:0.6,ease:"expo.out"}},0.82);')
    # middle: photo card, tiles, steps, or end logo
    if s.get("img"):
        html.append(f'<div class="card" id="{sid}-card"><div class="im" id="{sid}-im" style="background-image:url(assets/img/{s["img"]}.jpg)"></div></div>')
        A(f'tl.fromTo("{P}card",{{clipPath:"inset(0% 100% 0% 0% round 22px)"}},{{clipPath:"inset(0% 0% 0% 0% round 22px)",duration:0.8,ease:"expo.inOut"}},0.45);')
        A(f'tl.fromTo("{P}im",{{scale:1.16}},{{scale:1.0,duration:{dur},ease:"power1.out"}},0.45);')
    if s.get("steps"):
        js[-2:] = []
        html[-1] = f'<div class="card" id="{sid}-card" style="top:1000px;height:300px"><div class="im" id="{sid}-im" style="background-image:url(assets/img/{s["img"]}.jpg)"></div></div>'
        A(f'tl.fromTo("{P}card",{{clipPath:"inset(0% 100% 0% 0% round 22px)"}},{{clipPath:"inset(0% 0% 0% 0% round 22px)",duration:0.8,ease:"expo.inOut"}},0.45);')
        A(f'tl.fromTo("{P}im",{{scale:1.16}},{{scale:1.0,duration:{dur},ease:"power1.out"}},0.45);')
        rows = "".join(f'<div id="{sid}-st{j}"><b>{n}</b>{t}</div>' for j, (n, t) in enumerate([(1, "Choose your C-HR"), (2, "A deposit locks your price"), (3, "Collect it in January")]))
        html.append(f'<div class="steps">{rows}</div>')
        for j in range(3):
            A(f'tl.fromTo("{P}st{j}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.5,ease:"power3.out"}},{round(0.7 + j * 0.22, 2)});')
    if s.get("tiles"):
        cols, rows_, items = s["tiles"]
        cells = ""
        for j, (im, lab) in enumerate(items):
            if im:
                cells += f'<div class="tile" id="{sid}-t{j}" style="background-image:url(assets/img/{im}.jpg)"><span>{lab}</span></div>'
            else:
                cells += (f'<div class="tile" id="{sid}-t{j}" style="background:linear-gradient(135deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);display:flex;flex-direction:column;justify-content:center;padding:0 30px">'
                          '<p style="font-size:100px;font-weight:800;letter-spacing:-.05em;line-height:.95;color:#FF5F15">3</p>'
                          '<p style="font-size:27px;font-weight:300;line-height:1.25;margin-top:6px">cars, photographed at the <b style="font-weight:800">Japan auction</b></p></div>')
        html.append(f'<div class="tiles" style="grid-template-columns:{cols};grid-template-rows:{rows_}">{cells}</div>')
        for j in range(len(items)):
            A(f'tl.fromTo("{P}t{j}",{{opacity:0,y:60,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.6,ease:"expo.out"}},{round(0.5 + j * 0.12, 2)});')
    if s.get("end"):
        html.append(f'<img id="{sid}-big" src="assets/logo.png" style="position:absolute;left:330px;top:760px;width:420px">')
        A(f'tl.fromTo("{P}big",{{opacity:0,scale:0.86}},{{opacity:1,scale:1,duration:0.9,ease:"expo.out"}},0.6);')
        html.append(f'<div id="{sid}-jan" style="position:absolute;left:0;right:0;top:1150px;text-align:center;font-size:30px;font-weight:300">Arriving <b style="font-weight:800;color:#FF5F15">January</b> · Finance available*</div>')
        A(f'tl.fromTo("{P}jan",{{opacity:0}},{{opacity:1,duration:0.6}},1.0);')
        html.append(f'<div id="{sid}-fine" style="position:absolute;left:96px;right:96px;top:1220px;text-align:center;font-size:19px;line-height:1.5;color:rgba(247,245,242,.72)">*Pre-order prices plus stamp duty. A deposit locks the price before the car lands; the price rises on arrival. Finance subject to lender approval. Scenes digitally created. MD32748</div>')
        A(f'tl.fromTo("{P}fine",{{opacity:0}},{{opacity:1,duration:0.6}},1.2);')
    # price block
    f1, v, f3, r1, r2 = s["blk"]
    if isinstance(v, int):
        vhtml = f'<div class="v"><sup>$</sup><span id="{sid}-num">{v:,}</span></div>'
    else:
        vhtml = f'<div class="v t">{v}</div>'
    html.append(f'<div class="blk" id="{sid}-blk"><div><div class="f">{f1}</div>{vhtml}<div class="s">{f3}</div></div><div class="r"><small>{r1}</small><b>{r2}</b></div></div>')
    A(f'tl.fromTo("{P}blk",{{opacity:0,y:70}},{{opacity:1,y:0,duration:0.7,ease:"expo.out"}},0.62);')
    if isinstance(v, int):
        A(f'(function(){{const o={{v:{int(v * 0.6)}}};const el=document.querySelector("{P}num");'
          f'tl.fromTo(o,{{v:{int(v * 0.6)}}},{{v:{v},duration:0.85,ease:"expo.out",onUpdate:()=>{{el.textContent=Math.round(o.v/10)*10>={v}?"{v:,}":Math.round(o.v).toLocaleString("en-AU")}}}},0.72);}})();')
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    html.append(f'<div class="dots" id="{sid}-dots">{dots}</div>')
    body = "\n      ".join(html)
    open(f"compositions/{sid}.html", "w").write(f"""<template>
  <style>{CSS}</style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
    <div class="wrap" id="{sid}-wrap" data-layout-allow-overflow data-layout-allow-overlap>
      {body}
    </div>
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join('      ' + j for j in js)}
      {"tl.shiftChildren(-0.3, false);" if i == 1 else ""}
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
""")
    return sid, dur


hosts = ""
for i, s in enumerate(SLIDES, 1):
    sid, dur = scene(i, s)
    st = round((i - 1) * STEP, 2)
    hosts += (f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" '
              f'data-duration="{min(dur, round(TOTAL - st, 2))}" data-track-index="{1 + (i % 2)}" data-track-kind="graphics" '
              f'data-width="{W}" data-height="{H}" style="z-index:{10 + i}"></div>\n')
open("index.html", "w").write(f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0A1B33; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{hosts}      <audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="0.9"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok", TOTAL)
