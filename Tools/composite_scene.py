"""Composite cut-outs (real car photos, presenter) into a background plate so they sit in one world.

- clean_edges(): shrink and soften the alpha, and remove the colour fringe of the old background
- match(): pull the subject's colour and brightness toward the plate around where it stands
- light_wrap(): let the plate's light bleed a little onto the subject's edges
- shadow(): soft ground shadow plus a darker contact shadow
Run with /opt/miniconda3/bin/python -I
"""
import numpy as np
from PIL import Image, ImageFilter


def clean_edges(im, erode=2, feather=1.0, bg=(200, 200, 200)):
    im = im.convert("RGBA")
    a = np.asarray(im).astype(np.float32) / 255
    alpha = Image.fromarray((a[..., 3] * 255).astype(np.uint8))
    if erode:
        alpha = alpha.filter(ImageFilter.MinFilter(erode * 2 + 1))
    if feather:
        alpha = alpha.filter(ImageFilter.GaussianBlur(feather))
    al = np.asarray(alpha).astype(np.float32) / 255
    rgb = a[..., :3]
    # un-mix the old background from semi-transparent edge pixels
    bgc = np.array(bg, np.float32) / 255
    orig = np.clip(a[..., 3:4], 0.05, 1)
    rgb = np.clip((rgb - (1 - orig) * bgc) / orig, 0, 1)
    out = np.dstack([rgb, al[..., None]])
    return Image.fromarray((out * 255).astype(np.uint8))


def match(sub, plate, box, strength=0.35, gain=1.0):
    """box: (x0, y0, x1, y1) area of the plate around the subject."""
    s = np.asarray(sub).astype(np.float32) / 255
    p = np.asarray(plate.crop(box).convert("RGB")).astype(np.float32) / 255
    m = s[..., 3] > 0.5
    sm = s[..., :3][m].mean(0)
    pm = p.reshape(-1, 3).mean(0)
    tint = (pm / max(pm.mean(), 1e-3)) / (sm / max(sm.mean(), 1e-3))
    tint = 1 + (tint - 1) * strength
    rgb = np.clip(s[..., :3] * tint * gain, 0, 1)
    return Image.fromarray((np.dstack([rgb, s[..., 3:]]) * 255).astype(np.uint8))


def light_wrap(sub, plate, pos, amount=0.35, radius=18):
    w, h = sub.size
    x, y = pos
    bgp = plate.crop((x, y, x + w, y + h)).convert("RGB").filter(ImageFilter.GaussianBlur(radius))
    s = np.asarray(sub).astype(np.float32) / 255
    a = s[..., 3]
    inner = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius / 2))).astype(np.float32) / 255
    ring = np.clip(a - inner, 0, 1) * 2 + np.clip(1 - inner, 0, 1) * a * 0.6
    ring = np.clip(ring, 0, 1)[..., None]
    b = np.asarray(bgp).astype(np.float32) / 255
    rgb = s[..., :3]
    rgb = 1 - (1 - rgb) * (1 - b * ring * amount)  # screen
    return Image.fromarray((np.dstack([np.clip(rgb, 0, 1), a[..., None]]) * 255).astype(np.uint8))


def shadow(canvas, cx, cy, w, h, opacity=0.55, blur=18, contact=None):
    """Soft ellipse shadow on canvas (RGB PIL). contact: list of (x, y, w, h) darker spots."""
    W, H = canvas.size
    m = Image.new("L", (W, H), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(m)
    d.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=int(255 * opacity))
    m = m.filter(ImageFilter.GaussianBlur(blur))
    if contact:
        c = Image.new("L", (W, H), 0)
        dc = ImageDraw.Draw(c)
        for (x, y, ww, hh) in contact:
            dc.ellipse([x - ww / 2, y - hh / 2, x + ww / 2, y + hh / 2], fill=235)
        c = c.filter(ImageFilter.GaussianBlur(max(3, blur / 4)))
        m = Image.fromarray(np.maximum(np.asarray(m), np.asarray(c)))
    dark = Image.new("RGB", (W, H), (8, 8, 12))
    return Image.composite(dark, canvas, m)


def place(canvas, sub, pos):
    canvas.paste(sub, pos, sub)
    return canvas
