"""Apply each Higgsfield cut-out's alpha to the corrected photo, trim, light grade (no grain: grain goes on the reel)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage
from tokyo_film_grade import grade
for d in ['Cars/Toyota C-HR Hybrid (white black roof)/', 'Cars/Toyota C-HR Hybrid (black)/']:
    for f in sorted(os.listdir(d + 'cutout')):
        if not f.startswith('raw-'): continue
        n = f[4:-4]
        raw = Image.open(d + 'cutout/' + f).convert('RGBA')
        cor = Image.open(d + 'corrected/' + n + '.png').convert('RGB').resize(raw.size)
        g = grade(cor, strength=0.5, grain=0.0, vignette=0.0)
        al = np.asarray(raw.split()[-1]).astype(np.float32)
        lab, k = ndimage.label(al > 128)
        if k > 1:
            sizes = ndimage.sum(np.ones_like(al), lab, range(1, k + 1))
            keep = lab == (np.argmax(sizes) + 1)
            keep = ndimage.binary_fill_holes(keep)
            al = al * ndimage.binary_dilation(keep, iterations=3)
        a_im = Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
        g.putalpha(a_im)
        bb = g.getbbox()
        g = g.crop(bb)
        g.thumbnail((2400, 2400), Image.LANCZOS)
        g.save(d + 'cutout/' + n + '.png')
        print(n, g.size)
