#!/opt/miniconda3/bin/python -I
"""Procedural orange paint splashes (transparent PNG) for the Jeep carousel.
Thrown-paint look: an asymmetric body with a noisy, domain-warped edge, streaks smeared in one
throw direction, and a fine spray. Filled with the Monsoor orange range (#FF8A3D -> #FF5F15 ->
#E24E0C) plus a faint wet sheen. No AI, no credits.
Usage: splash.py <out_dir>"""
import math, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def fbm(h, w, rng, octaves=5, base=6):
    acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        n = base * 2 ** o
        g = rng.random((n + 1, int(n * w / h) + 1)).astype(np.float32)
        acc += amp * np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
        tot += amp; amp *= 0.5
    return acc / tot


def splash(seed, w=2600, h=1800, throw=0.0, body=0.30):
    RW, RH = 1800, 1100  # reference size the shape is designed at
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w * 0.5, h * 0.5
    # domain-warped noise for an organic edge
    n1, n2 = fbm(h, w, rng), fbm(h, w, rng)
    wx = xx + (n1 - 0.5) * 260; wy = yy + (n2 - 0.5) * 260
    ca, sa = math.cos(throw), math.sin(throw)
    u = ((wx - cx) * ca + (wy - cy) * sa) / (RW * body * 1.25)   # along the throw
    v = (-(wx - cx) * sa + (wy - cy) * ca) / (RH * body)
    blob = np.exp(-(u ** 2 + v ** 2) * 1.6) * (0.55 + 0.9 * fbm(h, w, rng, base=3))
    # smeared streaks + flung drops in the throw direction
    ej = Image.new("L", (w, h), 0); d = ImageDraw.Draw(ej)
    for _ in range(46):
        a = throw + rng.normal(0, 0.55)
        dist0 = RW * body * rng.uniform(0.35, 0.8)
        L = RW * rng.uniform(0.05, 0.28)
        r0 = RH * rng.uniform(0.008, 0.035)
        steps = 24
        for i in range(steps):
            f = i / steps
            x = cx + (dist0 + L * f) * math.cos(a); y = cy + (dist0 + L * f) * math.sin(a)
            r = r0 * (1 - 0.75 * f)
            d.ellipse((x - r * 1.6, y - r, x + r * 1.6, y + r), fill=255)
        rr = r0 * rng.uniform(0.6, 1.3)
        x = cx + (dist0 + L + rr * 3) * math.cos(a); y = cy + (dist0 + L + rr * 3) * math.sin(a)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
    for _ in range(26):  # a few short splats on the back side
        a = throw + math.pi + rng.normal(0, 0.9)
        dist = RW * body * rng.uniform(0.45, 0.9); rr = RH * rng.uniform(0.006, 0.02)
        x = cx + dist * math.cos(a); y = cy + dist * math.sin(a)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
    ej = np.asarray(ej.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255
    field = np.maximum(blob, ej * 0.95)
    t = 0.42
    alpha = np.clip((field - t) / 0.01, 0, 1)
    # fine spray (mist dots), denser toward the throw
    sp = Image.new("L", (w, h), 0); d = ImageDraw.Draw(sp)
    for _ in range(700):
        a = throw + rng.normal(0, 0.9)
        dist = RW * body * rng.uniform(0.55, 1.6)
        rr = rng.uniform(0.8, 4.5) * (1.6 - min(dist / (RW * body), 1.5) * 0.6)
        x = cx + dist * math.cos(a); y = cy + dist * math.sin(a)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
    alpha = np.maximum(alpha, np.asarray(sp.filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255)
    # colour: Monsoor orange range + faint wet sheen near the top edge of the body
    tt = np.clip(xx / w * 0.6 + yy / h * 0.4, 0, 1)[..., None]
    c1, c2, c3 = np.array([255, 138, 61]), np.array([255, 95, 21]), np.array([226, 78, 12])
    col = np.where(tt < 0.5, c1 + (c2 - c1) * tt / 0.5, c2 + (c3 - c2) * (tt - 0.5) / 0.5)
    tex = fbm(h, w, rng, base=24)
    col = col * (0.93 + 0.1 * tex[..., None])
    a_img = Image.fromarray((alpha * 255).astype(np.uint8))
    inner = np.asarray(a_img.filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32) / 255
    sheen = np.clip(np.roll(inner, 10, axis=0) - inner, 0, 1)
    col = col + 60 * sheen[..., None]
    rgba = np.dstack([col.clip(0, 255), alpha * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    return im.crop(im.getbbox())


if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for i, (seed, throw, body) in enumerate([(4, 0.15, 0.30), (9, -0.25, 0.27), (17, 3.0, 0.30), (23, 0.05, 0.24)], 1):
        p = out / f"splash{i}.png"
        splash(seed, throw=throw, body=body).save(p)
        print(p)
