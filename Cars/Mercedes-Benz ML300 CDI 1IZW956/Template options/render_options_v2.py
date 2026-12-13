#!/opt/miniconda3/bin/python -I
"""Round 2 (13 Dec 2026): modern hero options with display fonts. 1080x1350 at 2x, headless Chrome."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
CAR = HERE.parent
ROOT = CAR.parents[1]
FD = ROOT / "Brand Kit/00 Fonts/Display (OFL)"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
LOGO_N = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-Navy.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PHOTO = CAR / "Generated/01_hero.jpg"
CUT = CAR / "Generated/01_hero_cutout.png"
N, O, W, INK = "#0F2747", "#FF5F15", "#F7F5F2", "#07111F"
def ff(name, file, w="400"):
    return f"@font-face{{font-family:{name};src:url('{(FD / file).as_uri()}');font-weight:{w}}}"
BASE = f"""<!doctype html><meta charset=utf-8><style>
{ff('BS','BigShoulders-Bold.ttf')}{ff('BG','BricolageGrotesque-Bold.ttf')}
{ff('IS','InstrumentSans-Regular.ttf','400')}{ff('IS','InstrumentSans-Bold.ttf','700')}
{ff('GM','GeistMono-Regular.ttf','400')}{ff('GM','GeistMono-Bold.ttf','700')}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{INK};font-family:IS;color:{W}}}
.a{{position:absolute}}
.m{{font-family:GM;font-size:17px;letter-spacing:.14em;text-transform:uppercase}}
.chip{{display:inline-flex;align-items:baseline;gap:10px;padding:13px 22px;border-radius:999px;border:1.5px solid rgba(247,245,242,.28);background:rgba(247,245,242,.07);backdrop-filter:blur(14px);font-weight:700;font-size:24px;white-space:nowrap}}
.chip span{{font-family:GM;font-weight:400;font-size:14px;letter-spacing:.12em;text-transform:uppercase;opacity:.7}}
</style>"""
tf = "transform:translateY(-70px) scale(1.1);transform-origin:540px 780px"
SPEC = [("187,409", "km"), ("3.0L V6", "turbo diesel"), ("Auto", "4MATIC"), ("6 month", "warranty")]
chips = "".join(f'<div class="chip">{a}<span>{b}</span></div>' for a, b in SPEC)

# D: EDITORIAL - full photo, tall condensed name behind the car, hairlines and mono labels
Dh = BASE + f"""
<img class="a" src="{PHOTO.as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(7,17,31,.72) 0%,rgba(7,17,31,.15) 26%,rgba(7,17,31,0) 45%)"></div>
<div class="a" style="left:0;right:0;top:118px;text-align:center;white-space:nowrap;font-family:BS;font-size:338px;line-height:.9;letter-spacing:-2px;color:{W}">ML 300</div>
<img class="a" src="{CUT.as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
<div class="a" style="left:0;right:0;top:900px;height:450px;background:linear-gradient(180deg,rgba(7,17,31,0) 0%,rgba(7,17,31,.92) 36%,{INK} 100%)"></div>
<img class="a" src="{LOGO.as_uri()}" style="left:56px;top:40px;height:84px">
<div class="a m" style="right:56px;top:58px;text-align:right;line-height:1.7">2009 Mercedes-Benz<br><span style="color:{O}">CDI · 4MATIC · Stock 109</span></div>
<div class="a m" style="left:56px;top:1030px;color:{O};font-size:14px">Price · excl. govt charges</div>
<div class="a" style="left:52px;top:1050px;font-family:BS;font-size:176px;line-height:1;letter-spacing:-2px">$10,990</div>
<div class="a" style="right:56px;top:1074px;background:{O};border-radius:999px;padding:20px 34px;text-align:center"><div class="m" style="font-size:14px;color:{INK};font-weight:700">Call or text</div><div style="font-family:BS;font-size:58px;line-height:1;margin-top:4px;color:{W}">0434 137 393</div></div>
<div class="a" style="left:56px;right:56px;top:1238px;display:flex;justify-content:space-between">{chips}</div>
<div class="a m" style="left:56px;right:56px;bottom:16px;display:flex;justify-content:space-between;font-size:12px;opacity:.6"><span>530 Albany Hwy, Victoria Park WA</span><span>monsoormotors.com.au · MD32748</span></div>
"""

# E: BENTO - warm white page, rounded tiles
def tile(x, y, w, h, bg, inner, extra=""):
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:40px;background:{bg};overflow:hidden;{extra}">{inner}</div>'
small = lambda a, b: f'<div style="padding:26px 28px"><div class="m" style="font-size:13px;color:{N};opacity:.6">{b}</div><div style="font-family:BG;font-size:44px;letter-spacing:-2px;color:{N};margin-top:12px;line-height:1;white-space:nowrap">{a}</div></div>'
Eh = BASE.replace(f"background:{INK};font-family:IS;color:{W}", f"background:{W};font-family:IS;color:{N}") + f"""
<img class="a" src="{LOGO_N.as_uri()}" style="left:48px;top:36px;height:80px">
<div class="a m" style="right:48px;top:52px;text-align:right;line-height:1.7;color:{N}">2009 Mercedes-Benz<br><span style="color:{O}">Stock 109 · Victoria Park</span></div>
{tile(40,140,1000,690,'#2a2f36',f'<img src="{PHOTO.as_uri()}" style="position:absolute;width:1120px;left:-60px;top:-430px"><div class="a" style="left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,rgba(7,17,31,.7),rgba(7,17,31,0))"></div><div class="a" style="left:36px;top:18px;font-family:BG;font-size:120px;letter-spacing:-6px;color:{W};line-height:1">ML 300 CDI</div><div class="a m" style="left:42px;top:150px;color:{W};opacity:.85">4MATIC · turbo diesel SUV</div>')}
{tile(40,850,610,250,O,f'<div style="padding:26px 34px"><div class="m" style="font-size:14px;color:{INK};font-weight:700">Price · excl. govt charges</div><div style="font-family:BG;font-size:158px;letter-spacing:-9px;color:{W};line-height:1;margin-top:2px">$10,990</div></div>')}
{tile(670,850,370,250,N,f'<div style="padding:30px 32px"><div class="m" style="font-size:14px;color:{O};font-weight:700">Call or text</div><div style="font-family:BG;font-size:74px;letter-spacing:-3px;color:{W};line-height:.98;margin-top:14px">0434<br>137 393</div></div>')}
{tile(40,1120,235,150,'#fff',small('187,409','km'),'box-shadow:0 0 0 1.5px rgba(15,39,71,.12)')}
{tile(295,1120,235,150,'#fff',small('3.0L V6','turbo diesel'),'box-shadow:0 0 0 1.5px rgba(15,39,71,.12)')}
{tile(550,1120,235,150,'#fff',small('Auto','4MATIC'),'box-shadow:0 0 0 1.5px rgba(15,39,71,.12)')}
{tile(805,1120,235,150,'#fff',small('6 month','warranty'),'box-shadow:0 0 0 1.5px rgba(15,39,71,.12)')}
<div class="a m" style="left:48px;right:48px;bottom:26px;display:flex;justify-content:space-between;font-size:13px;color:{N};opacity:.65"><span>530 Albany Hwy, Victoria Park WA 6100</span><span>monsoormotors.com.au · MV Dealer Licence MD32748</span></div>
"""

# F: NIGHT GLASS - dark stage, orange glow, outlined name, frosted panel
Fh = BASE + f"""
<div class="a" style="inset:0;background:radial-gradient(760px 520px at 56% 52%,rgba(255,95,21,.85) 0%,rgba(255,95,21,.28) 45%,rgba(7,17,31,0) 70%),linear-gradient(180deg,#0b1a30,{INK})"></div>
<div class="a" style="left:0;right:0;top:128px;text-align:center;white-space:nowrap;font-family:BS;font-size:338px;line-height:.9;letter-spacing:-2px;color:transparent;-webkit-text-stroke:3px rgba(247,245,242,.55)">ML 300</div>
<div class="a" style="left:150px;right:150px;top:935px;height:60px;background:radial-gradient(closest-side,rgba(0,0,0,.75),transparent)"></div>
<img class="a" src="{CUT.as_uri()}" style="left:0;top:0;width:1080px;height:1350px;transform:translateY(-118px) scale(1.0);transform-origin:540px 780px">
<img class="a" src="{LOGO.as_uri()}" style="left:56px;top:40px;height:84px">
<div class="a m" style="right:56px;top:58px;text-align:right;line-height:1.7">2009 Mercedes-Benz<br><span style="color:{O}">CDI · 4MATIC · Stock 109</span></div>
<div class="a" style="left:40px;right:40px;top:1046px;height:258px;border-radius:40px;background:rgba(247,245,242,.08);border:1.5px solid rgba(247,245,242,.22);backdrop-filter:blur(26px)"></div>
<div class="a m" style="left:78px;top:1070px;color:{O};font-size:13px">Price · excl. govt charges</div>
<div class="a" style="left:74px;top:1088px;font-family:BS;font-size:132px;line-height:1;letter-spacing:-1px">$10,990</div>
<div class="a" style="right:72px;top:1080px;background:{O};border-radius:999px;padding:18px 32px;text-align:center"><div class="m" style="font-size:13px;color:{INK};font-weight:700">Call or text</div><div style="font-family:BS;font-size:54px;line-height:1;margin-top:4px">0434 137 393</div></div>
<div class="a" style="left:72px;right:72px;top:1232px;display:flex;justify-content:space-between;transform:scale(.94);transform-origin:50% 50%">{chips}</div>
<div class="a m" style="left:56px;right:56px;bottom:14px;display:flex;justify-content:space-between;font-size:12px;opacity:.6"><span>530 Albany Hwy, Victoria Park WA</span><span>monsoormotors.com.au · MD32748</span></div>
"""
outs = []
with tempfile.TemporaryDirectory() as td:
    for name, html in (("D", Dh), ("E", Eh), ("F", Fh)):
        h = Path(td) / f"{name}.html"; h.write_text(html); png = Path(td) / f"{name}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--force-device-scale-factor=2", "--window-size=1080,1350", f"--screenshot={png}", h.as_uri()],
                       check=True, capture_output=True)
        out = HERE / f"option_{name}.jpg"; Image.open(png).convert("RGB").save(out, quality=93); outs.append(out)
sheet = Image.new("RGB", (1080 * 3 + 40, 1350), "white")
for i, o in enumerate(outs): sheet.paste(Image.open(o).resize((1080, 1350)), (i * 1100, 0))
sheet.save(HERE / "options_D_E_F.jpg", quality=90); print("done")
