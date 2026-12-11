"""Fix white balance of a photo from a neutral reference area, then a gentle levels stretch.

Usage: awb_fix.py SRC DST --box x0 y0 x1 y1 [--box ...] [--stretch 0.5] [--strength 1.0]
Each --box should be a surface that is truly neutral grey (studio wall, concrete floor).
Gains are computed in linear light so the reference becomes neutral; --stretch is the
percentile clipped at each end for the levels stretch (0 to skip).
Made 11 Dec 2026 for the C-HR auction studio photos.
"""
import argparse
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--box', type=int, nargs=4, action='append', required=True)
ap.add_argument('--stretch', type=float, default=0.5)
ap.add_argument('--strength', type=float, default=1.0, help='share of the correction to apply (0-1)')
a = ap.parse_args()

im = np.asarray(Image.open(a.src).convert('RGB')).astype(float) / 255
lin = np.where(im <= 0.04045, im / 12.92, ((im + 0.055) / 1.055) ** 2.4)
ref = np.concatenate([lin[y0:y1, x0:x1].reshape(-1, 3) for x0, y0, x1, y1 in a.box])
m = np.median(ref, 0)
gains = (m.mean() / m) ** a.strength
lin = np.clip(lin * gains, 0, 1)
out = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - 0.055)
if a.stretch:
    lo, hi = np.percentile(out, [a.stretch, 100 - a.stretch])
    out = np.clip((out - lo) / (hi - lo), 0, 1)
Image.fromarray((out * 255).round().astype('uint8')).save(a.dst, quality=97)
print('gains R G B:', np.round(gains, 3))
