"""Composite the three REAL auction-photo C-HRs into a dark navy launch-studio set.
Cars stay real pixels; only light is matched: top-down studio falloff, rim light on top edges,
contact shadows and glossy-floor reflections. Output 2160x2682 (ad layer size) + car alpha."""
import numpy as np
import cv2

W, H = 2160, 2682
rng = np.random.default_rng(5)

# ---- studio plate: navy cyc + glossy floor
y = np.linspace(0, 1, H)[:, None]
x = np.linspace(-1, 1, W)[None, :]
hz = 0.585                                            # floor meets backdrop
top = np.array([0.090, 0.055, 0.030])[None, None, :]  # BGR deep navy-black
mid = np.array([0.255, 0.165, 0.098])[None, None, :]  # lit backdrop behind cars
flo = np.array([0.070, 0.045, 0.026])[None, None, :]
glow = np.exp(-((x / 0.75) ** 2) - ((y - 0.50) / 0.16) ** 2)[..., None]
back = top + (mid - top) * np.clip((y - 0.15) / (hz - 0.15), 0, 1)[..., None] ** 1.6
back = back * (0.85 + 0.35 * glow)
floor = flo * (1 - 0.35 * np.clip((y - hz) / (1 - hz), 0, 1))[..., None] + 0.10 * glow * flo
plate = np.where((y < hz)[..., None], back, floor)
# soft horizon (cyc curve, no hard line)
blend = np.clip((y - (hz - 0.03)) / 0.06, 0, 1)[..., None]
plate = back * (1 - blend) + floor * blend + 0 * x[..., None]
# faint overhead softbox reflection band on the floor
band = np.exp(-((y - 0.70) / 0.012) ** 2) * np.exp(-((x / 0.55) ** 2))
plate = plate + band[..., None] * np.array([0.05, 0.05, 0.055])
pool = np.exp(-((x / 0.95) ** 2) - ((y - 0.585) / 0.05) ** 2)[..., None]
plate = plate + pool * np.array([0.10, 0.075, 0.055])
plate = np.clip(plate, 0, 1).astype(np.float32)

def load(k):
    im = cv2.imread(f'{k}.png').astype(np.float32) / 255
    m = cv2.imread(f'{k}_mask.png', 0).astype(np.float32) / 255
    m = np.clip((m - 0.04) / 0.92, 0, 1)
    ys, xs = np.where(m > 0.5)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    pad = 6
    return im[y0 - pad:y1 + pad, x0 - pad:x1 + pad], m[y0 - pad:y1 + pad, x0 - pad:x1 + pad]

def relight(im, a, dark=1.0):
    h, w = a.shape
    yy = np.linspace(0, 1, h)[:, None]
    lin = np.power(im, 2.2)
    grad = (1.06 - 0.38 * yy ** 1.3)                      # light from above
    lin = lin * grad[..., None] * 0.86 * dark
    # cool the shadows a touch toward the set colour
    L = lin @ np.array([0.0722, 0.7152, 0.2126], np.float32)
    sh = np.clip((0.12 - L) / 0.12, 0, 1)[..., None]
    lin = lin * (1 - 0.25 * sh) + 0.25 * sh * np.array([0.020, 0.012, 0.007])
    out = np.power(np.clip(lin, 0, 1), 1 / 2.2)
    # rim light on upward-facing edges
    er = cv2.erode(a, np.ones((5, 5), np.uint8))
    edge = np.clip(a - er, 0, 1)
    gy = cv2.Sobel(cv2.GaussianBlur(a, (0, 0), 3), cv2.CV_32F, 0, 1, ksize=5)
    up = np.clip(gy / (np.abs(gy).max() + 1e-6) * 4, 0, 1)
    rim = cv2.GaussianBlur(edge * up, (0, 0), 1.2)[..., None]
    return np.clip(out + rim * 0.35, 0, 1)

def place(canvas, alpha_acc, im, a, x0, bottom, width, dark=1.0):
    s = width / im.shape[1]
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    a = cv2.GaussianBlur(a, (0, 0), 0.6)
    h, w = a.shape
    y0 = bottom - h
    im = relight(im, a, dark)
    # reflection (flipped, fading, darker, slightly soft)
    rh = int(h * 0.55)
    ref = np.flipud(im)[:rh] * 0.45
    ra = np.flipud(a)[:rh] * np.linspace(0.12, 0.0, rh)[:, None]
    ref = cv2.GaussianBlur(ref, (0, 0), 7); ra = cv2.GaussianBlur(ra, (0, 0), 7)
    ys, ye = bottom, min(bottom + rh, H)
    seg = canvas[ys:ye, x0:x0 + w]
    rr = ra[:ye - ys, :seg.shape[1]][..., None]
    canvas[ys:ye, x0:x0 + w] = seg * (1 - rr) + ref[:ye - ys, :seg.shape[1]] * rr
    # contact shadow traced from the car's own lowest outline (tyres, bumper) per column
    hard = (a > 0.5)
    cols = np.where(hard.any(0))[0]
    lowest = h - 1 - np.argmax(hard[::-1, :], axis=0)
    line = np.zeros((H, W), np.float32)
    for c in cols:
        yy = y0 + lowest[c]
        if 0 <= yy < H and 0 <= x0 + c < W:
            line[yy - 2:yy + 3, x0 + c] = 1
    tight = cv2.GaussianBlur(line, (0, 0), 5) * 2.2
    soft = cv2.GaussianBlur(cv2.dilate(line, np.ones((1, 41), np.uint8)), (0, 0), 28) * 1.1
    amb = np.zeros((H, W), np.float32)
    cv2.ellipse(amb, (x0 + w // 2, bottom - int(h * 0.05)), (int(w * 0.50), int(h * 0.11)), 0, 0, 360, 1, -1)
    amb = cv2.GaussianBlur(amb, (0, 0), w * 0.04) * 0.55
    shadow = np.clip(tight + soft + amb, 0, 0.93)[..., None]
    canvas *= (1 - shadow)
    # car
    seg = canvas[y0:bottom, x0:x0 + w]
    aa = a[:, :seg.shape[1]][..., None]
    canvas[y0:bottom, x0:x0 + w] = seg * (1 - aa) + im[:, :seg.shape[1]] * aa
    alpha_acc[y0:bottom, x0:x0 + w] = np.maximum(alpha_acc[y0:bottom, x0:x0 + w], a[:, :seg.shape[1]])
    return (x0, y0, w, h)

canvas = plate.copy()
alpha = np.zeros((H, W), np.float32)
g = load('g'); b = load('bruno'); n = load('nero')
boxes = {}
boxes['nero'] = place(canvas, alpha, *n, x0=1448, bottom=1560, width=690, dark=1.0)
boxes['bruno'] = place(canvas, alpha, *b, x0=736, bottom=1560, width=690, dark=0.93)
boxes['g'] = place(canvas, alpha, *g, x0=24, bottom=1560, width=690, dark=0.92)
print(boxes)
# light haze in the air
haze = cv2.GaussianBlur(rng.normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 6)
haze = cv2.resize(haze, (W, H))[..., None] * 0.010 * np.exp(-((y - 0.45) / 0.18) ** 2)[..., None]
canvas = np.clip(canvas + haze, 0, 1)
cv2.imwrite('studio_real.png', np.clip(canvas * 255 + 0.5, 0, 255).astype(np.uint8))
cv2.imwrite('studio_real_mask.png', np.clip(alpha * 255, 0, 255).astype(np.uint8))
