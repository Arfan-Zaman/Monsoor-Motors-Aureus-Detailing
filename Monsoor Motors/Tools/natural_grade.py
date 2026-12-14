"""Natural 'more alive' grade for car scenes. Car colours keep their hue; no heavy look.
- gentle S-curve contrast with protected highlights and shadows
- vibrance (lifts muted colours more than already-saturated ones), stronger in the background
- a touch of late-afternoon warmth in the light, slightly cooler shadows (real sun/sky split)
- local contrast (clarity) on the cars only, so paint and trim read crisp
Usage: python -I grade.py <scene.png> <mask.png> <out.png> [strength 0-1.5]"""
import sys
import numpy as np
import cv2

src, msk, out = sys.argv[1:4]
k = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
img = cv2.imread(src).astype(np.float32) / 255           # BGR
m = cv2.imread(msk, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
if m.shape != img.shape[:2]:
    m = cv2.resize(m, (img.shape[1], img.shape[0]))
m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]

# 1) clarity on the cars only (large-radius unsharp, small amount)
blur = cv2.GaussianBlur(img, (0, 0), 18)
clar = np.clip(img + (img - blur) * 0.22 * k, 0, 1)
x = img * (1 - m) + clar * m

# 2) gentle S-curve on luminance
lum = x @ np.array([0.114, 0.587, 0.299], np.float32)
s = 0.10 * k
curved = lum + s * np.sin((lum - 0.5) * np.pi) * (1 - np.abs(lum - 0.5) * 0.6) / np.pi * 2
ratio = np.where(lum > 1e-3, curved / np.maximum(lum, 1e-3), 1)
x = np.clip(x * ratio[..., None], 0, 1)

# 3) vibrance
hsv = cv2.cvtColor((x * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
sat = hsv[..., 1] / 255
amt = (0.28 * (1 - m[..., 0]) + 0.10 * m[..., 0]) * k          # background more, cars a little
sat = sat + amt * sat * (1 - sat) * 1.6
hsv[..., 1] = np.clip(sat * 255, 0, 255)
x = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255

# 4) split tone: warm light, slightly cool shadows (subtle)
lum = x @ np.array([0.114, 0.587, 0.299], np.float32)
hi = np.clip((lum - 0.45) / 0.55, 0, 1)[..., None]
lo = np.clip((0.40 - lum) / 0.40, 0, 1)[..., None]
warm = np.array([-0.018, 0.004, 0.022], np.float32) * k       # B, G, R
cool = np.array([0.016, 0.004, -0.010], np.float32) * k
x = np.clip(x + hi * warm + lo * cool, 0, 1)

cv2.imwrite(out, np.clip(x * 255 + 0.5, 0, 255).astype(np.uint8))
print(out)
