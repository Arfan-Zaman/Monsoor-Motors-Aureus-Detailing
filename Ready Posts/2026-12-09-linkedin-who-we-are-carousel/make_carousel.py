"""LinkedIn 'Who we are' carousel: 5 slides 1080x1350, exported as PNGs + one PDF for a document post.

Company voice, verified facts only (playbook section 1). Brand colours only. No credits.
Usage: /opt/miniconda3/bin/python -I make_carousel.py
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "2026-12-08-chr-1-booked-2-left"))
from make_post import font, NAVY, ORANGE, WARM, DEEP, W, H, LOGO, PHONE

SOFT = (247, 245, 242, 200)
X0 = 80
N = 5


def bg(glow_x=980, glow_y=120):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    t = y / H
    img = np.array(DEEP, np.float32) * (1 - t[..., None]) + np.array(NAVY, np.float32) * t[..., None]
    g = np.exp(-(((x - glow_x) / 520) ** 2 + ((y - glow_y) / 420) ** 2))
    img += g[..., None] * np.array([120, 40, 6], np.float32) * 0.28
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def frame(im, page, logo_w=220):
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.resize((logo_w, int(logo_w * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, (X0, 70))
    d = ImageDraw.Draw(im)
    f = font(22, b"Bold"); s = f"{page} / {N}"; tw = d.textlength(s, font=f)
    d.text((W - X0 - tw, 92), s, font=f, fill=SOFT)
    d.line((X0, 1240, W - X0, 1240), fill=(247, 245, 242, 50), width=2)
    d.text((X0, 1262), "Monsoor Motors  ·  Victoria Park, Perth", font=font(21, b"Medium"), fill=SOFT)
    if page < N:
        f = font(22, b"ExtraBold"); s = "SWIPE  →"; tw = d.textlength(s, font=f)
        d.text((W - X0 - tw, 1262), s, font=f, fill=ORANGE)
    else:
        f = font(21, b"Medium"); s = "MV Dealership Licence MD32748"; tw = d.textlength(s, font=f)
        d.text((W - X0 - tw, 1262), s, font=f, fill=SOFT)
    return ImageDraw.Draw(im)


def eyebrow(d, y, s):
    d.text((X0, y), s, font=font(24, b"ExtraBold"), fill=ORANGE)


def lines(d, y, rows, size, gap, weight=b"ExtraBold"):
    f = font(size, weight)
    for i, (s, c) in enumerate(rows):
        d.text((X0, y + i * gap), s, font=f, fill=c)
    return y + len(rows) * gap


def card(im, y, h, title, body, num=None):
    x1 = W - X0
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((X0 + 4, y + 10, x1 + 4, y + h + 10), 22, fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(c).rounded_rectangle((X0, y, x1, y + h), 22, fill=(30, 60, 104, 150), outline=(247, 245, 242, 40), width=2)
    im.alpha_composite(c)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((X0, y + 24, X0 + 8, y + h - 24), 4, fill=ORANGE)
    tx = X0 + 40
    if num:
        r = 28; cy = y + h / 2
        d.ellipse((tx, cy - r, tx + 2 * r, cy + r), fill=ORANGE)
        f = font(28, b"ExtraBold"); tw = d.textlength(num, font=f); l, t, rr, b = f.getbbox(num)
        d.text((tx + r - tw / 2, cy - (t + b) / 2), num, font=f, fill=WARM)
        tx += 2 * r + 28
    d.text((tx, y + h / 2 - 40), title, font=font(34, b"Bold"), fill=WARM)
    d.text((tx, y + h / 2 + 6), body, font=font(24, b"Medium"), fill=SOFT)


def slide1():
    im = bg(); d = frame(im, 1)
    eyebrow(d, 330, "WHO WE ARE")
    y = lines(d, 380, [("A LICENSED", WARM), ("PERTH CAR", WARM), ("DEALER,", WARM), ("BUILT ON TRUST.", ORANGE)], 96, 108)
    d.rounded_rectangle((X0, y + 30, X0 + 120, y + 38), 4, fill=ORANGE)
    d.text((X0, y + 70), "We import, buy, sell and finance quality cars", font=font(30, b"Medium"), fill=SOFT)
    d.text((X0, y + 112), "for Perth drivers and businesses.", font=font(30, b"Medium"), fill=SOFT)
    return im


def slide2():
    im = bg(200, 200); d = frame(im, 2)
    eyebrow(d, 230, "WHAT WE DO")
    lines(d, 276, [("FOUR SERVICES,", WARM), ("ONE TEAM.", ORANGE)], 84, 96)
    rows = [("Import", "Hand-picked at Japanese auctions"),
            ("Buy", "Quality used cars, fair drive-away prices"),
            ("Sell", "A fair offer on your car"),
            ("Finance", "Finance, warranty and rent to own available")]
    for i, (t, b) in enumerate(rows):
        card(im, 520 + i * 166, 140, t, b)
    return im


def slide3():
    im = bg(); d = frame(im, 3)
    eyebrow(d, 230, "HOW WE IMPORT")
    lines(d, 276, [("NO GUESSWORK.", WARM), ("NO SURPRISES.", ORANGE)], 84, 96)
    rows = [("1", "Tell us what you need", "Model, budget, how you'll use it"),
            ("2", "See the auction sheet", "Grade, kilometres and condition first"),
            ("3", "We bid and import", "Only with your go-ahead"),
            ("4", "Drive it away", "Finance and warranty available")]
    for i, (n, t, b) in enumerate(rows):
        card(im, 520 + i * 166, 140, t, b, num=n)
    return im


def slide4():
    im = bg(200, 200); d = frame(im, 4)
    eyebrow(d, 230, "HOW WE WORK")
    lines(d, 276, [("THE STANDARD", WARM), ("WE HOLD.", ORANGE)], 84, 96)
    rows = [("Licensed", "MV Dealership Licence MD32748"),
            ("Transparent", "You see the auction sheet before we bid"),
            ("Fair", "Drive-away prices, no surprises"),
            ("Local", "Family-run, on Albany Hwy, Victoria Park")]
    for i, (t, b) in enumerate(rows):
        card(im, 520 + i * 166, 140, t, b)
    return im


def slide5():
    im = bg(540, 300); d = frame(im, 5)
    eyebrow(d, 300, "LET'S TALK")
    y = lines(d, 350, [("FOR YOU OR", WARM), ("YOUR BUSINESS.", ORANGE)], 92, 104)
    d.text((X0, y + 30), "One car or a small fleet: tell us what you need.", font=font(30, b"Medium"), fill=SOFT)
    num = "0434 137 393"; fn_ = font(72, b"Bold")
    icon = Image.open(PHONE).convert("RGBA").resize((76, 76), Image.LANCZOS)
    yy = y + 130; im.alpha_composite(icon, (X0, yy)); d = ImageDraw.Draw(im)
    l, t, r, b = fn_.getbbox(num); d.text((X0 + 96, yy + 38 - (t + b) / 2), num, font=fn_, fill=WARM)
    f = font(32, b"SemiBold")
    for k, s in enumerate(("info@monsoormotors.com.au", "monsoormotors.com.au", "530 Albany Hwy, Victoria Park WA 6100")):
        d.text((X0, yy + 140 + k * 54), s, font=f, fill=WARM if k < 2 else SOFT)
    d.text((X0, yy + 340), "Built on trust. Driven by community.", font=font(30, b"SemiBoldItalic") if False else font(30, b"Bold"), fill=ORANGE)
    return im


if __name__ == "__main__":
    pages = [s() for s in (slide1, slide2, slide3, slide4, slide5)]
    rgb = [p.convert("RGB") for p in pages]
    for i, p in enumerate(rgb, 1):
        p.save(os.path.join(HERE, f"Who-We-Are-Slide-{i}.png"))
    pdf = os.path.join(HERE, "Monsoor-Motors-Who-We-Are-LinkedIn-Carousel.pdf")
    rgb[0].save(pdf, save_all=True, append_images=rgb[1:], resolution=150)
    print("wrote", pdf)
