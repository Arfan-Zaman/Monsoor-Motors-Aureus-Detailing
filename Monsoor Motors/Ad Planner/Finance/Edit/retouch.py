"""Thumbnail retouch for a cut-out person: punchy 'YouTuber HDR' look, rim light and white sticker outline.
Usage: python retouch.py image.png alpha.npy out.png"""
import sys, cv2, numpy as np
src, alpha_path, out_path = sys.argv[1:4]
im = cv2.imread(src).astype(np.float32) / 255
a = np.load(alpha_path).astype(np.float32)
# tighten the edge a little so no wall colour fringes the hair, then re-feather
hard = cv2.erode((a > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
a = cv2.GaussianBlur(hard.astype(np.float32), (0, 0), 1.8)

# 1 tone: open the shadows, then a gentle S-curve
x = np.clip(im, 0, 1) ** 0.86
x = x + 0.10 * np.sin((x - 0.5) * np.pi) * 0.5
# 2 HDR-style local contrast on lightness (CLAHE) + clarity (large-radius high pass) + fine detail
lab = cv2.cvtColor((np.clip(x, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2LAB)
L = lab[..., 0]
Lc = cv2.createCLAHE(clipLimit=2.4, tileGridSize=(10, 10)).apply(L)
lab[..., 0] = cv2.addWeighted(L, 0.68, Lc, 0.32, 0)
x = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR).astype(np.float32) / 255
x = x + 0.22 * (x - cv2.GaussianBlur(x, (0, 0), 40))
x = x + 0.35 * (x - cv2.GaussianBlur(x, (0, 0), 3))
x = np.clip(x, 0, 1)
# 3 skin: brighter, warmer, a touch more colour (the face should be the brightest thing)
hsv = cv2.cvtColor((x * 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
skin = ((hsv[..., 0] < 22) & (hsv[..., 1] > 45) & (hsv[..., 2] > 95)).astype(np.float32)
skin = cv2.GaussianBlur(cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), (0, 0), 14)[..., None]
warm = (x ** 0.82) * np.array([0.95, 1.02, 1.08], np.float32) * 1.06        # BGR: less blue, more red
x = x * (1 - 0.7 * skin) + np.clip(warm, 0, 1) * (0.7 * skin)
# 4 saturation
hsv = cv2.cvtColor((np.clip(x, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
hsv[..., 1] = np.clip(hsv[..., 1] * 1.16, 0, 255)
x = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255
# 5 rim light: warm-white light wrapping the edge of the figure
inner = cv2.erode(hard, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23))).astype(np.float32)
band = cv2.GaussianBlur(np.clip(hard - inner, 0, 1), (0, 0), 5)[..., None]
rim = np.array([0.80, 0.90, 1.0], np.float32)
x = 1 - (1 - x) * (1 - 0.34 * band * rim)
x = np.clip(x, 0, 1)

# 6 white sticker outline behind the figure
pad = 60
A = cv2.copyMakeBorder(a, pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=0)
X = cv2.copyMakeBorder(x, pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=0)
Hd = cv2.copyMakeBorder(hard, pad, 0, pad, pad, cv2.BORDER_CONSTANT, value=0)
stroke = cv2.GaussianBlur(cv2.dilate(Hd, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))).astype(np.float32), (0, 0), 1.6)
rgb = X * A[..., None] + 1.0 * (1 - A[..., None])
alpha = np.maximum(stroke, A)
ys, xs = np.where(alpha > 0.02)
x0, x1, y0 = xs.min() - 4, xs.max() + 4, ys.min() - 4
out = np.dstack([rgb, alpha])[y0:, x0:x1]
cv2.imwrite(out_path, (np.clip(out, 0, 1) * 255).astype(np.uint8))
print('size', out.shape[1], out.shape[0])
