"""Make a Reels-safe 9:16 from a finished 1:1 ad design.

The square design is placed inside Meta's Reels safe band (y 270-1250 of 1920,
scaled to 980 px), and the rest of the frame is a soft, darkened blur of the
same design, so nothing important sits under Meta's caption and buttons.

Usage: /opt/miniconda3/bin/python -I Tools/reels_safe_from_square.py SQUARE.png OUT.png [--scale 2]
"""
import argparse

from PIL import Image, ImageEnhance, ImageFilter, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("square")
ap.add_argument("out")
ap.add_argument("--scale", type=int, default=2, help="output = 1080x1920 * scale")
a = ap.parse_args()

s = a.scale
W, H = 1080 * s, 1920 * s
top, size = 270 * s, 980 * s
sq = Image.open(a.square).convert("RGB")

# background: square scaled to cover the full frame, blurred and darkened
bg = sq.resize((H, H), Image.LANCZOS).crop(((H - W) // 2, 0, (H - W) // 2 + W, H))
bg = bg.filter(ImageFilter.GaussianBlur(40 * s))
bg = ImageEnhance.Brightness(bg).enhance(0.45)
navy = Image.new("RGB", (W, H), (15, 39, 71))
bg = Image.blend(bg, navy, 0.35)

card = sq.resize((size, size), Image.LANCZOS)
mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=28 * s, fill=255)
# soft shadow
sh = Image.new("L", (W, H), 0)
ImageDraw.Draw(sh).rounded_rectangle(((W - size) // 2, top + 18 * s, (W + size) // 2, top + size + 18 * s), radius=28 * s, fill=150)
sh = sh.filter(ImageFilter.GaussianBlur(24 * s))
bg.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
bg.paste(card, ((W - size) // 2, top), mask)
bg.save(a.out)
print("saved", a.out, bg.size)
