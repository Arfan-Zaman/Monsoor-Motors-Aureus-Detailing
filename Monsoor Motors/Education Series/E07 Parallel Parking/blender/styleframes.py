"""E07 style-frame mock (three steps side by side). Run from blender/: python styleframes.py"""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/Users/mdarfanuzzaman/Library/Fonts/Montserrat-Variable.ttf"
NAVY, ORANGE, WHITE = (15, 39, 71), (255, 95, 21), (247, 245, 242)
LOGO = "../../E06 Who Goes First/video/assets/logo-white.png"


def font(size, weight="ExtraBold"):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def shadow_box(img, box, r, fill):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 10, box[2], box[3] + 10), r, fill=(3, 11, 23, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(box, r, fill=fill)
    img.alpha_composite(ov)


def frosted(img, box, r, tint):
    region = img.crop(box).filter(ImageFilter.GaussianBlur(18))
    img.paste(region, box[:2])
    shadow_box(img, box, r, tint)


def wheel(img, cx, cy, ang, label):
    """Steering wheel badge rotated by ang degrees (negative = left lock)."""
    S = 220
    w = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(w)
    c = S / 2
    d.ellipse((10, 10, S - 10, S - 10), fill=NAVY + (235,))
    d.ellipse((34, 34, S - 34, S - 34), outline=WHITE, width=16)
    for a in (90, 210, 330):
        rad = math.radians(a)
        d.line((c, c, c + 62 * math.cos(rad), c + 62 * math.sin(rad)), fill=WHITE, width=14)
    d.ellipse((c - 20, c - 20, c + 20, c + 20), fill=ORANGE)
    d.rectangle((c - 7, 30, c + 7, 52), fill=ORANGE)  # top marker shows the turn
    w = w.rotate(-ang, resample=Image.BICUBIC)
    img.alpha_composite(w, (int(cx - c), int(cy - c)))
    d = ImageDraw.Draw(img)
    f = font(30, "ExtraBold")
    tw = d.textlength(label, font=f)
    shadow_box(img, (cx - tw / 2 - 22, cy + 120, cx + tw / 2 + 22, cy + 170), 25, WHITE + (255,))
    d = ImageDraw.Draw(img)
    d.text((cx, cy + 145), label, font=f, fill=NAVY, anchor="mm")


def header(img, step, title, sub):
    lg = Image.open(LOGO).convert("RGBA")
    lg.thumbnail((250, 80))
    lg.putalpha(lg.split()[3].point(lambda v: int(v * 0.55)))
    img.alpha_composite(lg, (48, 176))
    frosted(img, (90, 270, 990, 520), 44, (247, 245, 242, 220))
    d = ImageDraw.Draw(img)
    chip = (130, 300, 130 + 296, 352)
    d.rounded_rectangle(chip, 26, fill=ORANGE)
    d.text(((chip[0] + chip[2]) / 2, 327), "PARALLEL PARKING", font=font(26, "ExtraBold"), fill=NAVY, anchor="mm")
    d.text((446, 327), step, font=font(30, "Black"), fill=ORANGE, anchor="lm")
    d.text((130, 372), title, font=font(70, "Black"), fill=NAVY)
    d.text((132, 462), sub, font=font(30, "SemiBold"), fill=(15, 39, 71, 210))


def dashed(d, p0, p1, color, w=6, dash=18, gap=12):
    L = math.dist(p0, p1)
    n = int(L // (dash + gap)) + 1
    for i in range(n):
        a = i * (dash + gap) / L
        b = min(1, (i * (dash + gap) + dash) / L)
        d.line((p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a, p0[0] + (p1[0] - p0[0]) * b, p0[1] + (p1[1] - p0[1]) * b), fill=color, width=w)


def frame1():
    img = Image.open("../stills/raw_150.png").convert("RGBA")
    header(img, "STEP 1", "LINE UP", "Stop beside the front car, about 1 m out.")
    d = ImageDraw.Draw(img)
    dashed(d, (400, 1027), (760, 1027), WHITE + (255,))
    shadow_box(img, (770, 1001, 1010, 1053), 26, WHITE + (255,))
    d = ImageDraw.Draw(img)
    d.text((890, 1027), "bumpers level", font=font(28, "ExtraBold"), fill=NAVY, anchor="mm")
    # 1 m gap bracket between cars
    d.line((541, 860, 598, 860), fill=ORANGE, width=8)
    for x in (541, 598):
        d.line((x, 840, x, 880), fill=ORANGE, width=8)
    shadow_box(img, (529, 770, 610, 818), 22, ORANGE + (255,))
    d = ImageDraw.Draw(img)
    d.text((569, 794), "1 m", font=font(28, "Black"), fill=NAVY, anchor="mm")
    wheel(img, 860, 1240, 0, "Indicate left")
    return img


def frame2():
    img = Image.open("../stills/raw_300.png").convert("RGBA")
    header(img, "STEP 2", "FULL LEFT LOCK", "Back until your car sits at 45°.")
    d = ImageDraw.Draw(img)
    cx, cy = 652, 1124
    d.arc((cx - 150, cy - 150, cx + 150, cy + 150), 270, 315, fill=ORANGE, width=10)
    dashed(d, (cx, cy), (cx, cy - 190), WHITE + (255,))
    shadow_box(img, (cx + 70, cy - 230, cx + 170, cy - 178), 26, ORANGE + (255,))
    d = ImageDraw.Draw(img)
    d.text((cx + 120, cy - 204), "45°", font=font(32, "Black"), fill=NAVY, anchor="mm")
    wheel(img, 860, 1300, -90, "Full left")
    return img


def frame3():
    img = Image.open("../stills/raw_528.png").convert("RGBA")
    header(img, "STEP 3", "FULL RIGHT LOCK", "Front clears their bumper? Swing in.")
    shadow_box(img, (600, 1238, 860, 1318), 40, NAVY + (240,))
    d = ImageDraw.Draw(img)
    d.text((730, 1278), "PARKED!", font=font(40, "Black"), fill=WHITE, anchor="mm")
    wheel(img, 930, 1080, 90, "Full right")
    return img


if __name__ == "__main__":
    frames = [frame1(), frame2(), frame3()]
    for i, f in enumerate(frames, 1):
        f.convert("RGB").save(f"../stills/E07-styleframe-{i}.jpg", quality=93)
    W = 1080 * 3 + 40
    c = Image.new("RGB", (W, 1920), "white")
    for i, f in enumerate(frames):
        c.paste(f.convert("RGB"), (i * 1100, 0))
    c.save("../stills/E07-styleframes.jpg", quality=90)
    print("ok")
