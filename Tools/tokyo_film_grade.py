"""Tokyo film look for car photos: soft grain, teal shadows, warm highlights, light halation.

Keeps the car's own colours close to real (mid-tones stay neutral). Reusable:
    from tokyo_film_grade import grade, hide_region
    out = grade(pil_image, strength=1.0, seed=1)
Run with: /opt/miniconda3/bin/python -I
"""
import numpy as np
from PIL import Image, ImageFilter


def hide_region(im, box, darken=0.55, blur=0.012):
    """Blur and darken an ellipse (fractions x0,y0,x1,y1), e.g. a person behind glass."""
    W, H = im.size
    x0, y0, x1, y1 = [int(v * s) for v, s in zip(box, (W, H, W, H))]
    soft = im.filter(ImageFilter.GaussianBlur(max(W, H) * blur))
    soft = Image.eval(soft, lambda v: int(v * darken))
    mask = Image.new("L", im.size, 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).ellipse([x0, y0, x1, y1], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur((x1 - x0) * 0.12))
    return Image.composite(soft, im, mask)


def grade(im, strength=1.0, seed=1, grain=0.030, vignette=0.14):
    im = im.convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = (a * [0.2126, 0.7152, 0.0722]).sum(-1, keepdims=True)

    # gentle film curve: lifted blacks, soft shoulder
    a = 0.035 * strength + a * (1 - 0.035 * strength)
    a = a + strength * 0.10 * (a - 0.5) * (1 - np.abs(2 * a - 1))  # mid contrast
    a = np.clip(a, 0, 1)

    # split tone: teal-green shadows, slightly warm highlights; mid-tones untouched
    sh = np.clip(1 - lum / 0.45, 0, 1) ** 1.5
    hi = np.clip((lum - 0.72) / 0.28, 0, 1) ** 1.5
    a += strength * sh * np.array([-0.030, 0.012, 0.022], np.float32)
    a += strength * hi * np.array([0.012, 0.004, -0.018], np.float32)

    # slight desaturation
    g = (a * [0.2126, 0.7152, 0.0722]).sum(-1, keepdims=True)
    a = g + (a - g) * (1 - 0.08 * strength)
    a = np.clip(a, 0, 1)

    # halation: bright areas glow faintly red-orange
    base = Image.fromarray((a * 255).astype(np.uint8))
    W, H = base.size
    hl = np.clip((lum - 0.80) / 0.20, 0, 1)
    hl_im = Image.fromarray((hl[..., 0] * 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(max(W, H) * 0.012))
    glow = np.asarray(hl_im).astype(np.float32)[..., None] / 255.0
    a += strength * 0.07 * glow * np.array([1.0, 0.42, 0.22], np.float32) * (1 - hl)
    # soft bloom
    bl = np.asarray(base.filter(ImageFilter.GaussianBlur(max(W, H) * 0.006))).astype(np.float32) / 255.0
    a = a * (1 - 0.10 * strength) + (1 - (1 - a) * (1 - bl)) * (0.10 * strength)

    # vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.414
    a *= (1 - vignette * strength * np.clip(r, 0, 1) ** 2.2)[..., None]

    # grain: luminance noise, a little softer than pixel level, stronger in mid-tones
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (H, W)).astype(np.float32)
    n_im = Image.fromarray(np.clip(n * 40 + 128, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    n = (np.asarray(n_im).astype(np.float32) - 128) / 40.0
    g = (a * [0.2126, 0.7152, 0.0722]).sum(-1)
    amp = grain * strength * (0.55 + 0.9 * (1 - np.abs(2 * g - 1)))
    a += (n * amp)[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
