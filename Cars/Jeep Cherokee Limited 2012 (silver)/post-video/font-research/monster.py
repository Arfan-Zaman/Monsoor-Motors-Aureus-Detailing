#!/opt/miniconda3/bin/python -I
"""Monster type study: the fattest open-licence faces at monster scale on the real slides.
Monster rules tested: one word fills the frame edge to edge (a slight bleed is allowed), the car sits IN FRONT of the
word wherever the photo allows (depth), the price is the biggest thing on the end card, tight leading, nothing polite.
Small text stays Montserrat. Web fonts load from the Google Fonts CSS API for this preview only."""
import importlib.util, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("specimens", HERE / "specimens.py")
S = importlib.util.module_from_spec(_s); _s.loader.exec_module(S)
IMG, CHROME, BASE, FIT = S.IMG, S.CHROME, S.BASE, S.FIT
CUT = HERE / "png" / "plate-b-car.png"  # car cut out of the LIMITED plate, so the word can sit behind it

G = "https://fonts.googleapis.com/css2?family="
FONTS = {
    "m1-MonaSans": dict(name="Mona Sans Expanded Black", css="font-family:'Mona Sans';font-weight:900;font-stretch:125%;letter-spacing:-.035em",
                        link=G + "Mona+Sans:wdth,wght@125,900&display=block"),
    "m2-Unbounded": dict(name="Unbounded Black", css="font-family:'Unbounded';font-weight:900;letter-spacing:-.04em",
                         link=G + "Unbounded:wght@900&display=block"),
    "m3-Dela": dict(name="Dela Gothic One", css="font-family:'Dela Gothic One';letter-spacing:-.02em",
                    link=G + "Dela+Gothic+One&display=block"),
    "m4-Climate": dict(name="Climate Crisis (fattest)", css="font-family:'Climate Crisis';letter-spacing:-.01em",
                       link=G + "Climate+Crisis&display=block"),
    "m5-BigShoulders": dict(name="Big Shoulders Black (tall)", css="font-family:'Big Shoulders Display','Big Shoulders';font-weight:900;letter-spacing:-.01em",
                            link=G + "Big+Shoulders+Display:wght@900&display=block"),
    "m6-Anybody": dict(name="Anybody Black, width 115", css="font-family:'Anybody';font-weight:900;font-stretch:115%;letter-spacing:-.035em",
                       link=G + "Anybody:wdth,wght@50..150,900&display=block"),
}


def car_cutout():
    """BiRefNet cut-out of the car from plate-b, reused from the house tool if it is not made yet"""
    if CUT.exists():
        return
    tool = Path("/Users/mdarfanuzzaman/Documents/Monsoor Motors PTY LTD/Monsoor Motors/Tools/car_mask_hi.py")
    mask = HERE / "png" / "plate-b-mask.png"
    subprocess.run(["/opt/miniconda3/bin/python", "-I", str(tool), str(IMG / "plate-b.jpg"), str(mask), "200,1960", "560,2330"], check=True,
                   env={"U2NET_HOME": str(Path.home() / ".rembg/models/birefnet-general"), "PATH": "/usr/bin:/bin:/opt/miniconda3/bin",
                        "HOME": str(Path.home())})
    im = Image.open(IMG / "plate-b.jpg").convert("RGBA")
    im.putalpha(Image.open(mask).convert("L"))
    im.save(CUT)


def slides(h):
    sp = lambda n, x, y, w, hh, r: f'<img class="sp" src="{(IMG / f"splash{n}.png").as_uri()}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;transform:rotate({r}deg)">'
    car_b = f'<div class="L" style="background-image:url({CUT.as_uri()})"></div>' if CUT.exists() else ""
    return {
        "cover": f"""
<div class="L" style="background-image:url({(IMG / 'plate-a.jpg').as_uri()})"></div>
<img class="a" src="{(IMG / 'Monsoor-Logo-Horizontal-White.png').as_uri()}" style="left:64px;top:52px;height:66px;filter:drop-shadow(0 3px 10px rgba(8,21,40,.5))">
<div class="a kick gw shl" style="left:66px;top:150px">2012 · JEEP · LIMITED 4X4</div>
<div class="a cs" style="left:0;right:0;top:196px;text-align:center"><span class="hero gn fit" data-w="1060" data-h="330" style="{h}">CHEROKEE</span></div>
<div class="L" style="background-image:url({(IMG / 'plate-a-car.png').as_uri()})"></div>
{sp(1, -80, 990, 1000, 360, -4)}
<div class="a cs" style="left:40px;top:1040px"><span class="hero gn fit" data-w="700" data-h="210" style="{h}">$8,980</span></div>
<div class="a kick gn" style="left:66px;top:1262px">+ STAMP DUTY</div>
<div class="a fine gn" style="right:64px;top:1206px;text-align:right;line-height:1.4"><b>MD32748</b> · Concept image<br>of the actual car</div>""",
        "limited": f"""
<div class="L" style="background-image:url({(IMG / 'plate-b.jpg').as_uri()})"></div>
<div class="a cs" style="left:0;right:0;top:150px;text-align:center"><span class="hero gn fit" data-w="1060" data-h="340" style="{h}">LIMITED</span></div>
{car_b}
{sp(2, 200, 1030, 960, 290, 3)}
<div class="a cs" style="right:44px;top:1060px;text-align:right"><span class="hero gn fit" data-w="660" data-h="130" style="{h};font-variant-numeric:tabular-nums">141,900 KM</span></div>
<div class="a line gn nd" style="right:64px;top:1206px">AUTOMATIC<i>·</i>PETROL<i>·</i>4X4</div>
<div class="a fine gn" style="left:64px;top:1288px">Concept image of the actual car</div>""",
        "end": f"""
<img class="a" src="{(IMG / 'Monsoor-Logo-Horizontal-Navy.png').as_uri()}" style="left:64px;top:56px;height:70px">
<div class="a kick gn" style="left:66px;top:176px">2012 · JEEP CHEROKEE · LIMITED 4X4</div>
{sp(3, -90, 270, 1260, 520, -3)}
<div class="a cs" style="left:0;right:0;top:300px;text-align:center"><span class="hero gn fit" data-w="1050" data-h="420" style="{h}">$8,980</span></div>
<div class="a kick gn" style="left:70px;top:770px">+ STAMP DUTY</div>
<div class="a line gn" style="left:66px;top:826px">AUTOMATIC<i>·</i>PETROL<i>·</i>141,900 KM<i>·</i>TOWBAR</div>
<div class="a kick gn" style="left:66px;top:910px">CALL OR TEXT</div>
<div class="a" style="left:36px;top:950px"><span class="hero go fit" data-w="1010" data-h="170" style="{h}">0434 137 393</span></div>
<div class="a fine gn" style="left:66px;top:1170px;line-height:1.5"><b style="font-weight:800">Monsoor Motors · 530 Albany Hwy, Victoria Park WA 6100</b><br>MD32748 · Price plus stamp duty · Concept images of the actual car</div>""",
    }


def render(key, f):
    out = {}
    for sid, body in slides(f["css"]).items():
        html = HERE / "html" / f"{key}-{sid}.html"
        html.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{f["link"]}"><style>{BASE}</style></head><body>{body}{FIT}</body></html>')
        png = HERE / "png" / f"{key}-{sid}.png"
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            f"--user-data-dir={td}/p", "--window-size=1080,1350", "--virtual-time-budget=8000",
                            f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
        out[sid] = png
    return out


if __name__ == "__main__":
    (HERE / "html").mkdir(exist_ok=True); (HERE / "png").mkdir(exist_ok=True)
    car_cutout()
    shots = {k: render(k, f) for k, f in FONTS.items()}
    tw, th, pad, lab = 432, 540, 12, 360
    title = ImageFont.truetype(str(HERE.parent / "assets/fonts/Montserrat-Variable.ttf"), 30); title.set_variation_by_axes([800])
    sheet = Image.new("RGB", (lab + 3 * (tw + pad) + pad, len(FONTS) * (th + pad) + pad), (15, 39, 71))
    d = ImageDraw.Draw(sheet)
    for r, (k, f) in enumerate(FONTS.items()):
        y = pad + r * (th + pad)
        words = f["name"].replace(", ", ",\n").replace(" (", "\n(").split("\n")
        d.multiline_text((pad + 6, y + 14), f"M{r + 1}.  " + "\n".join(words), fill=(247, 245, 242), font=title, spacing=10)
        for c, sid in enumerate(("cover", "limited", "end")):
            sheet.paste(Image.open(shots[k][sid]).convert("RGB").resize((tw, th), Image.LANCZOS), (lab + c * (tw + pad), y))
    sheet.save(HERE / "monster-options.jpg", quality=88)
    print(sheet.size)
