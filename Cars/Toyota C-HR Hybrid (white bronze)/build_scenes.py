"""Build composited scenes for the anime-presenter reel and carousel (real car + presenter in one world).

Outputs in scenes/: <name>-bg.jpg (plate + car + all shadows) and <name>-lady.png (graded presenter at full canvas size).
Run from the repo root: /opt/miniconda3/bin/python -I "Cars/Toyota C-HR Hybrid (white bronze)/build_scenes.py"
"""
import os, sys
from PIL import Image, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "..", "..", "Tools"))
from composite_scene import clean_edges, match, light_wrap, shadow  # noqa: E402

W, H = 1080, 1920
OUT = os.path.join(ROOT, "scenes"); os.makedirs(OUT, exist_ok=True)
CAR = os.path.join(ROOT, "reel", "assets", "img")
LADY = os.path.join(ROOT, "anime")


def plate(name, bright=1.0):
    p = Image.open(os.path.join(ROOT, "plates", name + ".png")).convert("RGB")
    p = p.resize((W, round(p.height * W / p.width)), Image.LANCZOS).crop((0, 0, W, H))
    if bright != 1.0:
        p = ImageEnhance.Brightness(p).enhance(bright)
    return p


def car(name, width, erode=1):
    c = Image.open(os.path.join(CAR, name + ".png")).convert("RGBA")
    c = c.resize((width, round(c.height * width / c.width)), Image.LANCZOS)
    return clean_edges(c, erode=erode, feather=0.8, bg=(235, 235, 235))


def lady(name, height):
    im = Image.open(os.path.join(LADY, name + ".png")).convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    return clean_edges(im, erode=2, feather=1.0, bg=(205, 205, 205))


def put(canvas, sub, pos, strength, gain, wrap=0.35):
    x, y = pos
    box = (max(0, x), max(0, y - 200), min(W, x + sub.width), min(H, y + sub.height))
    s = match(sub, canvas, box, strength=strength, gain=gain)
    s = light_wrap(s, canvas, (x, y), amount=wrap)
    canvas.paste(s, (x, y), s)
    return canvas


def lady_layer(sub, canvas, pos, strength, gain, wrap=0.3):
    x, y = pos
    box = (max(0, x), max(0, y), min(W, x + sub.width), min(H, y + sub.height))
    s = match(sub, canvas, box, strength=strength, gain=gain)
    s = light_wrap(s, canvas, (x, y), amount=wrap)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(s, (x, y), s)
    return layer


def save(name, bg, ly=None):
    bg.save(os.path.join(OUT, name + "-bg.jpg"), quality=93)
    if ly is not None:
        ly.save(os.path.join(OUT, name + "-lady.png"))
        prev = bg.copy(); prev.paste(ly, (0, 0), ly)
        prev.save(os.path.join(OUT, name + "-preview.jpg"), quality=88)


# B: street, golden hour, sun low from the left -> shadows fall to the right
bg = plate("p1-street")
c = car("car-03-front-34", 820)
cx, cy = 300, 1180
bg = shadow(bg, cx + c.width * 0.55, cy + c.height - 34, c.width * 1.0, 110, opacity=0.62, blur=24,
            contact=[(cx + c.width * 0.66, cy + c.height - 24, 170, 30), (cx + c.width * 0.2, cy + c.height - 140, 120, 24), (cx + c.width * 0.9, cy + c.height - 120, 90, 20)])
bg = put(bg, c, (cx, cy), strength=0.5, gain=0.95, wrap=0.4)
lb = lady("lady-present", 1120)
lx, ly = -40, 1920 - 1120 + 30
bg = shadow(bg, lx + lb.width * 0.55, 1920 - 20, lb.width * 0.9, 60, opacity=0.5, blur=20)
save("B-street", bg, lady_layer(lb, bg, (lx, ly), strength=0.45, gain=1.0))

# C: dealership yard at dusk, front three-quarter car
bg = plate("p2-yard")
c = car("car-03-front-34", 1000)
cx, cy = 40, 1080
bg = shadow(bg, cx + c.width * 0.5, cy + c.height - 40, c.width * 0.95, 110, opacity=0.65, blur=26,
            contact=[(cx + c.width * 0.68, cy + c.height - 30, 180, 30), (cx + c.width * 0.2, cy + c.height - 150, 130, 26)])
bg = put(bg, c, (cx, cy), strength=0.65, gain=0.74, wrap=0.5)
save("C-yard", bg)

# D: yard, presenter with the auction sheet, rear car behind
bg = plate("p2-yard")
c = car("car-04-rear-34", 760)
cx, cy = 330, 1060
bg = shadow(bg, cx + c.width * 0.5, cy + c.height - 30, c.width * 1.0, 110, opacity=0.72, blur=24,
            contact=[(cx + c.width * 0.62, cy + c.height - 20, 150, 26), (cx + c.width * 0.12, cy + c.height - 70, 110, 22)])
bg = put(bg, c, (cx, cy), strength=0.65, gain=0.72, wrap=0.5)
ls = lady("lady-sheet", 1240)
save("D-sheet", bg, lady_layer(ls, bg, (-40, 1920 - 1240), strength=0.55, gain=0.85))

# E: riverside at night, presenter with phone, car on the left
bg = plate("p3-river")
c = car("car-03-front-34", 720)
cx, cy = -60, 1210
bg = shadow(bg, cx + c.width * 0.5, cy + c.height - 30, c.width * 0.95, 90, opacity=0.65, blur=24,
            contact=[(cx + c.width * 0.68, cy + c.height - 22, 140, 24)])
bg = put(bg, c, (cx, cy), strength=0.25, gain=0.7, wrap=0.3)
lp = lady("lady-phone", 1200)
save("E-river", bg, lady_layer(lp, bg, (1080 - lp.width + 60, 1920 - 1200), strength=0.6, gain=0.78, wrap=0.45))
print("ok")
