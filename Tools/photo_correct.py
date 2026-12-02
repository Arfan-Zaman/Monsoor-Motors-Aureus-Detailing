"""Correct car photos before grading: auto white balance, exposure levelling, plate blur, hide people.

AWB uses the near-neutral pixels (auction-hall walls and floor, grey trim) and caps the
correction so real paint colours never shift far. Levels use one stretch for all channels,
so colours keep their balance. Reusable:
    from photo_correct import correct, blur_box
    im = correct(pil_image, awb_cap=0.12)
    im = blur_box(im, (x0, y0, x1, y1))      # fractions of width/height, e.g. a number plate
Run with: /opt/miniconda3/bin/python -I
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def awb(a, cap=0.12):
    """Grey-world on low-saturation mid/high tones. Returns corrected float array."""
    mx, mn = a.max(-1), a.min(-1)
    lum = (a * [0.2126, 0.7152, 0.0722]).sum(-1)
    sat = (mx - mn) / np.maximum(mx, 1e-4)
    m = (sat < 0.14) & (lum > 0.30) & (lum < 0.94)
    if m.sum() < 2000:
        return a, (1, 1, 1)
    mean = a[m].mean(0)
    gains = mean.mean() / mean
    gains = np.clip(gains, 1 - cap, 1 + cap)
    return np.clip(a * gains, 0, 1), tuple(np.round(gains, 3))


def levels(a, lo_pct=0.3, hi_pct=99.7, lo_to=0.015, hi_to=0.975, mid_target=None):
    lum = (a * [0.2126, 0.7152, 0.0722]).sum(-1)
    lo, hi = np.percentile(lum, [lo_pct, hi_pct])
    hi = max(hi, lo + 0.2)
    a = (a - lo) / (hi - lo) * (hi_to - lo_to) + lo_to
    a = np.clip(a, 0, 1)
    if mid_target:  # lift dark interiors with a gamma on the median
        med = np.median((a * [0.2126, 0.7152, 0.0722]).sum(-1))
        if med < mid_target:
            g = np.log(mid_target) / np.log(max(med, 1e-3))
            a = a ** max(g, 0.7)
    return a


def correct(im, awb_cap=0.12, mid_target=None, clarity=0.18, do_awb=True, lo_to=0.015):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255.0
    gains = (1, 1, 1)
    if do_awb:
        a, gains = awb(a, awb_cap)
    a = levels(a, lo_to=lo_to, mid_target=mid_target)
    out = Image.fromarray((a * 255).astype(np.uint8))
    W, H = out.size
    # local contrast (clarity), then fine detail
    out = out.filter(ImageFilter.UnsharpMask(radius=max(W, H) * 0.008, percent=int(clarity * 100), threshold=2))
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=3))
    return out, gains


def restore_box(up, src, box, pad=0.35):
    """Put the original (pre-upscale) pixels back where the upscaler garbled small text,
    e.g. a HYBRID badge. box = fractions (x0, y0, x1, y1); src is the low-res original."""
    W, H = up.size
    sw, sh = src.size
    x0, y0, x1, y1 = box
    px, py = (x1 - x0) * pad, (y1 - y0) * pad
    x0, y0, x1, y1 = max(0, x0 - px), max(0, y0 - py), min(1, x1 + px), min(1, y1 + py)
    patch = src.crop((int(x0 * sw), int(y0 * sh), int(x1 * sw), int(y1 * sh)))
    X0, Y0, X1, Y1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)
    scale = W / sw
    patch = patch.resize((X1 - X0, Y1 - Y0), Image.BICUBIC).filter(ImageFilter.GaussianBlur(scale * 0.45))
    mask = Image.new("L", patch.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, patch.size[0] - 1, patch.size[1] - 1], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(min(patch.size) * 0.12))
    up = up.copy()
    up.paste(patch, (X0, Y0), mask)
    return up


def blur_box(im, box, pad=0.15, radius_frac=0.25):
    """Heavy blur inside a rounded rectangle given as fractions (x0, y0, x1, y1)."""
    W, H = im.size
    x0, y0, x1, y1 = box[0] * W, box[1] * H, box[2] * W, box[3] * H
    pw, ph = (x1 - x0) * pad, (y1 - y0) * pad
    x0, y0, x1, y1 = int(x0 - pw), int(y0 - ph), int(x1 + pw), int(y1 + ph)
    region = im.crop((x0, y0, x1, y1))
    small = region.resize((max(4, (x1 - x0) // 24), max(3, (y1 - y0) // 24)), Image.BILINEAR)
    region = small.resize(region.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur((x1 - x0) * 0.04))
    mask = Image.new("L", region.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, region.size[0] - 1, region.size[1] - 1],
                                           radius=int(min(region.size) * radius_frac), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(min(region.size) * 0.05))
    im = im.copy()
    im.paste(region, (x0, y0), mask)
    return im
