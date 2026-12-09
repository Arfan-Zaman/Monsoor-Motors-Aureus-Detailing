#!/opt/miniconda3/bin/python -I
"""Monsoor Motors sale cards, design v3 "bold block" (1080x1350, rendered at 2x).

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards_v3.py "Cars/<car folder>"

Same cards.json as car_sale_cards.py, plus car["stats"]: [["328,243", "KM"], ...] (3 or 4
big number tiles on the hero). Design: upright heavy type, the model name very large and
tucked behind the car (needs the hero "cutout"), a big orange price block with a hard navy
shadow, number tiles instead of small icons, and a caption bar on every slide.
Monsoor colours only: navy #0F2747, orange #FF5F15 accent, warm white #F7F5F2, Montserrat.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Brand Kit/00 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@font-face{font-family:M;src:url('%(font)s');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#0F2747;font-family:M,sans-serif;color:#F7F5F2}
.card{position:relative;width:1080px;height:1350px;overflow:hidden}
.photo{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}
.layer{position:absolute;left:0;top:0;width:1080px;height:1350px}
.tab{position:absolute;left:0;top:0;width:290px;height:150px;background:#0F2747;border-bottom:8px solid #FF5F15;border-radius:0 0 26px 0}
.tab img{position:absolute;left:44px;top:12px;width:190px}
.yr{position:absolute;right:44px;top:44px;font-weight:900;font-size:58px;line-height:1;color:#0F2747;letter-spacing:-.5px;white-space:nowrap}
.yr b{background:#FF5F15;color:#fff;padding:2px 16px 4px;margin-right:14px;border-radius:6px}
.big{position:absolute;left:0;top:200px;width:1080px;text-align:center;font-weight:900;line-height:1;color:#0F2747;letter-spacing:-6px;white-space:nowrap}
.big span{display:inline-block}
.tag{position:absolute;background:#0F2747;color:#F7F5F2;font-weight:800;font-size:27px;letter-spacing:3px;
  padding:12px 26px 12px 22px;border-left:12px solid #FF5F15;white-space:nowrap}
.pricewrap{position:absolute;left:36px}
.pshadow{position:absolute;left:12px;top:12px;width:100%%;height:100%%;background:#0F2747;border-radius:14px}
.price{position:relative;background:#FF5F15;color:#fff;border-radius:14px;padding:14px 34px 16px 30px;overflow:hidden}
.price .only{font-weight:800;font-size:25px;letter-spacing:5px;line-height:1;color:#0F2747}
.price .amt{font-weight:900;font-size:122px;line-height:.98;letter-spacing:-4px;font-variant-numeric:tabular-nums}
.price .note{font-weight:700;font-size:16px;letter-spacing:.3px;color:#0F2747;margin-top:2px}
.shine{position:absolute;top:0;left:0;width:90px;height:100%%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:translateX(-200px) skewX(-24deg)}
.tiles{position:absolute;left:0;bottom:110px;width:1080px;height:164px;display:flex;gap:6px;background:#FF5F15;padding-top:6px}
.tile{flex:1;background:#0F2747;display:flex;flex-direction:column;align-items:center;justify-content:center;transform-origin:50%% 100%%}
.tile .v{font-weight:900;line-height:1;letter-spacing:-1px;white-space:nowrap;font-variant-numeric:tabular-nums}
.tile .l{font-weight:800;font-size:17px;letter-spacing:3.5px;color:#FF5F15;margin-top:10px;white-space:nowrap}
.foot{position:absolute;left:0;bottom:0;width:1080px;height:110px;background:#0A1C35;display:flex;align-items:center;padding:0 36px}
.foot .ph{font-weight:900;font-size:47px;letter-spacing:-.5px;color:#FF5F15;white-space:nowrap;transform-origin:0 50%%}
.foot .ad{margin-left:auto;text-align:right;font-weight:700;font-size:19px;line-height:1.3;white-space:nowrap}
.foot .ad small{display:block;font-weight:600;font-size:14.5px;opacity:.85;letter-spacing:.3px}
.count{position:absolute;right:36px;top:40px;background:#0F2747;color:#F7F5F2;font-weight:900;font-size:26px;letter-spacing:2px;padding:12px 22px;border-radius:40px}
.count b{color:#FF5F15}
.cap{position:absolute;left:0;bottom:110px;width:1080px;height:186px;background:rgba(15,39,71,.96);border-top:10px solid #FF5F15;display:flex;align-items:center;padding:0 0 0 44px}
.cap .k{font-weight:800;font-size:21px;letter-spacing:4px;color:#FF5F15;white-space:nowrap}
.cap .h{font-weight:900;line-height:1.02;letter-spacing:-1px;margin-top:8px;white-space:nowrap}
.cap .p{margin-left:auto;height:100%%;background:#FF5F15;color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 34px 0 34px;text-align:right}
.cap .p small{font-weight:800;font-size:18px;letter-spacing:2.5px;color:#0F2747;white-space:nowrap}
.cap .p b{font-weight:900;font-size:62px;line-height:1;letter-spacing:-2px;margin-top:4px}
"""

FOOT = """<div class="foot" id="foot"><div class="ph" id="ph">0434 137 393</div>
<div class="ad">530 Albany Highway, Victoria Park WA<small>monsoormotors.com.au · MV Dealer Licence MD32748</small></div></div>"""


def fit(text, width, em, cap):
    """Font size so heavy caps of this text span about `width` px."""
    return min(cap, int(width / (em * max(len(text), 1))))


def photo_style(c):
    st = f"object-position:{c.get('pos', '50% 50%')};"
    if c.get("zoom") or c.get("shift"):
        st += (f"transform:translateY({c.get('shift', 0)}px) scale({c.get('zoom', 1)});"
               f"transform-origin:{c.get('origin', '50% 50%')};")
    return st


def hero_body(car, c, src, cut):
    """Hero card. Layers back to front: photo, type behind the car, car cut-out, panels."""
    word = car["model"].upper()
    size = fit(word, 1010, 0.72, car.get("name_cap", 300))
    letters = "".join(f'<span class="lt">{ch}</span>' for ch in word)
    stats = car.get("stats", [])
    vs = fit(max((s[0] for s in stats), key=len), 1080 / max(len(stats), 1) - 40, 0.66, 58) if stats else 50
    tiles = "".join(f'<div class="tile"><div class="v" style="font-size:{vs}px" data-v="{v}">{v}</div><div class="l">{l}</div></div>'
                    for v, l in stats)
    note = f'<div class="note">{car["price_note"]}</div>' if car.get("price_note") else ""
    st = photo_style(c)
    cutimg = f'<img class="photo" id="cut" src="{cut.as_uri()}" style="{st}">' if cut else ""
    return f"""<div class="card">
<img class="photo" id="bg2" src="{src.as_uri()}" style="transform:translateY({c.get('shift', 0) + 1349}px) scaleY(-1)">
<img class="photo" id="bg" src="{src.as_uri()}" style="{st}">
<div class="layer" id="behind">
 <div class="yr" id="yr"><b>{car['year']}</b>{car['make'].upper()}</div>
 <div class="big" id="big" style="font-size:{size}px;{car.get('name_style', '')}">{letters}</div>
</div>
{cutimg}
<div class="layer" id="front">
 <div class="tab" id="tab"><img src="{LOGO.as_uri()}"></div>
 <div class="tag" id="tag" style="right:36px;bottom:{110 + 164 + 92}px">{car['tagline'].upper()}</div>
 <div class="pricewrap" id="price" style="bottom:{110 + 164 + 34}px"><div class="pshadow"></div>
  <div class="price"><div class="only">ONLY</div><div class="amt" id="amt" data-v="{car['price']}">{car['price']}</div>{note}<div class="shine" id="shine"></div></div></div>
 <div class="tiles" id="tiles">{tiles}</div>
 {FOOT}
</div></div>"""


def slide_body(car, c, src, n, total):
    a, _, b = c.get("info", "").rpartition("|")
    head = (b or c["label"]).upper()
    kick = " · ".join(x for x in (c["label"].upper(), a.upper()) if x and x != head)
    return f"""<div class="card"><img class="photo" src="{src.as_uri()}" style="{photo_style(c)}">
<div class="tab"><img src="{LOGO.as_uri()}"></div>
<div class="count"><b>{n:02d}</b> / {total:02d}</div>
<div class="cap"><div><div class="k">{kick}</div><div class="h" style="font-size:{fit(head, 660, 0.7, 62)}px">{head}</div></div>
 <div class="p"><small>{car['year']} {car['model'].upper()}</small><b>{car['price']}</b></div></div>
{FOOT}</div>"""


def page(body):
    return f"<!doctype html><meta charset=utf-8><style>{CSS % {'font': FONT.as_uri()}}</style>{body}"


def main(folder):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    srcdir = folder / cfg.get("source", "Generated")
    out = folder / cfg.get("out", "Final - Ready to Post")
    out.mkdir(exist_ok=True)
    total = len(cfg["cards"])
    with tempfile.TemporaryDirectory() as td:
        for n, c in enumerate(cfg["cards"], 1):
            src = srcdir / c["file"]
            if c.get("hero"):
                body = hero_body(car, c, src, srcdir / c["cutout"] if c.get("cutout") else None)
            else:
                body = slide_body(car, c, src, n, total)
            h = Path(td) / "card.html"
            h.write_text(page(body))
            png = Path(td) / "card.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            f"--user-data-dir={td}/p", "--force-device-scale-factor=2", "--window-size=1080,1350",
                            "--virtual-time-budget=4000", f"--screenshot={png}", h.as_uri()],
                           check=True, capture_output=True, timeout=120)
            im = Image.open(png).convert("RGB")
            im.save(out / c["out"], quality=93, subsampling=0)
            print(c["out"], im.size)


if __name__ == "__main__":
    main(sys.argv[1])
