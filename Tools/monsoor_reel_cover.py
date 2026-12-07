"""Monsoor Motors reel cover / thumbnail (1080x1920) from a real video frame.

Layout (owner-approved 7 Dec 2026): the frame fills the card; a navy fade over the lower half
carries a big two-line headline, an orange bar + sub-line, the horizontal white logo, and the
billboard phone icon + 0434 137 393. Brand colours only. Everything important sits inside the
Instagram grid crop (y 240-1680).

Usage:
  /opt/miniconda3/bin/python -I Tools/monsoor_reel_cover.py FRAME.png OUT.png \
      --line1 "SELLING" --line2 "YOUR CAR?" --sub "We buy all makes and models."
"""
import argparse, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "Brand Kit", "00 Fonts", "Montserrat-Variable.ttf")
LOGO = os.path.join(ROOT, "Brand Kit", "01 Logo", "Monsoor-Logo-Horizontal-White.png")
PHONE = os.path.join(ROOT, "Brand Kit", "01 Logo", "Monsoor-Phone-Icon.png")
NAVY, ORANGE, WARM = (15, 39, 71), (255, 95, 21), (247, 245, 242)
W, H = 1080, 1920


def font(size, weight):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_name(weight); return f


def centred(draw, y, text, f, fill, shadow=True, base=None):
    tw = draw.textlength(text, font=f); x = (W - tw) / 2
    if shadow and base is not None:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x, y + 4), text, font=f, fill=(5, 15, 30, 170))
        base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        draw = ImageDraw.Draw(base)
    draw.text((x, y), text, font=f, fill=fill)
    return draw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame"); ap.add_argument("out")
    ap.add_argument("--line1", default="SELLING")
    ap.add_argument("--line2", default="YOUR CAR?")
    ap.add_argument("--sub", default="We buy all makes and models.")
    a = ap.parse_args()
    im = Image.open(a.frame).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    # navy fade over the lower half
    y = np.arange(H)[:, None]
    alpha = np.clip((y - 880) / 520, 0, 1) ** 1.3 * 0.94
    fade = np.zeros((H, W, 4), np.uint8); fade[..., :3] = NAVY; fade[..., 3] = (alpha * 255).astype(np.uint8)
    im.alpha_composite(Image.fromarray(fade))
    d = ImageDraw.Draw(im)
    f1 = font(128, b"ExtraBold")
    d = centred(d, 1010, a.line1, f1, WARM, base=im)
    d = centred(d, 1140, a.line2, f1, ORANGE, base=im)
    d.rounded_rectangle(((W - 110) / 2, 1300, (W + 110) / 2, 1308), 4, fill=ORANGE)
    d = centred(d, 1328, a.sub, font(44, b"SemiBold"), WARM, base=im)
    logo = Image.open(LOGO).convert("RGBA"); lw = 470
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, ((W - lw) // 2, 1440))
    num = "0434 137 393"; fn = font(54, b"Bold")
    icon = Image.open(PHONE).convert("RGBA").resize((58, 58), Image.LANCZOS)
    tw = d.textlength(num, font=fn); total = 58 + 18 + tw; x0 = (W - total) / 2; yy = 1580
    im.alpha_composite(icon, (int(x0), yy))
    d = ImageDraw.Draw(im)
    l, t, r, b = fn.getbbox(num)
    d.text((x0 + 76, yy + 29 - (t + b) / 2), num, font=fn, fill=WARM)
    im.convert("RGB").save(a.out, quality=95)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
