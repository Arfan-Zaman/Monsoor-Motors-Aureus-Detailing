"""Monsoor Motors number plate surround artwork (377 x 154 mm, printer template "1001 Standard MV").

Builds a print PDF (exact mm page size, vector, fonts embedded) and a PNG preview for each frame
colour, using the real logo mark from Brand Kit/01 Logo and Montserrat Bold for the wordmark.
Rendering is done with headless Google Chrome.

Run:  /opt/miniconda3/bin/python -I Tools/make_plate_surround.py
"""
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent / "Monsoor Motors"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.svg"
FONTS = ROOT.parent / "Aureus Detailing/11 Flyer/v3 Car Wash/assets/fonts"  # static weights: no Type 3 fonts in the PDF
OUT = ROOT / "Brand Kit/04 Print"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

ORANGE = "#FF5F15"  # print as PMS 172 C
VARIANTS = {
    "Navy": "#0F2747",   # main file: brand navy, ask printer for PMS 2767 C frame / flood
    "Black": "#000000",  # fallback: printer's standard 1001 MV Black frame
}

# The mark (car + sun) sits in this part of the logo's 579 x 140 viewBox.
MARK_VIEWBOX = "19 19 237 102"
MARK_RATIO = 237 / 102

PHONE = ("M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20"
         "c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z")


def logo_inner() -> str:
    svg = LOGO.read_text()
    start = svg.index(">", svg.index("<svg")) + 1
    end = svg.rindex("</svg>")
    body = svg[start:end]
    # drop metadata blocks, keep paths
    while "<metadata" in body:
        a = body.index("<metadata")
        b = body.index("</metadata>") + len("</metadata>")
        body = body[:a] + body[b:]
    return body


def html(frame: str, preview: bool) -> str:
    window_fill = "#FFFFFF" if preview else "none"
    window_stroke = "#C9CDD3" if preview else "#FF00FF"
    mark_h = 15.5
    mark_w = mark_h * MARK_RATIO
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: M; src: url('file://{FONTS}/Montserrat-600.ttf'); font-weight: 600; }}
@font-face {{ font-family: M; src: url('file://{FONTS}/Montserrat-700.ttf'); font-weight: 700; }}
@page {{ size: 377mm 154mm; margin: 0; }}
html, body {{ margin: 0; padding: 0; background: {'#E9ECEF' if preview else 'transparent'}; }}
.page {{ position: relative; width: 377mm; height: 154mm; font-family: M; }}
.frame {{ position: absolute; inset: 0; background: {frame}; border-radius: 10mm; }}
.window {{ position: absolute; left: 7mm; right: 7mm; top: 16mm; height: 112mm; border-radius: 4mm;
          background: {window_fill}; box-sizing: border-box;
          border: {'0.4mm solid' if preview else '0.25mm dashed'} {window_stroke}; }}
.top {{ position: absolute; left: 0; right: 0; top: 0; height: 16mm; display: flex; align-items: center;
       justify-content: center; gap: 3mm; color: #FFFFFF; font-weight: 700; font-size: 8.2mm;
       letter-spacing: 0.35mm; }}
.top svg {{ width: 7mm; height: 7mm; }}
.top .bar {{ width: 0.5mm; height: 7mm; background: #FFFFFF; margin: 0 2mm; }}
.top .sub {{ font-weight: 600; font-size: 6.6mm; letter-spacing: 0.6mm; }}
.bottom {{ position: absolute; left: 0; right: 0; top: 128mm; height: 26mm; display: flex; align-items: center;
          justify-content: center; gap: 6mm; color: #FFFFFF; }}
.bottom svg {{ width: {mark_w:.2f}mm; height: {mark_h}mm; margin-bottom: 2.2mm; }}
.word {{ font-weight: 700; font-size: 15.5mm; letter-spacing: 0.4mm; line-height: 1; padding-top: 0.6mm; }}
</style></head><body><div class="page">
<div class="frame"></div>
<div class="window"></div>
<div class="top">
  <svg viewBox="0 0 24 24"><path fill="{ORANGE}" d="{PHONE}"/></svg>
  <span>0434 137 393</span><span class="bar"></span><span class="sub">VIC PARK</span>
</div>
<div class="bottom">
  <svg viewBox="{MARK_VIEWBOX}">{logo_inner()}</svg>
  <span class="word">MONSOOR MOTORS</span>
</div>
</div></body></html>"""


def chrome(args):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=4", *args], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    tmp = OUT / "_plate_tmp"
    tmp.mkdir(exist_ok=True)
    for name, colour in VARIANTS.items():
        base = f"Number-Plate-Surround-377x154-{name}"
        pdf_html = tmp / f"{base}-print.html"
        png_html = tmp / f"{base}-preview.html"
        pdf_html.write_text(html(colour, preview=False))
        png_html.write_text(html(colour, preview=True))
        chrome([f"--print-to-pdf={OUT / (base + '.pdf')}", "--no-pdf-header-footer",
                "--print-to-pdf-no-header", pdf_html.as_uri()])
        # 377 x 154 mm at 96 css px per inch = 1425 x 582 px; x4 scale factor
        chrome([f"--screenshot={OUT / (base + '-preview.png')}", "--window-size=1425,582",
                png_html.as_uri()])
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    print("done:", OUT)


if __name__ == "__main__":
    main()
