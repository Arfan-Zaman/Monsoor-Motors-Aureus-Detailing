#!/opt/miniconda3/bin/python -I
"""Three bold hero template options for the owner's pick (13 Dec 2026). Renders 1080x1350 at 2x with headless Chrome."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
CAR = HERE.parent
ROOT = CAR.parents[1]
FONT = ROOT / "Brand Kit/00 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PHOTO = CAR / "Generated/01_hero.jpg"
CUT = CAR / "Generated/01_hero_cutout.png"
N, O, W = "#0F2747", "#FF5F15", "#F7F5F2"

tight = HERE / "_cutout_tight.png"
im = Image.open(CUT); im.crop(im.getbbox()).save(tight)

BASE = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;src:url('{FONT.as_uri()}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:M;position:relative;background:{N}}}
.a{{position:absolute}} .caps{{text-transform:uppercase;letter-spacing:.32em;font-weight:800;font-size:20px}}
.stats{{left:60px;right:60px;display:flex;justify-content:space-between}}
.st b{{display:block;font-weight:900;font-size:40px;letter-spacing:-.5px;line-height:1}}
.st i{{font-style:normal;font-weight:800;font-size:15px;letter-spacing:.28em;text-transform:uppercase;opacity:.75;display:block;margin-top:8px}}
.foot{{left:60px;right:60px;bottom:34px;display:flex;justify-content:space-between;font-weight:600;font-size:17px;opacity:.8}}
</style>"""
STATS = [("187,409", "km"), ("3.0L V6", "turbo diesel"), ("Auto", "4MATIC AWD"), ("6 month", "warranty")]
def stats(color):
    return "".join(f'<div class="st" style="color:{color}"><b>{a}</b><i>{b}</i></div>' for a, b in STATS)
FOOT = "<span>530 Albany Highway, Victoria Park WA 6100</span><span>monsoormotors.com.au · MV Dealer Licence MD32748</span>"

# A: POWER SLAB - navy stage, giant name, car bursting over a slanted orange price slab
A = BASE + f"""
<div class="a" style="inset:0;background:radial-gradient(900px 620px at 50% 46%,#1d4278 0%,{N} 62%,#081830 100%)"></div>
<div class="a" style="left:-80px;right:-80px;top:905px;height:560px;background:{O};transform:skewY(-5deg)"></div>
<div class="a" style="left:-80px;right:-80px;top:893px;height:10px;background:{W};transform:skewY(-5deg)"></div>
<img class="a" src="{LOGO.as_uri()}" style="left:60px;top:44px;height:92px">
<div class="a caps" style="right:60px;top:74px;color:{W}">2009 <span style="color:{O}">Mercedes-Benz</span></div>
<div class="a" style="left:0;right:0;top:150px;text-align:center;font-weight:900;font-size:268px;letter-spacing:-12px;line-height:1;color:{W}">ML 300</div>
<div class="a caps" style="left:0;right:0;top:418px;text-align:center;color:{O};font-size:26px;letter-spacing:.5em">CDI · 4MATIC · Turbo Diesel</div>
<div class="a" style="left:110px;right:110px;top:905px;height:70px;background:radial-gradient(closest-side,rgba(0,0,0,.55),transparent)"></div>
<img class="a" src="{tight.as_uri()}" style="left:105px;width:870px;top:462px">
<div class="a" style="left:60px;top:1012px;font-weight:900;font-size:150px;letter-spacing:-7px;line-height:1;color:{N}">$10,990</div>
<div class="a caps" style="left:66px;top:1160px;color:{N};font-size:16px">Excl. govt charges</div>
<div class="a" style="right:60px;top:1040px;text-align:right;color:{W}"><div class="caps" style="font-size:17px;color:{N}">Call or text</div><div style="font-weight:900;font-size:46px;letter-spacing:-1px;margin-top:6px">0434 137 393</div></div>
<div class="a stats" style="top:1212px">{stats(N)}</div>
<div class="a foot" style="color:{N};opacity:1;font-weight:700;bottom:26px">{FOOT}</div>
"""

# B: BEHIND THE CAR - real studio photo full-bleed, giant name sits on the wall behind the car, dark glass price bar
tf = "transform:translateY(-100px) scale(1.08);transform-origin:540px 780px"
B = BASE + f"""
<img class="a" src="{PHOTO.as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(15,39,71,.55) 0%,rgba(15,39,71,0) 30%)"></div>
<div class="a" style="left:0;right:0;top:112px;text-align:center;font-weight:900;font-size:262px;letter-spacing:-12px;line-height:1;color:{O}">ML 300</div>
<img class="a" src="{CUT.as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
<div class="a" style="left:0;right:0;top:880px;height:470px;background:linear-gradient(180deg,rgba(8,24,48,0) 0%,rgba(8,24,48,.94) 34%,#081830 100%)"></div>
<img class="a" src="{LOGO.as_uri()}" style="left:60px;top:44px;height:92px">
<div class="a caps" style="right:60px;top:74px;color:{W}">2009 Mercedes-Benz · CDI 4MATIC</div>
<div class="a" style="left:60px;top:1024px;font-weight:900;font-size:146px;letter-spacing:-7px;line-height:1;color:{W}">$10,990</div>
<div class="a caps" style="left:66px;top:1176px;color:{W};font-size:15px;opacity:.75">Excl. govt charges</div>
<div class="a" style="right:60px;top:1044px;background:{O};color:{W};padding:14px 24px 16px;border-radius:14px;text-align:right"><div class="caps" style="font-size:14px">Call or text</div><div style="font-weight:900;font-size:40px;letter-spacing:-1px;margin-top:4px">0434 137 393</div></div>
<div class="a" style="left:60px;right:60px;top:1212px;height:2px;background:{O}"></div>
<div class="a stats" style="top:1232px">{stats(W)}</div>
<div class="a foot" style="color:{W};bottom:22px;font-size:15px">{FOOT}</div>
"""

# C: WEEKLY PRICE - orange stage, the per-week figure is the headline, car over a navy base
C = BASE + f"""
<div class="a" style="inset:0;background:radial-gradient(820px 560px at 50% 40%,#ff8a3d 0%,{O} 60%,#e04c08 100%)"></div>
<div class="a" style="left:0;right:0;top:1010px;bottom:0;background:{N}"></div>
<div class="a" style="left:0;right:0;top:1004px;height:6px;background:{W}"></div>
<img class="a" src="{LOGO.as_uri()}" style="left:60px;top:44px;height:92px">
<div class="a caps" style="right:60px;top:74px;color:{N}">2009 Mercedes-Benz <span style="color:{W}">ML 300 CDI</span></div>
<div class="a caps" style="left:64px;top:186px;color:{N};font-size:26px;letter-spacing:.4em">Finance from</div>
<div class="a" style="left:52px;top:214px;font-weight:900;font-size:330px;letter-spacing:-18px;line-height:1;color:{W}">$53</div>
<div class="a" style="left:640px;top:330px;font-weight:900;font-size:88px;letter-spacing:-3px;line-height:.95;color:{N}">PER<br>WEEK*</div>
<div class="a" style="left:150px;right:150px;top:968px;height:60px;background:radial-gradient(closest-side,rgba(0,0,0,.5),transparent)"></div>
<img class="a" src="{tight.as_uri()}" style="left:110px;width:860px;top:486px">
<div class="a" style="left:60px;top:1052px;color:{W}"><div class="caps" style="font-size:16px;color:{O}">Or buy it for</div><div style="font-weight:900;font-size:92px;letter-spacing:-4px;line-height:1;margin-top:6px">$10,990</div></div>
<div class="a" style="right:60px;top:1052px;text-align:right;color:{W}"><div class="caps" style="font-size:16px;color:{O}">Call or text</div><div style="font-weight:900;font-size:50px;letter-spacing:-1px;margin-top:14px">0434 137 393</div></div>
<div class="a stats" style="top:1196px">{stats(W)}</div>
<div class="a foot" style="color:{W};bottom:22px;font-size:14px"><span>*Conditions apply. Price excl. govt charges.</span><span>530 Albany Hwy, Victoria Park · MV Dealer Licence MD32748</span></div>
"""

outs = []
with tempfile.TemporaryDirectory() as td:
    for name, html in (("A", A), ("B", B), ("C", C)):
        h = Path(td) / f"{name}.html"; h.write_text(html)
        png = Path(td) / f"{name}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--force-device-scale-factor=2", "--window-size=1080,1350", f"--screenshot={png}", h.as_uri()],
                       check=True, capture_output=True)
        out = HERE / f"option_{name}.jpg"; Image.open(png).convert("RGB").save(out, quality=93); outs.append(out)
ims = [Image.open(o).resize((1080, 1350)) for o in outs]
sheet = Image.new("RGB", (1080 * 3 + 40, 1350), "white")
for i, im in enumerate(ims): sheet.paste(im, (i * 1100, 0))
sheet.save(HERE / "options_A_B_C.jpg", quality=90)
print("done")
