#!/usr/bin/env python
"""White balance for studio car frames. Default is white balance ONLY (owner's rule, 11 Dec 2026:
"just adjust AWB, not colour grade"; the full grade was rejected). Add --grade for the old
levels + contrast grade, only if the owner asks for it.

Usage: python -I Tools/studio_grade.py "Cars/<car folder>" [--hero-cutout 01_front34_cutout.png] [--grade]

Reads Generated/ungraded/*.jpg (made on first run from Generated/0*.jpg, so the grade is
never applied twice) and writes the graded frames back to Generated/.
Hue is preserved: every tonal move is a per-pixel scale of R, G and B together.
The real odometer photo (name contains "real_photo") is left alone.
"""
import sys, glob, os, shutil
import numpy as np
from PIL import Image, ImageFilter

WALL = 150.0      # target brightness of the neutral studio wall / roof lining
SAT = 1.06        # small saturation lift
CURVE = 0.22      # S-curve strength
CLARITY = 0.14    # large-radius local contrast


def params(rgb):
    """White-balance gains and exposure gain from the neutral area at the top of the frame."""
    h = rgb.shape[0]
    ref = np.median(rgb[: int(h * 0.15)].reshape(-1, 3), 0)
    wb = ref.mean() / ref                      # make the reference neutral
    gain = float(np.clip(WALL / ref.mean(), 1.0, 1.45))
    return wb, gain


FULL = "--grade" in sys.argv


def grade(rgb, wb, gain):
    if not FULL:                                   # white balance only, brightness untouched
        return np.uint8(np.clip(rgb * wb, 0, 255) + 0.5)
    x = rgb * wb * gain / 255.0
    lum = x @ np.array([0.2126, 0.7152, 0.0722])
    # black point, then soft shoulder so highlights roll off instead of clipping
    l2 = np.clip((lum - 0.012) / 0.988, 0, None)
    knee = 0.82
    hi = l2 > knee
    l2[hi] = knee + (1 - knee) * np.tanh((l2[hi] - knee) / (1 - knee))
    # S-curve around mid grey
    l3 = l2 + CURVE * (l2 - 0.5) * (1 - np.abs(2 * l2 - 1)) * 2 * 0.5
    # clarity
    im = Image.fromarray(np.uint8(np.clip(l3, 0, 1) * 255))
    blur = np.asarray(im.filter(ImageFilter.GaussianBlur(rgb.shape[1] / 45))).astype(float) / 255
    l4 = np.clip(l3 + CLARITY * (l3 - blur), 0, 1)
    ratio = l4 / np.maximum(lum, 1e-4)
    y = x * ratio[..., None]
    # saturation
    g = (y @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    y = g + (y - g) * SAT
    return np.uint8(np.clip(y, 0, 1) * 255 + 0.5)


def main():
    car = sys.argv[1]
    cut = sys.argv[sys.argv.index("--hero-cutout") + 1] if "--hero-cutout" in sys.argv else None
    gen = os.path.join(car, "Generated"); raw = os.path.join(gen, "ungraded")
    os.makedirs(raw, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(gen, "[0-9]*.jpg"))):
        if "real_photo" in f: continue
        dst = os.path.join(raw, os.path.basename(f))
        if not os.path.exists(dst): shutil.copy(f, dst)
    if cut and not os.path.exists(os.path.join(raw, cut)):
        shutil.copy(os.path.join(gen, cut), os.path.join(raw, cut))
    hero = None
    for f in sorted(glob.glob(os.path.join(raw, "*.jpg"))):
        a = np.asarray(Image.open(f).convert("RGB")).astype(float)
        wb, gain = params(a)
        if hero is None: hero = (wb, gain)
        Image.fromarray(grade(a, wb, gain)).save(os.path.join(gen, os.path.basename(f)), quality=95)
        print(os.path.basename(f), "wb", wb.round(3), "gain", round(gain, 2))
    if cut:
        im = Image.open(os.path.join(raw, cut)).convert("RGBA")
        a = np.asarray(im).astype(float)
        out = np.dstack([grade(a[..., :3], *hero), np.uint8(a[..., 3])])
        Image.fromarray(out, "RGBA").save(os.path.join(gen, cut))
        print(cut, "graded with hero settings")


if __name__ == "__main__":
    main()
