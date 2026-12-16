"""Free local upscaler: Real-ESRGAN x4plus via spandrel + PyTorch (Apple GPU / MPS if available).

Usage:
  /opt/miniconda3/bin/python -I Tools/upscale_esrgan.py IN.png OUT.png [--out-scale 2] [--crop x0,y0,x1,y1] [--tile 384]

Runs the 4x model, then resizes (Lanczos) to --out-scale x the input size (default 4).
Downscaling the 4x result to 2x usually looks more natural than a straight 2x.
Model: ~/Models/realesrgan/RealESRGAN_x4plus.pth (BSD-3, github.com/xinntao/Real-ESRGAN, v0.1.0).
Check results at full size: Real-ESRGAN can smooth fine texture or invent detail on badges and text.
"""
import argparse
import os

import numpy as np
import torch
from PIL import Image
from spandrel import ModelLoader

MODEL = os.path.expanduser("~/Models/realesrgan/RealESRGAN_x4plus.pth")


def upscale(img: Image.Image, tile: int = 384, pad: int = 24) -> Image.Image:
    dev = "mps" if torch.backends.mps.is_available() else "cpu"
    model = ModelLoader(device=dev).load_from_file(MODEL)
    model.eval()
    s = model.scale
    x = torch.from_numpy(np.asarray(img.convert("RGB"), dtype=np.float32) / 255).permute(2, 0, 1)[None]
    _, _, H, W = x.shape
    out = torch.zeros((1, 3, H * s, W * s))
    for y0 in range(0, H, tile):
        for x0 in range(0, W, tile):
            y1, x1 = min(y0 + tile, H), min(x0 + tile, W)
            py0, px0 = max(y0 - pad, 0), max(x0 - pad, 0)
            py1, px1 = min(y1 + pad, H), min(x1 + pad, W)
            with torch.no_grad():
                t = model(x[:, :, py0:py1, px0:px1].to(dev)).cpu()
            out[:, :, y0 * s:y1 * s, x0 * s:x1 * s] = t[:, :, (y0 - py0) * s:(y0 - py0 + y1 - y0) * s,
                                                     (x0 - px0) * s:(x0 - px0 + x1 - x0) * s]
    arr = (out[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255 + 0.5).astype(np.uint8)
    return Image.fromarray(arr)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--out-scale", type=float, default=4)
    ap.add_argument("--crop", default=None, help="x0,y0,x1,y1 crop of the input before upscaling")
    ap.add_argument("--tile", type=int, default=384)
    a = ap.parse_args()
    im = Image.open(a.inp).convert("RGB")
    if a.crop:
        im = im.crop(tuple(int(v) for v in a.crop.split(",")))
    big = upscale(im, a.tile)
    w, h = round(im.width * a.out_scale), round(im.height * a.out_scale)
    if big.size != (w, h):
        big = big.resize((w, h), Image.LANCZOS)
    kw = {"quality": 94, "subsampling": 0} if a.out.lower().endswith((".jpg", ".jpeg")) else {}
    big.save(a.out, **kw)
    print(a.out, big.size)
