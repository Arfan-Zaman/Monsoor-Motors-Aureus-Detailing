"""C-HR "1 booked. 2 left." static, listing-card layout (1080x1350).

Each car sits in its own card, so the three auction photos (shot at different angles and
heights) never have to share one fake floor. Two large cards for the available cars, a slim
card for the booked one. Brand colours only. Reuses helpers from make_post.py.

Usage: /opt/miniconda3/bin/python -I make_post_cards.py cutouts OUT.png
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_post import (font, car, text_c, spaced, NAVY, ORANGE, WARM, DEEP, W, H, LOGO, PHONE)


def bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    t = y / H
    img = np.array(DEEP, np.float32) * (1 - t[..., None]) + np.array(NAVY, np.float32) * t[..., None]
    g = np.exp(-(((x - W / 2) / 560) ** 2 + ((y - 300) / 260) ** 2))
    img += g[..., None] * np.array([120, 40, 6], np.float32) * 0.35
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def card(base, x0, y0, x1, y1, glow=True):
    w, h = x1 - x0, y1 - y0
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 6, y0 + 16, x1 + 6, y1 + 16), 30, fill=(0, 0, 0, 120))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    yy = np.linspace(0, 1, h)[:, None, None]
    top, bot = np.array([30, 60, 104], np.float32), np.array([14, 34, 64], np.float32)
    fill = (top * (1 - yy) + bot * yy) * np.ones((1, w, 1))
    if glow:  # soft orange floor light under the car
        xx = np.linspace(-1, 1, w)[None, :, None]; ys = np.linspace(0, 1, h)[:, None, None]
        fill += np.exp(-((xx / 0.55) ** 2 + ((ys - 0.66) / 0.12) ** 2)) * np.array([110, 38, 6], np.float32) * 0.45
    c = Image.fromarray(np.clip(fill, 0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    base.paste(c, (x0, y0), m)
    ImageDraw.Draw(base).rounded_rectangle((x0, y0, x1, y1), 30, outline=(247, 245, 242, 46), width=2)


def put_car(base, c, cx, bottom, dim=0.0):
    x, y = int(cx - c.width / 2), int(bottom - c.height)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((x + c.width * 0.08, bottom - 18, x + c.width * 0.92, bottom + 16), fill=(0, 0, 0, 175))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    if dim:
        a = np.array(c).astype(np.float32); a[..., :3] *= (1 - dim)
        c = Image.fromarray(a.astype(np.uint8), "RGBA")
    base.alpha_composite(c, (x, y))


def chip(base, x, y, text, fill, fg=WARM, size=24):
    f = font(size, b"ExtraBold"); d = ImageDraw.Draw(base)
    tw = d.textlength(text, font=f); w, h = int(tw + 36), size + 22
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=fill)
    d.text((x + 18, y + 9), text, font=f, fill=fg)
    return w


def main(cuts, out):
    im = bg(); d = ImageDraw.Draw(im)
    logo = Image.open(LOGO).convert("RGBA"); lw = 250
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, ((W - lw) // 2, 46))
    spaced(d, W / 2, 140, "C-HR HYBRIDS · STRAIGHT FROM JAPANESE AUCTION", font(23, b"Bold"), ORANGE, 3)
    fh = font(116, b"ExtraBold")
    text_c(d, 176, "1 BOOKED.", fh, WARM)
    text_c(d, 296, "2 LEFT.", fh, ORANGE)

    # two available cars, one card each
    specs = [("bruno_cut.png", 0, "2019 C-HR Mode-Bruno", "Japan-only · 106k km"),
             ("wbroof_cut.png", 1, "2019 C-HR Hybrid", "Pearl white · 44k km")]
    for k, (fn, er, name, fact) in enumerate(specs):
        x0 = 40 + k * 510; x1 = x0 + 490; y0, y1 = 448, 900
        card(im, x0, y0, x1, y1)
        # fit the whole car inside the card: below the chip, above the name, inside the sides
        c = car(os.path.join(cuts, fn), 420, erode=er)
        box_top, box_bot = y0 + 84, y0 + 326
        if c.height > box_bot - box_top:
            c = c.resize((int(c.width * (box_bot - box_top) / c.height), box_bot - box_top), Image.LANCZOS)
        put_car(im, c, (x0 + x1) / 2, box_bot)
        chip(im, x0 + 22, y0 + 22, "AVAILABLE", ORANGE)
        d = ImageDraw.Draw(im)
        f1, f2 = font(34, b"Bold"), font(25, b"Medium")
        tw = d.textlength(name, font=f1); d.text(((x0 + x1 - tw) / 2, y0 + 346), name, font=f1, fill=WARM)
        tw = d.textlength(fact, font=f2); d.text(((x0 + x1 - tw) / 2, y0 + 396), fact, font=f2, fill=(247, 245, 242, 205))

    # booked car, slim card
    x0, y0, x1, y1 = 40, 918, 1040, 1104
    card(im, x0, y0, x1, y1, glow=False)
    c = car(os.path.join(cuts, "black_cut.png"), 250, erode=1)
    if c.height > (y1 - y0) - 40:
        c = c.resize((int(c.width * ((y1 - y0) - 40) / c.height), (y1 - y0) - 40), Image.LANCZOS)
    put_car(im, c, x0 + 28 + c.width / 2, y1 - 20, dim=0.10)
    d = ImageDraw.Draw(im)
    tx = x0 + 56 + c.width
    d.text((tx, y0 + 48), "Black C-HR Hybrid", font=font(32, b"Bold"), fill=WARM)
    d.text((tx, y0 + 96), "2019 · 101k km · body kit", font=font(24, b"Medium"), fill=(247, 245, 242, 205))
    f = font(34, b"ExtraBold"); tw = d.textlength("PRE-BOOKED", font=f)
    bx1 = x1 - 34; bx0 = bx1 - tw - 52
    d.rounded_rectangle((bx0, y0 + 62, bx1, y0 + 124), 14, fill=ORANGE)
    d.text((bx0 + 26, y0 + 73), "PRE-BOOKED", font=f, fill=WARM)

    # footer
    text_c(d, 1132, "Refundable deposit  ·  See the auction sheet before you pay", font(28, b"SemiBold"), WARM)
    num = "0434 137 393"; fn_ = font(54, b"Bold")
    icon = Image.open(PHONE).convert("RGBA").resize((58, 58), Image.LANCZOS)
    tw = d.textlength(num, font=fn_); x = (W - (58 + 18 + tw)) / 2; yy = 1186
    im.alpha_composite(icon, (int(x), yy)); d = ImageDraw.Draw(im)
    l, t, r, b = fn_.getbbox(num); d.text((x + 76, yy + 29 - (t + b) / 2), num, font=fn_, fill=WARM)
    text_c(d, 1280, "530 Albany Hwy, Victoria Park  ·  MV Dealership Licence MD32748", font(20, b"Medium"), WARM)
    im.convert("RGB").save(out, quality=95)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
