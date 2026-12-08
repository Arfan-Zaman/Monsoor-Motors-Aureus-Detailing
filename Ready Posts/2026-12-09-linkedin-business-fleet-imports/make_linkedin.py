"""LinkedIn post: business vehicles imported for fleets and corporate transport (1080x1350, 4:5).

Graphic only (owner chose no photo, no credits, 9 Dec 2026). Brand colours only: navy, orange accent,
warm white. Reuses helpers from the C-HR static.

Usage: /opt/miniconda3/bin/python -I make_linkedin.py OUT.png
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "2026-12-08-chr-1-booked-2-left"))
from make_post import font, NAVY, ORANGE, WARM, DEEP, W, H, LOGO, PHONE

SOFT = (247, 245, 242, 200)
X0 = 72


def bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    t = y / H
    img = np.array(DEEP, np.float32) * (1 - t[..., None]) + np.array(NAVY, np.float32) * t[..., None]
    g = np.exp(-(((x - 980) / 520) ** 2 + ((y - 120) / 420) ** 2))
    img += g[..., None] * np.array([120, 40, 6], np.float32) * 0.30
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # faint lane lines, bottom right: a quiet road motif
    ln = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ln)
    for i in range(6):
        o = i * 120
        d.line((620 + o, H, 1080 + o, 560), fill=(247, 245, 242, 10), width=3)
    im.alpha_composite(ln)
    return im


def row(base, y, model, use, idx):
    d = ImageDraw.Draw(base)
    x1, h = W - X0, 104
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((X0 + 4, y + 10, x1 + 4, y + h + 10), 22, fill=(0, 0, 0, 90))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle((X0, y, x1, y + h), 22, fill=(30, 60, 104, 150),
                                           outline=(247, 245, 242, 40), width=2)
    base.alpha_composite(card)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((X0, y + 22, X0 + 8, y + h - 22), 4, fill=ORANGE)
    fn = font(26, b"ExtraBold")
    d.text((X0 + 36, y + 14), f"0{idx}", font=fn, fill=ORANGE)
    d.text((X0 + 36, y + 44), model, font=font(36, b"Bold"), fill=WARM)
    f2 = font(23, b"Medium"); tw = d.textlength(use, font=f2)
    d.text((x1 - 34 - tw, y + 54), use, font=f2, fill=SOFT)


def step(base, cx, y, n, l1, l2):
    d = ImageDraw.Draw(base)
    r = 30
    d.ellipse((cx - r, y, cx + r, y + 2 * r), fill=ORANGE)
    f = font(30, b"ExtraBold"); tw = d.textlength(n, font=f)
    l, t, rr, b = f.getbbox(n)
    d.text((cx - tw / 2, y + r - (t + b) / 2), n, font=f, fill=WARM)
    for k, s in enumerate((l1, l2)):
        fs = font(23, b"SemiBold"); tw = d.textlength(s, font=fs)
        d.text((cx - tw / 2, y + 2 * r + 16 + k * 30), s, font=fs, fill=WARM)


def main(out):
    im = bg(); d = ImageDraw.Draw(im)
    logo = Image.open(LOGO).convert("RGBA"); lw = 300
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, (X0, 64))
    # chip, top right
    f = font(22, b"ExtraBold"); s = "FOR BUSINESS"; tw = d.textlength(s, font=f)
    d.rounded_rectangle((W - X0 - tw - 44, 76, W - X0, 120), 22, outline=ORANGE, width=2)
    d.text((W - X0 - tw - 22, 86), s, font=f, fill=ORANGE)

    d.text((X0, 196), "FLEETS  ·  STAFF TRANSPORT  ·  CORPORATE", font=font(24, b"Bold"), fill=ORANGE)
    fh = font(92, b"ExtraBold")
    for i, (s, c) in enumerate((("WORK VEHICLES,", WARM), ("IMPORTED FOR", WARM), ("YOUR BUSINESS.", ORANGE))):
        d.text((X0, 240 + i * 104), s, font=fh, fill=c)
    d.text((X0, 574), "Sourced from Japanese auction. You see the auction sheet before we bid.",
           font=font(24, b"Medium"), fill=SOFT)

    rows = [("Toyota HiAce Van", "Trades · deliveries · service"),
            ("Toyota HiAce Commuter", "Staff and site crew transport"),
            ("Toyota Alphard", "Executive and client travel")]
    for i, (m, u) in enumerate(rows):
        row(im, 650 + i * 124, m, u, i + 1)

    d = ImageDraw.Draw(im)
    d.text((X0, 1032), "HOW IT WORKS", font=font(22, b"ExtraBold"), fill=ORANGE)
    d.line((X0 + 212, 1046, W - X0, 1046), fill=(247, 245, 242, 50), width=2)
    steps = [("1", "Tell us", "the brief"), ("2", "See the", "auction sheet"),
             ("3", "We import", "it for you"), ("4", "Finance and", "warranty")]
    span = (W - 2 * X0) / 4
    for i, (n, a, b) in enumerate(steps):
        step(im, X0 + span * (i + 0.5), 1074, n, a, b)
    d = ImageDraw.Draw(im)

    # footer
    d.line((X0, 1238, W - X0, 1238), fill=(247, 245, 242, 50), width=2)
    num = "0434 137 393"; fn_ = font(44, b"Bold")
    icon = Image.open(PHONE).convert("RGBA").resize((48, 48), Image.LANCZOS)
    im.alpha_composite(icon, (X0, 1260)); d = ImageDraw.Draw(im)
    l, t, r, b = fn_.getbbox(num); d.text((X0 + 62, 1284 - (t + b) / 2), num, font=fn_, fill=WARM)
    fr = font(21, b"Medium")
    for k, s in enumerate(("monsoormotors.com.au  ·  Victoria Park WA", "MV Dealership Licence MD32748")):
        tw = d.textlength(s, font=fr); d.text((W - X0 - tw, 1256 + k * 30), s, font=fr, fill=SOFT)
    im.convert("RGB").save(out, quality=95)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1])
