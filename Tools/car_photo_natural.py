#!/opt/miniconda3/bin/python -I
"""Natural colour balance and light adjustment for real dealer car photos (no AI, no pixels invented).

Usage: car_photo_natural.py <in.jpg> <out.jpg> [--sat 0.88] [--report]
Steps, all global and gentle:
  1. White balance from near-neutral mid/bright pixels (gains clamped to +/-6%).
  2. Black point: phone HDR lifts shadows; pull the 0.3rd percentile back to near black (max 10 levels).
  3. Soft highlight roll-off so clouds and chrome keep detail.
  4. Saturation eased (default x0.88), more on the most saturated pixels (phone-boosted sky, signs).
No sharpening, no local edits, no grade.
"""
import sys
import numpy as np
from PIL import Image, ImageOps

def process(src, dst, sat=0.88, report=False):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    mx, mn = a.max(2), a.min(2)
    chroma = mx - mn
    lo, hi = np.percentile(lum, [55, 97])
    m = (lum > lo) & (lum < hi) & (chroma < 0.06)
    gains = np.ones(3, np.float32)
    if m.sum() > 5000:
        mean = a[m].mean(0)
        gains = np.clip(mean.mean() / mean, 0.94, 1.06)
    a = a * gains
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    bp = min(float(np.percentile(lum, 0.3)), 10 / 255)
    a = (a - bp) / (1 - bp)
    a = np.clip(a, 0, None)
    # highlight roll-off above 0.85
    k = 0.85
    over = a > k
    a[over] = k + (1 - k) * np.tanh((a[over] - k) / (1 - k))
    lum = (a @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
    s = (a.max(2) - a.min(2))[..., None]
    f = sat - 0.18 * np.clip((s - 0.45) / 0.45, 0, 1)
    a = lum + (a - lum) * f
    out = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    out.save(dst, quality=95, subsampling=0)
    if report:
        print(f"{src.split('/')[-1]}: neutral px {int(m.sum())}, gains {gains.round(3)}, black point {bp*255:.1f}")

if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    sat = float(sys.argv[sys.argv.index("--sat") + 1]) if "--sat" in sys.argv else 0.88
    if "--sat" in sys.argv: args.remove(str(sys.argv[sys.argv.index("--sat") + 1]))
    process(args[0], args[1], sat, "--report" in sys.argv)
