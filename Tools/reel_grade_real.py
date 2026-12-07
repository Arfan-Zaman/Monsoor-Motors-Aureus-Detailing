"""Natural "real camera" finish for AI-generated reels: a gentle grade, tiny handheld
drift, a light lens vignette and fine sensor texture. Never retimes; keeps every frame.

Usage:
  /opt/miniconda3/bin/python -I Tools/reel_grade_real.py IN.mp4 OUT.mp4 \
      [--grade 0.55] [--drift 2.5] [--vignette 1] [--texture 2.2] [--seed 7]

--grade     0 = none, 0.55 = "halfway to a hard-winter-sun camera look" (approved 7 Dec 2026),
            1.0 = full match to the We-buy-cars reference (too dark for navy shirts).
            Darker exposure, lower black point, S-curve, cooler white balance, +saturation.
            Brand orange (Monsoor #FF5F15) and skin hues are hue-locked so they stay true.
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
    ap.add_argument("--grade", type=float, default=0.55)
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
    vig = (1 - 0.18 * max(a.grade, 0.55) * a.vignette * r2).astype(np.float32)[..., None]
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
        fr = grade(fr, a.grade)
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
