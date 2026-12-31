"""Happy New Year 2027 posts, v2. Run: python -I "Ready Posts/2027 New Year/source/build_new_year.py"
Scenes come from Tools/yard_2027.py and Tools/water_beads_text.py. Edit wording and hours in BRANDS."""
import subprocess, pathlib
from PIL import Image
import numpy as np
H = pathlib.Path(__file__).resolve().parent; R = H.parents[2]; OUT = H.parent
uri = lambda p: pathlib.Path(p).as_uri()
def expose(src, k, lift):
    a = np.asarray(Image.open(src)).astype(float)/255; a = np.where(a <= .04045, a/12.92, ((a+.055)/1.055)**2.4)*k
    w = np.clip((a[..., 0]-1.9*np.maximum(a[..., 1], a[..., 2]))/(a[..., 0]+1e-6)*4, 0, 1)[..., None]   # only the orange cars
    a = a*(1+w*np.array([.95, .75, 0]))   # lift paint to brand orange
    a = np.where(a > .7, .7+.3*(1-np.exp(-(a-.7)/.3)), a); a = np.where(a <= .0031308, a*12.92, 1.055*a**(1/2.4)-.055)
    l = np.array(lift)/255; a = 1-(1-a)*(1-l)   # screen a touch of brand navy into the blacks
    p = H/(pathlib.Path(src).stem+"-graded.jpg"); Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8)).save(p, quality=95); return p
BRANDS = {
 "yard": dict(file="Monsoor-Motors-Happy-New-Year-2027-1080x1350", logo=R/"Monsoor Motors/Brand Kit/01 Logo/Monsoor-Logo-White.png", lw=370, lt=34, sub="",
   k=1.75, lift=(2, 6, 14), dy=0, acc="#FF5F15", hy=1006, line="IMPORT · BUY · SELL", hours="Mon–Fri 8am–6pm<br>Wed till 7pm · Sat 8am–1pm", site="monsoormotors.com.au<br>530 Albany Hwy, Victoria Park"),
 "bead": dict(file="Aureus-Detailing-Happy-New-Year-2027-1080x1350", logo=R/"Aureus Detailing/02 Logo/PNG/aureus-stacked-3d-chrome.png", lw=340, lt=16, sub="by Monsoor Motors Pty Ltd",
   k=1.9, lift=(4, 13, 27), dy=-34, acc="#00A8A8", hy=1062, line="CAR DETAILING IN PERTH", hours="Mon–Sat<br>8:30am–6pm", site="aureusdetailing.com.au<br>Mobile or workshop"),
}
for n, b in BRANDS.items():
    im = expose(H/f"{n}-render.png", b["k"], b["lift"])
    html = f"""<meta charset=utf-8><style>@font-face{{font-family:M;src:url('{uri(R/'Monsoor Motors/Brand Kit/00 Fonts/Montserrat-Variable.ttf')}');font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#061428;font-family:M;color:#F7F5F2;text-align:center}}body>*{{position:absolute;left:0;width:1080px}}
h1{{top:{b['hy']}px;font-weight:800;font-size:96px;letter-spacing:-2px;line-height:1;white-space:nowrap}}
.l{{top:{b['hy']+109}px;font-weight:700;font-size:26px;letter-spacing:7px;color:{b['acc']};text-indent:7px}}
.f{{left:70px;width:940px;bottom:40px;border-top:1px solid rgba(247,245,242,.28);padding-top:20px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;font-weight:500;font-size:21px;line-height:1.4}}
.f :first-child{{text-align:left}}.f :last-child{{text-align:right}}.f b{{font-weight:800;font-size:37px;letter-spacing:-.5px;white-space:nowrap}}
.s{{top:284px;font-size:21px;font-weight:500;letter-spacing:.5px}}</style>
<img src="{uri(im)}" style="top:{b['dy']}px;height:1350px"><div style="top:{b['hy']-90}px;height:500px;background:linear-gradient(transparent,rgba(5,16,34,.88) 38%)"></div>
<img src="{uri(b['logo'])}" style="width:{b['lw']}px;left:{540-b['lw']/2}px;top:{b['lt']}px">{f'<div class=s>{b["sub"]}</div>' if b['sub'] else ''}
<h1>HAPPY NEW YEAR</h1><div class=l>{b['line']}</div><div class=f><div>{b['hours']}</div><b>0434 137 393</b><div>{b['site']}</div></div>"""
    t = H/f"{n}.html"; t.write_text(html); x2 = H/f"{n}-x2.png"
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1350", "--virtual-time-budget=4000", f"--screenshot={x2}", uri(t)], check=True, capture_output=True, timeout=60)
    Image.open(x2).convert("RGB").resize((1080, 1350), Image.LANCZOS).save(OUT/(b["file"]+".png")); x2.unlink(); t.unlink(); im.unlink(); print(b["file"])
