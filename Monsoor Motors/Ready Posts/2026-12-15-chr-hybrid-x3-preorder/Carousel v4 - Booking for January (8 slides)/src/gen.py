"""C-HR booking carousel v4: clean approved design, per-car facts from DETAILS.md. 8 slides, 1080x1350."""
N = 8
CSS = """
@font-face{font-family:M;src:url("Montserrat-Variable.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--orD:#E24E0C;--orL:#FF8A3D;--ch1:#2C3038;--ch2:#15171B;--w:#F7F5F2;--w2:rgba(247,245,242,.76)}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--navyD);font-family:M,sans-serif;color:var(--w)}
.w{position:relative;width:1080px;height:1350px;overflow:hidden}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.wall{position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(10,27,51,.74) 0,rgba(10,27,51,.62) 70%,rgba(10,27,51,0) 100%)}
.fade{position:absolute;left:0;right:0;top:780px;height:300px;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.92) 55%,var(--navyD) 100%)}
.panel{position:absolute;left:0;right:0;top:1080px;bottom:0;background:linear-gradient(180deg,var(--navyD),var(--navy))}
.M{position:absolute;left:108px;right:108px}
.top{top:112px;display:flex;justify-content:space-between;align-items:center}
.top img{height:66px}
.pill{background:linear-gradient(135deg,var(--orL),var(--or) 50%,var(--orD));color:var(--navyD);font-size:15px;font-weight:800;letter-spacing:.3em;padding:12px 16px 12px 22px;border-radius:40px;box-shadow:0 12px 30px rgba(255,95,21,.35)}
.pill:before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--navyD);margin-right:12px;vertical-align:1px}
.k1{top:222px;font-size:16px;font-weight:600;letter-spacing:.5em;color:var(--w);white-space:nowrap}
.h1{top:244px;left:102px;font-weight:800;letter-spacing:-.05em;line-height:1;color:var(--w);white-space:nowrap}
.h1{line-height:.98}.h1 i{font-style:normal;font-weight:200;letter-spacing:-.02em;margin-left:14px}
.rib{position:absolute;left:108px;top:412px;display:inline-flex;align-items:center;gap:16px;font-size:25px;font-weight:300;color:var(--w);white-space:nowrap}
.rib b{font-weight:800;color:var(--or)}
.rib:before{content:"";width:64px;height:3px;background:var(--or)}
.chips{position:absolute;left:108px;right:108px;top:882px;display:flex;flex-wrap:wrap;gap:10px 10px}
.chips span{font-size:17px;font-weight:600;letter-spacing:.02em;padding:10px 16px;border-radius:30px;background:rgba(15,39,71,.78);border:1.5px solid rgba(247,245,242,.28);white-space:nowrap}
.chips span.o{border-color:var(--or);color:var(--w);background:rgba(255,95,21,.16)}
.blk{position:absolute;left:108px;right:108px;top:1088px;height:176px;border-radius:20px;background:linear-gradient(135deg,var(--orL) 0,var(--or) 40%,var(--orD) 100%);box-shadow:0 20px 48px rgba(255,95,21,.34);display:flex;align-items:center;justify-content:space-between;padding:0 34px 0 38px;color:var(--navyD)}
.blk .from{font-size:13px;font-weight:800;letter-spacing:.46em}
.blk .price{font-size:104px;font-weight:800;letter-spacing:-.045em;line-height:1;margin-top:2px;white-space:nowrap}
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
.grid{position:absolute;left:108px;right:108px;top:478px;height:574px;display:grid;gap:16px}
.grid > div{border-radius:16px;background-size:cover;background-position:50% 60%;position:relative;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.45)}
.grid span{position:absolute;left:12px;top:12px;font-size:12px;font-weight:800;letter-spacing:.24em;color:var(--w);background:rgba(10,27,51,.85);padding:6px 10px 6px 12px;border-radius:6px;white-space:nowrap}
.cmp{position:absolute;left:108px;right:108px;top:478px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.cmp > div{background:linear-gradient(180deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);border-radius:16px;overflow:hidden}
.cmp .im{height:190px;background-size:cover;background-position:50% 62%}
.cmp .tx{padding:14px 16px 18px}
.cmp .nm{font-size:25px;font-weight:800;letter-spacing:-.02em}
.cmp .sub{font-size:13px;font-weight:600;letter-spacing:.14em;color:var(--w2);margin-top:3px;text-transform:uppercase}
.cmp .row{display:flex;justify-content:space-between;border-top:1px solid rgba(247,245,242,.16);margin-top:12px;padding-top:10px;font-size:15px}
.cmp .row b{font-weight:800}
.cmp .pr{margin-top:14px;font-size:38px;font-weight:800;letter-spacing:-.03em;color:var(--or)}
.cmp .pr small{font-size:12px;font-weight:700;letter-spacing:.08em;color:var(--w2);margin-left:4px}
.steps{position:absolute;left:108px;right:108px;top:478px}
.steps div{display:flex;align-items:flex-start;gap:26px;padding:18px 0;border-top:1px solid rgba(247,245,242,.22)}
.steps b{font-size:46px;font-weight:800;color:var(--or);width:52px;line-height:1}
.steps p{font-size:30px;font-weight:700;line-height:1.15}
.steps p small{display:block;font-size:19px;font-weight:400;color:var(--w2);margin-top:6px}
"""
CALL = ("CALL OR TEXT", "0434 137 393")


def P(p):
    return f"<sup>$</sup>{p}"


def page(i, inner, fine="*Plus stamp duty"):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    open(f"s{i:02d}.html", "w").write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="w">
{inner}
<div class="foot"><span><b>530 Albany Hwy, Victoria Park</b> · MD32748 · {fine}</span><span class="dots">{dots}</span></div>
</div></body></html>""")


def slide(i, img, kicker, bold, light, rib, block, hsize=150, mid="", pos="50% 50%", fade=True, fine="*Plus stamp duty", rtop=412):
    l1, big, l3, rs, rb = block
    bg = f'<div class="ph" style="background-image:url(img/{img}.jpg);background-position:{pos}"></div><div class="wall"></div>' if img else ""
    page(i, f"""{bg}{'<div class="fade"></div>' if fade else ''}<div class="panel"></div>
<div class="M top"><img src="logo.png" alt=""><div class="pill">BOOKING FOR JANUARY</div></div>
<div class="M k1">{kicker}</div>
<div class="M h1" style="font-size:{hsize}px">{bold}<i>{light}</i></div>
<div class="rib" style="top:{rtop}px">{rib}</div>{mid}
<div class="blk"><div><div class="from">{l1}</div><div class="price">{big}</div><div class="sd">{l3}</div></div>
<div class="call"><small>{rs}</small><span>{rb}</span></div></div>""", fine)


def chips(items):
    return '<div class="chips">' + "".join(f'<span class="{"o" if o else ""}">{t}</span>' for t, o in items) + "</div>"


# 1 cover
slide(1, "cover", "2019 TOYOTA C-HR HYBRID · THREE CARS", "Booking", "for<br><span style='font-weight:800;color:#FF5F15;margin-left:-14px;letter-spacing:-.05em'>January</span>", "2019 C-HR Hybrid · <b>3 cars</b> · price locked today",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=118, fade=True, rtop=492, pos="50% 8%",
      fine="*Plus stamp duty. Scene digitally created.")
# 2 G
slide(2, "g", "CAR 1 OF 3 · 2019 C-HR HYBRID G · PEARL WHITE", "The G", "Pearl", "<b>44,000 km</b> · Modellista Aero kit",
      ("BOOKING PRICE", P("28,990"), "+ STAMP DUTY*", "COMMENT", "“G”"), hsize=128,
      mid=chips([("1.8 Hybrid", True), ("9-inch navigation", False), ("Reversing camera", False), ("Blind-spot monitor", False),
                 ("LED headlights", False), ("Radar cruise", False), ("Seat heaters", False), ("Half-leather", False)]))
# 3 Bruno
slide(3, "bruno", "CAR 2 OF 3 · 2019 C-HR HYBRID G MODE-BRUNO", "Mode", "Bruno", "<b>106,000 km</b> · pearl white, brown roof",
      ("BOOKING PRICE", P("26,990"), "+ STAMP DUTY*", "COMMENT", "“BRUNO”"), hsize=136,
      mid=chips([("1.8 Hybrid", True), ("Modellista Aero kit", False), ("Brown mica roof", False), ("18-inch alloys", False),
                 ("Round fog lights", False), ("Radar cruise", False), ("Half-leather", False), ("Push start", False)]))
# 4 Nero
slide(4, "nero", "CAR 3 OF 3 · 2019 C-HR HYBRID G MODE-NERO", "Mode", "Nero", "<b>101,000 km</b> · black, Mode-Nero kit",
      ("BOOKING PRICE", P("25,990"), "+ STAMP DUTY*", "COMMENT", "“NERO”"), hsize=136,
      mid=chips([("1.8 Hybrid", True), ("Mode-Nero kit", False), ("LED headlights", False), ("Radar cruise", False),
                 ("Seat heaters", False), ("Half-leather", False), ("Push start", False), ("Alloy wheels", False)]))
# 5 auction photos
slide(5, None, "FROM THE JAPAN AUCTION", "Auction", "photos", "The three cars <b>before shipping</b>",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=124, fade=False,
      mid='<div class="grid" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">'
          '<div style="background-image:url(img/a_g.jpg)"><span>THE G · 44,000 KM</span></div>'
          '<div style="background-image:url(img/a_bruno.jpg)"><span>MODE-BRUNO · 106,000 KM</span></div>'
          '<div style="background-image:url(img/a_nero.jpg)"><span>MODE-NERO · 101,000 KM</span></div>'
          '<div style="background:linear-gradient(135deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);display:flex;flex-direction:column;justify-content:center;padding:0 30px">'
          '<p style="font-size:30px;font-weight:300;line-height:1.25">All three are <b style="font-weight:800">2019 C-HR Hybrid G</b>, landing in Perth in <b style="font-weight:800;color:#FF5F15">January</b></p></div></div>')


# 6 compare
def card(img, nm, sub, km, kit, price):
    return (f'<div><div class="im" style="background-image:url(img/{img}.jpg)"></div><div class="tx">'
            f'<div class="nm">{nm}</div><div class="sub">{sub}</div>'
            f'<div class="row"><span>Km</span><b>{km}</b></div><div class="row"><span>Kit</span><b>{kit}</b></div>'
            f'<div class="pr">${price}<small>+SD*</small></div></div></div>')


slide(6, None, "2019 C-HR HYBRID · SIDE BY SIDE", "Pick", "yours", "Same 1.8 hybrid, <b>three looks</b>",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=150, fade=False,
      mid='<div class="cmp">' + card("a_g", "The G", "Pearl white", "44,000", "Modellista", "28,990")
          + card("a_bruno", "Bruno", "Brown roof", "106,000", "Modellista", "26,990")
          + card("a_nero", "Nero", "Black", "101,000", "Mode-Nero", "25,990") + "</div>")
# 7 how booking works
slide(7, None, "HOW BOOKING WORKS", "Book", "now", "Your price is <b>locked today</b>",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=150, fade=False,
      mid='<div class="steps">'
          '<div><b>1</b><p>Pick your C-HR<small>The G, Mode-Bruno or Mode-Nero</small></p></div>'
          '<div><b>2</b><p>Pay a deposit<small>Your booking price is locked in</small></p></div>'
          '<div><b>3</b><p>Collect in January<small>At 530 Albany Hwy, Victoria Park</small></p></div>'
          '<div style="border-bottom:1px solid rgba(247,245,242,.22)"><b style="font-size:30px">!</b><p style="font-size:24px;font-weight:600">Price goes up when they land<small>Finance available*</small></p></div></div>')
# 8 end
slide(8, None, "ONLY THREE · BOOKING FOR JANUARY", "Which", "one's yours?", "Comment <b>G · Bruno · Nero</b>",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=94, fade=False,
      fine="*Plus stamp duty. Finance subject to lender approval.",
      mid='<div class="M" style="top:540px;text-align:center"><img src="logo.png" style="width:330px"></div>'
          '<div class="M" style="top:850px;text-align:center;font-size:26px;font-weight:300">2019 Toyota C-HR Hybrid · landing <b style="font-weight:800;color:var(--or)">January</b></div>'
          '<div class="M" style="top:906px;text-align:center;font-size:14px;line-height:1.5;color:var(--w2)">Booking prices plus stamp duty. A deposit locks the price before the cars land in Perth; the price rises on arrival. Finance subject to lender approval.</div>')
print("ok")
