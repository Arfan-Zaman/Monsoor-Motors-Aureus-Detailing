#!/opt/miniconda3/bin/python -I
"""Jeep Cherokee Limited 2012 carousel, typography style (Arfan, 16 Dec 2026):
only type on the photos, gradient-filled monster lettering, orange paint splashes.
No boxes, no gradient panels or overlays. Monsoor colours only, Montserrat 900.
7 slides, 1080x1350, rendered at 2x with headless Chrome."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PRICE = "8,980"
PHONE = "0434 137 393"

CSS = """
@font-face{font-family:M;src:url('Montserrat-Variable.ttf');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--w:#F7F5F2}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--w);font-family:M,sans-serif}
.w{position:relative;width:1080px;height:1350px;overflow:hidden}
.L{position:absolute;inset:0;background-size:cover;background-position:center}
.a{position:absolute;white-space:nowrap}
.sp{position:absolute;pointer-events:none}
/* gradient-filled type */
.gn{background:linear-gradient(178deg,#3A6AAE 0%,#1B3D6E 38%,#0F2747 62%,#081528 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.go{background:linear-gradient(178deg,#FFB27A 0%,#FF8A3D 26%,#FF5F15 58%,#D9480A 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.gw{background:linear-gradient(178deg,#FFFFFF 0%,#F7F5F2 45%,#C8CED8 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.sh{filter:drop-shadow(0 8px 18px rgba(8,21,40,.45))}
.shl{filter:drop-shadow(0 3px 8px rgba(8,21,40,.55))}
.mega{font-weight:900;letter-spacing:-.07em;line-height:.84;padding-right:.14em;margin-right:-.14em}
/* tight tracking makes the last glyph overhang its box; the padding keeps the gradient fill painting it */
.kick{font-size:22px;font-weight:800;letter-spacing:.42em}
.line{font-size:23px;font-weight:800;letter-spacing:.2em}
.line i{font-style:normal;color:var(--or);margin:0 12px}
.fine{font-size:13px;font-weight:600;letter-spacing:.05em}
"""


def sp(n, x, y, w, h, rot=0, op=1):
    """Orange paint splash, squashed into a horizontal swipe; only ever behind type, never on the car."""
    return f'<img class="sp" src="img/splash{n}.png" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);opacity:{op}">'


def logo(color="White", x=64, y=60, h=74, shadow=True):
    f = 'filter:drop-shadow(0 3px 10px rgba(8,21,40,.5));' if shadow else ''
    return f'<img class="a" src="Monsoor-Logo-Horizontal-{color}.png" style="left:{x}px;top:{y}px;height:{h}px;{f}">'


DOLLAR = '<span style="font-size:.42em;vertical-align:.95em;letter-spacing:0">$</span>'
SLIDES = []

# 1 COVER: giant CHEROKEE behind the car; price on an orange swipe
SLIDES.append(("01-Cover", f"""
<div class="L" style="background-image:url(img/a.jpg)"></div>
{logo('White')}
<div class="a kick gw shl" style="left:66px;top:208px">2012 · JEEP · LIMITED 4X4</div>
<div class="a mega gn" style="left:0;right:0;top:262px;text-align:center;font-size:190px;padding-right:.07em;padding-left:.07em">CHEROKEE</div>
<div class="L" style="background-image:url(img/a-car.png)"></div>
{sp(1, -60, 1030, 900, 320, -4)}
<div class="a mega gn" style="left:52px;top:1096px;font-size:176px">{DOLLAR}{PRICE}</div>
<div class="a kick gn" style="left:66px;top:1252px;font-size:18px">+ STAMP DUTY</div>
<div class="a mega gn" style="right:62px;top:1112px;text-align:right;font-size:50px;letter-spacing:-.02em">{PHONE}</div>
<div class="a line gn" style="right:64px;top:1186px;text-align:right;font-size:19px;line-height:1.7">AUTOMATIC<i>·</i>PETROL<br>141,900 KM</div>
<div class="a fine" style="right:64px;bottom:22px;color:var(--navy)"><b>530 Albany Hwy, Victoria Park</b> · MD32748 · Concept image of the actual car</div>
"""))

# 2 LIMITED
SLIDES.append(("02-Limited", f"""
<div class="L" style="background-image:url(img/b.jpg)"></div>
<div class="a mega gn" style="left:0;right:0;top:44px;text-align:center;font-size:236px;padding-right:.07em">LIMITED</div>
{sp(2, 250, 1112, 900, 260, 3)}
<div class="a mega gn" style="right:60px;top:1140px;text-align:right;font-size:112px">141,900<span style="font-size:.5em;letter-spacing:-.02em"> KM</span></div>
<div class="a line gn" style="right:64px;top:1258px;text-align:right;font-size:19px">AUTOMATIC<i>·</i>PETROL<i>·</i>4X4</div>
<div class="a fine" style="left:64px;bottom:22px;color:var(--navy)">Concept image of the actual car</div>
"""))

# 3 4X4
SLIDES.append(("03-4x4", f"""
<div class="L" style="background-image:url(img/c.jpg)"></div>
{sp(4, 290, 940, 840, 380, -3)}
<div class="a mega gn" style="right:44px;top:956px;font-size:286px">4X4</div>
<div class="a line gn" style="right:64px;top:1222px;text-align:right;font-size:19px">FOUR-WHEEL DRIVE<i>·</i>AUTOMATIC</div>
<div class="a fine gw shl" style="left:64px;bottom:22px">Concept image of the actual car</div>
"""))

# 4 CARPLAY (real interior photo)
SLIDES.append(("04-CarPlay", f"""
<div class="L" style="background-image:url(img/d.jpg);background-position:50% 50%"></div>
{sp(3, -70, 924, 1260, 284, 3)}
<div class="a mega gn" style="left:50px;top:986px;font-size:192px">CARPLAY</div>
<div class="a line gw shl" style="left:64px;top:1204px;font-size:19px;line-height:1.75">ANDROID AUTO<i>·</i>REVERSE CAMERA<br>BLUETOOTH<i>·</i>ELECTRIC LEATHER SEATS</div>
<div class="a fine gw shl" style="right:64px;bottom:22px">Real interior photo · the view through the glass is a concept</div>
"""))

# 5 FULL SERVICE HISTORY
SLIDES.append(("05-Service-History", f"""
<div class="L" style="background-image:url(img/f.jpg)"></div>
{sp(1, 170, 30, 960, 400, 6)}
<div class="a kick gn" style="right:66px;top:104px;text-align:right">FULL</div>
<div class="a mega gn" style="right:56px;top:144px;text-align:right;font-size:150px;line-height:.86">SERVICE<br>HISTORY</div>
<div class="a fine" style="right:64px;bottom:22px;color:var(--navy)">Concept image of the actual car</div>
"""))

# 6 TOWBAR
SLIDES.append(("06-Towbar", f"""
<div class="L" style="background-image:url(img/h.jpg)"></div>
{sp(2, -30, 8, 1130, 272, -3)}
<div class="a mega gn" style="left:0;right:0;top:46px;text-align:center;font-size:206px;padding-right:.07em">TOWBAR</div>
<div class="a line gn" style="right:64px;top:1252px;text-align:right;font-size:19px">READY TO TOW<i>·</i>4X4<i>·</i>AUTOMATIC</div>
<div class="a fine" style="right:64px;bottom:22px;color:var(--navy)">Concept image of the actual car</div>
"""))

# 7 END CARD: type and one splash only
SLIDES.append(("07-Call", f"""
{logo('Navy', 64, 64, 80, False)}
<div class="a kick gn" style="left:66px;top:214px">2012 · JEEP CHEROKEE · LIMITED 4X4</div>
{sp(3, -70, 420, 1220, 380, -3)}
<div class="a mega gn" style="left:44px;top:470px;font-size:296px">{DOLLAR}{PRICE}</div>
<div class="a kick gn" style="left:70px;top:770px;font-size:24px">+ STAMP DUTY</div>
<div class="a line gn" style="left:66px;top:842px;font-size:21px">AUTOMATIC<i>·</i>PETROL<i>·</i>141,900 KM<i>·</i>FULL SERVICE HISTORY</div>
<div class="a kick gn" style="left:66px;top:1000px">CALL OR TEXT</div>
<div class="a mega go" style="left:58px;top:1040px;font-size:118px;letter-spacing:-.04em">{PHONE}</div>
<div class="a fine" style="left:66px;top:1214px;color:var(--navy);line-height:1.6"><b style="font-weight:800">Monsoor Motors · 530 Albany Hwy, Victoria Park WA 6100</b> · Dealer licence MD32748 · Price plus stamp duty<br>Studio scenes are concept images of the actual vehicle; the interior is a real photo.</div>
"""))


def render(name, body):
    html = HERE / f"{name}.html"
    html.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="w">{body}</div></body></html>')
    png = OUT / f"{name}.png"
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--user-data-dir={td}/p", "--force-device-scale-factor=2", "--window-size=1080,1350",
                        "--virtual-time-budget=4000", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
    return png


if __name__ == "__main__":
    pngs = [render(n, b) for n, b in SLIDES]
    tw, th, pad = 540, 675, 14
    sheet = Image.new("RGB", (4 * tw + 5 * pad, 2 * th + 3 * pad), (247, 245, 242))
    for i, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (pad + (i % 4) * (tw + pad), pad + (i // 4) * (th + pad)))
    sheet.save(OUT / "00-Overview.jpg", quality=88)
    print("\n".join(str(p) for p in pngs))
