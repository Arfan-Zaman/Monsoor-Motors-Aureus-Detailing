"""Aureus Detailing Facebook cover (3280x1440, 2x of 1640x720).

Usage: /opt/miniconda3/bin/python -I Tools/aureus_cover.py <background.png> <out.png>

Text block sits left, inside the mobile safe area (Facebook crops about 360 px
off each side on phones and about 100 px top/bottom on desktop). The bottom-left
corner stays empty for the profile picture.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Aureus Detailing/04 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Aureus Detailing/02 Logo/PNG/aureus-stacked-3d-chrome.png"
W, H = 3280, 1440
NAVY = (7, 26, 51)
AQUA = (0, 168, 168)
WHITE = (245, 248, 252)


def font(size, weight):
    f = ImageFont.truetype(str(FONT), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def spaced(draw, xy, text, f, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking
    return x


def spaced_width(draw, text, f, tracking):
    return sum(draw.textlength(c, font=f) for c in text) + tracking * (len(text) - 1)


def main(bg_path, out_path):
    bg = Image.open(bg_path).convert("RGB")
    # cover-crop to 3280x1440, keep the car (right) in frame
    scale = max(W / bg.width, H / bg.height)
    bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
    left = bg.width - W  # anchor right
    top = (bg.height - H) // 2
    bg = bg.crop((left, top, left + W, top + H))

    # deepen the left side into brand navy so the text reads cleanly
    grad = Image.new("L", (W, 1))
    for x in range(W):
        # solid navy behind the text column, soft fade into the photo
        t = min(1.0, max(0.0, (1900 - x) / 650))
        t = t * t * (3 - 2 * t)  # smoothstep
        grad.putpixel((x, 0), int(250 * t))
    grad = grad.resize((W, H))
    bg = Image.composite(Image.new("RGB", (W, H), NAVY), bg, grad)

    d = ImageDraw.Draw(bg)
    cx = 960  # centre of the text column (inside mobile safe area)

    logo = Image.open(LOGO).convert("RGBA")
    lw = 640
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    ly = 200
    bg.paste(logo, (cx - lw // 2, ly), logo)
    y = ly + logo.height + 18

    sub = "by Monsoor Motors Pty Ltd"
    f_sub = font(34, 500)
    sw = spaced_width(d, sub, f_sub, 3)
    spaced(d, (cx - sw / 2, y), sub, f_sub, (205, 214, 226), 3)
    y += 100

    head = "Car Detailing in Perth"
    f_head = font(92, 700)
    hw = d.textlength(head, font=f_head)
    d.text((cx - hw / 2, y), head, font=f_head, fill=WHITE)
    y += 132

    d.rounded_rectangle((cx - 60, y, cx + 60, y + 6), radius=3, fill=AQUA)
    y += 40

    line = "Mobile or workshop  ·  Victoria Park  ·  0434 137 393"
    f_line = font(40, 500)
    lw2 = d.textlength(line, font=f_line)
    d.text((cx - lw2 / 2, y), line, font=f_line, fill=(220, 228, 238))

    bg.save(out_path, optimize=True)
    print(out_path, bg.size)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
