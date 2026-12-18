"""Flyer back side "Find your next car": five car categories (replaces the 17 Dec stock list).

Arfan's brief, 18 Dec 2026: Japanese import (no price, just which cars we can import),
Utes & vans, SUV under $10k, Budget under $5k, Family 7-8 seaters. Photos added 18 Dec (our cars first, Wikimedia for the rest).
Utes/vans and family show a price range and "Call us for price".
Models are examples of what we can source, not stock.

Run:  /opt/miniconda3/bin/python -I "Ready Posts/C-HR Arriving Soon/categories/build_categories.py"
"""
import pathlib, subprocess, shutil, sys, json
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FINAL = HERE.parent / "FINAL"
FLYER = ROOT / "Monsoor Motors/Flyer/2026-12-12 Toyota C-HR Hybrid x3 Pre-Order"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DATE = "2026-12-18"

# (title, price chip, note, [(model, short line, photo key in img/)])
# Photos: our own where available, else Wikimedia Commons; all framed alike (front 3/4, front right). Credits: img/CREDITS.txt.
CATS = [
    ("Japanese imports", "Imported to order", "We show you the auction sheet before we bid", [
        ("Toyota C-HR Hybrid", "1.8 hybrid small SUV", "chr"),
        ("Toyota Prius", "1.8 hybrid hatch", "prius"),
        ("Toyota Aqua Hybrid", "1.5 hybrid city car", "aqua"),
        ("Toyota Harrier 2021", "2.5 hybrid SUV", "harrier"),
        ("Honda Vezel Hybrid", "1.5 hybrid small SUV", "vezel"),
        ("Toyota Yaris Cross", "1.5 hybrid SUV", "yariscross"),
    ]),
    ("Utes and vans", "$10k to $40k", None, [
        ("Toyota HiLux", "Diesel, 2WD or 4x4", "hilux"),
        ("Ford Ranger", "Turbo diesel, 4x4", "ranger"),
        ("Isuzu D-Max", "3.0 turbo diesel", "dmax"),
        ("Mitsubishi Triton", "Diesel, 2WD or 4x4", "triton"),
        ("Toyota HiAce", "Van or 12-seater", "hiace"),
        ("Hyundai iLoad", "Turbo diesel van", "iload"),
    ]),
    ("SUVs under $10k", "Under $10,000", None, [
        ("Toyota RAV4", "Reliable, easy to park", "rav4"),
        ("Honda CR-V", "Big boot", "crv"),
        ("Nissan X-Trail", "Roomy, 4x4 option", "xtrail"),
        ("Mitsubishi Outlander", "5 or 7 seats", "outlander"),
        ("Subaru Forester", "All-wheel drive", "forester"),
    ]),
    ("Budget cars under $5k", "Under $5,000", None, [
        ("Toyota Corolla", "Cheap to run", "corolla"),
        ("Toyota Yaris", "Low fuel use", "yaris"),
        ("Honda Jazz", "Big space, small car", "jazz"),
        ("Mazda 2", "Easy city car", "mazda2"),
        ("Hyundai Getz", "Good first car", "getz"),
        ("Honda Civic", "Reliable sedan", "civic"),
    ]),
    ("Family 7 and 8 seaters", "$8k to $30k", None, [
        ("Kia Carnival", "8 seats, sliding doors", "carnival"),
        ("Toyota Kluger", "7 seats, V6", "kluger"),
        ("Honda Odyssey", "7 or 8 seats", "odyssey"),
        ("Toyota Tarago", "7 or 8 seats", "tarago"),
        ("Mitsubishi Pajero", "7 seats, 4WD", "pajero"),
        ("Toyota Noah or Voxy", "7-8 seats, import", "noah"),
    ]),
]

CSS = """
@font-face{font-family:M;src:url("../../../Monsoor Motors/Brand Kit/00 Fonts/Montserrat-Variable.ttf");font-weight:100 900}
:root{--navy:#0F2747;--orange:#FF5F15;--white:#F7F5F2;--grey:#5E6778;--line:#E6E1DA;--soft:#FFB08A}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;font-family:M,sans-serif;color:var(--navy)}
body{background:var(--orange);padding:18px 40px 0;display:flex;flex-direction:column;gap:14px;overflow:hidden;position:relative}
body::before{content:"";position:absolute;right:-220px;top:-260px;width:620px;height:620px;border-radius:50%;background:rgba(255,255,255,.10)}
header{display:flex;align-items:center;gap:22px;position:relative}
.logo{background:var(--white);border-radius:18px;padding:10px 18px;flex:none}
.logo img{height:50px;display:block}
h1{font-size:50px;white-space:nowrap;font-weight:900;line-height:1;letter-spacing:-2.2px}
.tag{margin-left:auto;background:var(--navy);color:var(--white);font-weight:800;font-size:18px;padding:9px 16px;border-radius:12px;white-space:nowrap;text-align:center;line-height:1.3}
.tag b{color:var(--soft)}
.grid{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:14px;position:relative;padding-bottom:4px}
.cat{background:var(--white);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;min-height:0;box-shadow:0 2px 0 rgba(15,39,71,.12)}
.hd{background:var(--navy);color:var(--white);padding:9px 16px 8px;display:flex;align-items:center;justify-content:space-between;gap:10px}
.hd h2{font-size:23px;font-weight:900;letter-spacing:-.5px;white-space:nowrap}
.chip{flex:none;background:var(--orange);color:#fff;font-weight:900;font-size:15px;border-radius:999px;padding:5px 12px;white-space:nowrap}
.cars{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:5px 8px;padding:8px 10px 5px;align-items:start}
.car{display:flex;flex-direction:column;min-height:0;min-width:0;text-align:center}
.car i{flex:none;width:100%;aspect-ratio:1.75;background:#ddd center/cover no-repeat;border-radius:9px}
.car b{font-weight:800;font-size:13.5px;letter-spacing:-.2px;line-height:1.12;margin-top:3px}
.more{aspect-ratio:1.75;display:flex;flex-direction:column;align-items:center;justify-content:center;border:2px dashed var(--soft);border-radius:10px;text-align:center;gap:2px}
.more b{font-size:16px;font-weight:900;color:var(--orange)}
.more span{font-size:12px;font-weight:700;color:var(--grey)}
.credit{font-size:10.5px;font-weight:500;opacity:.6;line-height:1.3}
.car span{font-weight:600;font-size:11.5px;color:var(--grey);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:1px}
.ft{border-top:3px solid var(--orange);padding:5px 18px 7px;font-weight:800;font-size:14px;display:flex;justify-content:space-between;align-items:center}
.ft em{font-style:normal;color:var(--orange)}
.cfp{background:var(--navy);color:var(--white);border-radius:18px;padding:22px 26px;display:flex;flex-direction:column;justify-content:center;gap:10px;position:relative;overflow:hidden}
.cfp .k{align-self:flex-start;background:var(--orange);color:#fff;font-weight:900;font-size:14px;letter-spacing:.8px;border-radius:7px;padding:4px 9px}
.cfp h2{font-size:38px;font-weight:900;line-height:1.02;letter-spacing:-1.2px}
.cfp h2 em{font-style:normal;color:var(--orange)}
.cfp p{font-size:16px;font-weight:600;line-height:1.35;color:#D9DEE8;position:relative}
.cfp .num{align-self:flex-start;background:var(--orange);color:#fff;border-radius:40px;font-weight:900;font-size:30px;padding:8px 22px;letter-spacing:.5px;position:relative}
footer{background:var(--navy);color:var(--white);margin:0 -40px;padding:12px 40px 22px;display:flex;flex-direction:column;gap:8px;position:relative}
.cta{display:flex;align-items:center;justify-content:space-between;gap:24px}
.cta h3{font-size:25px;font-weight:900;line-height:1.1;letter-spacing:-.5px}
.cta h3 em{font-style:normal;color:var(--orange)}
.cta p{font-size:13.5px;font-weight:600;line-height:1.35;color:#D9DEE8;margin-top:4px}
.cta p.v{color:var(--soft);font-weight:700;font-size:14.5px}
.call{flex:none;background:var(--orange);color:#fff;border-radius:44px;font-weight:900;font-size:32px;padding:10px 28px;letter-spacing:.5px}
.fine{font-size:15px;font-weight:500;opacity:.85;display:flex;justify-content:space-between}
"""


def cat(title, chip, note, cars):
    rows = "".join(f"<div class=car><i style=\"background-image:url('img/{k}.jpg')\"></i><b>{m}</b><span>{s}</span></div>" for m, s, k in cars)
    if len(cars) < 6:
        rows += '<div class="more"><b>Many more</b><span>Ask us for any model</span></div>'
    foot_html = (f'<div class="ft"><span>{note}</span></div>' if note
                 else '<div class="ft"><span><em>Call us</em> for today\'s price</span></div>')
    return (f'<article class="cat"><div class="hd"><h2>{title}</h2><span class="chip">{chip}</span></div>'
            f'<div class="cars">{rows}</div>{foot_html}</article>')


def credit_line():
    c = json.loads((HERE / "img" / "credits.json").read_text())
    names = sorted({v["artist"].replace("User:", "").rstrip(".") for v in c.values()}, key=str.lower)
    return ("Photos: our own cars where we have them; the rest are examples from Wikimedia Commons (plates blurred, edges extended slightly) by "
            + ", ".join(names) + ". Licences CC BY-SA 4.0, CC BY-SA 3.0, CC BY 2.0, CC0. Photos are examples, not stock.")


def build_html():
    global CREDIT
    CREDIT = credit_line()
    tiles = [cat(*c) for c in CATS]
    tiles.append('<article class="cfp"><span class="k">CALL US FOR PRICE</span>'
                 '<h2>Can\'t see your car? <em>We\'ll find it.</em></h2>'
                 '<p>Tell us the model, year and budget. We search local stock and Japanese auctions and call you back with a price.</p>'
                 '<span class="num">0434 137 393</span></article>')
    return ('<!DOCTYPE html>\n<html lang="en-AU"><head><meta charset="utf-8"><title>Monsoor Motors car categories (flyer back)</title>'
            f'<style>{CSS}</style></head>\n<body>\n<header>\n'
            '  <div class="logo"><img src="../../../Monsoor Motors/Brand Kit/01 Logo/Monsoor-Logo-Horizontal-Navy.png" alt="Monsoor Motors"></div>\n'
            '  <h1>Find your next car</h1>\n'
            '  <span class="tag">Buy · Import · <b>Finance</b><br>Licensed dealer</span>\n</header>\n'
            '<section class="grid">\n' + "\n".join(tiles) + '\n</section>\n'
            '<footer>\n  <div class="cta"><div class="q"><h3>Visit or call us <em>today</em></h3>'
            '<p>Cars shown are examples of what we can source; year, kilometres and price vary. Prices plus stamp duty and government charges.</p>'
            '<p class="v">Finance available · Warranty options · Rent to own</p></div>'
            '<span class="call">0434 137 393</span></div>\n'
            '  <div class="fine"><span>530 Albany Hwy, Victoria Park WA 6100</span><span>monsoormotors.com.au</span><span>Dealer licence MD32748</span></div>\n'
            f'  <div class="credit">{CREDIT}</div>\n'
            '</footer>\n</body></html>\n')


def shot(html, out, scale):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1080,1350", f"--force-device-scale-factor={scale}", "--virtual-time-budget=4000",
                    f"--screenshot={out}", html.as_uri()], check=True, capture_output=True)


def print_ready(front_png, back_png, out_pdf, bleed_mm=3):
    """2-sided print file: trim 210 x 262.5 mm, 3 mm bleed (edge pixels extended), TrimBox/BleedBox set."""
    import numpy as np
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    pxmm = 3240 / 210
    b = round(bleed_mm * pxmm)
    pages = [Image.fromarray(np.pad(np.array(Image.open(f).convert("RGB")), ((b, b), (b, b), (0, 0)), mode="edge"))
             for f in (front_png, back_png)]
    tmp = out_pdf.with_suffix(".tmp.pdf")
    pages[0].save(tmp, "PDF", resolution=pxmm * 25.4, save_all=True, append_images=pages[1:], quality=95)
    pt = 72 / (pxmm * 25.4)
    w = PdfWriter(clone_from=PdfReader(str(tmp)))
    for pg in w.pages:
        W_, H_ = float(pg.mediabox.width), float(pg.mediabox.height)
        pg.trimbox = RectangleObject([b * pt, b * pt, W_ - b * pt, H_ - b * pt])
        pg.bleedbox = RectangleObject([0, 0, W_, H_])
    w.add_metadata({"/Title": "Monsoor Motors flyer: C-HR pre-order (front) + find your next car (back)",
                    "/Author": "Monsoor Motors Pty Ltd"})
    w.write(str(out_pdf)); tmp.unlink()


def main():
    html = HERE / "back.html"
    html.write_text(build_html(), encoding="utf-8")
    if "--html" in sys.argv:
        return
    png1, png3 = FINAL / "Monsoor-Categories-BACK-1080x1350.png", FINAL / "Monsoor-Categories-BACK-PRINT-3240x4050.png"
    shot(html, png1, 1)
    shot(html, png3, 3)
    jpg = FINAL / "Monsoor-Categories-BACK-1080x1350.jpg"
    Image.open(png1).convert("RGB").save(jpg, quality=92)
    shutil.copy(jpg, FLYER / f"{DATE} Monsoor-Flyer-BACK-Categories-WhatsApp-Facebook-1080x1350.jpg")
    front3 = FINAL / "Monsoor-CHR-Hybrid-Preorder-FINAL-PRINT-3240x4050.png"
    print_ready(front3, png3, FLYER / f"{DATE} Monsoor-Flyer-FINAL-2-SIDED-PRINT-210x262.5mm-3mm-bleed.pdf")
    Image.open(png3).convert("RGB").resize((2160, 2700), Image.LANCZOS).save(
        FLYER / f"{DATE} Monsoor-Flyer-FINAL-BACK-HD-2160x2700.jpg", quality=92)
    print("done")


if __name__ == "__main__":
    main()
