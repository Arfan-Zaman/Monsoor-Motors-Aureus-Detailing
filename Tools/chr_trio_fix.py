"""Correct + Tokyo grade the white/black-roof and black C-HR auction photos (3 Dec 2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from photo_correct import correct, blur_box, restore_box
from tokyo_film_grade import grade, hide_region

W = 'Cars/Toyota C-HR Hybrid (white black roof)/'
B = 'Cars/Toyota C-HR Hybrid (black)/'
plates = {
    'wb-01-rear-34': [(0.150, 0.437, 0.227, 0.513)],
    'wb-02-rear-34b': [(0.766, 0.479, 0.845, 0.558)],
    'wb-03-front-34': [(0.117, 0.687, 0.211, 0.780)],
    'wb-04-front-34b': [(0.852, 0.635, 0.915, 0.708)],
}
badges = {
    'bk-04-side': [(0.7195, 0.413, 0.7534, 0.425)],
    'bk-02-front-34': [(0.3575, 0.389, 0.3875, 0.406)],
    'bk-05-odo': [(0.400, 0.650, 0.433, 0.672)],
    'wb-01-rear-34': [(0.269, 0.455, 0.296, 0.471)],
    'wb-02-rear-34b': [(0.677, 0.495, 0.730, 0.508), (0.873, 0.455, 0.887, 0.473)],
}
people = {'bk-02-front-34': [(0.24, 0.20, 0.35, 0.34)], 'bk-04-side': [(0.43, 0.27, 0.54, 0.45)]}
opts = {  # name: (awb_cap, mid_target, do_awb)
    'wb-05-dash': (0.06, 0.30, True), 'bk-05-odo': (0.0, 0.22, False),
    'bk-06-wheel': (0.06, 0.30, True), 'bk-07-seat': (0.08, 0.32, True),
}
for d in (W, B):
    for f in sorted(os.listdir(d + 'upscaled')):
        n = f[:-4]
        im = Image.open(d + 'upscaled/' + f).convert('RGB')
        if n in badges:
            src = Image.open(d + 'source/' + n + '.jpg').convert('RGB')
            for b in badges[n]:
                im = restore_box(im, src, b)
        cap, mid, do = opts.get(n, (0.12, None, True))
        black = d == B and n[3:5] in ('01', '02', '03', '04')
        im, g = correct(im, awb_cap=cap, mid_target=mid, do_awb=do, lo_to=0.0 if black else 0.015)
        for b in plates.get(n, []):
            im = blur_box(im, b, pad=0.04)
        for b in people.get(n, []):
            im = hide_region(im, b, darken=0.35, blur=0.02)
        im.save(d + 'corrected/' + n + '.png')
        small = im.resize((2048, 1536), Image.LANCZOS)
        grade(small, strength=0.6 if black else 0.9, seed=hash(n) % 1000).save(d + 'graded/' + n + '-tokyo.jpg', quality=93)
        print(n, 'awb gains', g)
