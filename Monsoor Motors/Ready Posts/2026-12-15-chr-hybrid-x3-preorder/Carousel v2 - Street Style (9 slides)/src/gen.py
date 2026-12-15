"""C-HR pre-booking carousel v2: street / Gen Z look. 9 slides, 1080x1350.
Layers per slide: photo -> 3D type BEHIND the car -> car cut-out -> stickers and front type."""
N = 9


def ramp(c0, c1, n):
    a = [int(c0[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    return ["#%02x%02x%02x" % tuple(round(a[k] + (b[k] - a[k]) * i / (n - 1)) for k in range(3)) for i in range(n)]


def extrude(c0, c1, n=18):
    cols = ramp(c0, c1, n)
    sh = ",".join(f"{i + 1}px {i + 1}px 0 {cols[i]}" for i in range(n))
    return sh + f",{n + 10}px {n + 16}px 34px rgba(0,0,0,.6)"


CSS = f"""
@font-face{{font-family:M;src:url("Montserrat-Variable.ttf");font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
:root{{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--w:#F7F5F2}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:var(--navyD);font-family:M,sans-serif;color:var(--w)}}
.w{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.L{{position:absolute;inset:0;background-size:cover;background-position:center}}
.tint{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,27,51,.72) 0,rgba(10,27,51,.30) 34%,rgba(10,27,51,.10) 60%,rgba(10,27,51,.88) 100%)}}
.glow{{position:absolute;border-radius:50%;filter:blur(90px);background:radial-gradient(circle,rgba(255,95,21,.55),rgba(255,95,21,0) 70%)}}
/* 3D type */
.t3{{position:absolute;font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-.06em;line-height:.84;white-space:nowrap;padding:0 .12em .1em 0;transform-origin:0 50%}}
.t3:after{{content:attr(data-t);position:absolute;left:0;top:0;padding:inherit;-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none}}
.t3.o{{color:#b23a06;text-shadow:{extrude('#d9480b', '#3d1203')}}}
.t3.o:after{{background-image:linear-gradient(170deg,#FFC08A 0%,#FF8A3D 26%,#FF5F15 58%,#E24E0C 100%)}}
.t3.wh{{color:#8f9bb3;text-shadow:{extrude('#9aa6bd', '#16233c')}}}
.t3.wh:after{{background-image:linear-gradient(170deg,#FFFFFF 0%,#F7F5F2 45%,#C9D2E2 100%)}}
.ol{{position:absolute;font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-.04em;line-height:.9;white-space:nowrap;color:transparent;-webkit-text-stroke:2.5px rgba(247,245,242,.42)}}
.ol.o{{-webkit-text-stroke:2.5px rgba(255,95,21,.75)}}
/* stickers */
.st{{position:absolute;display:inline-block;white-space:nowrap;font-weight:900;font-style:italic;text-transform:uppercase;letter-spacing:-.01em;line-height:1;border-radius:16px;padding:14px 22px 15px;box-shadow:8px 10px 0 rgba(4,12,26,.85)}}
.st.or{{background:linear-gradient(135deg,#FF9A52,#FF5F15 50%,#E24E0C);color:var(--navyD)}}
.st.wt{{background:var(--w);color:var(--navyD)}}
.st.nv{{background:var(--navy);color:var(--w);border:3px solid var(--or)}}
.st small{{display:block;font-size:.3em;font-weight:800;font-style:normal;letter-spacing:.3em;margin-bottom:6px}}
.st sup{{font-size:.45em;vertical-align:.95em;margin-right:3px}}
.st em{{font-style:normal;font-size:.36em;vertical-align:1.2em}}
.pol{{position:absolute;background:var(--w);padding:10px 10px 34px;box-shadow:10px 14px 30px rgba(0,0,0,.55)}}
.pol div{{width:100%;height:100%;background-size:cover}}
.pol span{{position:absolute;left:0;right:0;bottom:8px;text-align:center;font-size:13px;font-weight:800;letter-spacing:.18em;color:var(--navyD)}}
/* header, call line, footer */
.logo{{position:absolute;left:64px;top:60px;height:66px}}
.open{{right:60px;top:66px;font-size:20px;padding:11px 18px 12px;border-radius:40px;transform:rotate(3deg);letter-spacing:.06em}}
.call{{position:absolute;left:64px;right:64px;top:1206px;display:flex;justify-content:space-between;align-items:baseline;font-weight:900;font-style:italic;text-transform:uppercase}}
.call .a{{font-size:19px;letter-spacing:.24em;color:var(--or)}}
.call .b{{font-size:50px;letter-spacing:-.02em;color:var(--w)}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:56px;background:#0b0d11;border-top:3px solid var(--or);display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-size:12.5px;font-weight:600;letter-spacing:.04em;color:rgba(247,245,242,.78)}}
.foot b{{color:var(--w);font-weight:800}}
.dots{{display:flex;align-items:center;gap:7px}}
.dots i{{width:7px;height:7px;border-radius:50%;background:rgba(247,245,242,.3)}}
.dots i.on{{background:var(--or);width:22px;border-radius:4px}}
.dots em{{font-style:italic;font-weight:900;color:var(--w);letter-spacing:.2em;margin-left:10px}}
"""


def t3(text, cls, size, left, top, rot=-5, skew=0):
    return f'<div class="t3 {cls}" data-t="{text}" style="font-size:{size}px;left:{left}px;top:{top}px;transform:rotate({rot}deg) skewX({skew}deg)">{text}</div>'


def ol(text, size, left, top, rot=-5, orange=False):
    return f'<div class="ol{" o" if orange else ""}" style="font-size:{size}px;left:{left}px;top:{top}px;transform:rotate({rot}deg);transform-origin:0 50%">{text}</div>'


def st(html, cls, size, top, rot, left=None, right=None):
    pos = f"left:{left}px;" if left is not None else f"right:{right}px;"
    return f'<div class="st {cls}" style="font-size:{size}px;top:{top}px;{pos}transform:rotate({rot}deg)">{html}</div>'


def pol(img, label, left, top, w, h, rot, pos="50% 50%"):
    return (f'<div class="pol" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div style="background-image:url(img/{img}.jpg);background-position:{pos}"></div><span>{label}</span></div>')


def price(p, label="PRE-BOOK FROM", top=1030, left=58, rot=-4, size=96):
    return st(f"<small>{label}</small><sup>$</sup>{p}<em>*</em>", "or", size, top, rot, left=left)


CALL = '<div class="call"><span class="a">Call or text →</span><span class="b">0434 137 393</span></div>'


def page(i, bg, behind, cut, front, call=True, tint=True):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    swipe = "<em>SWIPE ›</em>" if i < N else ""
    b = f'<div class="L" style="background-image:url(img/{bg}_bg.jpg)"></div>' if bg else '<div class="L" style="background:radial-gradient(120% 80% at 50% 30%,#17355F 0%,#0F2747 45%,#0A1B33 100%)"></div>'
    c = f'<div class="L" style="background-image:url(img/{cut}_cut.png)"></div>' if cut else ""
    open(f"s{i:02d}.html", "w").write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="w">
{b}{'<div class="tint"></div>' if tint else ''}
{behind}
{c}
<img class="logo" src="logo.png" alt="">{st("● Pre-booking open", "or open", 20, 66, 3, right=60)}
{front}
{CALL if call else ''}
<div class="foot"><span><b>530 Albany Hwy, Victoria Park</b> · MD32748 · *Plus stamp duty</span><span class="dots">{dots}{swipe}</span></div>
</div></body></html>""")


# 1 cover
page(1, "cover",
     '<div class="glow" style="left:40px;top:120px;width:900px;height:460px"></div>' + ol("HYBRID · HYBRID", 120, -20, 150, -5) + t3("C-HR", "o", 330, 40, 250, -5),
     "cover",
     st("<small>ARRIVING</small>Drops January", "wt", 58, 880, 4, right=52) + price("25,990"))
# 2 Nero
page(2, "nero",
     ol("MODE", 130, 44, 150, -6) + t3("NERO", "o", 300, 40, 250, -6),
     "nero",
     st("<small>BLACK · N° 01 / 03</small>101,000 km", "wt", 44, 902, -3, left=64)
     + pol("nlip", "LED LIP", 690, 930, 170, 214, 6, "50% 70%") + pol("nwheel", "BLACK WHEELS", 872, 950, 170, 214, -5, "50% 62%")
     + price("25,990", "COMMENT “NERO”"))
# 3 G
page(3, "g",
     ol("PEARL WHITE", 110, 44, 160, -5) + t3("THE G", "o", 300, 40, 250, -5),
     "g",
     st("<small>N° 02 / 03 · LOWEST KM</small>44,000 km", "wt", 44, 902, -3, left=64)
     + pol("gwheel", "TWO-TONE", 860, 940, 170, 214, -5, "50% 60%")
     + price("28,990", "COMMENT “G”"))
# 4 Bruno
page(4, "bruno",
     ol("MODE", 130, 44, 150, -6) + t3("BRUNO", "o", 248, 40, 262, -6),
     "bruno",
     st("<small>BROWN ROOF · N° 03 / 03</small>106,000 km", "wt", 44, 902, -3, left=64)
     + pol("bhead", "BROWN NOSE", 690, 930, 170, 214, 6, "50% 42%") + pol("broof", "BROWN ROOF", 872, 950, 170, 214, -5, "60% 48%")
     + price("26,990", "COMMENT “BRUNO”"))
# 5 inside
page(5, "seat", "", None,
     ol("ALL THREE", 120, 44, 160, -5) + t3("INSIDE", "wh", 250, 40, 300, -5)
     + st("1.8 Hybrid", "or", 58, 620, -4, left=70) + st("Push start", "wt", 50, 640, 5, right=70)
     + st("Half-leather", "nv", 50, 760, 3, left=150) + st("Radar cruise", "wt", 50, 880, -3, right=90)
     + pol("start", "PUSH START", 60, 870, 180, 226, -6, "62% 50%")
     + price("25,990", top=1040, left=280, size=88))
# 6 steps
page(6, "dark",
     ol("PRE-BOOKING", 110, 44, 160, -5) + t3("3 STEPS", "o", 225, 40, 262, -5),
     "dark",
     st("<b style='color:#FF5F15'>1</b> &nbsp;Choose your C-HR", "wt", 40, 950, -2, left=70)
     + st("<b>2</b> &nbsp;A deposit locks your price", "or", 40, 1034, 2, left=110)
     + st("<b style='color:#FF5F15'>3</b> &nbsp;Collect it in January", "wt", 40, 1118, -2, left=70))
# 7 Japan -> Perth
page(7, "japan",
     ol("SOURCED IN", 110, 44, 160, -5) + t3("JAPAN", "wh", 262, 40, 262, -5),
     "japan",
     t3("→ PERTH", "o", 150, 60, 912, -5)
     + pol("ship", "ON THE WATER", 820, 890, 200, 250, 5, "50% 36%")
     + st("<small>PRICE RISES ON ARRIVAL</small>Drops January", "wt", 50, 1076, -3, left=64))
# 8 handover
page(8, "hand", "", None,
     t3("IT'S YOURS", "o", 176, 40, 900, -5)
     + st("<small>HANDED OVER AT</small>530 Albany Hwy", "wt", 46, 1070, 3, left=70)
     + st("January", "nv", 40, 1090, -4, right=70))
# 9 end
page(9, None,
     ol("NERO · G · BRUNO · NERO", 150, -60, 170, -5)
     + '<div class="glow" style="left:120px;top:330px;width:840px;height:520px"></div>',
     None,
     t3("WHICH", "wh", 220, 60, 330, -5) + t3("ONE'S", "wh", 220, 60, 515, -5) + t3("YOURS?", "o", 220, 60, 700, -5)
     + st("Comment G · Bruno · Nero", "wt", 38, 930, 3, right=64)
     + price("25,990", top=1040, left=64, size=84)
     + '<div style="position:absolute;right:64px;top:1068px;width:430px;text-align:right;font-size:12.5px;line-height:1.45;color:rgba(247,245,242,.75)">*Pre-order prices plus stamp duty. A deposit locks the price before the car lands; the price rises on arrival. Finance subject to lender approval. Scenes digitally created; cars are our real stock.</div>',
     tint=False)
print("ok")
