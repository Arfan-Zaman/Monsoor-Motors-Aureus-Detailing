"""Remove an AI-drawn sunroof (the real car has none): refill it with the roof paint just below it."""
import sys
import numpy as np, cv2
src, out, x0, x1, ya, yb = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
im = cv2.imread(src).astype(np.float32)
lum = im.mean(axis=2)
xs, A, B = [], [], []
for x in range(x0, x1):
    col = lum[ya:yb, x]
    bright = np.where(col > 148)[0]              # bright roof edge against the darker wall
    if not len(bright): continue
    t = bright[0]
    dark = np.where((np.arange(len(col)) > t) & (col < 140))[0]
    if not len(dark) or dark[0] - t > 8: continue
    d2 = dark[0]
    for d in dark:                               # the dark run, allowing small bright gaps (glass rim)
        if d - d2 <= 4: d2 = d
        else: break
    xs.append(x); A.append(ya + max(dark[0] - 2, t + 1)); B.append(ya + d2 + 3)
xs, A, B = np.array(xs), np.array(A, float), np.array(B, float)
full = np.arange(xs.min() - 3, xs.max() + 4)
med = lambda v: np.array([np.median(v[max(0, i - 7):i + 8]) for i in range(len(v))])
a = np.round(np.interp(full, xs, med(A))).astype(int)      # top of the fill, per column
b = np.round(np.interp(full, xs, np.maximum(med(B), B))).astype(int)
b = np.array([b[max(0, i - 4):i + 5].max() for i in range(len(b))])
mask = np.zeros(lum.shape, np.float32); fill = im.copy()
for x, ta, tb in zip(full, a, b):
    mask[ta:tb, x] = 1
    fill[ta:tb, x] = np.median(im[tb + 2:tb + 6, x], axis=0)
fs = cv2.GaussianBlur(fill, (0, 0), 2.5)                     # no column streaks
rng = np.random.default_rng(7)
fs += cv2.GaussianBlur(rng.normal(0, 2.0, fs.shape[:2]).astype(np.float32), (0, 0), 0.8)[..., None]
m = cv2.GaussianBlur(mask, (0, 0), 0.9)[..., None]
cv2.imwrite(out, np.clip(im * (1 - m) + fs * m, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 97])
print(out, "columns:", len(full), "pixels refilled:", int(mask.sum()))
