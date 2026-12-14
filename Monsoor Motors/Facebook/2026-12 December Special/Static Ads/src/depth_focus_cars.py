"""Make the cars the focus with a gentle, camera-like depth of field; keep the cars untouched.
Background blur grows with distance from the cars, so the cut-out edge blends in smoothly.
Usage: python -I depth.py <scene.png> <mask.png> <out.png>"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

src, msk, out = sys.argv[1:4]
im = Image.open(src).convert("RGB")
m = Image.open(msk).convert("L").resize(im.size)
W, H = im.size
f = lambda a: np.asarray(a).astype(np.float32)

# soft, smooth alpha: close tiny gaps, then feather
m = m.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(2.2))
mm = f(m)[..., None] / 255

# depth: light blur next to the cars, a bit more further away
b_near = im.filter(ImageFilter.GaussianBlur(1.6))
b_far = im.filter(ImageFilter.GaussianBlur(4.5))
near = f(Image.fromarray((mm[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(40)))[..., None] / 255
y = np.linspace(0, 1, H)[:, None, None]
ground = np.clip((y - 0.74) / 0.12, 0, 1)          # foreground ground stays crisper
k = np.clip(near + ground, 0, 1)
bg = f(b_near) * k + f(b_far) * (1 - k)

# calm the background slightly, more at the top (building, lights)
haze = np.clip(0.20 - (y - 0.55) * 0.6, 0.04, 0.20) * (1 - near * 0.6)
navy = np.array([15, 39, 71], np.float32)
bg = bg * (0.92 + 0.08 * near) * (1 - haze) + navy * haze

car = f(ImageEnhance.Brightness(im).enhance(1.03))
res = car * mm + bg * (1 - mm)
Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(out)
print(out)
