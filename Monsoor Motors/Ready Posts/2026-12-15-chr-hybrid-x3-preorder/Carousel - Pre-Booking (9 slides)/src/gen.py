"""C-HR pre-booking carousel, 9 slides, 1080x1350, option-B style. Writes s01.html … s09.html."""
N = 9
CSS = """
@font-face{font-family:M;src:url("Montserrat-Variable.ttf");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--orD:#E24E0C;--orL:#FF8A3D;--ch1:#2C3038;--ch2:#15171B;--w:#F7F5F2;--w2:rgba(247,245,242,.76)}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--navyD);font-family:M,sans-serif;color:var(--w)}
.w{position:relative;width:1080px;height:1350px;overflow:hidden}
.ph{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.sT{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(10,27,51,.88) 0,rgba(10,27,51,.66) 55%,rgba(10,27,51,0) 100%)}
.sB{position:absolute;left:0;right:0;top:880px;bottom:0;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.86) 42%,var(--navyD) 78%)}
.M{position:absolute;left:108px;right:108px}
.top{top:84px;display:flex;justify-content:space-between;align-items:center}
.top img{height:66px}
.pill{background:linear-gradient(135deg,var(--orL),var(--or) 50%,var(--orD));color:var(--navyD);font-size:15px;font-weight:800;letter-spacing:.3em;padding:12px 16px 12px 22px;border-radius:40px;box-shadow:0 12px 30px rgba(255,95,21,.35)}
.pill:before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--navyD);margin-right:12px;vertical-align:1px}
.k1{top:196px;font-size:16px;font-weight:600;letter-spacing:.58em;color:var(--w)}
.h1{top:218px;left:102px;font-size:128px;font-weight:800;letter-spacing:-.05em;line-height:1;color:var(--w);white-space:nowrap}
.h1 i{font-style:normal;font-weight:200;letter-spacing:-.02em;margin-left:12px}
.rib{position:absolute;left:108px;top:366px;display:inline-flex;align-items:center;gap:16px;font-size:25px;font-weight:300;color:var(--w);white-space:nowrap}
.rib b{font-weight:800;color:var(--or)}
.rib:before{content:"";width:64px;height:3px;background:var(--or)}
.inset{position:absolute;right:108px;top:430px;width:250px;height:312px;border-radius:16px;border:3px solid var(--or);background-size:cover;box-shadow:0 18px 44px rgba(0,0,0,.5)}
.steps{position:absolute;left:108px;right:108px;top:430px}
.steps div{display:flex;align-items:baseline;gap:22px;padding:9px 0;border-top:1px solid rgba(247,245,242,.22);font-size:27px;font-weight:300}
.steps div b{font-size:34px;font-weight:800;color:var(--or);width:44px}
.blk{position:absolute;left:108px;right:108px;top:1066px;height:176px;border-radius:20px;background:linear-gradient(135deg,var(--orL) 0,var(--or) 40%,var(--orD) 100%);box-shadow:0 20px 48px rgba(255,95,21,.34);display:flex;align-items:center;justify-content:space-between;padding:0 34px 0 38px;color:var(--navyD)}
.blk .l1{font-size:13px;font-weight:800;letter-spacing:.44em}
.blk .big{font-size:96px;font-weight:800;letter-spacing:-.045em;line-height:1;margin-top:2px;white-space:nowrap}
.blk .big.t{font-size:62px;letter-spacing:-.03em;margin-top:6px}
.blk .big sup{font-size:.42em;vertical-align:.98em;margin-right:4px}
.blk .l3{font-size:14px;font-weight:700;letter-spacing:.1em;margin-top:5px}
.blk .r{text-align:right;border-left:2px solid rgba(10,27,51,.28);padding-left:30px}
.blk .r small{display:block;font-size:12px;font-weight:800;letter-spacing:.36em}
.blk .r span{display:block;font-size:31px;font-weight:800;margin-top:4px;white-space:nowrap}
.foot{position:absolute;left:0;right:0;bottom:0;height:62px;background:linear-gradient(180deg,var(--ch1),var(--ch2));border-top:2px solid var(--or);display:flex;align-items:center;justify-content:space-between;padding:0 108px;font-size:12.5px;font-weight:600;letter-spacing:.04em;color:var(--w2)}
.foot b{color:var(--w);font-weight:700}
.dots{display:flex;align-items:center;gap:7px}
.dots i{width:7px;height:7px;border-radius:50%;background:rgba(247,245,242,.3)}
.dots i.on{background:var(--or);width:22px;border-radius:4px}
.dots em{font-style:normal;font-weight:800;color:var(--w);letter-spacing:.24em;margin-left:10px}
/* end card */
.end{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 36%,#16335C 0%,var(--navy) 45%,var(--navyD) 100%)}
.ec{position:absolute;left:0;right:0;text-align:center}
"""


def page(i, body):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    swipe = "<em>SWIPE ›</em>" if i < N else ""
    note = "*Plus stamp duty"
    open(f"s{i:02d}.html", "w").write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="w">
{body}
<div class="foot"><span><b>530 Albany Hwy, Victoria Park</b> · MD32748 · {note}</span><span class="dots">{dots}{swipe}</span></div>
</div></body></html>""")


HEAD = '<div class="M top"><img src="logo.png" alt=""><div class="pill">PRE-BOOKING OPEN</div></div>'


def slide(i, img, pos, kicker, h_bold, h_light, rib, block, inset=None, inset_pos="50% 50%", extra="", size="cover", pre=""):
    ins = f'<div class="inset" style="background-image:url(img/{inset}.jpg);background-position:{inset_pos}"></div>' if inset else ""
    l1, big, l3, rs, rb, small = block
    cls = "big t" if small else "big"
    page(i, f"""<div class="ph" style="background-image:url(img/{img}.jpg);background-position:{pos};background-size:{size}"></div><div class="sT"></div><div class="sB"></div>{pre}
{HEAD}
<div class="M k1">{kicker}</div>
<div class="M h1">{h_bold}<i>{h_light}</i></div>
<div class="rib">{rib}</div>{ins}{extra}
<div class="blk"><div><div class="l1">{l1}</div><div class="{cls}">{big}</div><div class="l3">{l3}</div></div>
<div class="r"><small>{rs}</small><span>{rb}</span></div></div>""")


PRICE = lambda p: f"<sup>$</sup>{p}"
CALL = ("CALL OR TEXT", "0434 137 393")

# 1 cover
slide(1, "lineup", "50% 12%", "TOYOTA · THREE ON THE WAY", "C-HR", "Hybrid", "Arriving <b>January</b>",
      ("PRE-BOOK FROM", PRICE("25,990"), "+ STAMP DUTY*", *CALL, False))
# 2 Nero
slide(2, "nlip", "50% 78%", "N° 01 OF 03 · BLACK", "Mode", "Nero", "<b>101,000 km</b> · LED lip · black wheels",
      ("PRE-BOOK PRICE", PRICE("25,990"), "+ STAMP DUTY*", "COMMENT", "“NERO”", False), inset="nwheel", inset_pos="50% 62%")
# 3 G
slide(3, "gcar", "62% 74%", "N° 02 OF 03 · PEARL WHITE", "The G", "Pearl", "<b>44,000 km</b> · the lowest of the three",
      ("PRE-BOOK PRICE", PRICE("28,990"), "+ STAMP DUTY*", "COMMENT", "“G”", False), inset="gwheel", inset_pos="50% 60%")
# 4 Bruno
slide(4, "bhead", "50% 42%", "N° 03 OF 03 · BROWN ROOF", "Mode", "Bruno", "<b>106,000 km</b> · brown roof and nose",
      ("PRE-BOOK PRICE", PRICE("26,990"), "+ STAMP DUTY*", "COMMENT", "“BRUNO”", False), inset="broof", inset_pos="60% 48%")
# 5 inside
slide(5, "bseat", "50% 88%", "INSIDE · ALL THREE", "1.8", "Hybrid", "Push start · <b>half-leather</b> · radar cruise",
      ("PRE-BOOK FROM", PRICE("25,990"), "+ STAMP DUTY*", *CALL, False), inset="start", inset_pos="62% 50%")
# 6 how it works
slide(6, "dark", "50% 46px", "HOW PRE-BOOKING WORKS", "Three", "steps", "Lock it in <b>before they land</b>",
      ("PRE-BOOK FROM", PRICE("25,990"), "+ STAMP DUTY*", *CALL, False),
      size="auto 100%", extra='<div class="steps"><div><b>1</b>Choose your C-HR</div><div><b>2</b>A deposit locks your price</div><div><b>3</b>Collect it in January</div></div>')
# 7 Japan -> Perth
slide(7, "japan", "50% 72%", "SOURCED IN JAPAN", "Japan", "→ Perth", "Arriving <b>January</b>",
      ("PRICE RISES", "On arrival", "PRE-BOOK NOW TO LOCK YOURS", "PRE-BOOK FROM", "$25,990*", True), inset="ship", inset_pos="50% 36%")
# 8 handover
slide(8, "hand", "50% 60%", "JANUARY · VICTORIA PARK", "Then", "it's yours", "Handed over at <b>530 Albany Hwy</b>",
      ("PRE-BOOK FROM", PRICE("25,990"), "+ STAMP DUTY*", *CALL, False),
      pre='<div style="position:absolute;left:0;right:0;top:0;height:470px;background:linear-gradient(180deg,rgba(10,27,51,.96) 0,rgba(10,27,51,.9) 62%,rgba(10,27,51,0) 100%)"></div>')
# 9 end card
page(9, f"""<div class="end"></div>
<div class="ec" style="top:150px"><img src="logo.png" style="width:330px"></div>
<div class="ec" style="top:470px"><span class="pill" style="display:inline-block">PRE-BOOKING OPEN</span></div>
<div class="ec" style="top:566px;font-size:92px;font-weight:800;letter-spacing:-.045em;line-height:1">Which one's<br><span style="font-weight:200;letter-spacing:-.02em">yours?</span></div>
<div class="ec" style="top:800px;font-size:17px;font-weight:700;letter-spacing:.5em">COMMENT &nbsp;G · BRUNO · NERO</div>
<div class="blk" style="top:880px"><div><div class="l1">PRE-BOOK FROM</div><div class="big">{PRICE("25,990")}</div><div class="l3">+ STAMP DUTY*</div></div>
<div class="r"><small>CALL OR TEXT</small><span>0434 137 393</span></div></div>
<div class="ec" style="top:1100px;font-size:24px;font-weight:300">Arriving <b style="font-weight:800;color:var(--or)">January</b> · Finance available*</div>
<div class="ec" style="top:1158px;left:120px;right:120px;font-size:13px;line-height:1.5;color:var(--w2)">*Pre-order prices plus stamp duty. A deposit locks the price before the car lands in Perth; the price rises on arrival. Finance subject to lender approval. Scenes digitally created; cars are our real stock.</div>""")
print("ok")
