"""Put a real car's visible flaws back into a cleaned-up / AI-generated photo, so a listing
never shows a better car than the one on the yard. Always copy each flaw from a real photo
of the same car, and check the result at 4x zoom.

  /opt/miniconda3/bin/python -I add_real_flaws.py <in.jpg> <out.jpg> <flaw> [<flaw> ...]

Flaws (pixel coordinates in the input image):
  peel:X0,X1,YTOP,YBOT,D0,D1     clear coat peeling along the top of a door. The black window
                                  trim is found between YTOP and YBOT; the peel hangs under it,
                                  D0 px deep at X0 growing to D1 px at X1, with a ragged edge.
  haze:X0,Y0,X1,Y1[,S]            faded, milky headlight lens inside the box (lens found by its
                                  neutral colour against the paint; leave a margin round the lens,
                                  anything touching the box edge is ignored). S = strength, default 1.
  hazep:X,Y,X,Y,...              same haze inside a traced lens outline (use this; check the overlay)
  scuff:CX,CY,R                   small dark scuffs on a silver wheel cover (centre, radius),
                                  placed on the spokes like the real cover's marks.
  seed:N                          change the random pattern (default 7).
"""
import sys
import numpy as np
import cv2

rng = np.random.default_rng(7)


def noise1d(n, scales=(40, 14, 5, 2), amps=(1.0, 0.6, 0.35, 0.2)):
    out = np.zeros(n)
    for s, a in zip(scales, amps):
        k = max(2, n // s + 2)
        out += a * np.interp(np.arange(n), np.linspace(0, n - 1, k), rng.uniform(-1, 1, k))
    return out / sum(amps)


def noise2d(h, w, sigma):
    return cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), sigma)


def peel(im, x0, x1, ytop, ybot, d0, d1):
    lum = im.mean(axis=2)
    xs = np.arange(x0, x1)
    tops = []
    for x in xs:                                    # bottom edge of the black window trim
        dark = np.where(lum[ytop:ybot, x] < 90)[0]
        tops.append(ytop + dark[-1] + 2 if len(dark) else np.nan)
    tops = np.array(tops, float)
    ok = ~np.isnan(tops)
    tops = np.interp(xs, xs[ok], tops[ok])
    tops = np.round(cv2.GaussianBlur(tops.reshape(1, -1).astype(np.float32), (0, 0), 3).ravel()).astype(int)
    t = (xs - x0) / max(1, x1 - x0 - 1)
    depth = d0 + (d1 - d0) * t ** 1.4                # thin at the front, widest at the rear edge
    depth = depth * (1 + 0.45 * noise1d(len(xs))) + 1.2 * noise1d(len(xs), (6, 2), (1, 1))
    depth = np.clip(depth, 0.5, None)
    h, w = lum.shape
    mask = np.zeros((h, w), np.float32)
    for x, ty, d in zip(xs, tops, depth):
        mask[ty:ty + int(np.ceil(d)) + 1, x] = 1
        frac = d - int(d)
        mask[ty + int(np.ceil(d)), x] = frac
    # flaky islands just below the edge, as on the real door
    isl = (noise2d(h, w, 1.2) > 0.55).astype(np.float32)
    band = np.zeros_like(mask)
    for x, ty, d in zip(xs, tops, depth):
        band[ty + int(d): ty + int(d) + 4, x] = 1
    mask = np.maximum(mask, isl * band)
    mask[lum < 95] = 0                              # never paint over shut lines or trim
    feather = np.zeros_like(mask)
    feather[ytop - 2:, x0:x1] = mask[ytop - 2:, x0:x1]
    m = cv2.GaussianBlur(feather, (0, 0), 0.6)
    # chalky, matte, lighter, less saturated paint with a little mottling
    base = cv2.GaussianBlur(im, (0, 0), 1.5)
    grey = base.mean(axis=2, keepdims=True)
    chalk = grey + 0.55 * (base - grey)             # most of the colour gone
    chalk = chalk * 1.03 + 7 + 5 * noise2d(h, w, 2.5)[..., None] + 2.0 * rng.normal(0, 1, (h, w, 1))
    out = im * (1 - m[..., None]) + chalk * m[..., None]
    # lifted clear-coat rim: thin bright, broken line along the ragged edge
    edge = cv2.morphologyEx((feather > 0.5).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((2, 2), np.uint8)).astype(np.float32)
    edge *= (noise2d(h, w, 1.0) > -0.35)
    er = cv2.GaussianBlur(edge, (0, 0), 0.5)[..., None]
    out = out * (1 - 0.35 * er) + np.array([240, 241, 240], np.float32) * 0.35 * er
    return out, feather


def lens_mask(im, x0, y0, x1, y1):
    roi = im[y0:y1, x0:x1]
    rb = roi[:, :, 2] - roi[:, :, 0]                # BGR: R - B, paint is warm, lens is neutral/cool
    lum = roi.mean(axis=2)
    m = ((rb < 9) & (lum > 60)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
    hh, ww = m.shape
    best, area = 0, 0
    for i in range(1, n):                           # the lens sits inside its dark outline; anything
        x, y, w, h, a = stats[i]                    # touching the box edge is the wall or paint
        if x == 0 or y == 0 or x + w >= ww or y + h >= hh:
            continue
        if a > area:
            best, area = i, a
    if not best:
        return np.zeros(im.shape[:2], np.float32)
    m = cv2.morphologyEx((lab == best).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    filled = np.zeros_like(m)
    cv2.drawContours(filled, cnts, -1, 1, -1)
    filled = cv2.erode(filled, np.ones((3, 3), np.uint8))
    full = np.zeros(im.shape[:2], np.float32)
    full[y0:y1, x0:x1] = filled
    return full


def poly_mask(im, pts):
    m = np.zeros(im.shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32).reshape(-1, 2)], 1)
    return cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32)   # stay inside the lens outline


def haze(im, x0, y0, x1, y1, s=1.0, m=None):
    if m is None:
        m = lens_mask(im, x0, y0, x1, y1)
    if m.sum() == 0:
        return im, m
    h, w = m.shape
    ys = np.where(m.any(axis=1))[0]
    yy = np.clip((np.arange(h) - ys.min()) / max(1, ys.max() - ys.min()), 0, 1)[:, None]
    soft = cv2.GaussianBlur(im, (0, 0), 0.7)
    flat = soft * 0.75 + soft.mean(axis=2, keepdims=True) * 0.25   # less contrast and colour
    milk = np.array([228, 226, 222], np.float32)                     # BGR: milky, faintly cool like the real lens
    patch = np.clip(0.5 + 0.5 * noise2d(h, w, 6), 0, 1)
    veil = s * (0.10 + 0.12 * yy + 0.08 * patch)                     # cloudier towards the bottom
    crust = (noise2d(h, w, 0.9) > 1.0).astype(np.float32) * (yy > 0.72)   # frosty oxidation at the lower edge
    crust = cv2.GaussianBlur(crust, (0, 0), 0.6) * s
    hz = flat * (1 - veil[..., None]) + milk * veil[..., None]
    hz = hz * (1 - 0.6 * crust[..., None]) + np.array([235, 238, 240], np.float32) * 0.6 * crust[..., None]
    mm = cv2.GaussianBlur(m, (0, 0), 0.8)[..., None]
    return im * (1 - mm) + hz * mm, m


def scuff(im, cx, cy, r):
    out = im.copy()
    lum = im.mean(axis=2)
    h, w = lum.shape
    marks = [(-0.93, -0.05, 1.0), (0.72, 0.42, 0.7), (0.17, 0.82, 1.3), (-0.57, 0.72, 0.9)]   # from the real cover
    allm = np.zeros((h, w), np.float32)
    for dx, dy, size in marks:
        px, py = int(cx + dx * r), int(cy + dy * r)
        best, bd = None, 1e9                         # nudge onto the nearest bright spoke surface
        for yy in range(py - 6, py + 7):
            for xx in range(px - 6, px + 7):
                if lum[yy, xx] > 175 and (xx - px) ** 2 + (yy - py) ** 2 < bd:
                    best, bd = (xx, yy), (xx - px) ** 2 + (yy - py) ** 2
        if best is None:
            continue
        bx, by = best
        rad = max(1.6, r * 0.055 * size)
        yy, xx = np.mgrid[0:h, 0:w]
        ang = rng.uniform(0, np.pi)
        u = (xx - bx) * np.cos(ang) + (yy - by) * np.sin(ang)
        v = -(xx - bx) * np.sin(ang) + (yy - by) * np.cos(ang)
        blob = np.exp(-((u / (rad * 1.8)) ** 2 + (v / rad) ** 2))
        blob *= np.clip(0.6 + 0.8 * noise2d(h, w, 0.7), 0, 1)
        blob[lum < 150] = 0                          # only on the silver cover
        allm = np.maximum(allm, blob.astype(np.float32))
    dirt = np.array([58, 60, 64], np.float32)
    a = np.clip(allm * 0.95, 0, 0.85)[..., None]
    return out * (1 - a) + dirt * a, allm


def main():
    global rng
    src, dst, flaws = sys.argv[1], sys.argv[2], sys.argv[3:]
    im = cv2.imread(src).astype(np.float32)
    for f in flaws:
        kind, _, args = f.partition(":")
        v = [float(a) for a in args.split(",")]
        if kind == "seed":
            rng = np.random.default_rng(int(v[0]))
        elif kind == "peel":
            im, m = peel(im, *map(int, v[:4]), v[4], v[5])
            print("peel px:", int((m > 0.5).sum()))
        elif kind == "haze":
            im, m = haze(im, *map(int, v[:4]), *(v[4:5] or [1.0]))
            print("haze lens px:", int(m.sum()))
        elif kind == "hazep":                        # traced lens outline: x,y,x,y,... (most reliable)
            m = poly_mask(im, v)
            im, m = haze(im, 0, 0, 0, 0, 1.0, m)
            print("haze lens px:", int(m.sum()))
        elif kind == "scuff":
            im, m = scuff(im, *v[:3])
            print("scuff px:", int((m > 0.3).sum()))
    cv2.imwrite(dst, np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 97])
    print("saved", dst)


if __name__ == "__main__":
    main()
