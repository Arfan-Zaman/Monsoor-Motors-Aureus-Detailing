"""Natural cinematic grade + real camera character. Car colours keep their hue, detail is preserved.
1. -0.15 EV and a filmic tone curve (soft shoulder so white paint keeps its detail, gently lifted toe)
2. restrained colour: slightly lower saturation overall, cool-teal shadows, warm neutral highlights
3. halation: a faint warm glow around the brightest highlights (as on film / old glass)
4. lateral chromatic aberration growing toward the edges (tiny, like a fast prime)
5. luminance-weighted film grain, finer in shadows/highlights, strongest in the mids; mostly mono
Run at the final output resolution so the grain is the right size.
Usage: python -I cine.py in.png out.png [grain 0-2]"""
import sys
import numpy as np
import cv2

src, out = sys.argv[1:3]
g = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
x = cv2.imread(src).astype(np.float32) / 255            # BGR, display-referred
H, W = x.shape[:2]
lin = np.power(x, 2.2) * (2 ** -0.15)

# 1) filmic curve on luminance, colour ratios kept (with gentle desaturation into the highlights)
L = lin @ np.array([0.0722, 0.7152, 0.2126], np.float32)
def film(v):
    a, b, c, d, e = 2.51, 0.03, 2.43, 0.59, 0.14          # ACES-fitted curve
    v = v * 0.80
    return np.clip((v * (a * v + b)) / (v * (c * v + d) + e), 0, 1)
Lt = film(L) ** (1 / 2.2)                                 # display
Lt = 0.025 + Lt * 0.965                                   # lifted toe, soft black
ratio = np.power(np.clip(lin, 0, None), 1 / 2.2) / (np.maximum(L, 1e-5) ** (1 / 2.2))[..., None]
desat_hi = np.clip((Lt - 0.75) / 0.25, 0, 1)[..., None] * 0.5
ratio = ratio * (1 - desat_hi) + desat_hi
y = np.clip(Lt[..., None] * ratio, 0, 1)

# 2) colour: restrained saturation + split tone
gray = (y @ np.array([0.114, 0.587, 0.299], np.float32))[..., None]
y = gray + (y - gray) * 0.95
lum = gray[..., 0]
sh = np.clip((0.45 - lum) / 0.45, 0, 1)[..., None] ** 1.4
hi = np.clip((lum - 0.55) / 0.45, 0, 1)[..., None]
y = y + sh * np.array([0.022, 0.010, -0.012], np.float32)    # teal shadows (B,G,R)
y = y + hi * np.array([-0.010, 0.000, 0.012], np.float32)    # warm neutral highlights
y = np.clip(y, 0, 1)

# 3) halation
bright = np.clip((lum - 0.88) / 0.12, 0, 1)
glow = cv2.GaussianBlur(bright, (0, 0), W * 0.006)
y = np.clip(y + glow[..., None] * np.array([0.010, 0.030, 0.060], np.float32), 0, 1)

# 4) lateral chromatic aberration (R slightly bigger, B slightly smaller toward the edges)
def scale_ch(ch, s):
    M = np.float32([[s, 0, (1 - s) * W / 2], [0, s, (1 - s) * H / 2]])
    return cv2.warpAffine(ch, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
y[..., 2] = scale_ch(y[..., 2], 1.0007)
y[..., 0] = scale_ch(y[..., 0], 0.9993)

# 5) film grain
rng = np.random.default_rng(11)
n = rng.normal(0, 1, (H, W)).astype(np.float32)
n = cv2.GaussianBlur(n, (0, 0), 0.55)
n /= n.std()
nc = cv2.GaussianBlur(rng.normal(0, 1, (H, W, 3)).astype(np.float32), (0, 0), 1.2)
lum = y @ np.array([0.114, 0.587, 0.299], np.float32)
amp = (0.010 + 0.020 * np.exp(-((lum - 0.45) / 0.28) ** 2)) * g
y = y + (n * amp)[..., None] + nc * 0.0015 * g
cv2.imwrite(out, np.clip(y * 255 + 0.5, 0, 255).astype(np.uint8))
print(out)
