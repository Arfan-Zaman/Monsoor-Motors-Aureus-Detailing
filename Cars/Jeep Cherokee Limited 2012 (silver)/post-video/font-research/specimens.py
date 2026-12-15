#!/opt/miniconda3/bin/python -I
"""Font research for the Jeep post video: the same three slides (cover, LIMITED, end card) set in five display faces.
Heroes and numbers change font; kickers, lines and fine print stay Montserrat (the brand font).
Web fonts load from the Google Fonts CSS API for this preview only; the chosen face gets downloaded for the build."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
IMG = HERE.parent / "assets" / "img"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LOCAL = "/Users/mdarfanuzzaman/.claude/skills/canvas-design/canvas-fonts"
MONT = (HERE.parent / "assets" / "fonts" / "Montserrat-Variable.ttf").as_uri()

FONTS = {
    "0-Montserrat": dict(name="Montserrat Black (now)", face=f"@font-face{{font-family:H;src:url('{MONT}');font-weight:100 900}}",
                         css="font-family:H;font-weight:900;letter-spacing:-.045em", link=""),
    "1-Boldonse": dict(name="Boldonse (tall poster)", face=f"@font-face{{font-family:H;src:url('{LOCAL}/Boldonse-Regular.ttf')}}",
                       css="font-family:H;font-weight:400;letter-spacing:-.02em", link=""),
    "2-Archivo": dict(name="Archivo Expanded (engineered)", face="",
                      css="font-family:'Archivo';font-weight:900;font-stretch:125%;letter-spacing:-.03em",
                      link="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@125,900&display=block"),
    "3-Stencil": dict(name="Big Shoulders Stencil (cast)", face="",
                      css="font-family:'Big Shoulders Stencil Display','Big Shoulders Stencil';font-weight:900;letter-spacing:-.01em",
                      link="https://fonts.googleapis.com/css2?family=Big+Shoulders+Stencil+Display:wght@900&display=block"),
    "4-Anybody": dict(name="Anybody, width 150 (breaks out)", face="",
                      css="font-family:'Anybody';font-weight:900;font-stretch:150%;letter-spacing:-.03em",
                      link="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,900&display=block"),
    "5-Saira": dict(name="Saira Expanded (machined)", face="",
                    css="font-family:'Saira';font-weight:900;font-stretch:125%;letter-spacing:-.02em",
                    link="https://fonts.googleapis.com/css2?family=Saira:wdth,wght@125,900&display=block"),
}

BASE = f"""
@font-face{{font-family:M;src:url('{MONT}');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:#F7F5F2;font-family:M,sans-serif}}
.L{{position:absolute;inset:0;background-size:cover;background-position:center}}
.a{{position:absolute;white-space:nowrap}}
.gn{{background:linear-gradient(178deg,#3A6AAE 0%,#1B3D6E 38%,#0F2747 62%,#081528 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.go{{background:linear-gradient(178deg,#FFB27A 0%,#FF8A3D 26%,#FF5F15 58%,#D9480A 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.gw{{background:linear-gradient(178deg,#FFFFFF 0%,#F7F5F2 45%,#C8CED8 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.shl{{filter:drop-shadow(0 3px 8px rgba(8,21,40,.6))}}
.cs{{filter:drop-shadow(0 12px 22px rgba(8,21,40,.30))}}
.hero{{line-height:.86;padding:.16em .12em .16em .04em;margin:-.16em -.12em -.16em 0;display:inline-block}}
.kick{{font-size:26px;font-weight:800;letter-spacing:.3em}}
.line{{font-size:28px;font-weight:800;letter-spacing:.13em}}
.line i{{font-style:normal;color:#FF5F15;margin:0 12px}} .nd i{{color:#0F2747}}
.fine{{font-size:24px;font-weight:600}}
.sp{{position:absolute}}
"""
# fit each .fit element to its data-w width (after the web font has loaded)
FIT = """<script>
function fit(){document.querySelectorAll('.fit').forEach(e=>{const w=+e.dataset.w,h=+e.dataset.h;let s=200;e.style.fontSize=s+'px';
 const r=e.getBoundingClientRect().width;e.style.fontSize=Math.min(s*w/r,h/0.86).toFixed(1)+'px';});}
document.fonts.ready.then(()=>{fit();document.body.dataset.ok=1;});
</script>"""


def slides(h):
    sp = lambda n, x, y, w, hh, r: f'<img class="sp" src="{(IMG / f"splash{n}.png").as_uri()}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;transform:rotate({r}deg)">'
    return {
        "cover": f"""
<div class="L" style="background-image:url({(IMG / 'plate-a.jpg').as_uri()})"></div>
<img class="a" src="{(IMG / 'Monsoor-Logo-Horizontal-White.png').as_uri()}" style="left:64px;top:62px;height:74px;filter:drop-shadow(0 3px 10px rgba(8,21,40,.5))">
<div class="a kick gw shl" style="left:66px;top:206px">2012 · JEEP · LIMITED 4X4</div>
<div class="a cs" style="left:0;right:0;top:258px;text-align:center"><span class="hero gn fit" data-w="1000" data-h="190" style="{h}">CHEROKEE</span></div>
<div class="L" style="background-image:url({(IMG / 'plate-a-car.png').as_uri()})"></div>
{sp(1, -60, 1014, 900, 320, -4)}
<div class="a cs" style="left:52px;top:1092px"><span class="hero gn fit" data-w="560" data-h="150" style="{h}">$8,980</span></div>
<div class="a kick gn" style="left:66px;top:1252px">+ STAMP DUTY</div>
<div class="a fine gn" style="right:64px;top:1180px;text-align:right;line-height:1.4"><b>MD32748</b> · Concept image<br>of the actual car</div>""",
        "limited": f"""
<div class="L" style="background-image:url({(IMG / 'plate-b.jpg').as_uri()})"></div>
<div class="a cs" style="left:0;right:0;top:44px;text-align:center"><span class="hero gn fit" data-w="1010" data-h="230" style="{h}">LIMITED</span></div>
{sp(2, 250, 1052, 900, 260, 3)}
<div class="a cs" style="right:60px;top:1084px;text-align:right"><span class="hero gn fit" data-w="560" data-h="100" style="{h};font-variant-numeric:tabular-nums">141,900 KM</span></div>
<div class="a line gn nd" style="right:64px;top:1206px">AUTOMATIC<i>·</i>PETROL<i>·</i>4X4</div>
<div class="a fine gn" style="left:64px;top:1288px">Concept image of the actual car</div>""",
        "end": f"""
<img class="a" src="{(IMG / 'Monsoor-Logo-Horizontal-Navy.png').as_uri()}" style="left:64px;top:64px;height:80px">
<div class="a kick gn" style="left:66px;top:212px">2012 · JEEP CHEROKEE · LIMITED 4X4</div>
{sp(3, -70, 400, 1220, 380, -3)}
<div class="a cs" style="left:50px;top:456px"><span class="hero gn fit" data-w="900" data-h="250" style="{h}">$8,980</span></div>
<div class="a kick gn" style="left:70px;top:748px">+ STAMP DUTY</div>
<div class="a line gn" style="left:66px;top:812px">AUTOMATIC<i>·</i>PETROL<i>·</i>141,900 KM</div>
<div class="a line gn" style="left:66px;top:856px">FULL SERVICE HISTORY<i>·</i>TOWBAR</div>
<div class="a kick gn" style="left:66px;top:946px">CALL OR TEXT</div>
<div class="a" style="left:58px;top:990px"><span class="hero go fit" data-w="760" data-h="104" style="{h}">0434 137 393</span></div>
<div class="a fine gn" style="left:66px;top:1132px;line-height:1.5"><b>Monsoor Motors · 530 Albany Hwy, Victoria Park WA 6100</b><br>MD32748 · Price plus stamp duty · Concept images of the actual car</div>""",
    }


def render(key, f):
    out = {}
    for sid, body in slides(f["css"]).items():
        link = f'<link rel="stylesheet" href="{f["link"]}">' if f["link"] else ""
        html = HERE / "html" / f"{key}-{sid}.html"
        html.parent.mkdir(exist_ok=True)
        html.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8">{link}<style>{BASE}{f["face"]}</style></head><body>{body}{FIT}</body></html>')
        png = HERE / "png" / f"{key}-{sid}.png"
        png.parent.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            f"--user-data-dir={td}/p", "--window-size=1080,1350", "--virtual-time-budget=8000",
                            f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
        out[sid] = png
    return out


if __name__ == "__main__":
    shots = {k: render(k, f) for k, f in FONTS.items()}
    tw, th, pad, lab = 432, 540, 12, 430
    title = ImageFont.truetype(str(HERE.parent / "assets/fonts/Montserrat-Variable.ttf"), 30); title.set_variation_by_axes([800])
    sheet = Image.new("RGB", (lab + 3 * (tw + pad) + pad, len(FONTS) * (th + pad) + pad), (15, 39, 71))
    d = ImageDraw.Draw(sheet)
    for r, (k, f) in enumerate(FONTS.items()):
        y = pad + r * (th + pad)
        words = f["name"].replace(" (", "\n(").split("\n")
        d.multiline_text((pad + 6, y + 14), "\n".join([k.split("-")[0] + ".  " + words[0]] + words[1:]), fill=(247, 245, 242), font=title, spacing=10)
        for c, sid in enumerate(("cover", "limited", "end")):
            im = Image.open(shots[k][sid]).convert("RGB").resize((tw, th), Image.LANCZOS)
            sheet.paste(im, (lab + c * (tw + pad), y))
    sheet.save(HERE / "font-options.jpg", quality=88)
    print(sheet.size)
