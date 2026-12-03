"""Put the three-car cutout on a floor: a soft footprint shadow per car, dark
contact shadows under each tyre and a faint mirror reflection, all baked into
one RGBA PNG so the PDF prints it (no CSS filters). Run:
  /opt/miniconda3/bin/python -I "Display Board/cars/make_cars_floor.py"

Tyre contact points were measured from the cutout's alpha (source pixels).
The cars stand at different depths, so each car gets its own ground line.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
car = Image.open(HERE / "three-cars-cut.png").convert("RGBA")
W, H = car.size
EXTRA = 300
CH = H + EXTRA
a = np.asarray(car).astype(np.float32) / 255

# visible tyre contact points per car, left to right along each car's ground line
CARS = [
    {"cols": (0, 545),     "tyres": [(100, 489), (480, 508)],              "foot": [(100, 489), (480, 508), (700, 452), (330, 442)]},
    {"cols": (545, 1700),  "tyres": [(680, 691), (1280, 729), (1640, 583)], "foot": [(680, 691), (1280, 729), (1640, 583), (1050, 556)]},
    {"cols": (1700, W),    "tyres": [(1760, 405), (2060, 515), (2490, 468)], "foot": [(1760, 405), (2060, 515), (2490, 468), (2150, 386)]},
]

# footprint + contact shadows
amb = Image.new("L", (W, CH), 0)
con = Image.new("L", (W, CH), 0)
da, dc = ImageDraw.Draw(amb), ImageDraw.Draw(con)
for c in CARS:
    da.polygon([(x, y + 6) for x, y in c["foot"]], fill=150)
    for x, y in c["tyres"]:
        dc.ellipse([x - 55, y - 6, x + 55, y + 12], fill=235)
amb = amb.filter(ImageFilter.GaussianBlur(26))
con = con.filter(ImageFilter.GaussianBlur(6))
sh = np.maximum(np.asarray(amb), np.asarray(con)).astype(np.uint8)
shadow = Image.new("RGBA", (W, CH), (8, 24, 48, 0))
shadow.putalpha(Image.fromarray(sh))

# reflection: mirror each column about that car's ground line (piecewise through its tyres)
refl = np.zeros((CH, W, 4), np.float32)
for c in CARS:
    xs_t = [p[0] for p in c["tyres"]]
    ys_t = [p[1] for p in c["tyres"]]
    for x in range(*c["cols"]):
        g = int(round(np.interp(x, xs_t, ys_t)))
        col = a[:g + 1, x]
        if col[:, 3].max() < 0.5:
            continue
        n = min(160, g, CH - g - 1)
        src = col[g - n:g + 1][::-1]
        k = np.arange(src.shape[0], dtype=np.float32)
        fade = np.clip(1 - k / 140, 0, 1) ** 1.8 * 0.20
        refl[g:g + src.shape[0], x, :3] = src[:, :3]
        refl[g:g + src.shape[0], x, 3] = src[:, 3] * fade
refl_img = Image.fromarray((refl * 255).astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(3))

final = Image.new("RGBA", (W, CH), (0, 0, 0, 0))
final.alpha_composite(refl_img)
final.alpha_composite(shadow)
final.alpha_composite(car)
final.save(HERE / "three-cars-floor.png")
print("three-cars-floor.png", final.size)
