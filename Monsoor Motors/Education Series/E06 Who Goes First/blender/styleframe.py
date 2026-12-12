"""Overlay mock for the E06 style frames (quiz moment). Usage: python styleframe.py raw.png out.png"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/Users/mdarfanuzzaman/Library/Fonts/Montserrat-Variable.ttf"
NAVY, ORANGE, WHITE = (15, 39, 71), (255, 95, 21), (247, 245, 242)
LOGO = "../../../../Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.png"


def font(size, weight="ExtraBold"):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def frosted(img, box, radius, tint=(247, 245, 242, 205)):
    x0, y0, x1, y1 = box
    region = img.crop(box).filter(ImageFilter.GaussianBlur(18))
    img.paste(region, box[:2])
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle(box, radius, fill=tint)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 10, x1, y1 + 10), radius, fill=(3, 11, 23, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(sh)
    img.alpha_composite(ov)


def badge(img, cx, cy, letter, fill, fg):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    r = 46
    d.ellipse((cx - r - 6, cy - r - 6 + 8, cx + r + 6, cy + r + 6 + 8), fill=(3, 11, 23, 110))
    ov = ov.filter(ImageFilter.GaussianBlur(8))
    d = ImageDraw.Draw(ov)
    d.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), fill=WHITE + (255,))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill + (255,))
    f = font(54, "Black")
    d.text((cx, cy + 2), letter, font=f, fill=fg, anchor="mm")
    img.alpha_composite(ov)


def arrow(img, pts, color):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.line(pts, fill=color + (235,), width=14, joint="curve")
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    L = 40
    tip = (x1 + 14 * math.cos(a), y1 + 14 * math.sin(a))
    left = (x1 - L * math.cos(a - 0.6), y1 - L * math.sin(a - 0.6))
    right = (x1 - L * math.cos(a + 0.6), y1 - L * math.sin(a + 0.6))
    d.polygon([tip, left, right], fill=color + (235,))
    img.alpha_composite(ov)


def main(raw, out):
    img = Image.open(raw).convert("RGBA")
    d = ImageDraw.Draw(img)
    # dashed path arrows showing where each car wants to go
    arrow(img, [(411, 1150), (411, 760)], ORANGE)
    arrow(img, [(840, 910), (430, 910)], WHITE)
    # quiz card (inside safe area: below 250 px)
    frosted(img, (90, 270, 990, 520), 44)
    d = ImageDraw.Draw(img)
    chip = (130, 300, 380, 352)
    d.rounded_rectangle(chip, 26, fill=ORANGE)
    d.text(((chip[0] + chip[2]) / 2, (chip[1] + chip[3]) / 2 + 1), "ROAD RULE QUIZ", font=font(26, "Bold"), fill=WHITE, anchor="mm")
    d.text((130, 375), "WHO GOES FIRST?", font=font(84, "Black"), fill=NAVY)
    d.text((132, 468), "No signs. No lights. Perth suburb.", font=font(30, "SemiBold"), fill=(15, 39, 71, 200))
    # badges on the cars
    badge(img, 411 - 95, 1286, "A", NAVY, WHITE)
    badge(img, 960, 910 - 95, "B", ORANGE, WHITE)
    # bottom prompt (above the bottom 400 px safe line)
    frosted(img, (250, 1420, 830, 1505), 42, tint=(15, 39, 71, 215))
    d = ImageDraw.Draw(img)
    d.text((540, 1463), "Comment A or B", font=font(40, "ExtraBold"), fill=WHITE, anchor="mm")
    # watermark logo top left ~55%
    lg = Image.open(LOGO).convert("RGBA")
    lg.thumbnail((300, 80))
    a = lg.split()[3].point(lambda v: int(v * 0.55))
    lg.putalpha(a)
    img.alpha_composite(lg, (48, 150))
    img.convert("RGB").save(out, quality=95)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
