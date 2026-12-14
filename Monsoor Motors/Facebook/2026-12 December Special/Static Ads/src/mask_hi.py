"""High-detail car mask: run BiRefNet on overlapping crops around each car at native resolution, merge with max.
Usage: U2NET_HOME=~/.rembg/models/birefnet-general python -I mask_hi.py <scene.png> <out_mask.png> x0,x1;x0,x1;... y0,y1"""
import sys
import numpy as np
from PIL import Image
from rembg import new_session, remove

src, out, xs, ys = sys.argv[1:5]
im = Image.open(src).convert("RGB")
W, H = im.size
y0, y1 = [int(v) for v in ys.split(",")]
s = new_session("birefnet-general")
acc = np.zeros((H, W), np.float32)
for part in xs.split(";"):
    x0, x1 = [int(v) for v in part.split(",")]
    x0, x1 = max(0, x0), min(W, x1)
    crop = im.crop((x0, y0, x1, y1))
    m = np.asarray(remove(crop, session=s, only_mask=True)).astype(np.float32)
    acc[y0:y1, x0:x1] = np.maximum(acc[y0:y1, x0:x1], m)
Image.fromarray(acc.astype(np.uint8)).save(out)
print(out)
