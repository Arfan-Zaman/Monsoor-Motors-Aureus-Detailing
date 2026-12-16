#!/opt/miniconda3/bin/python -I
"""C-HR pre-booking reel v2 (9:16, 25.4 s, Meta Reels ad).

The carousel designs rebuilt as live 9:16 scenes: full-screen photos, every element animates in.
Text stays inside Meta's Reels safe area (y 290-1248); the bottom band carries only picture.
Music: "Exhilarate" Kevin MacLeod (CC BY 4.0), 170 bpm; scenes land on its bars.
"""
import os

W, H, END = 1080, 1920, 25.42
T = 0.45
LAND = [0.0, 4.25, 7.07, 9.89, 12.73, 15.54, 18.36, 21.18]
CTA = 22.59

BASE = """@font-face{font-family:M;src:url("assets/fonts/Montserrat-Variable.ttf");font-weight:100 900}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;color:#F7F5F2}
.sc{position:absolute;inset:0;overflow:hidden;background:#0A1B33}
.ph{position:absolute;background-repeat:no-repeat}
.phw{position:absolute;inset:0}
.topfade{position:absolute;left:0;right:0;top:0;height:780px;background:linear-gradient(180deg,rgba(10,27,51,.92) 0,rgba(10,27,51,.78) 45%,rgba(10,27,51,.35) 78%,rgba(10,27,51,0) 100%)}
.botfade{position:absolute;left:0;right:0;top:1110px;bottom:0;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.88) 30%,#0A1B33 43%)}
.k{position:absolute;left:120px;top:300px;font-size:22px;font-weight:700;letter-spacing:.4em;color:#FF8A3D;white-space:nowrap}
.tt{position:absolute;left:114px;top:330px;height:136px;overflow:hidden;white-space:nowrap;font-size:112px;line-height:1.08;letter-spacing:-.045em}
.tt span{display:inline-block}
.tt .b{font-weight:800}.tt .l{font-weight:200;margin-left:20px;letter-spacing:-.02em}
.row{position:absolute;left:120px;right:120px;top:470px;display:flex;align-items:center;gap:26px}
.pill{background:linear-gradient(135deg,#FF8A3D,#FF5F15 45%,#E24E0C);color:#0A1B33;border-radius:18px;padding:10px 22px 12px;box-shadow:0 14px 36px rgba(255,95,21,.38);white-space:nowrap}
.pill small{display:block;font-size:14px;font-weight:800;letter-spacing:.34em}
.pill b{display:block;font-size:50px;font-weight:800;letter-spacing:-.04em;line-height:1}
.pill b sup{font-size:.45em;vertical-align:.9em;margin-right:2px}
.pill i{font-style:normal;font-size:16px;font-weight:800;letter-spacing:.06em}
.kmt{font-size:26px;font-weight:300;line-height:1.3;text-shadow:0 2px 12px rgba(10,27,51,.9)}
.kmt b{font-weight:800;color:#FF5F15}
.chips{position:absolute;left:120px;right:170px;top:566px;display:flex;flex-wrap:wrap;gap:10px}
.chips span{font-size:19px;font-weight:600;padding:7px 14px;border-radius:26px;background:rgba(10,27,51,.8);border:1.5px solid rgba(247,245,242,.3);white-space:nowrap}
.chips span.o{border-color:#FF5F15;background:rgba(255,95,21,.2)}
.line{position:absolute;left:120px;top:466px;display:flex;align-items:center;gap:16px;font-size:30px;font-weight:300;white-space:nowrap}
.line:before{content:"";width:60px;height:3px;background:#FF5F15}
.line b{font-weight:800;color:#FF5F15}
"""


def car_scene(i, img, pos, kicker, bold, light, price_lbl, price, side, km_html, chips):
    """pos = (left, top, width, height) of the photo on the 1080x1920 canvas."""
    l, t, w, h = pos
    chip_html = "".join(f'<span class="{"o" if j == 0 else ""}">{c}</span>' for j, c in enumerate(chips))
    side_html = f'<div class="kmt">{km_html}<br><span style="font-size:21px;font-weight:500;color:rgba(247,245,242,.8)">{" · ".join(chips[1:3])}</span></div>' if km_html else ""
    body = f'''
<div class="sc" id="s{i}-sc">
  <div class="phw" id="s{i}-phw"><div class="ph" id="s{i}-ph" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:url(assets/img/{img}) 0 0/{w}px {h}px"></div></div>
  <div class="topfade"></div><div class="botfade"></div>
  <div class="k" id="s{i}-k">{kicker}</div>
  <div class="tt" data-layout-allow-overflow><span class="b" id="s{i}-b">{bold}</span><span class="l" id="s{i}-l">{light}</span></div>
  <div class="row"><div class="pill" id="s{i}-pill"><small>{price_lbl}</small><b><sup>$</sup>{price}</b><i>+ STAMP DUTY*{side}</i></div>{side_html.replace('class="kmt"', f'class="kmt" id="s{i}-km"')}</div>
  <div class="chips" id="s{i}-chips" style="display:none">{chip_html}</div>
</div>'''
    anim = f'''
tl.fromTo("#s{i}-ph", {{ scale: 1.16 }}, {{ scale: 1.0, duration: 1.0, ease: "power3.out" }}, A);
tl.to("#s{i}-ph", {{ scale: 1.045, duration: D - A - 1.0, ease: "none" }}, A + 1.0);
tl.fromTo("#s{i}-k", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }}, A + 0.05);
tl.fromTo("#s{i}-b", {{ yPercent: 110 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, A + 0.1);
tl.fromTo("#s{i}-l", {{ yPercent: 110 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, A + 0.22);
tl.fromTo("#s{i}-pill", {{ scale: 0.4, opacity: 0, transformOrigin: "left center" }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2.2)" }}, A + 0.5);
tl.fromTo("#s{i}-km", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, A + 0.65);
'''
    return body, anim


def scene(i, body, anim, css=""):
    s = 0.0 if i == 1 else LAND[i - 1] - T
    e = LAND[i] if i < 8 else END
    d = round(e - s, 3)
    a = 0.0 if i == 1 else T
    ent = "" if i == 1 else f'''
tl.fromTo("#s{i}-sc", {{ x: 1080 }}, {{ x: 0, duration: T, ease: "power3.out" }}, 0);
tl.fromTo("#s{i}-sc .phw", {{ x: 260 }}, {{ x: 0, duration: T + 0.2, ease: "power3.out" }}, 0);'''
    ex = "" if i == 8 else f'''
tl.to("#s{i}-sc", {{ x: -1080, duration: T, ease: "power3.in" }}, D - T);'''
    html = f'''<template id="s{i}-template">
<style>{BASE}{css}</style>
<div id="root" data-composition-id="s{i}" data-width="1080" data-height="1920" data-duration="{d}">{body}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const D = {d}, A = {a}, T = {T};{ent}{anim}{ex}
window.__timelines["s{i}"] = tl;
</script>
</template>
'''
    open(f"compositions/s{i}.html", "w").write(html)
    return s, d


os.makedirs("compositions", exist_ok=True)
spans = []

# 1 cover: three cars, full screen. Frame 0 already shows the headline (thumbnail + hook).
b, a = car_scene(1, "p_cover.jpg", (-140, -76, 1360, 1700), "ONLY 3 COMING · ARRIVING",
                 "<span style='color:#FF5F15'>January</span>", "",
                 "BOOK FROM", "25,990", "", "2019 Toyota C-HR Hybrid<br><b>3 cars</b> · pre-book today",
                 ["1.8 Hybrid", "Japan auction import", "Landing in January"])
a = a.replace('tl.fromTo("#s1-b", { yPercent: 110 }', 'tl.fromTo("#s1-b", { yPercent: 0 }').replace('tl.fromTo("#s1-l", { yPercent: 110 }', 'tl.fromTo("#s1-l", { yPercent: 0 }')
a = a.replace('tl.fromTo("#s1-ph", { scale: 1.16 }', 'tl.fromTo("#s1-ph", { scale: 1.08 }')
for sel in ("#s1-k", "#s1-pill", "#s1-km"):
    import re as _re
    a = _re.sub(r'tl\.fromTo\("' + _re.escape(sel) + r'", \{[^}]*\}, \{', 'tl.fromTo("' + sel + '", { opacity: 1 }, {', a)
spans.append(scene(1, b, a, "#s1-b{font-size:120px}#s1-sc .tt{height:150px}#s1-sc .row{top:494px}#s1-sc .chips{top:592px}"))

# 2 The G (black borders in the source sit outside the crop)
b, a = car_scene(2, "p_g.jpg", (-120, -31, 1320, 1650), "CAR 1 OF 3 · PEARL WHITE", "The G", "Pearl",
                 "BOOKING PRICE", "28,990", "", "<b>44,000 km</b><br>Modellista Aero kit",
                 ["1.8 Hybrid", "9-inch navigation", "Reversing camera", "Blind-spot monitor"])
spans.append(scene(2, b, a))
# 3 Bruno
b, a = car_scene(3, "p_bruno.jpg", (-60, 85, 1320, 1650), "CAR 2 OF 3 · BROWN ROOF", "Mode", "Bruno",
                 "BOOKING PRICE", "26,990", "", "<b>106,000 km</b><br>Pearl white, brown roof",
                 ["1.8 Hybrid", "Modellista Aero kit", "Brown mica roof", "18-inch alloys"])
spans.append(scene(3, b, a))
# 4 Nero (price gets a stamp)
b, a = car_scene(4, "p_nero.jpg", (0, 124, 1080, 1350), "CAR 3 OF 3 · BLACK", "Mode", "Nero",
                 "LOWEST PRICE", "25,990", "", "<b>101,000 km</b><br>Black, Mode-Nero kit",
                 ["1.8 Hybrid", "Mode-Nero kit", "LED headlights", "Radar cruise"])
a += '''
tl.fromTo("#s4-pill b", { scale: 1 }, { scale: 1.12, duration: 0.14, ease: "power2.out" }, A + 0.95);
tl.to("#s4-pill b", { scale: 1, duration: 0.25, ease: "power2.inOut" }, A + 1.09);'''
spans.append(scene(4, b, a))

# 5 auction photos: polaroids drop in one by one
pol_css = """.bgp{position:absolute;inset:-60px;background:url(assets/img/p_a_g.jpg) center/cover;opacity:.18}
.pol{position:absolute;width:520px;background:#F7F5F2;border-radius:14px;padding:12px 12px 0;box-shadow:0 26px 60px rgba(0,0,0,.55)}
.pol .im{width:496px;height:372px;border-radius:8px;background-size:cover;background-position:center}
.pol p{height:46px;display:flex;align-items:center;justify-content:space-between;padding:0 6px;color:#0A1B33;font-size:24px;font-weight:800}
.pol p span{font-size:20px;font-weight:600;color:#5a6474}"""
pols = [("p_a_g.jpg", "The G", "44,000 km", 112, 600, -5), ("p_a_bruno.jpg", "Mode-Bruno", "106,000 km", 448, 640, 5),
        ("p_a_nero.jpg", "Mode-Nero", "101,000 km", 280, 780, -2)]
body = '''
<div class="sc" id="s5-sc"><div class="phw"><div class="bgp"></div></div><div class="topfade" style="height:600px"></div>
  <div class="k" id="s5-k">STRAIGHT FROM THE JAPAN AUCTION</div>
  <div class="tt" data-layout-allow-overflow><span class="b" id="s5-b">Auction</span><span class="l" id="s5-l">photos</span></div>
  <div class="line" id="s5-line">The three cars <b>before shipping</b></div>
  <div class="line" id="s5-line2" style="top:520px;font-size:26px">Landing in Perth in <b>&nbsp;January</b></div>''' + "".join(
    f'<div class="pol" id="s5-p{j}" style="left:{x}px;top:{y}px"><div class="im" style="background-image:url(assets/img/{im})"></div><p>{n}<span>{km}</span></p></div>'
    for j, (im, n, km, x, y, r) in enumerate(pols)) + "\n</div>"
anim = '''
tl.fromTo("#s5-k", { x: -40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }, A + 0.05);
tl.fromTo("#s5-b", { yPercent: 110 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, A + 0.1);
tl.fromTo("#s5-l", { yPercent: 110 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, A + 0.22);
tl.fromTo("#s5-line", { x: 40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, A + 0.4);
tl.fromTo("#s5-line2", { x: 40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, A + 0.5);''' + "".join(
    f'''
tl.fromTo("#s5-p{j}", {{ x: {-900 if j % 2 == 0 else 900}, rotation: {r * 4}, scale: 1.1 }}, {{ x: 0, rotation: {r}, scale: 1, duration: 0.55, ease: "power3.out" }}, A + {0.35 + j * 0.28:.2f});'''
    for j, (_, _, _, _, _, r) in enumerate(pols))
anim += '''
tl.to("#s5-sc .bgp", { scale: 1.06, duration: D, ease: "none" }, 0);'''
spans.append(scene(5, body, anim, pol_css))

# 6 pick yours: three comparison rows slide in, km bars fill
cmp_css = """.cr{position:absolute;left:120px;right:170px;height:206px;border-radius:22px;background:linear-gradient(135deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);box-shadow:0 18px 40px rgba(0,0,0,.4);overflow:hidden}
.cr .im{position:absolute;left:0;top:0;bottom:0;width:230px;background-size:cover;background-position:center}
.cr .n{position:absolute;left:12px;top:12px;width:40px;height:40px;border-radius:50%;background:#FF5F15;color:#0A1B33;font-size:22px;font-weight:800;display:flex;align-items:center;justify-content:center}
.cr .tx{position:absolute;left:250px;right:18px;top:16px}
.cr .nm{display:flex;align-items:center;gap:10px;font-size:32px;font-weight:800;letter-spacing:-.02em}
.cr .dot{width:18px;height:18px;border-radius:50%;border:2px solid rgba(247,245,242,.75)}
.cr .sub{font-size:16px;font-weight:600;letter-spacing:.14em;color:rgba(247,245,242,.72);margin-top:2px}
.cr .km{display:flex;justify-content:space-between;font-size:18px;color:rgba(247,245,242,.75);margin-top:12px}.cr .km b{color:#F7F5F2}
.cr .bar{height:8px;border-radius:4px;background:rgba(247,245,242,.14);margin-top:6px;overflow:hidden}
.cr .bar i{display:block;height:100%;border-radius:4px;background:linear-gradient(90deg,#FF8A3D,#FF5F15);transform-origin:left center}
.cr .pr{position:absolute;right:18px;top:20px;font-size:32px;font-weight:800;color:#FF5F15;letter-spacing:-.03em}
.cr .bd{position:absolute;right:20px;top:62px;font-size:13px;font-weight:800;letter-spacing:.14em;padding:5px 10px;border-radius:14px;border:1.5px solid rgba(247,245,242,.5)}"""
rows = [("p_a_g.jpg", "The G", "#F2F0EA", "PEARL WHITE · MODELLISTA", "44,000", 44, "28,990", "LOWEST KM"),
        ("p_a_bruno.jpg", "Bruno", "linear-gradient(135deg,#F2F0EA 50%,#6B3A22 50%)", "BROWN ROOF · MODELLISTA", "106,000", 106, "26,990", ""),
        ("p_a_nero.jpg", "Nero", "#15171B", "BLACK · MODE-NERO", "101,000", 101, "25,990", "LOWEST PRICE")]
body = '''
<div class="sc" id="s6-sc"><div class="phw"><div class="bgp" style="position:absolute;inset:-60px;background:url(assets/img/p_a_bruno.jpg) center/cover;opacity:.14"></div></div>
  <div class="k" id="s6-k">SAME 1.8 HYBRID · SIDE BY SIDE</div>
  <div class="tt" data-layout-allow-overflow><span class="b" id="s6-b">Pick</span><span class="l" id="s6-l">yours</span></div>
  <div class="line" id="s6-line">Three looks, <b>three prices</b></div>''' + "".join(
    f'<div class="cr" id="s6-r{j}" style="top:{560 + j * 226}px"><div class="im" style="background-image:url(assets/img/{im})"></div><div class="n">{j + 1}</div>'
    f'<div class="tx"><div class="nm"><span class="dot" style="background:{dot}"></span>{nm}</div><div class="sub">{sub}</div>'
    f'<div class="km"><span>Kilometres</span><b>{km}</b></div><div class="bar"><i id="s6-bar{j}" style="width:{kmv / 110 * 100:.0f}%"></i></div></div>'
    f'<div class="pr">${pr}<small style="font-size:14px;color:rgba(247,245,242,.7)"> +SD*</small></div>'
    + (f'<div class="bd" id="s6-bd{j}">{bd}</div>' if bd else "") + '</div>'
    for j, (im, nm, dot, sub, km, kmv, pr, bd) in enumerate(rows)) + "\n</div>"
anim = '''
tl.fromTo("#s6-k", { x: -40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }, A + 0.05);
tl.fromTo("#s6-b", { yPercent: 110 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, A + 0.1);
tl.fromTo("#s6-l", { yPercent: 110 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, A + 0.22);
tl.fromTo("#s6-line", { x: 40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, A + 0.4);''' + "".join(
    f'''
tl.fromTo("#s6-r{j}", {{ x: 900, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, A + {0.5 + j * 0.3:.2f});
tl.fromTo("#s6-bar{j}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power2.out" }}, A + {0.85 + j * 0.3:.2f});'''
    for j in range(3)) + '''
tl.fromTo("#s6-bd0", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }, A + 1.7);
tl.fromTo("#s6-bd2", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }, A + 1.9);'''
spans.append(scene(6, body, anim, cmp_css))

# 7 book now: three steps tick in down a drawn line
st_css = """.steps{position:absolute;left:120px;right:120px;top:590px}
.vline{position:absolute;left:31px;top:40px;width:3px;height:470px;background:linear-gradient(180deg,#FF5F15,rgba(255,95,21,.2));transform-origin:top center}
.st{position:relative;display:flex;gap:28px;align-items:flex-start;height:160px}
.st .c{flex:none;width:64px;height:64px;border-radius:50%;background:#FF5F15;color:#0A1B33;font-size:32px;font-weight:800;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 28px rgba(255,95,21,.45)}
.st h3{font-size:44px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.st p{font-size:24px;font-weight:400;color:rgba(247,245,242,.75);margin-top:6px}
.warn{position:absolute;left:120px;right:120px;top:1060px;padding:20px 26px;border-radius:18px;border:2px solid #FF5F15;background:rgba(255,95,21,.12);font-size:30px;font-weight:700}
.warn small{display:block;font-size:20px;font-weight:400;color:rgba(247,245,242,.75);margin-top:4px}"""
steps = [("1", "Pick your C-HR", "The G, Mode-Bruno or Mode-Nero"), ("2", "Tap Book now", "We call you and show you the Japan auction sheet"),
         ("3", "Collect in January", "At 530 Albany Highway, Victoria Park")]
body = '''
<div class="sc" id="s7-sc"><div class="phw"><div style="position:absolute;inset:-60px;background:url(assets/img/p_cover.jpg) center/cover;opacity:.16"></div></div>
  <div class="k" id="s7-k">HOW BOOKING WORKS</div>
  <div class="tt" data-layout-allow-overflow><span class="b" id="s7-b">Book</span><span class="l" id="s7-l">now</span></div>
  <div class="line" id="s7-line">Pre-book in <b>three steps</b></div>
  <div class="steps"><div class="vline" id="s7-vl"></div>''' + "".join(
    f'<div class="st" id="s7-st{j}"><div class="c">{n}</div><div><h3>{h}</h3><p>{p}</p></div></div>' for j, (n, h, p) in enumerate(steps)) + '''</div>
  <div class="warn" id="s7-warn">Only three cars<small>The G, Mode-Bruno and Mode-Nero</small></div>
</div>'''
anim = '''
tl.fromTo("#s7-k", { x: -40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }, A + 0.05);
tl.fromTo("#s7-b", { yPercent: 110 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, A + 0.1);
tl.fromTo("#s7-l", { yPercent: 110 }, { yPercent: 0, duration: 0.5, ease: "power4.out" }, A + 0.22);
tl.fromTo("#s7-line", { x: 40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, A + 0.4);
tl.fromTo("#s7-vl", { scaleY: 0 }, { scaleY: 1, duration: 1.2, ease: "power1.inOut" }, A + 0.5);''' + "".join(
    f'''
tl.fromTo("#s7-st{j}", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, A + {0.45 + j * 0.25:.2f});
tl.fromTo("#s7-st{j} .c", {{ scale: 0 }}, {{ scale: 1, duration: 0.35, ease: "back.out(3)" }}, A + {0.45 + j * 0.25:.2f});'''
    for j in range(3)) + '''
tl.fromTo("#s7-warn", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, ease: "back.out(1.8)" }, A + 0.95);'''
spans.append(scene(7, body, anim, st_css))

# 8 which one's yours -> call-to-action
end_css = """.names{position:absolute;left:120px;right:120px;top:560px;display:flex;flex-direction:column;gap:18px}
.nm8{display:flex;align-items:center;gap:22px;padding:14px;border-radius:22px;background:rgba(15,39,71,.82);border:1px solid rgba(247,245,242,.18)}
.nm8 .im{width:190px;height:120px;border-radius:14px;background-size:cover;background-position:center}
.nm8 b{font-size:46px;font-weight:800;letter-spacing:-.02em}.nm8 span{margin-left:auto;margin-right:10px;font-size:22px;font-weight:800;letter-spacing:.12em;color:#FF8A3D}
.cta{position:absolute;left:120px;right:120px;top:640px;height:330px;border-radius:30px;background:linear-gradient(135deg,#FF8A3D,#FF5F15 45%,#E24E0C);box-shadow:0 30px 80px rgba(255,95,21,.5);color:#0A1B33;display:flex;flex-direction:column;align-items:center;justify-content:center}
.cta small{font-size:26px;font-weight:800;letter-spacing:.4em}
.cta b{font-size:80px;font-weight:800;line-height:1.05;margin-top:6px}
.cta span{font-size:24px;font-weight:700;margin-top:8px}
.logo8{position:absolute;left:0;right:0;top:1010px;text-align:center}.logo8 img{height:190px}"""
cta_local = round(CTA - (LAND[7] - T), 3)
body = f'''
<div class="sc" id="s8-sc"><div class="phw"><div class="ph" id="s8-ph" style="left:-140px;top:-26px;width:1360px;height:1700px;background:url(assets/img/p_cover.jpg) 0 0/1360px 1700px;opacity:.38"></div></div>
  <div class="topfade"></div><div class="botfade"></div>
  <div class="k" id="s8-k">ONLY THREE · BOOKING FOR JANUARY</div>
  <div class="tt" data-layout-allow-overflow><span class="b" id="s8-b">Which</span><span class="l" id="s8-l">one's yours?</span></div>
  <div class="line" id="s8-line">Tap <b>&nbsp;Book now</b>&nbsp;· we call you back</div>
  <div class="names" id="s8-names">''' + "".join(
    f'<div class="nm8" id="s8-n{j}"><div class="im" style="background-image:url(assets/img/{im})"></div><b>{n}</b><span>${p}*</span></div>'
    for j, (im, n, p) in enumerate([("p_a_g.jpg", "The G", "28,990"), ("p_a_bruno.jpg", "Bruno", "26,990"), ("p_a_nero.jpg", "Nero", "25,990")])) + f'''</div>
  <div class="cta" id="s8-cta"><small>CALL OR TEXT</small><b>0434 137 393</b><span>530 Albany Highway, Victoria Park</span></div>
  <div class="logo8" id="s8-logo"><img src="assets/img/logo.png" alt=""></div>
</div>'''
anim = f'''
tl.fromTo("#s8-k", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }}, A + 0.05);
tl.fromTo("#s8-b", {{ yPercent: 110 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, A + 0.1);
tl.fromTo("#s8-l", {{ yPercent: 110 }}, {{ yPercent: 0, duration: 0.5, ease: "power4.out" }}, A + 0.22);
tl.fromTo("#s8-line", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, A + 0.4);
tl.fromTo("#s8-n0", {{ x: -700, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, A + 0.3);
tl.fromTo("#s8-n1", {{ x: 700, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, A + 0.4);
tl.fromTo("#s8-n2", {{ x: -700, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, A + 0.5);
tl.to("#s8-ph", {{ scale: 1.06, duration: D, ease: "none" }}, 0);
tl.to("#s8-names", {{ opacity: 0, y: -60, duration: 0.3, ease: "power2.in" }}, {cta_local - 0.15});
tl.fromTo("#s8-cta", {{ y: 700, scale: 0.9, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.6)" }}, {cta_local - 0.05});
tl.fromTo("#s8-logo", {{ y: 60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {cta_local + 0.25});'''
spans.append(scene(8, body, anim, end_css + "#s8-sc .tt{font-size:84px;top:340px}"))

# HUD over everything: progress bar (decoration) and fine print
segs = "".join(f'<i id="p{i}"><b></b></i>' for i in range(8))
bk_pulse = "".join(f'\ntl.fromTo("#bkin", {{ scale: 1 }}, {{ scale: 1.07, duration: 0.14, ease: "power2.out" }}, {t:.3f});\ntl.to("#bkin", {{ scale: 1, duration: 0.3, ease: "power2.inOut" }}, {t + 0.14:.3f});' for t in LAND[1:])
hud_anim = "".join(
    f'\ntl.fromTo("#p{i} b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {((LAND[i + 1] if i < 7 else CTA) - LAND[i]):.3f}, ease: "none" }}, {LAND[i]:.3f});'
    for i in range(8))
open("compositions/hud.html", "w").write(f'''<template id="hud-template">
<style>@font-face{{font-family:M;src:url("assets/fonts/Montserrat-Variable.ttf");font-weight:100 900}}
#root{{position:relative;width:1080px;height:1920px;font-family:M,sans-serif;color:#F7F5F2}}
.prog{{position:absolute;left:120px;right:120px;top:238px;display:flex;gap:8px}}
.prog i{{flex:1;height:6px;border-radius:3px;background:rgba(247,245,242,.22);overflow:hidden}}
.prog b{{display:block;height:100%;width:100%;background:#FF5F15;transform-origin:left center;transform:scaleX(0)}}
.lg{{position:absolute;left:96px;top:120px;height:84px}}
.lic{{position:absolute;right:96px;top:140px;text-align:right;font-size:14px;font-weight:600;letter-spacing:.3em;color:rgba(247,245,242,.7)}}
.lic b{{display:block;font-size:22px;font-weight:800;letter-spacing:.12em;color:#F7F5F2}}
.bk{{position:absolute;left:0;right:0;top:1350px;display:flex;justify-content:center}}
.bk div{{display:flex;align-items:center;gap:22px;padding:20px 44px 22px;border-radius:60px;background:linear-gradient(135deg,#FF8A3D,#FF5F15 45%,#E24E0C);color:#0A1B33;box-shadow:0 20px 50px rgba(255,95,21,.45)}}
.bk b{{font-size:44px;font-weight:800;letter-spacing:.02em}}
.bk span{{font-size:24px;font-weight:700;border-left:2px solid rgba(10,27,51,.35);padding-left:22px;line-height:1.15}}
.bk i{{font-style:normal;font-size:40px;font-weight:800}}
.fine{{position:absolute;left:120px;right:120px;top:1262px;font-size:17px;line-height:1.4;color:rgba(247,245,242,.62);text-align:center}}
</style>
<div id="root" data-composition-id="hud" data-width="1080" data-height="1920" data-duration="{END}">
<img class="lg" src="assets/img/logo.png" alt="">
<div class="prog">{segs}</div>
<div class="bk clip" id="bk" data-start="0" data-duration="{CTA:.3f}" data-track-index="1"><div id="bkin"><b>BOOK NOW</b><span>Call or text<br>0434 137 393</span><i>›</i></div></div>
<div class="fine">*Plus stamp duty. Studio scenes digitally created; cars are real stock. MV Dealer Licence MD32748.</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});{hud_anim}
tl.fromTo("#bkin", {{ y: 140, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.7)" }}, 0.55);{bk_pulse}
tl.to("#bkin", {{ opacity: 0, y: 40, duration: 0.25, ease: "power2.in" }}, {CTA - 0.3:.3f});
window.__timelines["hud"] = tl;
</script>
</template>
''')

hosts = "".join(
    f'<div id="h{i + 1}" class="clip" data-composition-id="s{i + 1}" data-composition-src="compositions/s{i + 1}.html" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{i % 2}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:{i + 1}"></div>\n'
    for i, (s, d) in enumerate(spans))
hosts += f'<div id="hhud" class="clip" data-composition-id="hud" data-composition-src="compositions/hud.html" data-start="0" data-duration="{END}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:50"></div>\n'

SFX = [("whoosh-air", 0.48, .55), ("whoosh-swoosh", 0.897, .45), ("whoosh-deep", 0.649, .5)]
aud = []
for i in range(1, 8):
    name, pk, vol = SFX[(i - 1) % 3]
    aud.append(f'<audio id="w{i}" class="clip" src="assets/sfx/{name}.wav" data-start="{LAND[i] - 0.18 - pk:.3f}" data-duration="1.0" data-track-index="{11 + (i % 2)}" data-volume="{vol}"></audio>')
aud.append('<audio id="hit0" class="clip" src="assets/sfx/punch.wav" data-start="0.000" data-duration="0.7" data-track-index="15" data-volume="0.55"></audio>')
# price pills pop on each car scene (A + 0.5 local + 0.45 rise -> peak ~ A+0.62)
for i in range(1, 5):
    t = (0.0 if i == 1 else LAND[i - 1]) + 0.62
    if i == 4:
        aud.append(f'<audio id="pop{i}" class="clip" src="assets/sfx/stamp.wav" data-start="{t - 0.087 + 0.033:.3f}" data-duration="0.55" data-track-index="13" data-volume="0.75"></audio>')
    else:
        aud.append(f'<audio id="pop{i}" class="clip" src="assets/sfx/clank.wav" data-start="{t - 0.007 + 0.033:.3f}" data-duration="0.2" data-track-index="13" data-volume="0.35"></audio>')
# polaroids land
for j in range(3):
    t = LAND[4] + 0.35 + j * 0.28 + 0.5
    aud.append(f'<audio id="pol{j}" class="clip" src="assets/sfx/punch.wav" data-start="{t - 0.107 + 0.033:.3f}" data-duration="0.5" data-track-index="{14 + j}" data-volume="0.32"></audio>')
# step ticks
for j in range(3):
    t = LAND[6] + 0.45 + j * 0.25 + 0.2
    aud.append(f'<audio id="tk{j}" class="clip" src="assets/sfx/clank.wav" data-start="{t - 0.007 + 0.033:.3f}" data-duration="0.2" data-track-index="14" data-volume="0.3"></audio>')
aud.append(f'<audio id="rise" class="clip" src="assets/sfx/whoosh-deep.wav" data-start="{CTA - 0.649:.3f}" data-duration="1.4" data-track-index="12" data-volume="0.5"></audio>')
aud.append(f'<audio id="boom" class="clip" src="assets/sfx/boom.wav" data-start="{CTA + 0.27 - 0.018:.3f}" data-duration="1.2" data-track-index="13" data-volume="0.75"></audio>')

open("index.html", "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0A1B33}}
#root{{position:relative;width:{W}px;height:{H}px}}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{W}" data-height="{H}">
{hosts}<audio id="music" class="clip" src="assets/Exhilarate.mp3" data-start="0" data-duration="{END}" data-media-start="0.735" data-track-index="10" data-volume="0.42" data-fade-out="1.2"></audio>
{chr(10).join(aud)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
''')
if os.path.exists("compositions/reel.html"):
    os.remove("compositions/reel.html")
print("ok", spans)
