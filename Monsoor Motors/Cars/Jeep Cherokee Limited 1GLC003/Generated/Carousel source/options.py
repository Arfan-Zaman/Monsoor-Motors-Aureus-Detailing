#!/opt/miniconda3/bin/python -I
"""Jeep Cherokee Limited 2012 carousel: two cover-style options for Arfan to pick from.
1080x1350, rendered at 2x with headless Chrome. Monsoor colours only, Montserrat at heavy weights."""
import subprocess, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "options"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

BASE = """
@font-face{font-family:M;src:url('Montserrat-Variable.ttf');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0F2747;--navyD:#0A1B33;--or:#FF5F15;--orD:#E24E0C;--w:#F7F5F2}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--navyD);font-family:M,sans-serif}
.w{position:relative;width:1080px;height:1350px;overflow:hidden}
.L{position:absolute;inset:0;background-size:cover;background-position:center}
.foot{position:absolute;left:0;right:0;bottom:0;height:58px;background:var(--navyD);display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-size:13px;font-weight:600;letter-spacing:.06em;color:rgba(247,245,242,.72)}
.foot b{color:var(--w);font-weight:800}
"""

# Option 1: giant navy CHEROKEE behind the car (car cut out and layered on top of the type)
OPT1 = """
.k{position:absolute;left:64px;top:214px;font-size:22px;font-weight:800;letter-spacing:.4em;color:var(--w);background:var(--navy);padding:12px 14px 12px 20px;border-radius:6px}
.k i{font-style:normal;color:var(--or)}
.big{position:absolute;left:0;right:0;top:282px;text-align:center;font-size:186px;font-weight:900;letter-spacing:-.07em;line-height:1;color:var(--navy);padding-right:.07em}
.logo{position:absolute;left:64px;top:62px;height:96px;background:var(--w);padding:14px 22px;border-radius:12px;box-shadow:0 10px 26px rgba(10,27,51,.22)}
.tag{position:absolute;right:64px;top:84px;background:var(--navy);color:var(--w);font-size:17px;font-weight:800;letter-spacing:.3em;padding:14px 18px 14px 24px;border-radius:8px}
.facts{position:absolute;left:64px;right:64px;top:1018px;display:flex;gap:10px}
.facts span{flex:1;text-align:center;background:rgba(10,27,51,.88);color:var(--w);font-size:19px;font-weight:800;letter-spacing:.14em;padding:16px 0;border-radius:8px}
.price{position:absolute;left:64px;right:64px;top:1092px;height:176px;background:var(--or);border-radius:14px;box-shadow:12px 12px 0 var(--navyD);display:flex;align-items:center;justify-content:space-between;padding:0 40px 0 36px;color:var(--navyD)}
.price .p{font-size:150px;font-weight:900;letter-spacing:-.06em;line-height:1}
.price .p sup{font-size:.4em;vertical-align:1.05em;margin-right:6px}
.price .c{text-align:right}
.price .c small{display:block;font-size:14px;font-weight:800;letter-spacing:.36em}
.price .c b{display:block;font-size:38px;font-weight:900;letter-spacing:-.01em;margin-top:6px}
"""
BODY1 = """
<div class="L" style="background-image:url(img/a.jpg)"></div>
<div class="k">2012 · JEEP · <i>LIMITED 4X4</i></div>
<div class="big">CHEROKEE</div>
<div class="L" style="background-image:url(img/a-car.png)"></div>
<img class="logo" src="Monsoor-Logo-Horizontal-Navy.png">
<div class="tag">FOR SALE</div>
<div class="facts"><span>AUTOMATIC</span><span>PETROL</span><span>141,900 KM</span></div>
<div class="price"><div class="p"><sup>$</sup>8,980</div><div class="c"><small>CALL OR TEXT</small><b>0434 137 393</b></div></div>
<div class="foot"><span><b>530 Albany Hwy, Victoria Park</b> · MD32748</span><span>Concept image of the actual car</span></div>
"""

# Option 2: navy panel, stacked monster type over the photo edge, orange price stamp
OPT2 = """
.shade{position:absolute;left:0;right:0;top:640px;bottom:0;background:linear-gradient(180deg,rgba(10,27,51,0) 0,rgba(10,27,51,.86) 26%,var(--navyD) 44%)}
.logo{position:absolute;left:64px;top:60px;height:96px;background:var(--w);padding:14px 22px;border-radius:12px;box-shadow:0 10px 26px rgba(10,27,51,.22)}
.y{position:absolute;left:58px;top:760px;font-size:44px;font-weight:300;letter-spacing:.02em;color:var(--w)}
.y b{font-weight:900;color:var(--or)}
.big1{position:absolute;left:50px;top:806px;font-size:236px;font-weight:900;letter-spacing:-.07em;line-height:.86;color:var(--w)}
.big2{position:absolute;left:54px;top:1004px;font-size:150px;font-weight:900;letter-spacing:-.06em;line-height:.9;color:var(--or)}
.stamp{position:absolute;right:60px;top:600px;width:250px;height:250px;border-radius:50%;background:var(--or);color:var(--navyD);display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg);box-shadow:0 18px 40px rgba(255,95,21,.35)}
.stamp small{font-size:15px;font-weight:800;letter-spacing:.34em}
.stamp b{font-size:80px;font-weight:900;letter-spacing:-.06em;line-height:1;margin-top:4px}
.stamp b sup{font-size:.42em;vertical-align:.95em}
.row{position:absolute;left:64px;right:64px;top:1180px;display:flex;justify-content:space-between;align-items:center;color:var(--w)}
.row .f{font-size:20px;font-weight:800;letter-spacing:.2em}
.row .f i{font-style:normal;color:var(--or);margin:0 10px}
.row .t{font-size:34px;font-weight:900}
"""
BODY2 = """
<div class="L" style="background-image:url(img/a.jpg);background-position:50% 30%;background-size:1080px 1350px;top:-120px"></div>
<div class="shade"></div>
<img class="logo" src="Monsoor-Logo-Horizontal-Navy.png">
<div class="y">2012 · <b>LIMITED 4X4</b></div>
<div class="big1">JEEP</div>
<div class="big2">CHEROKEE</div>
<div class="stamp"><small>ONLY</small><b><sup>$</sup>8,980</b></div>
<div class="row"><span class="f">AUTOMATIC<i>·</i>PETROL<i>·</i>141,900 KM</span><span class="t">0434 137 393</span></div>
<div class="foot"><span><b>530 Albany Hwy, Victoria Park</b> · MD32748</span><span>Concept image of the actual car</span></div>
"""


def render(name, css, body):
    html = HERE / f"{name}.html"
    html.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body><div class="w">{body}</div></body></html>')
    OUT.mkdir(exist_ok=True)
    png = OUT / f"{name}.png"
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--user-data-dir={td}/p", "--force-device-scale-factor=2", "--window-size=1080,1350",
                        "--virtual-time-budget=4000", f"--screenshot={png}", html.as_uri()],
                       check=True, capture_output=True)
    print(png)


if __name__ == "__main__":
    render("Option-1-Behind-the-car", OPT1, BODY1)
    render("Option-2-Navy-panel", OPT2, BODY2)
