"""Shot-concept board for the Monsoor Motors yard hero photo. Brand colours only."""
import sys, math
from PIL import Image, ImageDraw, ImageFont

OUT, SAT = sys.argv[1], sys.argv[2]
F = "/Users/mdarfanuzzaman/Library/Fonts/Montserrat-Variable.ttf"
NAVY, ORANGE, WARM = "#0F2747", "#FF5F15", "#F7F5F2"
N2, N3, N4, N5 = "#2B4468", "#5B7396", "#9FB0C8", "#D5DCE6"   # navy tints
SKY, PAVE, PAVE2 = "#E6EBF2", "#C4CCD9", "#B3BDCD"


def font(sz, w=600):
    f = ImageFont.truetype(F, sz)
    try:
        f.set_variation_by_axes([w])
    except Exception:
        pass
    return f


def wrap(d, text, f, width):
    out, line = [], ""
    for word in text.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=f) <= width:
            line = t
        else:
            out.append(line)
            line = word
    out.append(line)
    return out


def rot_rect(cx, cy, w, h, ang):
    a = math.radians(ang)
    c, s = math.cos(a), math.sin(a)
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]


CARS = [WARM, N2, N4, NAVY, WARM, N3, N5, N2, WARM, N4]
FW, FH = 648, 405


def headline(im):
    """Navy fade on the left plus bars that stand in for the headline."""
    g = Image.new("L", (FW, 1))
    for x in range(FW):
        g.putpixel((x, 0), int(215 * max(0, 1 - x / (FW * 0.55)) ** 1.2))
    im.paste(Image.new("RGB", (FW, FH), "#001729"), (0, 0), g.resize((FW, FH)))
    d = ImageDraw.Draw(im)
    for i, (w, col) in enumerate([(250, "white"), (210, ORANGE), (230, "white")]):
        d.rounded_rectangle((30, 130 + i * 34, 30 + w, 130 + i * 34 + 20), 6, fill=col)
    d.rounded_rectangle((30, 250, 150, 280), 15, fill=ORANGE)


def car3d(d, x, y, s, col):
    """Simple car seen from a raised front angle."""
    w, h = 70 * s, 30 * s
    d.rounded_rectangle((x - w / 2, y - h, x + w / 2, y), int(8 * s), fill=col, outline=NAVY)
    d.rounded_rectangle((x - w * 0.32, y - h * 1.55, x + w * 0.32, y - h * 0.9), int(6 * s), fill=N2, outline=NAVY)


def frame_topdown():
    im = Image.new("RGB", (FW, FH), N4)
    d = ImageDraw.Draw(im)
    ang = -30
    d.polygon(rot_rect(360, 215, 760, 150, ang), fill=PAVE)                # the brick lot
    d.polygon(rot_rect(300, 55, 330, 110, ang), fill=N5)                   # neighbour roof
    d.polygon(rot_rect(590, 70, 120, 100, ang), fill=N2)                   # office roof
    d.polygon(rot_rect(470, 330, 560, 16, ang), fill=N3)                   # fence
    for k in range(11):                                                     # two rows of roofs
        t = k / 10
        for off, base in ((-52, 0), (52, 3)):
            cx = 110 + t * 500 + off * math.sin(math.radians(-ang))
            cy = 360 - t * 290 + off * math.cos(math.radians(ang))
            d.polygon(rot_rect(cx, cy, 26, 46, ang), fill=CARS[(k + base) % 10], outline=NAVY)
    d.polygon(rot_rect(205, 372, 70, 7, ang), fill=ORANGE)                 # sign, edge-on
    headline(im)
    return im


def frame_persp(horizon, sign, rows, hero=None):
    im = Image.new("RGB", (FW, FH), SKY)
    d = ImageDraw.Draw(im)
    hy = int(FH * horizon)
    d.rectangle((0, hy, FW, FH), fill=N5)
    vx = 330
    d.polygon([(40, FH), (FW + 60, FH), (vx + 70, hy), (vx - 40, hy)], fill=PAVE)   # lot
    d.polygon([(FW, hy - 26), (FW, hy + 60), (vx + 70, hy + 2), (vx + 70, hy - 10)], fill=N3)  # fence
    d.rectangle((vx - 70, hy - 26, vx + 10, hy), fill=N4)                   # office
    d.polygon([(vx - 80, hy - 26), (vx - 30, hy - 44), (vx + 20, hy - 26)], fill=N2)
    for k in range(rows, 0, -1):                                            # far to near
        t = k / rows
        s = 0.35 + 0.95 * (1 - t)
        y = hy + 14 + (FH - hy) * (1 - t) ** 1.25 * 0.92
        car3d(d, vx + 110 + (FW - vx - 150) * (1 - t), y, s, CARS[k % 10])
        car3d(d, vx - 60 - (vx - 190) * (1 - t), y, s, CARS[(k + 4) % 10])
    x0, y0, x1, y1 = sign
    d.rectangle((x0 + (x1 - x0) * 0.45, y1, x0 + (x1 - x0) * 0.55, y1 + 50), fill=N3)
    d.polygon([(x0, y0 + 10), (x1, y0), (x1, y1), (x0, y1 - 6)], fill=ORANGE, outline=NAVY)
    d.pieslice((x0 + (x1 - x0) * 0.25, y0 + (y1 - y0) * 0.3, x0 + (x1 - x0) * 0.7, y1 + (y1 - y0) * 0.8),
               180, 360, fill=NAVY)
    if hero:
        hx, hy2, hs = hero
        car3d(d, hx, hy2, hs, "#1D4E9E" if False else N2)
        d.rounded_rectangle((hx - 35 * hs, hy2 - 14 * hs, hx + 35 * hs, hy2 - 4 * hs), 4, fill=N3)
    headline(im)
    return im


def plan(cam, target, straight_down=False):
    im = Image.open(SAT).convert("RGB").resize((486, 405), Image.LANCZOS)
    k = 486 / 1500
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    cx, cy = cam[0] * k, cam[1] * k
    if straight_down:
        d.ellipse((cx - 95, cy - 70, cx + 95, cy + 70), fill=(255, 95, 21, 90), outline=(255, 95, 21, 255), width=3)
    else:
        tx, ty = target[0] * k, target[1] * k
        a = math.atan2(ty - cy, tx - cx)
        L = math.hypot(tx - cx, ty - cy)
        p = [(cx, cy)] + [(cx + L * math.cos(a + o), cy + L * math.sin(a + o)) for o in (-0.42, 0.42)]
        d.polygon(p, fill=(255, 95, 21, 90), outline=(255, 95, 21, 255))
    d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=(255, 95, 21, 255), outline=(255, 255, 255, 255), width=3)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 375, 486, 405), fill=NAVY)
    d.text((10, 381), "Where the camera sits (satellite view of the yard)", font=font(15, 600), fill="white")
    return im


CONCEPTS = [
    ("A", "Top-down bird's-eye", False,
     frame_topdown(), plan((720, 640), None, True),
     "Drone about 30 m up, pointing straight down, midday sun.",
     "Rows of car roofs on the red brick, the blue fence and the office roof as clean shapes. Very graphic and modern.",
     "The sign is edge-on from above, so the Monsoor name is not visible in the photo. No sky."),
    ("B", "High drone, three-quarter", True,
     frame_persp(0.2, (430, 60, 600, 150), 6), plan((330, 840), (930, 470)),
     "Drone about 12 m up over the Albany Highway entrance, tilted down about 35 degrees.",
     "The whole yard in one look: both rows of cars, the orange sign facing us, the blue fence, the office at the back, a strip of blue sky.",
     "Neighbouring yards come into view and need to be kept soft or cropped."),
    ("C", "Low crane, 4 m up", False,
     frame_persp(0.4, (400, 60, 630, 190), 5), plan((420, 790), (880, 520)),
     "Camera about 4 m up at the driveway, tilted down slightly.",
     "The sign large and readable, the front row of cars under it, half the frame open sky for the headline.",
     "Shows less of the yard's depth than B."),
    ("D", "Ground level, hero car", False,
     frame_persp(0.52, (420, 70, 640, 200), 4, hero=(400, 360, 2.2)), plan((450, 775), (800, 590)),
     "Camera at about 1.2 m at the driveway, wide lens.",
     "One car close in front, the sign behind it, the row running back. The view a customer has walking in.",
     "Not a bird's-eye view. The yard looks smaller than it is."),
]

CW, CH, PAD = 1200, 690, 30
W, H = 2 * CW + 3 * PAD, 150 + 2 * (CH + PAD) + 60
b = Image.new("RGB", (W, H), WARM)
d = ImageDraw.Draw(b)
d.text((PAD, 34), "Monsoor Motors hero photo: four ways to shoot the yard", font=font(46, 800), fill=NAVY)
d.text((PAD, 96), "Layout sketches only, to choose the camera angle. The final image will be a bright, natural-colour photograph of the real yard.",
       font=font(24, 500), fill=N2)
for i, (key, name, rec, fr, pl, cam, see, watch) in enumerate(CONCEPTS):
    x = PAD + (i % 2) * (CW + PAD)
    y = 150 + (i // 2) * (CH + PAD)
    d.rounded_rectangle((x, y, x + CW, y + CH), 18, fill="white", outline=N5, width=2)
    d.ellipse((x + 22, y + 18, x + 70, y + 66), fill=NAVY)
    d.text((x + 46, y + 42), key, font=font(28, 800), fill="white", anchor="mm")
    d.text((x + 86, y + 24), name, font=font(32, 800), fill=NAVY)
    if rec:
        tw = d.textlength("RECOMMENDED", font=font(18, 800))
        d.rounded_rectangle((x + CW - tw - 60, y + 22, x + CW - 22, y + 60), 19, fill=ORANGE)
        d.text((x + CW - tw - 41, y + 31), "RECOMMENDED", font=font(18, 800), fill="white")
    b.paste(pl, (x + 22, y + 84))
    b.paste(fr, (x + 22 + 486 + 22, y + 84))
    d.rectangle((x + 530, y + 84, x + 530 + FW, y + 84 + FH), outline=N4, width=2)
    ty = y + 84 + 405 + 18
    for label, text in (("Camera", cam), ("You see", see), ("Watch out", watch)):
        d.text((x + 22, ty), label, font=font(21, 800), fill=ORANGE)
        for ln in wrap(d, text, font(21, 500), CW - 190):
            d.text((x + 160, ty), ln, font=font(21, 500), fill=NAVY)
            ty += 29
        ty += 8
d.text((PAD, H - 50), "Orange cone = what the camera sees. White and orange bars = where the website headline and button sit.",
       font=font(22, 600), fill=N2)
b.save(OUT, quality=90)
print("saved", b.size)
