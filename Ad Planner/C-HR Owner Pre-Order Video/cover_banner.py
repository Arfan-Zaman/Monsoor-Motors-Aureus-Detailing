"""Hide two banner lines in the owner's clip: 'Rent-to-Own & Finance Options' and the licence line.

Tracks the banner logo per frame (multi-scale template match), blurs and navy-tints both bands,
and leaves the presenter's head untouched (face detection -> head ellipse excluded from the mask).
Run: /opt/miniconda3/bin/python -I cover_banner.py work/cut.mp4 work/clean.mp4
"""
import sys, subprocess
import cv2
import numpy as np

src, dst = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src)
W, H = int(cap.get(3)), int(cap.get(4))
fps = cap.get(5)

# reference frame (final 3.0 s ~ source 3.75 s): logo and band positions measured on it
cap.set(cv2.CAP_PROP_POS_MSEC, 3000)
ok, ref = cap.read()
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
g = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
# find logo by matching a template cut from the raw reference measured earlier at source 4.0 s
TPL_BOX = (400, 150, 790, 470)            # x0, y0, x1, y1 around sun-car icon + MONSOOR MOTORS
LIC = (285, 75, 905, 132)                 # licence line
RENT = (300, 660, 860, 790)               # rent-to-own band (both lines)
raw = cv2.VideoCapture("/Users/mdarfanuzzaman/Downloads/03_12_2026.mp4")
raw.set(cv2.CAP_PROP_POS_MSEC, 4000)
ok, rf = raw.read()
if rf.shape[1] != W:  # raw may be unrotated in OpenCV
    rf = cv2.rotate(rf, cv2.ROTATE_90_CLOCKWISE) if rf.shape[0] < rf.shape[1] else rf
tpl = cv2.cvtColor(rf, cv2.COLOR_BGR2GRAY)[TPL_BOX[1]:TPL_BOX[3], TPL_BOX[0]:TPL_BOX[2]]
th, tw = tpl.shape

import os
os.environ.setdefault("U2NET_HOME", os.path.expanduser("~/.rembg/models/bria-rmbg"))
from rembg import new_session, remove
from PIL import Image
seg = new_session("bria-rmbg")
person = None

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                        "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                        "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)

last = None
hits = 0
n = 0
navy = np.array([71, 39, 15], np.float32)  # BGR of #0F2747
while True:
    ok, f = cap.read()
    if not ok:
        break
    n += 1
    gray = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    best = (0, None, 1.0)
    for s in (0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15):
        t = cv2.resize(tpl, (int(tw * s), int(th * s)))
        r = cv2.matchTemplate(gray[:1100], t, cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(r)
        if mv > best[0]:
            best = (mv, ml, s)
    if best[0] > 0.55:
        mx, my = best[1]
        s = best[2]
        last = (mx - TPL_BOX[0] * s, my - TPL_BOX[1] * s, s)  # offset of the banner's reference origin
        hits += 1
    elif best[0] < 0.35:
        last = None  # monitor shot or pan: no banner
    if last is not None:
        ox, oy, s = last
        mask = np.zeros((H, W), np.uint8)
        for (x0, y0, x1, y1) in (LIC, RENT):
            cv2.rectangle(mask, (int(ox + x0 * s), int(oy + y0 * s)), (int(ox + x1 * s), int(oy + y1 * s)), 255, -1)
        if person is None or n % 3 == 1:
            top = cv2.resize(f[:1200], (540, 600))
            m = remove(Image.fromarray(cv2.cvtColor(top, cv2.COLOR_BGR2RGB)), session=seg, only_mask=True)
            m = cv2.resize(np.asarray(m), (W, 1200))
            person = np.zeros((H, W), np.uint8); person[:1200] = m
            person = cv2.dilate((person > 90).astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
        mask[person > 0] = 0
        mask = cv2.GaussianBlur(mask, (31, 31), 0).astype(np.float32)[..., None] / 255
        blur = cv2.GaussianBlur(f, (0, 0), 22).astype(np.float32)
        cover = blur * 0.45 + navy * 0.55
        f = (f.astype(np.float32) * (1 - mask) + cover * mask).astype(np.uint8)
    enc.stdin.write(f.tobytes())
enc.stdin.close()
enc.wait()
print("frames", n, "banner found", hits)
