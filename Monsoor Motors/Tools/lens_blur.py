"""Natural lens blur behind real cars.
- Cars cut out with a soft alpha and kept untouched.
- Background behind the cars is filled first (inpaint), so no car colour bleeds into the blur (no halo).
- Blur uses a disc (aperture) kernel in linear light; bright lights bloom into round bokeh.
- Blur radius follows depth: zero at the cars' ground line, growing towards the horizon and the building,
  gentle on the near foreground.
Usage: python -I lens.py <scene.png> <mask.png> <out.png> <focus_y_frac> <horizon_y_frac>"""
import sys
import numpy as np
import cv2

src, msk, out = sys.argv[1:4]
fy, hy = float(sys.argv[4]), float(sys.argv[5])
img = cv2.imread(src, cv2.IMREAD_COLOR).astype(np.float32) / 255
m = cv2.imread(msk, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
H, W = m.shape
if img.shape[:2] != (H, W):
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_LANCZOS4)

# ---- alpha: clean, soft, no stray specks
a = np.clip((m - 0.03) / 0.94, 0, 1)
hard = (a > 0.5).astype(np.uint8)
n, lab, stats, _ = cv2.connectedComponentsWithStats(hard, 8)
keep = np.zeros_like(hard)
for i in range(1, n):
    if stats[i, cv2.CC_STAT_AREA] > 4000:
        keep[lab == i] = 1
keep = cv2.dilate(keep, np.ones((5, 5), np.uint8))
a = a * keep
a = cv2.GaussianBlur(a, (0, 0), 0.8)

# ---- fill behind the cars (on a small copy, then upscale) so the blur has only background in it
hole = cv2.dilate((a > 0.02).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
sc = 0.25
small = cv2.resize((img * 255).astype(np.uint8), None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
hs = cv2.resize(hole, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
fill = cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA)
fill = cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
hf = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 6)[..., None]
bg = img * (1 - hf) + fill * hf

# ---- depth -> blur radius (pixels)
y = np.arange(H, dtype=np.float32)[:, None] / H
rmax = W * 0.0085                       # about 15 px on 1792 wide: f/2-ish look, not mush
far = np.clip((fy - y) / max(fy - hy, 1e-3), 0, 1)       # cars' ground line -> horizon
r = rmax * np.where(y < hy, 1.0, far ** 0.8)
ny = 0.90
r = np.where(y > fy, 0.0, r)
r = np.where(y > ny, rmax * 0.35 * np.clip((y - ny) / (1 - ny), 0, 1), r)  # near foreground
r = np.repeat(r, W, axis=1)
r = cv2.GaussianBlur(r, (0, 0), 12)

# ---- lens blur in linear light with highlight bloom
lin = np.power(np.clip(bg, 0, 1), 2.2)
lum = lin @ np.array([0.0722, 0.7152, 0.2126], np.float32)  # BGR
boost = 1 + 6 * np.clip((lum - 0.55) / 0.45, 0, 1) ** 2     # lights carry more energy -> bokeh discs
hdr = lin * boost[..., None]

def disc(rad):
    if rad < 0.6:
        return None
    k = int(np.ceil(rad))
    yy, xx = np.mgrid[-k:k + 1, -k:k + 1].astype(np.float32)
    d = np.sqrt(xx ** 2 + yy ** 2)
    ker = np.clip(rad + 0.5 - d, 0, 1)          # anti-aliased aperture edge
    return ker / ker.sum()

levels = [0, 2, 4, 7, 10, 13, 16]
stack = []
for rad in levels:
    ker = disc(rad)
    stack.append(hdr if ker is None else cv2.filter2D(hdr, -1, ker, borderType=cv2.BORDER_REFLECT))
res = np.zeros_like(hdr)
rr = np.clip(r, 0, levels[-1])
for i in range(len(levels) - 1):
    lo, hi = levels[i], levels[i + 1]
    w = np.clip((rr - lo) / (hi - lo), 0, 1)
    inside = ((rr >= lo) & (rr <= hi)).astype(np.float32)
    res += inside[..., None] * (stack[i] * (1 - w[..., None]) + stack[i + 1] * w[..., None])
cnt = np.zeros_like(rr)
for i in range(len(levels) - 1):
    cnt += ((rr >= levels[i]) & (rr <= levels[i + 1])).astype(np.float32)
res /= np.maximum(cnt, 1)[..., None]
res = res / (1 + 0.12 * np.maximum(res - 1, 0))             # soft roll-off of bloomed lights
blur = np.power(np.clip(res, 0, 1), 1 / 2.2)

# tiny grain so the blurred area matches the sharp photo's texture
rng = np.random.default_rng(7)
blur = np.clip(blur + rng.normal(0, 0.006, blur.shape).astype(np.float32), 0, 1)

# where the lens is in focus (ground at the cars), keep the real photo so contact shadows stay
t = np.clip(r / 3.0, 0, 1)[..., None]
bgo = img * (1 - t) + blur * t
out_img = img * a[..., None] + bgo * (1 - a[..., None])
cv2.imwrite(out, np.clip(out_img * 255 + 0.5, 0, 255).astype(np.uint8))
print(out)
