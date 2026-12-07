"""Natural "real camera" finish for AI-generated reels: a gentle grade, tiny handheld
drift, a light lens vignette and fine sensor texture. Never retimes; keeps every frame.

Usage:
  /opt/miniconda3/bin/python -I Tools/reel_grade_real.py IN.mp4 OUT.mp4 \
      [--look cine|punchy] [--grade 1.0] [--drift 2.5] [--vignette 1] [--texture 2.2] [--seed 7]

--look cine (default, owner-approved 7 Dec 2026): natural cinematic grade. Filmic tone curve on
            luma only (hue kept): soft toe, slightly lifted blacks, gentle mid contrast, highlight
            roll-off; faint teal shadows / warm highlights; -6% saturation, calmer AI-blue sky.
--look punchy: the old "hard winter sun" grade (darker, cooler, S-curve, +sat). The owner
            called it unnatural on 7 Dec 2026; don't use it for people.
--grade     strength 0-1 of the chosen look.
Brand orange (Monsoor #FF5F15) is hue- and saturation-locked in both looks.
--drift     peak handheld drift in pixels (slow, uneven); frame scaled 102% to hide edges.
--texture   std-dev of fine luma noise (0-255 scale); 0 turns it off.
Output is video only (no audio); mux audio afterwards.
"""
import argparse, subprocess
import cv2, numpy as np


def grade(img, k, hsv0=None):
    if k <= 0:
        return img
    if hsv0 is None:
        hsv0 = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    f = img.astype(np.float32) / 255.0
    f *= 1 - 0.16 * k                      # exposure down
    f[..., 0] *= 1 + 0.07 * k              # cooler: blue up
    f[..., 2] *= 1 - 0.06 * k              # red down
    bp = 0.035 * k                         # black point
    f = np.clip((f - bp) / (1 - bp), 0, 1)
    f = np.clip(0.5 + (f - 0.5) * (1 + 0.45 * k), 0, 1)  # contrast
    out = (f * 255).astype(np.uint8)
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * (1 + 0.18 * k), 0, 255)
    m = ((hsv0[..., 0] >= 4) & (hsv0[..., 0] <= 18) & (hsv0[..., 1] > 110)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 2)
    hsv[..., 0] = hsv[..., 0] * (1 - m) + hsv0[..., 0] * m
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


def cine(img, k=1.0):
    f = img.astype(np.float32) / 255.0
    hsv0 = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    L = 0.2126 * f[..., 2] + 0.7152 * f[..., 1] + 0.0722 * f[..., 0]
    xs = np.array([0, 0.06, 0.18, 0.40, 0.60, 0.80, 0.92, 1.0])
    ys = np.array([0.025, 0.068, 0.172, 0.385, 0.600, 0.780, 0.868, 0.935])
    L2 = np.interp(L, xs, xs + (ys - xs) * k)
    f = f * (L2 / np.maximum(L, 1e-4))[..., None]
    sh = np.clip(1 - L2 / 0.45, 0, 1)[..., None]; hi = np.clip((L2 - 0.55) / 0.45, 0, 1)[..., None]
    f += k * (sh * np.array([0.012, 0.006, -0.008]) + hi * np.array([-0.012, 0.002, 0.014]))
    out = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV).astype(np.float32)
    H = hsv0[..., 0].astype(np.float32)
    sat = np.full_like(H, 1 - 0.06 * k)
    sat[(H >= 95) & (H <= 125)] = 1 - 0.16 * k
    orange = (H >= 4) & (H <= 18) & (hsv0[..., 1] > 110)
    sat[orange] = 1.0
    hsv[..., 1] = np.clip(hsv[..., 1] * cv2.GaussianBlur(sat, (0, 0), 3), 0, 255)
    m = cv2.GaussianBlur(orange.astype(np.float32), (0, 0), 2)
    hsv[..., 0] = hsv[..., 0] * (1 - m) + hsv0[..., 0] * m
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


def drift_path(n, fps, amp, seed):
    rng = np.random.default_rng(seed)
    t = np.arange(n) / fps
    def wander(a):
        s = np.zeros(n)
        for f, w in [(0.23, 1.0), (0.51, 0.55), (1.1, 0.25), (2.3, 0.1)]:
            s += w * np.sin(2 * np.pi * (f * (0.8 + 0.4 * rng.random())) * t + rng.random() * 6.28)
        return a * s / 1.9
    return wander(amp), wander(amp * 0.8), wander(0.12)  # dx, dy, rotation degrees


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--look", choices=["cine", "punchy"], default="cine")
    ap.add_argument("--grade", type=float, default=1.0)
    ap.add_argument("--drift", type=float, default=2.5)
    ap.add_argument("--vignette", type=float, default=1.0)
    ap.add_argument("--texture", type=float, default=2.2)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    cap = cv2.VideoCapture(a.inp)
    fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w, h = int(cap.get(3)), int(cap.get(4))
    dx, dy, rot = drift_path(n, fps, a.drift, a.seed)
    yy, xx = np.ogrid[:h, :w]
    r2 = (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 2
    vig = (1 - 0.10 * a.vignette * r2).astype(np.float32)[..., None]
    rng = np.random.default_rng(a.seed)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264",
                          "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", a.out],
                         stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        fr = cine(fr, a.grade) if a.look == "cine" else grade(fr, a.grade)
        if a.drift > 0:
            M = cv2.getRotationMatrix2D((w / 2, h / 2), rot[i], 1.02)
            M[0, 2] += dx[i]; M[1, 2] += dy[i]
            fr = cv2.warpAffine(fr, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
        f = fr.astype(np.float32) * vig
        if a.texture > 0:
            f += rng.normal(0, a.texture, (h, w, 1)).astype(np.float32)
        p.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
        i += 1
    p.stdin.close(); p.wait()
    print("wrote", a.out, i, "frames")


if __name__ == "__main__":
    main()
