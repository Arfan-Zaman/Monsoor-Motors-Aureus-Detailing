#!/opt/miniconda3/bin/python -I
"""Monsoor Motors sale cards (1080x1350, rendered at 2x) from a car folder.

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards.py "Cars/<car folder>"

Reads <car folder>/cards.json, writes <car folder>/<out>/*.jpg.
Layout follows the owner's demo card (9 Dec 2026): logo panel top left, model title top
right, price flag, feature strip, model strip, contact footer. Monsoor colours only:
navy #0F2747, orange #FF5F15 as the accent, warm white #F7F5F2, Montserrat.
Renders HTML with headless Google Chrome.
"""
import html, json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Brand Kit/00 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

S = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    "seats": f'<svg viewBox="0 0 48 48" {S}><path d="M5 31V17a4 4 0 0 1 4-4h24c4 0 10 6 10 11v7z"/><path d="M5 22h37M16 13v9M27 13v9"/><circle cx="14" cy="33" r="3.5" fill="#0F2747"/><circle cx="34" cy="33" r="3.5" fill="#0F2747"/></svg>',
    "wheelchair": f'<svg viewBox="0 0 48 48" {S}><circle cx="20" cy="8" r="3.2"/><path d="M20 14v12h11l5 11"/><path d="M20 19h9"/><path d="M15 21a11 11 0 1 0 15 13"/></svg>',
    "aircon": f'<svg viewBox="0 0 48 48" {S}><path d="M24 5v38M7.5 14.5l33 19M40.5 14.5l-33 19"/><path d="M19 8l5 5 5-5M19 40l5-5 5 5M7 21l7-1.5-2-7M41 27l-7 1.5 2 7M41 21l-7-1.5 2-7M7 27l7 1.5-2 7"/></svg>',
    "bluetooth": f'<svg viewBox="0 0 48 48" {S}><path d="M14 15l20 18-10 9V6l10 9-20 18"/></svg>',
    "camera": f'<svg viewBox="0 0 48 48" {S}><rect x="17" y="14" width="14" height="24" rx="4"/><circle cx="24" cy="22" r="3"/><path d="M11 18a12 12 0 0 0 0 14M37 18a12 12 0 0 1 0 14M6 14a19 19 0 0 0 0 22M42 14a19 19 0 0 1 0 22"/></svg>',
    "cruise": f'<svg viewBox="0 0 48 48" {S}><path d="M8 36a18 18 0 1 1 32 0"/><path d="M24 30l8-11"/><circle cx="24" cy="30" r="2.6"/><path d="M24 10v4M11 24h4M33 24h4"/></svg>',
    "auto": f'<svg viewBox="0 0 48 48" {S}><circle cx="24" cy="24" r="17"/><path d="M17 33l7-18 7 18M19.5 27h9"/></svg>',
    "odo": f'<svg viewBox="0 0 48 48" {S}><circle cx="24" cy="24" r="17"/><path d="M24 24l7-9"/><path d="M14 33h20"/></svg>',
    "diesel": f'<svg viewBox="0 0 48 48" {S}><path d="M10 20h5l3-4h12l3 4h5v6h4v-4M42 30v-4M10 20v14h6l3 3h14l5-5v-6M6 23v8M6 27h4M20 12h8M24 12v4"/></svg>',
    "shield": f'<svg viewBox="0 0 48 48" {S}><path d="M24 5l15 6v11c0 10-6.500 17-15 21-8.500-4-15-11-15-21V11z"/><path d="M17 24l5 5 9-10"/></svg>',
    "tick": f'<svg viewBox="0 0 48 48" {S}><circle cx="24" cy="24" r="17"/><path d="M16 24l6 6 11-12"/></svg>',
}
PIN = '<svg viewBox="0 0 24 24" fill="#FF5F15"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
PHONE = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#FF5F15"/><path fill="#fff" d="M8.6 6.2l1.7 2.9-1.1 1.2c.8 1.6 2 2.800 3.600 3.600l1.200-1.100 2.900 1.700-.5 2.100c-.1.500-.6.800-1.100.800C10.500 17 7 13.500 6.600 8.700c0-.500.300-1 .800-1.100z"/></svg>'
GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="#FF5F15" stroke-width="1.8"><circle cx="12" cy="12" r="9.5"/><path d="M2.500 12h19M12 2.500c3 3 3 16 0 19M12 2.500c-3 3-3 16 0 19"/></svg>'

CSS = """
@font-face{font-family:M;src:url('%(font)s');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#0F2747;font-family:M,sans-serif;color:#F7F5F2}
.card{position:relative;width:1080px;height:1350px;overflow:hidden}
.photo{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}
.logo{position:absolute;left:0;top:0;width:430px;height:290px;background:#0F2747;
  clip-path:polygon(0 0,100%% 0,79%% 100%%,0 100%%);}
.logo:after{content:'';position:absolute;inset:0}
.logoedge{position:absolute;left:0;top:0;width:446px;height:300px;background:#FF5F15;
  clip-path:polygon(0 0,100%% 0,79%% 100%%,0 100%%)}
.logo img{position:absolute;left:44px;top:26px;width:270px}
.logo .svc{position:absolute;left:36px;top:246px;width:300px;text-align:center;font-weight:600;font-size:12.5px;letter-spacing:1.8px;white-space:nowrap}
.title{position:absolute;right:44px;top:40px;width:600px;text-align:right;color:#0F2747;font-style:italic}
.title .l1{font-weight:900;font-size:62px;line-height:1;letter-spacing:-1px}
.title .l2{font-weight:900;font-size:128px;line-height:.95;letter-spacing:-3px;margin-top:2px}
.title .l2 span{border-bottom:9px solid #FF5F15;padding-bottom:0}
.band{position:absolute;right:36px;top:236px;background:#0F2747;color:#F7F5F2;font-weight:800;font-style:italic;
  font-size:29px;letter-spacing:2.500px;padding:11px 44px 11px 50px;clip-path:polygon(22px 0,100%% 0,calc(100%% - 22px) 100%%,0 100%%);white-space:nowrap}
.label{position:absolute;right:0;top:46px;background:#0F2747;color:#F7F5F2;font-weight:800;font-style:italic;font-size:38px;
  letter-spacing:1.500px;padding:18px 48px 18px 70px;clip-path:polygon(34px 0,100%% 0,100%% 100%%,0 100%%);white-space:nowrap}
.labeledge{position:absolute;right:0;top:46px;height:82px;background:#FF5F15;clip-path:polygon(34px 0,100%% 0,100%% 100%%,0 100%%)}
.price{position:absolute;right:0;background:#FF5F15;color:#fff;font-style:italic;text-align:right;
  padding:10px 40px 12px 90px;clip-path:polygon(70px 0,100%% 0,100%% 100%%,0 100%%)}
.price .only{font-weight:800;font-size:26px;letter-spacing:2px;line-height:1;color:#0F2747}
.price .amt{font-weight:900;font-size:92px;line-height:1;letter-spacing:-2px}
.price .note{font-weight:600;font-size:15px;font-style:normal;letter-spacing:.300px;margin-top:2px;color:#0F2747}
.feat{position:absolute;left:0;width:1080px;height:150px;background:#0F2747;display:flex;align-items:center;padding:0 10px}
.feat .f{flex:1;text-align:center;font-weight:600;font-size:19.500px;line-height:1.22;border-left:1.500px solid rgba(247,245,242,.300);padding:4px 6px;height:112px}
.feat .f:first-child{border-left:0}
.feat svg{width:52px;height:52px;display:block;margin:0 auto 8px;color:#F7F5F2}
.model{position:absolute;left:0;width:1080px;height:84px;background:#F7F5F2;color:#0F2747;display:flex;align-items:center}
.model .yr{height:84px;width:238px;background:#FF5F15;color:#fff;font-weight:900;font-size:42px;font-style:italic;display:flex;align-items:center;justify-content:center;
  padding-right:26px;clip-path:polygon(0 0,100%% 0,calc(100%% - 34px) 100%%,0 100%%)}
.model .nm{font-weight:900;font-style:italic;font-size:33px;letter-spacing:.500px;margin-left:16px;white-space:nowrap}
.model .sp{margin-left:auto;margin-right:40px;font-weight:700;font-size:21px;text-align:right;line-height:1.25;white-space:nowrap}
.model .sp b{font-weight:900;font-size:36px;font-style:italic}
.info{position:absolute;left:0;bottom:214px;background:#0F2747;color:#F7F5F2;font-weight:900;font-style:italic;font-size:46px;letter-spacing:.5px;
  line-height:1;padding:20px 76px 20px 44px;border-left:14px solid #FF5F15;clip-path:polygon(0 0,100%% 0,calc(100%% - 40px) 100%%,0 100%%);white-space:nowrap}
.info small{display:block;font-weight:700;font-style:normal;font-size:19px;letter-spacing:2.5px;color:#FF5F15;margin-bottom:7px}
.foot{position:absolute;left:0;bottom:0;width:1080px;height:106px;background:#0A1C35;display:flex;align-items:center;padding:0 34px;border-top:4px solid #FF5F15}
.foot .i{display:flex;align-items:center;gap:13px;font-weight:700;font-size:21px;line-height:1.22}
.foot .i svg{width:38px;height:38px;flex:none}
.foot .ph{font-weight:900;font-size:35px;letter-spacing:.500px}
.foot .sep{width:1.500px;height:56px;background:rgba(247,245,242,.350);margin:0 24px}
.foot small{display:block;font-weight:500;font-size:13.500px;opacity:.850;letter-spacing:.300px}
"""

FOOT = f"""<div class="foot">
 <div class="i">{PIN}<div>530 Albany Highway,<br>Victoria Park WA 6100</div></div><div class="sep"></div>
 <div class="i">{PHONE}<div class="ph">0434 137 393</div></div><div class="sep"></div>
 <div class="i">{GLOBE}<div>monsoormotors.com.au<small>MV Dealer Licence MD32748</small></div></div>
</div>"""


def logo_block(services):
    return (f'<div class="logoedge"></div><div class="logo"><img src="{LOGO.as_uri()}">'
            f'<div class="svc">{services}</div></div>')


def photo_tag(src, c):
    st = f"object-position:{c.get('pos', '50% 50%')};"
    if c.get("zoom") or c.get("shift"):
        st += (f"transform:translateY({c.get('shift', 0)}px) scale({c.get('zoom', 1)});"
               f"transform-origin:{c.get('origin', '50% 50%')};")
    return f'<img class="photo" src="{src.as_uri()}" style="{st}">'


def hero_html(car, c, src):
    feats = "".join(f'<div class="f">{ICONS[i]}{t}</div>' for i, t in car["features"])
    note = f'<div class="note">{car["price_note"]}</div>' if car.get("price_note") else ""
    return f"""<div class="card">{photo_tag(src, c)}{logo_block(car['services'])}
<div class="title"><div class="l1">{car['year']} {car['make'].upper()}</div><div class="l2" style="font-size:{min(128, int(780 / max(len(car['model']), 1)))}px"><span>{car['model'].upper()}</span></div></div>
<div class="band">{car['tagline'].upper()}</div>
<div class="price" style="bottom:{106 + 84 + 150 + 14}px"><div class="only">ONLY</div><div class="amt">{car['price']}</div>{note}</div>
<div class="feat" style="bottom:{106 + 84}px">{feats}</div>
<div class="model" style="bottom:106px"><div class="yr">{car['year']}</div><div class="nm">{car['make'].upper()} {car['model_full'].upper()}</div><div class="sp">{car['spec']}</div></div>
{FOOT}</div>"""


def slide_html(car, c, src):
    lab = c["label"].upper()
    w = 34 + 70 + 48 + int(len(html.unescape(lab)) * 26.5)
    info = ""
    if c.get("info"):  # optional bold fact: "small line|BIG LINE" or just "BIG LINE"
        a, _, b = c["info"].rpartition("|")
        info = f'<div class="info">{f"<small>{a.upper()}</small>" if a else ""}{b.upper()}</div>'
    return f"""<div class="card">{photo_tag(src, c)}{logo_block(car['services'])}{info}
<div class="labeledge" style="width:{w}px"></div><div class="label">{lab}</div>
<div class="model" style="bottom:106px"><div class="yr">{car['year']}</div><div class="nm">{car['make'].upper()} {car['model_full'].upper()}</div><div class="sp"><b>{car['price']}</b></div></div>
{FOOT}</div>"""


def main(folder):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    out = folder / cfg.get("out", "Final - Ready to Post")
    out.mkdir(exist_ok=True)
    css = CSS % {"font": FONT.as_uri()}
    with tempfile.TemporaryDirectory() as td:
        for c in cfg["cards"]:
            src = folder / cfg.get("source", "Generated") / c["file"]
            body = hero_html(car, c, src) if c.get("hero") else slide_html(car, c, src)
            h = Path(td) / "card.html"
            h.write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{body}")
            png = Path(td) / "card.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--force-device-scale-factor=2", "--window-size=1080,1350", "--virtual-time-budget=4000",
                            f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
            im = Image.open(png).convert("RGB")
            im.save(out / c["out"], quality=93, subsampling=0)
            print(c["out"], im.size)


if __name__ == "__main__":
    main(sys.argv[1])
