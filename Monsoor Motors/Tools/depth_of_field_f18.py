"""Physically based depth of field: Sony FE 35mm F1.8 at f/1.8, full-frame, portrait 4:5 crop.
Depth comes from the scene geometry (camera height, horizon row), not a guess:
  ground:     distance from the row's angle below the horizon
  cars:       each column takes the distance of the car's own tyre contact in that column
  background: fence/building at their base distance, trees and sky further away
Blur = circle of confusion from the thin-lens formula, rendered with an aperture disc in linear light
(bright lights bloom into round bokeh). The cars are blurred with their own (small) CoC, so the focus
falls off naturally from the focused car instead of 'sharp cut-out on blurred plate'.
Usage: python -I dof.py scene.png mask.png out.png --focus 10 --fstop 1.8 --focal 35 --cam_h 1.3 --horizon 0.585 --bg_base 0.655
"""
import argparse
import numpy as np
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("scene"); ap.add_argument("mask"); ap.add_argument("out")
ap.add_argument("--focus", type=float, default=10.0)      # m
ap.add_argument("--fstop", type=float, default=1.8)
ap.add_argument("--focal", type=float, default=35.0)      # mm
ap.add_argument("--sensor_w", type=float, default=24.0)   # mm across the image width (portrait full frame)
ap.add_argument("--cam_h", type=float, default=1.3)       # m
ap.add_argument("--horizon", type=float, default=0.585)   # row fraction
ap.add_argument("--bg_base", type=float, default=0.655)   # row fraction where fence/building meet the ground
ap.add_argument("--far", type=float, default=60.0)        # trees / sky distance
ap.add_argument("--look_focal", type=float, default=0)    # same framing shot on a longer lens (e.g. 85): background blur scales with focal length
a = ap.parse_args()

img = cv2.imread(a.scene).astype(np.float32) / 255
H, W = img.shape[:2]
m = cv2.imread(a.mask, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
if m.shape != (H, W):
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_CUBIC)
m = np.clip((m - 0.03) / 0.94, 0, 1)
pitch = a.sensor_w / W                                    # mm per pixel
F = a.focal

def ground_dist(row):
    off = (row - a.horizon * H) * pitch                   # mm on sensor below horizon
    ang = np.arctan(np.maximum(off, 1e-3) / F)
    return a.cam_h / np.tan(ang)

rows = np.arange(H, dtype=np.float32)
gd = ground_dist(rows)                                    # per row
depth = np.repeat(gd[:, None], W, axis=1)

# background above its base line
base = a.bg_base * H
d_base = float(ground_dist(np.array([base]))[0])
bgrow = rows < base
t = np.clip((base - rows) / (0.09 * H), 0, 1)             # fence/building -> trees/sky
bgd = d_base * (1 - t) + a.far * t
depth[bgrow, :] = bgd[bgrow, None]

# cars: distance of the tyre contact in each column
hard = (m > 0.5)
bottom = np.where(hard.any(0), H - 1 - np.argmax(hard[::-1, :], axis=0), -1).astype(np.float32)
cols = bottom >= 0
bd = np.full(W, d_base, np.float32)
bd[cols] = ground_dist(bottom[cols])
bd = cv2.GaussianBlur(bd[None, :], (0, 0), sigmaX=W * 0.01)[0]
car_depth = np.repeat(bd[None, :], H, axis=0)
depth = np.where(m > 0.02, car_depth, depth)

# circle of confusion (diameter, px)
A = F / a.fstop
df = a.focus * 1000
d = depth * 1000
coc = A * F * np.abs(d - df) / (d * (df - F)) / pitch
if a.look_focal:
    coc = coc * (a.look_focal / F)
coc = cv2.GaussianBlur(coc, (0, 0), 6)
rad = coc / 2
print(f"CoC radius px: cars {rad[m > 0.5].min():.1f}-{rad[m > 0.5].max():.1f}, "
      f"bg base {rad[int(base) - 5, W // 2]:.1f}, far {rad[5, W // 2]:.1f}, bottom {rad[-5, W // 2]:.1f}")

# ---- fill behind the cars for the background pass
hole = cv2.dilate((m > 0.3).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))  # cars only: keep their shadows on the ground
sc = 0.2
small = cv2.resize((img * 255).astype(np.uint8), None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
hs = cv2.resize(hole, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
fill = cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA)
fill = cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
hf = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 2)[..., None]
bgimg = img * (1 - hf) + fill * hf

def lin_hdr(x):
    l = np.power(np.clip(x, 0, 1), 2.2)
    lum = l @ np.array([0.0722, 0.7152, 0.2126], np.float32)
    return l * (1 + 5 * np.clip((lum - 0.6) / 0.4, 0, 1) ** 2)[..., None]

def disc(r):
    if r < 0.5:
        return None
    k = int(np.ceil(r)) + 1
    yy, xx = np.mgrid[-k:k + 1, -k:k + 1].astype(np.float32)
    ker = np.clip(r + 0.5 - np.sqrt(xx ** 2 + yy ** 2), 0, 1)
    ker = ker * (0.85 + 0.15 * np.clip(np.sqrt(xx ** 2 + yy ** 2) / max(r, 1), 0, 1))  # slightly brighter rim, like real glass
    return ker / ker.sum()

def variable_blur(hdr, r):
    levels = [0, 0.75, 1.5, 2.5, 4, 6, 8.5, 12, 16]
    out = np.zeros_like(hdr); wsum = np.zeros(r.shape, np.float32)
    prev = None
    for i in range(len(levels)):
        ker = disc(levels[i])
        cur = hdr if ker is None else cv2.filter2D(hdr, -1, ker, borderType=cv2.BORDER_REFLECT)
        if i == 0:
            w = np.clip(1 - r / levels[1], 0, 1)
        else:
            lo = levels[i - 1]; hi = levels[i + 1] if i + 1 < len(levels) else None
            up = np.clip((r - lo) / (levels[i] - lo), 0, 1)
            down = np.clip((hi - r) / (hi - levels[i]), 0, 1) if hi else 1.0
            w = np.minimum(up, down) if hi else up
        out += cur * w[..., None]; wsum += w
    out /= np.maximum(wsum, 1e-4)[..., None]
    out = out / (1 + 0.1 * np.maximum(out - 1, 0))
    return np.power(np.clip(out, 0, 1), 1 / 2.2)

r_bg = np.clip(rad, 0, 16)
bg_blur = variable_blur(lin_hdr(bgimg), r_bg)

# cars: blur the car layer and its alpha with the cars' own CoC (premultiplied)
r_car = np.clip(np.where(m > 0.02, rad, 0), 0, 6)
pre = lin_hdr(img) * m[..., None]
car_blur_lin = np.zeros_like(pre); a_blur = np.zeros_like(m)
for lo, hi_ in [(0, 0.6), (0.6, 1.2), (1.2, 2.0), (2.0, 3.0), (3.0, 6.0)]:
    rr = (lo + hi_) / 2
    ker = disc(rr)
    pc = pre if ker is None else cv2.filter2D(pre, -1, ker)
    ac = m if ker is None else cv2.filter2D(m, -1, ker)
    sel = ((r_car >= lo) & (r_car < hi_)).astype(np.float32)
    sel = cv2.GaussianBlur(sel, (0, 0), 3)
    car_blur_lin += pc * sel[..., None]; a_blur += ac * sel
norm = np.maximum(cv2.GaussianBlur(np.ones_like(m), (0, 0), 3), 1e-3)
a_c = np.clip(a_blur, 0, 1)
col = car_blur_lin / np.maximum(a_blur, 1e-4)[..., None]
col = col / (1 + 0.1 * np.maximum(col - 1, 0))
col = np.power(np.clip(col, 0, 1), 1 / 2.2)

# ground right at the cars keeps the real photo (contact shadows), blending into the blurred plate by CoC
keep = np.clip(1 - r_bg / 2.0, 0, 1)[..., None]
plate = img * keep + bg_blur * (1 - keep)
outimg = col * a_c[..., None] + plate * (1 - a_c[..., None])

# gentle natural vignette (fast lens wide open)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rr = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
outimg = outimg * (1 - 0.18 * rr ** 2.2)[..., None]
rng = np.random.default_rng(3)
outimg = outimg + rng.normal(0, 0.004, outimg.shape).astype(np.float32)
cv2.imwrite(a.out, np.clip(outimg * 255 + 0.5, 0, 255).astype(np.uint8))
print(a.out)
