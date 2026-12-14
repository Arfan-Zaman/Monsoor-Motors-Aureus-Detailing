"""Cut the car row out of the supplied graphics, soften and flatten it, and add camera depth.
Usage: python -I prep.py <src.jpeg> <out.png> <y0> <y1> <boxes as x0,y0,x1,y1;...>"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance

src, out, y0, y1, boxes = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
kills = sys.argv[6] if len(sys.argv) > 6 else ""
im = Image.open(src).convert("RGB")
W = im.width
band = im.crop((0, y0, W, y1))
S = 2160 / W
band = band.resize((2160, round(band.height * S)), Image.LANCZOS)
bw, bh = band.size

# Soft, flat, balanced: take the HDR crunch out
soft = band.filter(ImageFilter.GaussianBlur(1.1))
soft = ImageEnhance.Contrast(soft).enhance(0.86)
soft = ImageEnhance.Color(soft).enhance(0.88)
a = np.asarray(soft).astype(np.float32)
# lift shadows a touch, roll off highlights (flatter tone curve)
a = 255 * (0.06 + 0.88 * (a / 255) ** 0.92)
soft = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# Depth: background falls out of focus, cars and near ground stay sharp-ish
bg = soft.filter(ImageFilter.GaussianBlur(14))
mask = Image.new("L", (bw, bh), 0)
d = ImageDraw.Draw(mask)
for b in boxes.split(";"):
    x0, by0, x1, by1 = [int(v) for v in b.split(",")]
    d.rounded_rectangle(((x0) * S, (by0 - y0) * S, (x1) * S, (by1 - y0) * S), radius=60, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(28))
m = np.asarray(mask).astype(np.float32) / 255
ramp = np.clip((np.arange(bh) - bh * 0.80) / (bh * 0.2), 0, 1)[:, None]  # near ground sharper
m = np.maximum(m, ramp * 0.7)[..., None]
res = np.asarray(soft).astype(np.float32) * m + np.asarray(bg).astype(np.float32) * (1 - m)

# Gentle haze toward brand navy in the background only (cool, even light)
navy = np.array([15, 39, 71], np.float32)
res = res * (1 - (1 - m) * 0.35) + navy * ((1 - m) * 0.35)
res = Image.fromarray(np.clip(res, 0, 255).astype(np.uint8))
# Remove old signage: heavy blur + navy wash inside each kill box (source coords)
for b in filter(None, kills.split(";")):
    x0, ky0, x1, ky1 = [int(v) for v in b.split(",")]
    box = (round(x0 * S), round((ky0 - y0) * S), round(x1 * S), round((ky1 - y0) * S))
    km = Image.new("L", res.size, 0); ImageDraw.Draw(km).rectangle(box, fill=255)
    km = km.filter(ImageFilter.GaussianBlur(30))
    wash = Image.blend(res.filter(ImageFilter.GaussianBlur(45)), Image.new("RGB", res.size, (15, 39, 71)), 0.75)
    res = Image.composite(wash, res, km)
res.save(out)
print(out, bw, bh)
