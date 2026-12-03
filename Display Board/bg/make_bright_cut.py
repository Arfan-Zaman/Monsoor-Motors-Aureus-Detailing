"""Bake the soft edge of the bright-sky scene into its alpha, so the PDF prints it
(Chrome's PDF export drops CSS masks). Board scale: 1 cm = 5 px.

Scene placement on the 3010 x 1035 board: left 283, top 298, scale 0.64 of the
2688 px source. The right C-HR touches the source edge, so the last column is
extended 300 px with a soft per-row fill to give the fade room. Run:
  /opt/miniconda3/bin/python -I "Display Board/bg/make_bright_cut.py"
"""
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
SRC = HERE / "sunrise-bright.png"
OUT = HERE / "sunrise-bright-cut.png"
S, LEFT, TOP, PAD = 0.64, 283.0, 298.0, 300
CX, CY, RX, RY = 1490.0, 640.0, 700.0, 470.0   # soft superellipse window, board px
RXR = 640.0                                     # right side finishes sooner (fill is plain)


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


im = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float32)
h, w, _ = im.shape
edge = im[:, w - 26:w - 2, :].mean(axis=1)            # per-row colour of the right edge
k = np.exp(-np.linspace(-3, 3, 31) ** 2); k /= k.sum()   # soften it vertically (no streaks)
edge = np.stack([np.convolve(np.pad(edge[:, c], 15, mode="edge"), k, "valid") for c in range(3)], 1)
im = np.concatenate([im, np.repeat(edge[:, None, :], PAD, axis=1)], axis=1)
W = w + PAD

ys, xs = np.mgrid[0:h, 0:W].astype(np.float32)
bx, by = LEFT + xs * S, TOP + ys * S
d = np.abs((bx - CX) / np.where(bx > CX, RXR, RX)) ** 3 + np.abs((by - CY) / RY) ** 3
alpha = (1 - smooth(0.45, 1.0, d)) * smooth(TOP, TOP + 140, by)

out = np.dstack([im, alpha[..., None] * 255]).clip(0, 255).astype(np.uint8)
Image.fromarray(out, "RGBA").save(OUT)
print(OUT.name, W, h, "board width", round(W * S))
