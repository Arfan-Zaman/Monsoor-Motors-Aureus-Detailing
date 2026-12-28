"""Modern dealership-style edit for yard car photos (bright, clean, crisp).

  1. white balance from the bright near-neutral surfaces in the middle of the frame
     (white/silver paint, concrete); sky, fences and brick are too coloured to count
  2. exposure lifted until those bright surfaces read as clean white
  3. local shadow lift: dark areas open up, bright areas stay put, edges stay sharp
  4. soft highlight shoulder so paint and sky don't clip
  5. vibrance (muted colours gain most) and luminance-only sharpening

Nothing is painted, cloned or generated: marks and dents stay as they are.
For crooked shots run Adobe image_auto_straighten (uprightMode "full") first.

Usage:
  /opt/miniconda3/bin/python -I Tools/modern_car_edit.py IN [IN ...] -o OUT_DIR
      [--mode paint|interior] [--white 0.90] [--shadows 0.55]
      [--vibrance 0.22] [--sharpen 0.5] [--wb 0.7] [--suffix=-modern]

--mode paint     white/silver car outside (default)
--mode interior  cabin, dash, engine: grey-average balance, exposure from mid-tones
"""
import argparse
import os

import cv2
import numpy as np

LUMA = np.array([0.0722, 0.7152, 0.2126], np.float32)  # BGR


def to_linear(x):
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4).astype(np.float32)


def to_srgb(x):
    x = np.clip(x, 0, None)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - 0.055).astype(np.float32)


def reference(srgb, mode):
    """Pixels used to judge neutral colour and exposure."""
    h, w = srgb.shape[:2]
    c = srgb[int(h * .22):int(h * .85), int(w * .15):int(w * .85)].reshape(-1, 3)
    mx, mn = c.max(1), c.min(1)
    sat = (mx - mn) / np.maximum(mx, 1e-3)
    if mode == "interior":
        return c[(sat < 0.55) & (mx < 0.97)]
    ok = (sat < 0.30) & (mx < 0.985)
    c, mx = c[ok], mx[ok]
    return c[mx > np.percentile(mx, 60)]


def edit(img, mode="paint", white=0.90, shadows=0.55, vib=0.22, sharp=0.5, wb=None):
    if wb is None:  # dark blue-grey trim would drag a cabin yellow, so go easy there
        wb = 0.7 if mode == "paint" else 0.15
    srgb = img.astype(np.float32) / 255
    lin = to_linear(srgb)
    ref = to_linear(reference(srgb, mode))

    med = np.median(ref, axis=0)
    gain = float(med @ LUMA) / med
    lin = lin * np.clip(1 + (gain - 1) * wb, 0.6, 1.6)

    if mode == "paint":
        level = np.percentile(ref @ LUMA, 65)
        ev = np.clip(to_linear(np.float32(white)) / level, 1.0, 1.7)
    else:
        ev = 1.12
    lin *= ev

    # local shadow lift, driven by an edge-preserving brightness map
    y = to_srgb(lin @ LUMA)
    small = cv2.resize(y, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
    base = cv2.bilateralFilter(small, 0, 0.12, 12)
    base = cv2.resize(base, (y.shape[1], y.shape[0]), interpolation=cv2.INTER_LINEAR)
    lift = 1 + shadows * 1.6 * np.clip(1 - base / 0.55, 0, 1) * np.clip(base / 0.10, 0.25, 1)
    lin *= lift[..., None]

    # shoulder on the brightest channel, applied as a ratio so hue is kept
    out = to_srgb(lin)
    m = out.max(2)
    k = 0.82
    rolled = np.where(m > k, k + (1 - k) * (1 - np.exp(-(m - k) / (1 - k))), m)
    out *= (rolled / np.maximum(m, 1e-4))[..., None]

    # small global contrast + true blacks
    out = np.clip((out - 0.012) / 0.988, 0, 1)
    out = out + 0.10 * (out * out * (3 - 2 * out) - out)

    y = (out @ LUMA)[..., None]
    sat = out.max(2, keepdims=True) - out.min(2, keepdims=True)
    out = y + (out - y) * (1 + vib * (1 - sat))

    y = out @ LUMA
    out += (sharp * np.clip(y - cv2.GaussianBlur(y, (0, 0), 1.1), -.06, .06))[..., None]
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("inputs", nargs="+")
    p.add_argument("-o", "--out", required=True)
    p.add_argument("--mode", choices=["paint", "interior"], default="paint")
    p.add_argument("--white", type=float, default=0.90)
    p.add_argument("--shadows", type=float, default=0.55)
    p.add_argument("--vibrance", type=float, default=0.22)
    p.add_argument("--sharpen", type=float, default=0.5)
    p.add_argument("--wb", type=float, help="white balance strength 0-1 (paint 0.7, interior 0.15)")
    p.add_argument("--suffix", default="-modern")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in a.inputs:
        img = cv2.imread(f, cv2.IMREAD_COLOR)
        if img is None:
            raise SystemExit(f"cannot read {f}")
        out = edit(img, a.mode, a.white, a.shadows, a.vibrance, a.sharpen, a.wb)
        dst = os.path.join(a.out, os.path.splitext(os.path.basename(f))[0] + a.suffix + ".jpg")
        if not cv2.imwrite(dst, out, [cv2.IMWRITE_JPEG_QUALITY, 95]):
            raise SystemExit(f"cannot write {dst}")
        print(dst)


if __name__ == "__main__":
    main()
