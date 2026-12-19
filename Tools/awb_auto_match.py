"""Automatic white balance (AWB) + exposure match for a set of car photos. No grade.

AWB (white patch): the brightest low-saturation pixels in the central car area (white or
silver paint, concrete) are taken as white; red brick, blue fences, sky and signs don't count. Gains are applied in
linear light (strength 0-1). Exposure: each photo's bright-area (92nd percentile) luminance is
pulled part-way to the set's common target with a gentle gamma, so the lighting matches.
Car paint colours are kept: only the overall cast and brightness change.

Usage: awb_auto_match.py IN_DIR OUT_DIR [--strength 0.9] [--expo 0.6]
Made 20 Dec 2026 for the Monsoor flyer photos.
"""
import argparse, pathlib
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--strength', type=float, default=0.85)
ap.add_argument('--expo', type=float, default=0.5, help='share of the exposure gap to close')
a = ap.parse_args()
src, dst = pathlib.Path(a.src), pathlib.Path(a.dst); dst.mkdir(parents=True, exist_ok=True)

def lin(x): return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def srgb(x): return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.clip(x, 0, 1) ** (1 / 2.4) - 0.055)

data = {}
for f in sorted(src.glob('*.jpg')):
    im = np.asarray(Image.open(f).convert('RGB')).astype(float) / 255
    H, W, _ = im.shape
    c = im[int(H*.2):int(H*.95), int(W*.12):int(W*.88)].reshape(-1, 3)
    mx, mn = c.max(1), c.min(1)
    sat = (mx - mn) / np.maximum(mx, 1e-3)
    redish = (c[:, 0] > c[:, 2] + 0.06) & (c[:, 0] > c[:, 1] + 0.03)        # brick pavers, red cars
    bluesat = (c[:, 2] > c[:, 0] + 0.12) & (sat > 0.22)                       # blue fence, sky, signs
    ok = (sat < 0.25) & ~redish & ~bluesat & (mx < 0.985)
    Y0 = 0.2126*c[:, 0] + 0.7152*c[:, 1] + 0.0722*c[:, 2]
    cut = np.percentile(Y0[ok], 75) if ok.sum() > 500 else 0
    neutral = c[ok & (Y0 >= cut)]                                            # white-patch: bright paint, concrete
    if len(neutral) < 300: neutral = c
    m = np.median(lin(neutral), 0)
    gains = (m.mean() / m) ** a.strength
    L = lin(im) * gains
    Y = 0.2126*L[...,0] + 0.7152*L[...,1] + 0.0722*L[...,2]
    luma = np.percentile(Y, 92)   # bright areas, so a black car is not pushed brighter
    data[f.name] = (L, gains, luma)

target = np.median([v[2] for v in data.values()])
for name, (L, gains, luma) in data.items():
    k = (target / luma) ** a.expo                      # linear exposure gain, partial
    out = srgb(np.clip(L * k, 0, 1))
    Image.fromarray((out * 255).round().astype('uint8')).save(dst / name, quality=94)
    print(f"{name:16s} gains R{gains[0]:.2f} G{gains[1]:.2f} B{gains[2]:.2f}  exposure x{k:.2f}")
