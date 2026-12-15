"""C-HR pre-booking carousel v3: every slide follows the approved option-B static ad exactly.
10 slides, 1080x1350."""
N = 10
CSS = """
@font-face{font-family:M;src:url("Montserrat-Variable.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--orD:#E24E0C;--orL:#FF8A3D;--ch1:#2C3038;--ch2:#15171B;--w:#F7F5F2;--w2:rgba(247,245,242,.74)}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--navyD);font-family:M,sans-serif;color:var(--w)}
.w{position:relative;width:1080px;height:1350px;overflow:hidden}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.wall{position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(10,27,51,.72) 0,rgba(10,27,51,.62) 70%,rgba(10,27,51,0) 100%)}
.fade{position:absolute;left:0;right:0;top:860px;height:230px;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.9) 60%,var(--navyD) 100%)}
.panel{position:absolute;left:0;right:0;top:1080px;bottom:0;background:linear-gradient(180deg,var(--navyD),var(--navy))}
.M{position:absolute;left:108px;right:108px}
.top{top:112px;display:flex;justify-content:space-between;align-items:center}
.top img{height:66px}
.pill{background:linear-gradient(135deg,var(--orL),var(--or) 50%,var(--orD));color:var(--navyD);font-size:15px;font-weight:800;letter-spacing:.3em;padding:12px 16px 12px 22px;border-radius:40px;box-shadow:0 12px 30px rgba(255,95,21,.35)}
.pill:before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--navyD);margin-right:12px;vertical-align:1px}
.k1{top:222px;font-size:17px;font-weight:600;letter-spacing:.62em;color:var(--w);white-space:nowrap}
.h1{top:244px;left:102px;font-weight:800;letter-spacing:-.05em;line-height:1;color:var(--w);white-space:nowrap}
.h1 i{font-style:normal;font-weight:200;letter-spacing:-.02em;margin-left:14px}
.rib{position:absolute;left:108px;top:412px;display:inline-flex;align-items:center;gap:16px;font-size:26px;font-weight:300;color:var(--w);white-space:nowrap}
.rib b{font-weight:800;color:var(--or)}
.rib:before{content:"";width:64px;height:3px;background:var(--or)}
.blk{position:absolute;left:108px;right:108px;top:1088px;height:176px;border-radius:20px;background:linear-gradient(135deg,var(--orL) 0,var(--or) 40%,var(--orD) 100%);box-shadow:0 20px 48px rgba(255,95,21,.34);display:flex;align-items:center;justify-content:space-between;padding:0 34px 0 38px;color:var(--navyD)}
.blk .from{font-size:13px;font-weight:800;letter-spacing:.46em}
.blk .price{font-size:104px;font-weight:800;letter-spacing:-.045em;line-height:1;margin-top:2px;white-space:nowrap}
.blk .price.t{font-size:66px;letter-spacing:-.035em;margin:8px 0 4px}
.blk .price sup{font-size:.42em;vertical-align:.98em;margin-right:4px}
.blk .sd{font-size:14px;font-weight:700;letter-spacing:.1em;margin-top:4px}
.call{text-align:right;border-left:2px solid rgba(10,27,51,.28);padding-left:30px}
.call small{display:block;font-size:12px;font-weight:800;letter-spacing:.38em}
.call span{display:block;font-size:32px;font-weight:800;margin-top:4px;white-space:nowrap}
.foot{position:absolute;left:0;right:0;bottom:0;height:62px;background:linear-gradient(180deg,var(--ch1),var(--ch2));border-top:2px solid var(--or);display:flex;align-items:center;justify-content:space-between;padding:0 108px;font-size:12.5px;font-weight:600;letter-spacing:.04em;color:var(--w2)}
.foot b{color:var(--w);font-weight:700}
.dots{display:flex;align-items:center;gap:7px}
.dots i{width:7px;height:7px;border-radius:50%;background:rgba(247,245,242,.3)}
.dots i.on{background:var(--or);width:22px;border-radius:4px}
.grid{position:absolute;left:108px;right:108px;top:486px;height:560px;display:grid;gap:16px}
.grid div{border-radius:16px;background-size:cover;position:relative;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.45)}
.grid span{position:absolute;left:12px;top:12px;font-size:12px;font-weight:800;letter-spacing:.26em;color:var(--w);background:rgba(10,27,51,.82);padding:6px 10px 6px 12px;border-radius:6px}
.steps{position:absolute;left:108px;right:108px;top:468px}
.steps div{display:flex;align-items:baseline;gap:22px;padding:8px 0;border-top:1px solid rgba(247,245,242,.22);font-size:25px;font-weight:300}
.steps div b{font-size:28px;font-weight:800;color:var(--or);width:40px}
"""
CALL = ("CALL OR TEXT", "0434 137 393")


def P(p):
    return f"<sup>$</sup>{p}"


def page(i, inner):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    note = "*Plus stamp duty. Scene digitally created; cars are our real stock." if i == 1 else "*Plus stamp duty"
    right = f'<span>{note}</span>' if i == 1 else f'<span class="dots">{dots}</span>'
    left = "<b>530 Albany Hwy, Victoria Park</b> · MD32748" + ("" if i == 1 else " · *Plus stamp duty")
    open(f"s{i:02d}.html", "w").write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="w">
{inner}
<div class="foot"><span>{left}</span>{right}</div>
</div></body></html>""")


def slide(i, img, kicker, bold, light, rib, block, hsize=150, mid="", pre="", wall=True):
    l1, big, l3, rs, rb, small = block
    bg = (f'<div class="ph" style="background-image:url(img/{img}.jpg)"></div>' if img else "")
    page(i, f"""{bg}{'<div class="wall"></div>' if wall else ''}<div class="fade"></div><div class="panel"></div>{pre}
<div class="M top"><img src="logo.png" alt=""><div class="pill">PRE-BOOKING OPEN</div></div>
<div class="M k1">{kicker}</div>
<div class="M h1" style="font-size:{hsize}px">{bold}<i>{light}</i></div>
<div class="rib">{rib}</div>{mid}
<div class="blk"><div><div class="from">{l1}</div><div class="price{' t' if small else ''}">{big}</div><div class="sd">{l3}</div></div>
<div class="call"><small>{rs}</small><span>{rb}</span></div></div>""")


def grid(tiles, cols, rows):
    cells = "".join(f'<div style="background-image:url(img/{im}.jpg);background-position:{pos}"><span>{lab}</span></div>' for im, pos, lab in tiles)
    return f'<div class="grid" style="grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr)">{cells}</div>'


FROM = ("PRE-BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL, False)
slide(1, "cover", "TOYOTA · THREE ON THE WAY", "C-HR", "Hybrid", "Arriving <b>January</b>", FROM, wall=False,
      mid='<div style="position:absolute;left:0;right:0;top:60px;height:420px;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.55) 30%,rgba(10,27,51,.55) 70%,rgba(10,27,51,0) 100%);z-index:0"></div>')
slide(2, "nero", "N° 01 OF 03 · BLACK", "Mode", "Nero", "<b>101,000 km</b>",
      ("PRE-BOOK PRICE", P("25,990"), "+ STAMP DUTY*", "COMMENT", "“NERO”", False))
slide(3, "g", "N° 02 OF 03 · PEARL WHITE", "The G", "Pearl", "<b>44,000 km</b> · lowest of the three",
      ("PRE-BOOK PRICE", P("28,990"), "+ STAMP DUTY*", "COMMENT", "“G”", False),
      pre='<div style="position:absolute;left:0;top:0;bottom:0;width:200px;background:linear-gradient(90deg,#060b16 0,#060b16 42%,rgba(6,11,22,0) 100%)"></div><div style="position:absolute;right:0;top:0;bottom:0;width:200px;background:linear-gradient(270deg,#060b16 0,#060b16 42%,rgba(6,11,22,0) 100%)"></div>')
slide(4, "bruno", "N° 03 OF 03 · BROWN ROOF", "Mode", "Bruno", "<b>106,000 km</b>",
      ("PRE-BOOK PRICE", P("26,990"), "+ STAMP DUTY*", "COMMENT", "“BRUNO”", False), hsize=132)
slide(5, None, "REAL PHOTOS · JAPAN AUCTION", "The", "real cars", "As photographed <b>at auction</b>", FROM, hsize=132,
      mid='<div class="grid" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">'
          '<div style="background-image:url(img/a_nero.jpg);background-position:50% 62%"><span>MODE-NERO · 101,000 KM</span></div>'
          '<div style="background-image:url(img/a_g.jpg);background-position:50% 62%"><span>THE G · 44,000 KM</span></div>'
          '<div style="background-image:url(img/a_bruno.jpg);background-position:50% 62%"><span>MODE-BRUNO · 106,000 KM</span></div>'
          '<div style="background:linear-gradient(135deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);display:flex;flex-direction:column;justify-content:center;padding:0 30px">'
          '<p style="font-size:92px;font-weight:800;letter-spacing:-.05em;line-height:.95;color:#FF5F15">3</p>'
          '<p style="font-size:25px;font-weight:300;line-height:1.25;margin-top:6px">real cars, photographed at the <b style="font-weight:800">Japan auction</b></p></div></div>')
slide(6, None, "INSIDE · ALL THREE", "1.8", "Hybrid", "Push start · <b>half-leather</b> · radar cruise", FROM,
      mid=grid([("seat", "50% 70%", "HALF-LEATHER"), ("start", "60% 48%", "PUSH START")], 2, 1))
slide(7, "dark", "HOW PRE-BOOKING WORKS", "Three", "steps", "Lock it in <b>before they land</b>", FROM,
      mid='<div class="steps"><div><b>1</b>Choose your C-HR</div><div><b>2</b>A deposit locks your price</div><div><b>3</b>Collect it in January</div></div>')
slide(8, None, "SOURCED IN JAPAN", "Japan", "→ Perth", "Arriving <b>January</b>",
      ("PRICE RISES", "On arrival", "PRE-BOOK NOW TO LOCK YOURS", "PRE-BOOK FROM", "$25,990*", True), hsize=132,
      mid=grid([("japan", "50% 60%", "AUCTION YARD, JAPAN"), ("ship", "50% 36%", "ON THE WATER")], 2, 1))
slide(9, "hand", "JANUARY · VICTORIA PARK", "Then", "it's yours", "Handed over at <b>530 Albany Hwy</b>", FROM, hsize=120,
      pre='<div style="position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(10,27,51,.97) 0,rgba(10,27,51,.92) 78%,rgba(10,27,51,0) 100%)"></div>')
slide(10, None, "THREE ON THE WAY", "Which", "one's yours?", "Comment <b>G · Bruno · Nero</b>", FROM, hsize=96,
      mid='<div class="M" style="top:560px;text-align:center"><img src="logo.png" style="width:330px"></div>'
          '<div class="M" style="top:860px;text-align:center;font-size:24px;font-weight:300">Arriving <b style="font-weight:800;color:var(--or)">January</b> · Finance available*</div>'
          '<div class="M" style="top:920px;text-align:center;font-size:13px;line-height:1.5;color:var(--w2)">*Pre-order prices plus stamp duty. A deposit locks the price before the car lands in Perth; the price rises on arrival. Finance subject to lender approval. Scenes digitally created; cars are our real stock.</div>')
print("ok")
