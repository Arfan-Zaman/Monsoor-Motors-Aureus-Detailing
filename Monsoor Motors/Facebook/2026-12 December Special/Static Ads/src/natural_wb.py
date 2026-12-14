"""Take the 'AI golden hour' look out: white balance only (from the cars' neutral paint, glass and tyres),
calmer warm saturation, natural tone curve. No creative grade.
Usage: python -I natural.py <scene.png> <mask.png> <out.png> [strength 0-1]"""
import sys
import numpy as np
import cv2

src, msk, out = sys.argv[1:4]
k = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
img = cv2.imread(src).astype(np.float32) / 255  # BGR
m = cv2.imread(msk, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
lin = np.power(img, 2.2)

# 1) White balance from neutral car pixels (silver/white/grey paint, glass, tyres): low chroma, mid brightness
hsv = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
sat, val = hsv[..., 1] / 255, hsv[..., 2] / 255
sel = (m > 0.9) & (sat < 0.35) & (val > 0.25) & (val < 0.92)
ref = lin[sel].mean(axis=0)                  # B, G, R
gain = ref[1] / ref                           # normalise to green
gain = 1 + (gain - 1) * 0.85 * k              # most of the way, not clinical
lin = lin * gain
print("wb gains B,G,R:", np.round(gain, 3), "from", int(sel.sum()), "px")

img = np.power(np.clip(lin, 0, 1), 1 / 2.2)

# 2) calm the oversaturated orange/pink/magenta (AI sunset) in the background only; cars keep their colour
hsv = cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
h, s = hsv[..., 0] * 2, hsv[..., 1] / 255      # hue in degrees
warm = ((h < 45) | (h > 300)).astype(np.float32)
bgw = (1 - m)
s = s * (1 - 0.30 * k * warm * bgw) * (1 - 0.08 * k)
hsv[..., 1] = np.clip(s * 255, 0, 255)
img = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255

# 3) natural tone: slightly deeper blacks, softer highlight roll-off (less glossy 'render' look)
x = img
x = np.clip((x - 0.015) / 0.985, 0, 1)
x = x - 0.06 * k * (x ** 3) + 0.02 * k * x * (1 - x)
cv2.imwrite(out, np.clip(x * 255 + 0.5, 0, 255).astype(np.uint8))
print(out)
