"""Flyer back side "In stock now": builds back.html from the CARS list, renders the
1080x1350 phone images, the 3x print PNG, the back PDF and the 2-sided A4 print PDF.

Rule (owner's call, 13 Dec 2026): flyer price = website price minus $850 for cars over
$12,000, minus $650 for the rest. All prices exclude government charges.
Car list = monsoormotors.com.au stock list (cars not on the website are dropped).

Run:  /opt/miniconda3/bin/python -I "Ready Posts/C-HR Arriving Soon/back/build_back.py"
"""
import pathlib, subprocess, shutil, sys
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FINAL = HERE.parent / "FINAL"
FLYER = ROOT / "Monsoor Motors/Flyer/2026-12-12 Toyota C-HR Hybrid x3 Pre-Order"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DATE = "2026-12-17"

# (img, year make, model, km, engine, [feature, feature], website price)
# Source: monsoormotors.com.au listings, read 17 Dec 2026.
CARS = [
    ("hiace",    "2014 Toyota",     "HiAce Commuter",  "208,725", "3.0L turbo diesel", ["Wheelchair access", "6-month warranty"], 29980),
    ("out18",    "2018 Mitsubishi", "Outlander ES",    "102,037", "2.4L petrol",       ["7 seats · Apple CarPlay", "Reverse camera"], 18950),
    ("carnival", "2018 Kia",        "Carnival S",      "144,399", "3.3L V6 petrol",    ["8 seats · Reverse camera", "6-month warranty"], 18499),
    ("mg",       "2025 MG",         "ZS Vibe",         "54,421",  "1.5L petrol",       ["One owner", "360° camera"], 18450),
    ("pajero",   "2012 Mitsubishi", "Pajero GLS LWB",  "221,369", "3.2L turbo diesel", ["7 seats · 4WD", "Tow bar · Sat nav"], 17800),
    ("rav4",     "2016 Toyota",     "RAV4 GX",         "205,667", "2.0L petrol",       ["Bluetooth", "6-month warranty"], 15980),
    ("outback", "2017 Subaru",   "Outback 2.0D",    "210,498", "2.0L turbo diesel", ["All-wheel drive", "Sat nav · Dual-zone A/C"], 14599),
    ("mazda",    "2018 Mazda",      "3 SP25 Astina",   "222,935", "2.5L petrol",       ["Sunroof · Head-up display", "Heated leather seats"], 13950),
    ("yaris",    "2019 Toyota",     "Yaris Ascent",    "111,596", "1.3L petrol",       ["Reverse camera", "Rego to 06/2027"], 13950),
    ("asx",      "2016 Mitsubishi", "ASX LS",          "128,732", "2.0L petrol",       ["Reverse camera", "Rego to 03/2027"], 13950),
    ("merc",     "2009 Mercedes-Benz", "ML 300 CDI 4MATIC", "187,409", "3.0L V6 diesel", ["All-wheel drive", "Leather · Sunroof"], 10990),
    ("yarisyr",  "2010 Toyota",     "Yaris YR",        "220,085", "petrol hatch",      ["Air conditioning", "Low running costs"], 9990),
    ("out14",    "2014 Mitsubishi", "Outlander ES 4x4","206,108", "2.4L petrol",       ["Reverse camera", "Cruise control"], 9980),
    ("lexus",    "2008 Lexus",      "RX350", "273,213", "3.5L V6 petrol", ["Sports Luxury · Sunroof", "Sat nav · Reverse camera"], 9850),
    ("civic",    "2007 Honda",      "Civic VTi-L",     "183,180", "4-cyl petrol",      ["Full service history", "Alloy wheels"], 8990),
    ("i30",      "2009 Hyundai",    "i30 CW SX",       "105,500", "2.0L petrol", ["Low kilometres", "Economical"], 8990),
    ("kluger",   "2009 Toyota",     "Kluger Altitude", "328,243", "3.5L V6 petrol",    ["Tow bar · Nudge bar", "6-month warranty"], 7490),
    ("corolla",  "2007 Toyota",     "Corolla Conquest","206,727", "1.8L petrol",       ["Air conditioning", "Toyota reliability"], 6450),
    ("accord",   "2009 Honda",      "Accord VTi",      "287,919", "2.4L petrol",       ["Cruise control", "Large boot"], 5980),
    ("jazz", "2006 Honda",    "Jazz GLi",        "245,616", "petrol hatch",      ["Easy to park", "Economical"], 5480),
]
NO_PHOTO = {"Outback 2.0D", "Jazz GLi"}   # website shows "photos coming soon" for these


def off(p):
    return 850 if p > 12000 else 650


def money(n):
    return f"${n:,}"


CSS = """
@font-face{font-family:M;src:url("../../../Monsoor Motors/Brand Kit/00 Fonts/Montserrat-Variable.ttf");font-weight:100 900}
:root{--navy:#0F2747;--orange:#FF5F15;--white:#F7F5F2;--grey:#5E6778;--line:#E6E1DA;--soft:#FFB08A}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;font-family:M,sans-serif;color:var(--navy)}
body{background:var(--orange);padding:18px 40px 0;display:flex;flex-direction:column;gap:8px;overflow:hidden;position:relative}
body::before{content:"";position:absolute;right:-220px;top:-260px;width:620px;height:620px;border-radius:50%;background:rgba(255,255,255,.10)}
header{display:flex;align-items:center;gap:22px;position:relative}
.logo{background:var(--white);border-radius:18px;padding:10px 18px;flex:none}
.logo img{height:50px;display:block}
h1{font-size:50px;white-space:nowrap;font-weight:900;line-height:1;letter-spacing:-2.2px}
.tag{margin-left:auto;background:var(--navy);color:var(--white);font-weight:800;font-size:18px;padding:9px 16px;border-radius:12px;white-space:nowrap;text-align:center;line-height:1.3}
.tag b{color:var(--soft)}
.grid{flex:1;min-height:0;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(4,1fr);gap:9px;position:relative}
.body{flex:1;justify-content:space-between}
.card{background:var(--white);border-radius:16px;overflow:hidden;display:flex;flex-direction:column;min-height:0;box-shadow:0 2px 0 rgba(15,39,71,.12)}
.ph{flex:none;aspect-ratio:1.7;background:#e9ebee center/cover no-repeat}
.ph.np{background:linear-gradient(150deg,#1B3A63,var(--navy) 70%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.ph.np .na{color:var(--orange);font-weight:900;font-size:17px;letter-spacing:.6px}
.ph.np .ps{color:#D9DEE8;font-weight:700;font-size:11.5px;letter-spacing:.4px}
.body{flex:none;padding:7px 10px 9px;display:flex;flex-direction:column;border-top:3px solid var(--orange)}
.top{display:flex;align-items:center;justify-content:space-between;gap:4px}
.ey{font-weight:800;font-size:10.5px;letter-spacing:.7px;text-transform:uppercase;color:var(--orange);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.save{display:block;width:max-content;margin-top:3px;background:var(--orange);color:#fff;font-weight:900;font-size:10px;letter-spacing:.3px;border-radius:999px;padding:3px 7px}
.t{font-weight:900;font-size:16.5px;letter-spacing:-.4px;line-height:1.12;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:2px}
.s{font-weight:700;font-size:11.5px;color:var(--grey);line-height:1.3;margin-top:1px;white-space:nowrap}
.feats{display:flex;flex-direction:column;gap:1px;margin-top:4px}
.f{font-weight:700;font-size:11.5px;display:flex;align-items:center;gap:4px;white-space:nowrap;overflow:hidden}
.f::before{content:"✓";color:var(--orange);font-weight:900;font-size:12px}
.price{display:flex;align-items:center;justify-content:space-between;border-top:1.5px solid var(--line);padding-top:6px;margin-top:6px}
.was{font-weight:700;font-size:11px;color:var(--grey);line-height:1.1}
.was s{text-decoration-thickness:2px;text-decoration-color:var(--orange);font-size:12.5px}
.now{background:var(--navy);color:var(--white);border-radius:9px;padding:6px 9px;line-height:1}
.now b{font-size:18px;font-weight:900;letter-spacing:-.4px}
footer{background:var(--navy);color:var(--white);margin:0 -40px;padding:12px 40px 28px;display:flex;flex-direction:column;gap:10px;position:relative}
.cta{display:flex;align-items:center;justify-content:space-between;gap:24px}
.cta .k{display:inline-block;background:var(--orange);color:#fff;font-weight:900;font-size:12px;letter-spacing:.8px;border-radius:7px;padding:4px 8px;margin-bottom:5px}
.cta h3{font-size:25px;font-weight:900;line-height:1.1;letter-spacing:-.5px}
.cta h3 em{font-style:normal;color:var(--orange)}
.cta p{font-size:13.5px;font-weight:600;line-height:1.35;color:#D9DEE8;margin-top:3px}
.cta p b{color:#fff}
.cta p.v{color:var(--soft);font-weight:700;font-size:14.5px}
.call{flex:none;background:var(--orange);color:#fff;border-radius:44px;font-weight:900;font-size:32px;padding:10px 28px;letter-spacing:.5px}
.fine{font-size:15px;font-weight:500;opacity:.85;display:flex;justify-content:space-between}
"""


def card(img, ey, t, km, eng, feats, price):
    o = off(price)
    if t in NO_PHOTO:
        ph = '<div class="ph np"><span class="na">NEW ARRIVAL</span><span class="ps">Photos coming soon</span></div>'
    else:
        ph = f'<div class="ph" style="background-image:url(\'img/{img}.jpg\')"></div>'
    return (f'<article class="card">{ph}'
            f'<div class="body"><div class="ey">{ey}</div>'
            f'<div class="t">{t}</div><div class="s">{km} km · {eng}</div>'
            f'<div class="feats">{"".join(f"<span class=f>{x}</span>" for x in feats)}</div>'
            f'<div class="price"><span class="was">Was <s>{money(price)}</s><span class="save">SAVE ${o}</span></span>'
            f'<span class="now"><b>{money(price - o)}</b></span></div></div></article>')


def build_html():
    cars = sorted(CARS, key=lambda c: -c[-1])
    return (f'<!DOCTYPE html>\n<html lang="en-AU"><head><meta charset="utf-8"><title>Monsoor Motors stock list (flyer back)</title>'
            f'<style>{CSS}</style></head>\n<body>\n<header>\n'
            '  <div class="logo"><img src="../../../Monsoor Motors/Brand Kit/01 Logo/Monsoor-Logo-Horizontal-Navy.png" alt="Monsoor Motors"></div>\n'
            '  <h1>In stock now</h1>\n'
            f'  <span class="tag">{len(cars)} cars · <b>up to $850 off</b><br>All automatic · Licensed dealer</span>\n</header>\n'
            '<section class="grid">\n' + "\n".join(card(*c) for c in cars) + '\n</section>\n'
            '<footer>\n  <div class="cta"><div class="q"><span class="k">HOW IT WORKS</span><h3>Show this flyer, save up to <em>$850</em></h3>'
            '<p>Bring it to the yard or mention it when you call. <b>$850 off</b> cars over $12,000, <b>$650 off</b> the rest. Prices exclude government charges.</p>'
            '<p class="v">Visit or call us today · Finance available · Warranty options · Rent to own</p></div>'
            '<span class="call">0434 137 393</span></div>\n'
            '  <div class="fine"><span>530 Albany Hwy, Victoria Park WA 6100</span><span>monsoormotors.com.au</span><span>Dealer licence MD32748</span></div>\n'
            '</footer>\n</body></html>\n')


def shot(html, out, scale):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1080,1350", f"--force-device-scale-factor={scale}", "--virtual-time-budget=4000",
                    f"--screenshot={out}", html.as_uri()], check=True, capture_output=True)


def pdf(images, out):
    ims = [Image.open(i).convert("RGB") for i in images]
    ims[0].save(out, "PDF", resolution=3240 / (210 / 25.4), save_all=True, append_images=ims[1:], quality=92)


def print_ready(front_png, back_png, out_pdf, bleed_mm=3):
    """Final 2-sided print file: trim 210 x 262.5 mm, 3 mm bleed (edge pixels extended),
    TrimBox/BleedBox set. Page 1 front, page 2 back. ~392 dpi."""
    import numpy as np
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    pxmm = 3240 / 210
    b = round(bleed_mm * pxmm)
    pages = []
    for f in (front_png, back_png):
        a = np.array(Image.open(f).convert("RGB"))
        pages.append(Image.fromarray(np.pad(a, ((b, b), (b, b), (0, 0)), mode="edge")))
    tmp = out_pdf.with_suffix(".tmp.pdf")
    pages[0].save(tmp, "PDF", resolution=pxmm * 25.4, save_all=True, append_images=pages[1:], quality=95)
    pt = 72 / (pxmm * 25.4)            # points per pixel
    r = PdfReader(str(tmp)); w = PdfWriter(clone_from=r)
    for pg in w.pages:
        W_, H_ = float(pg.mediabox.width), float(pg.mediabox.height)
        pg.trimbox = RectangleObject([b * pt, b * pt, W_ - b * pt, H_ - b * pt])
        pg.bleedbox = RectangleObject([0, 0, W_, H_])
    w.add_metadata({"/Title": "Monsoor Motors flyer: C-HR pre-order (front) + in stock now (back)",
                    "/Author": "Monsoor Motors Pty Ltd"})
    w.write(str(out_pdf)); tmp.unlink()


def main():
    html = HERE / "back.html"
    html.write_text(build_html(), encoding="utf-8")
    if "--html" in sys.argv:
        return
    png1, png3 = FINAL / "Monsoor-Stock-List-BACK-1080x1350.png", FINAL / "Monsoor-Stock-List-BACK-PRINT-3240x4050.png"
    shot(html, png1, 1)
    shot(html, png3, 3)
    Image.open(png1).convert("RGB").save(FINAL / "Monsoor-Stock-List-BACK-1080x1350.jpg", quality=92)
    pdf([png3], FINAL / "Monsoor-Stock-List-BACK-print.pdf")
    pdf([FINAL / "Monsoor-CHR-Hybrid-Preorder-FINAL-PRINT-3240x4050.png", png3], FINAL / "Monsoor-Flyer-2-SIDED-print.pdf")
    for src, name in [(FINAL / "Monsoor-Stock-List-BACK-print.pdf", "Monsoor-Flyer-BACK-Stock-List-PRINT-A4.pdf"),
                      (png3, "Monsoor-Flyer-BACK-Stock-List-PRINT-3240x4050.png"),
                      (FINAL / "Monsoor-Stock-List-BACK-1080x1350.jpg", "Monsoor-Flyer-BACK-Stock-List-WhatsApp-Facebook-1080x1350.jpg")]:
        shutil.copy(src, FLYER / f"{DATE} {name}")
    front3 = FINAL / "Monsoor-CHR-Hybrid-Preorder-FINAL-PRINT-3240x4050.png"
    print_ready(front3, png3, FLYER / f"{DATE} Monsoor-Flyer-FINAL-2-SIDED-PRINT-210x262.5mm-3mm-bleed.pdf")
    for src, name in [(front3, "FRONT"), (png3, "BACK")]:
        Image.open(src).convert("RGB").resize((2160, 2700), Image.LANCZOS).save(
            FLYER / f"{DATE} Monsoor-Flyer-FINAL-{name}-HD-2160x2700.jpg", quality=92)
    print("done")


if __name__ == "__main__":
    main()
