"""C-HR booking carousel v4: clean approved design, per-car facts from DETAILS.md. 8 slides, 1080x1080 square version."""
N = 8
CSS = """
@font-face{font-family:M;src:url("Montserrat-Variable.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--orD:#E24E0C;--orL:#FF8A3D;--ch1:#2C3038;--ch2:#15171B;--w:#F7F5F2;--w2:rgba(247,245,242,.76)}
html,body{width:1080px;height:1080px;overflow:hidden;background:var(--navyD);font-family:M,sans-serif;color:var(--w)}
.w{position:relative;width:1080px;height:1080px;overflow:hidden}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.wall{position:absolute;left:0;right:0;top:0;height:400px;background:linear-gradient(180deg,rgba(10,27,51,.74) 0,rgba(10,27,51,.62) 70%,rgba(10,27,51,0) 100%)}
.fade{position:absolute;left:0;right:0;top:600px;height:260px;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.92) 55%,var(--navyD) 100%)}
.panel{position:absolute;left:0;right:0;top:858px;bottom:0;background:linear-gradient(180deg,var(--navyD),var(--navy))}
.M{position:absolute;left:108px;right:108px}
.top{top:56px;display:flex;justify-content:space-between;align-items:center}
.top img{height:60px}
.pill{background:linear-gradient(135deg,var(--orL),var(--or) 50%,var(--orD));color:var(--navyD);font-size:15px;font-weight:800;letter-spacing:.3em;padding:12px 16px 12px 22px;border-radius:40px;box-shadow:0 12px 30px rgba(255,95,21,.35)}
.pill:before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--navyD);margin-right:12px;vertical-align:1px}
.k1{top:140px;font-size:16px;font-weight:600;letter-spacing:.5em;color:var(--w);white-space:nowrap}
.h1{top:158px;left:102px;font-weight:800;letter-spacing:-.05em;line-height:1;color:var(--w);white-space:nowrap}
.h1{line-height:.98}.h1 i{font-style:normal;font-weight:200;letter-spacing:-.02em;margin-left:14px}
.rib{position:absolute;left:108px;top:412px;display:inline-flex;align-items:center;gap:16px;font-size:25px;font-weight:300;color:var(--w);white-space:nowrap}
.rib b{font-weight:800;color:var(--or)}
.rib{text-shadow:0 2px 10px rgba(10,27,51,.95),0 0 22px rgba(10,27,51,.8)}
.rib:before{content:"";width:64px;height:3px;background:var(--or)}
.chips{position:absolute;left:108px;right:108px;top:803px;display:flex;flex-wrap:wrap;gap:10px 10px}
.chips span{font-size:15px;font-weight:600;letter-spacing:.02em;padding:10px 16px;border-radius:30px;background:rgba(15,39,71,.78);border:1.5px solid rgba(247,245,242,.28);white-space:nowrap}
.chips span.o{border-color:var(--or);color:var(--w);background:rgba(255,95,21,.16)}
.blk{position:absolute;left:108px;right:108px;top:862px;height:150px;border-radius:20px;background:linear-gradient(135deg,var(--orL) 0,var(--or) 40%,var(--orD) 100%);box-shadow:0 20px 48px rgba(255,95,21,.34);display:flex;align-items:center;justify-content:space-between;padding:0 34px 0 38px;color:var(--navyD)}
.blk .from{font-size:13px;font-weight:800;letter-spacing:.46em}
.blk .price{font-size:90px;font-weight:800;letter-spacing:-.045em;line-height:1;margin-top:2px;white-space:nowrap}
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
.grid{position:absolute;left:198px;right:198px;top:392px;height:444px;display:grid;gap:16px}
.grid > div{border-radius:16px;background-size:cover;background-position:50% 60%;position:relative;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.45)}
.grid span{position:absolute;left:12px;top:12px;font-size:12px;font-weight:800;letter-spacing:.24em;color:var(--w);background:rgba(10,27,51,.85);padding:6px 10px 6px 12px;border-radius:6px;white-space:nowrap}
.cmp{position:absolute;left:108px;right:108px;top:392px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.cmp > div{background:linear-gradient(180deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);border-radius:16px;overflow:hidden}
.cmp .im{height:150px;background-size:cover;background-position:50% 62%}
.cmp .tx{padding:10px 16px 12px}
.cmp .nm{font-size:25px;font-weight:800;letter-spacing:-.02em}
.cmp .sub{font-size:13px;font-weight:600;letter-spacing:.14em;color:var(--w2);margin-top:3px;text-transform:uppercase}
.cmp .row{display:flex;justify-content:space-between;border-top:1px solid rgba(247,245,242,.16);margin-top:8px;padding-top:7px;font-size:15px}
.cmp .row b{font-weight:800}
.cmp .pr{margin-top:8px;font-size:34px;font-weight:800;letter-spacing:-.03em;color:var(--or)}
.cmp .pr small{font-size:12px;font-weight:700;letter-spacing:.08em;color:var(--w2);margin-left:4px}
.steps{position:absolute;left:108px;right:108px;top:388px}
.steps div{display:flex;align-items:flex-start;gap:26px;padding:11px 0;border-top:1px solid rgba(247,245,242,.22)}
.steps b{font-size:46px;font-weight:800;color:var(--or);width:52px;line-height:1}
.steps p{font-size:27px;font-weight:700;line-height:1.15}
.steps p small{display:block;font-size:17px;font-weight:400;color:var(--w2);margin-top:6px}
"""
CSS += """
.feat{position:absolute;left:108px;right:108px;top:326px;font-size:17px;font-weight:500;letter-spacing:.02em;color:rgba(247,245,242,.82);text-shadow:0 2px 10px rgba(10,27,51,.9)}
.ap{position:absolute;left:108px;right:108px;top:392px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ap .im{aspect-ratio:4/3;border-radius:14px;background-size:cover;background-position:50% 50%;box-shadow:0 14px 34px rgba(0,0,0,.45);border:1px solid rgba(247,245,242,.14)}
.ap .cap{margin-top:12px;display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid var(--or);padding-top:8px}
.ap .cap b{font-size:20px;font-weight:800}
.ap .cap span{font-size:14px;font-weight:600;color:var(--w2);letter-spacing:.06em}
.apnote{position:absolute;left:108px;right:108px;top:676px;padding:20px 26px;border-radius:16px;background:linear-gradient(135deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);font-size:26px;font-weight:300;line-height:1.3}
.apnote b{font-weight:800}.apnote em{font-style:normal;font-weight:800;color:var(--or)}
.vs{position:absolute;left:108px;right:108px;top:378px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.vs > div{position:relative;border-radius:18px;background:linear-gradient(180deg,#17355F,#0F2747);border:1px solid rgba(247,245,242,.16);overflow:hidden;box-shadow:0 16px 36px rgba(0,0,0,.35)}
.vs .im{aspect-ratio:4/3;background-size:cover;background-position:50% 50%}
.vs .n{position:absolute;left:10px;top:10px;width:34px;height:34px;border-radius:50%;background:var(--or);color:var(--navyD);font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(255,95,21,.45)}
.vs .tx{padding:10px 14px 14px}
.vs .nm{display:flex;align-items:center;gap:8px;font-size:23px;font-weight:800;letter-spacing:-.02em}
.vs .dot{width:14px;height:14px;border-radius:50%;border:2px solid rgba(247,245,242,.7)}
.vs .sub{font-size:12px;font-weight:600;letter-spacing:.14em;color:var(--w2);text-transform:uppercase;margin-top:2px}
.vs .km{margin-top:9px;font-size:13px;color:var(--w2);display:flex;justify-content:space-between}.vs .km b{color:var(--w);font-weight:800}
.vs .bar{height:6px;border-radius:3px;background:rgba(247,245,242,.14);margin-top:5px;overflow:hidden}
.vs .bar i{display:block;height:100%;border-radius:3px;background:linear-gradient(90deg,var(--orL),var(--or))}
.vs .pr{margin-top:10px;font-size:32px;font-weight:800;letter-spacing:-.03em;color:var(--or);line-height:1}
.vs .pr small{font-size:11px;font-weight:700;color:var(--w2);margin-left:3px;letter-spacing:.06em}
.vs .tag{margin-top:9px;display:inline-block;font-size:12px;font-weight:800;letter-spacing:.12em;padding:6px 10px;border-radius:8px;border:1.5px solid var(--or);color:var(--w)}
.vs .best{position:absolute;right:12px;top:14px;font-size:10px;font-weight:800;letter-spacing:.14em;padding:5px 9px;border-radius:20px;background:rgba(10,27,51,.88);color:var(--w);border:1px solid rgba(247,245,242,.3)}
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


BAND_TOP, BAND_BOT = 345, 850


CROP = {"g": (168 / 2160, 1992 / 2160), "bruno": (0.0, 1886 / 2160)}   # black borders inside the source photos


def photo(img, car, band_top=None):
    """Full-bleed studio photo like the 1:1 static: text on the dark wall, soft fade only into the price area."""
    a, b = car
    BT = band_top or BAND_TOP
    cx0, cx1 = CROP.get(img, (0.0, 1.0))
    H = min(1350 / (cx1 - cx0), (BAND_BOT - BT) / (b - a))
    W = H * 0.8                              # full image size on canvas
    vis = W * (cx1 - cx0)                    # visible (border-free) width
    vleft = (1080 - vis) / 2
    top = BAND_BOT - b * H
    p = min(12, 80 / vis * 100)
    mask = f"-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 {p:.1f}%,#000 {100-p:.1f}%,transparent 100%);" if vleft > 1 else ""
    return (f'<div style="position:absolute;inset:0;overflow:hidden"><div style="position:absolute;inset:-60px;background:url(img/{img}.jpg) {50}% 55%/{150}% auto;filter:blur(30px) brightness(.62)"></div></div>'
            f'<div style="position:absolute;left:{vleft:.0f}px;top:{top:.0f}px;width:{vis:.0f}px;height:{H:.0f}px;overflow:hidden;{mask}">'
            f'<div style="position:absolute;left:{-cx0*W:.0f}px;top:0;width:{W:.0f}px;height:{H:.0f}px;background:url(img/{img}.jpg) center/100% 100%"></div></div>'
            f'<div style="position:absolute;left:0;right:0;top:0;height:{BT+40}px;background:linear-gradient(180deg,rgba(10,27,51,.72) 0,rgba(10,27,51,.5) 60%,rgba(10,27,51,0) 100%)"></div>'
            f'<div style="position:absolute;left:0;right:0;top:{BAND_BOT-40}px;bottom:0;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.92) 55%,#0A1B33 100%)"></div>')


def slide(i, img, kicker, bold, light, rib, block, hsize=150, mid="", pos="50% 50%", fade=True, fine="*Plus stamp duty", rtop=330, car=None, band_top=None):
    l1, big, l3, rs, rb = block
    bg = photo(img, car, band_top) if img else ""
    fade = fade and not img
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
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=88, fade=True, rtop=352, car=(0.36, 0.70), band_top=392,
      fine="*Plus stamp duty. Scene digitally created.")
# 2 G
slide(2, "g", "CAR 1 OF 3 · 2019 C-HR HYBRID G · PEARL WHITE", "The G", "Pearl", "<b>44,000 km</b> · Modellista Aero kit",
      ("BOOKING PRICE", P("28,990"), "+ STAMP DUTY*", "COMMENT", "“G”"), hsize=112, rtop=290, car=(0.34, 0.74),
      mid='<div class="feat">1.8 Hybrid · 9-inch navigation · Reversing camera · Blind-spot monitor</div>')
# 3 Bruno
slide(3, "bruno", "CAR 2 OF 3 · 2019 C-HR HYBRID G MODE-BRUNO", "Mode", "Bruno", "<b>106,000 km</b> · pearl white, brown roof",
      ("BOOKING PRICE", P("26,990"), "+ STAMP DUTY*", "COMMENT", "“BRUNO”"), hsize=116, rtop=290, car=(0.27, 0.67),
      mid='<div class="feat">1.8 Hybrid · Modellista Aero kit · Brown mica roof · 18-inch alloys</div>')
# 4 Nero
slide(4, "nero", "CAR 3 OF 3 · 2019 C-HR HYBRID G MODE-NERO", "Mode", "Nero", "<b>101,000 km</b> · black, Mode-Nero kit",
      ("BOOKING PRICE", P("25,990"), "+ STAMP DUTY*", "COMMENT", "“NERO”"), hsize=116, rtop=290, car=(0.30, 0.79),
      mid='<div class="feat">1.8 Hybrid · Mode-Nero kit · LED headlights · Radar cruise</div>')
# 5 auction photos
slide(5, None, "FROM THE JAPAN AUCTION", "Auction", "photos", "The three cars <b>before shipping</b>",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=124, fade=False,
      mid='<div class="ap">'
          '<div><div class="im" style="background-image:url(img/a_g.jpg)"></div><div class="cap"><b>The G</b><span>44,000 km</span></div></div>'
          '<div><div class="im" style="background-image:url(img/a_bruno.jpg)"></div><div class="cap"><b>Mode-Bruno</b><span>106,000 km</span></div></div>'
          '<div><div class="im" style="background-image:url(img/a_nero.jpg)"></div><div class="cap"><b>Mode-Nero</b><span>101,000 km</span></div></div></div>'
          '<div class="apnote">All three are <b>2019 C-HR Hybrid G</b>, photographed at the Japan auction and landing in Perth in <em>January</em>.</div>')


# 6 compare
def card(n, img, nm, sub, dot, km, kmv, kit, price, cm, best=""):
    w = kmv / 110000 * 100
    b = f'<div class="best">{best}</div>' if best else ""
    return (f'<div><div class="im" style="background-image:url(img/{img}.jpg)"></div><div class="n">{n}</div><div class="tx" style="position:relative">{b}'
            f'<div class="nm"><span class="dot" style="background:{dot}"></span>{nm}</div><div class="sub">{sub} · {kit}</div>'
            f'<div class="km"><span>Kilometres</span><b>{km}</b></div><div class="bar"><i style="width:{w:.0f}%"></i></div>'
            f'<div class="pr">${price}<small>+SD*</small></div><div class="tag">COMMENT “{cm}”</div></div></div>')


slide(6, None, "2019 C-HR HYBRID · SIDE BY SIDE", "Pick", "yours", "Same 1.8 hybrid, <b>three looks</b>",
      ("BOOK FROM", P("25,990"), "+ STAMP DUTY*", *CALL), hsize=150, fade=False, rtop=318,
      mid='<div class="vs">' + card(1, "a_g", "The G", "Pearl white", "#F2F0EA", "44,000", 44000, "Modellista", "28,990", "G", "LOWEST KM")
          + card(2, "a_bruno", "Bruno", "Brown roof", "linear-gradient(135deg,#F2F0EA 50%,#6B3A22 50%)", "106,000", 106000, "Modellista", "26,990", "BRUNO")
          + card(3, "a_nero", "Nero", "Black", "#15171B", "101,000", 101000, "Mode-Nero", "25,990", "NERO", "LOWEST PRICE") + "</div>")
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
      mid='<div class="M" style="top:420px;text-align:center"><img src="logo.png" style="width:270px"></div>'
          '<div class="M" style="top:682px;text-align:center;font-size:24px;font-weight:300">2019 Toyota C-HR Hybrid · landing <b style="font-weight:800;color:var(--or)">January</b></div>'
          '<div class="M" style="top:730px;text-align:center;font-size:13px;line-height:1.5;color:var(--w2)">Booking prices plus stamp duty. A deposit locks the price before the cars land in Perth; the price rises on arrival. Finance subject to lender approval.</div>')
print("ok")
