"""C-HR "1 booked. 2 left." static post, 1080x1350 (owner-approved layout, 8 Dec 2026).

Usage: /opt/miniconda3/bin/python -I make_post.py cutouts OUT.png [row|v|aside]   (cut-outs saved in ./cutouts)
CUTS_DIR holds black_cut.png, wbroof_cut.png, bruno_cut.png (real auction photos, background
removed, plates already blurred). Brand colours only: navy #0F2747, orange #FF5F15, warm white.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FONT = os.path.join(ROOT, "Brand Kit", "00 Fonts", "Montserrat-Variable.ttf")
LOGO = os.path.join(ROOT, "Brand Kit", "01 Logo", "Monsoor-Logo-Horizontal-White.png")
PHONE = os.path.join(ROOT, "Brand Kit", "01 Logo", "Monsoor-Phone-Icon.png")
NAVY, ORANGE, WARM = (15, 39, 71), (255, 95, 21), (247, 245, 242)
DEEP = (8, 22, 42)
W, H = 1080, 1350
FLOOR = 1000  # floor line where the front car's tyres sit


def font(size, weight):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_name(weight); return f


def background():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    t = y / H
    top = np.array(DEEP, np.float32); mid = np.array(NAVY, np.float32)
    img = top[None, None, :] * (1 - t[..., None]) ** 1.2 + mid[None, None, :] * (1 - (1 - t[..., None]) ** 1.2)
    # orange horizon glow behind the cars
    g = np.exp(-(((x - W / 2) / 520) ** 2 + ((y - 760) / 170) ** 2))
    img += g[..., None] * np.array([150, 52, 8], np.float32) * 0.55
    # floor: darker below the horizon with a soft sheen
    fl = np.clip((y - 800) / 260, 0, 1)
    img = img * (1 - 0.35 * fl[..., None])
    sheen = np.exp(-(((x - W / 2) / 600) ** 2 + ((y - 1015) / 60) ** 2))
    img += sheen[..., None] * np.array([40, 30, 30], np.float32) * 0.6
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # perspective floor grid in a navy tint
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gl)
    vx, vy = W / 2, 790
    for k in range(-14, 15):
        d.line((vx, vy, vx + k * 140, H + 200), fill=(70, 100, 150, 38), width=2)
    for j in range(1, 12):
        yy = vy + (H - vy) * (j / 11) ** 2.2
        d.line((0, yy, W, yy), fill=(70, 100, 150, 32), width=2)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).rectangle((0, vy, W, H), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(30))
    im.alpha_composite(Image.composite(gl, Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask))
    return im


def grade_car(c):
    """Auto white balance + tone for a real car photo: neutralise the paint's grey/white,
    set black and white points, gentle S-curve, +saturation, light clarity. Never changes
    the car's actual colour, only the camera cast."""
    a = np.array(c).astype(np.float32); rgb = a[..., :3]; m = a[..., 3] > 200
    px = rgb[m]; L = px.mean(1); chroma = px.max(1) - px.min(1)
    neutral = px[(chroma < 22) & (L > 60) & (L < 246)]
    ref = neutral.mean(0) if len(neutral) > 500 else px.mean(0)
    gains = ref.mean() / np.maximum(ref, 1)
    gains *= np.array([1.012, 1.0, 0.985])            # a hint of daylight warmth
    rgb = rgb * gains
    Lm = rgb[m].mean(1)
    lo, hi = np.percentile(Lm, 0.8), np.percentile(Lm, 99.6)
    rgb = (rgb - lo) / max(hi - lo, 1) * 250 + 3        # black point ~3, white ~253
    x = np.clip(rgb / 255, 0, 1)
    x = x + 0.10 * np.sin((x - 0.5) * np.pi) * (1 - np.abs(x - 0.5) * 0.6) * (x * (1 - x) * 4)  # gentle S
    rgb = np.clip(x * 255, 0, 255)
    Y = rgb.mean(2, keepdims=True); rgb = np.clip(Y + (rgb - Y) * 1.10, 0, 255)
    out = Image.fromarray(np.concatenate([rgb, a[..., 3:4]], 2).astype(np.uint8), "RGBA")
    sharp = out.convert("RGB").filter(ImageFilter.UnsharpMask(radius=2.2, percent=45, threshold=2)).convert("RGBA")
    sharp.putalpha(out.getchannel("A"))
    return sharp


def car(path, width, erode=0):
    c = Image.open(path).convert("RGBA"); c = c.crop(c.getbbox())
    c = grade_car(c)
    if erode:  # pull the matte in to drop the pale garage-wall halo, then soften the edge
        a = c.getchannel("A").filter(ImageFilter.MinFilter(erode * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
        c.putalpha(a)
    # fill see-through glass with a dark interior tone inside the car's outline
    import cv2
    a = np.array(c.getchannel("A"))
    solid = (a > 40).astype(np.uint8)
    pad = 40
    solid = cv2.copyMakeBorder(solid, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
    solid = cv2.morphologyEx(solid, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
    ff = solid.copy(); h, w = ff.shape; m = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(ff, m, (0, 0), 1)
    hull = (solid | (1 - ff))[pad:-pad, pad:-pad]  # outline with interior holes filled
    hull = cv2.erode(hull, np.ones((5, 5), np.uint8))
    back = Image.new("RGBA", c.size, (22, 26, 32, 0))
    back.putalpha(Image.fromarray((hull * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)))
    back.alpha_composite(c)
    c = back
    return c.resize((width, int(width * c.height / c.width)), Image.LANCZOS)


def place(base, c, cx, bottom, dim=0.0):
    x, y = int(cx - c.width / 2), int(bottom - c.height)
    # contact shadow
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((x + c.width * 0.06, bottom - 26, x + c.width * 0.94, bottom + 22), fill=(0, 0, 0, 170))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    # reflection on the floor
    ref = c.transpose(Image.FLIP_TOP_BOTTOM)
    fade = np.linspace(0.28, 0, ref.height) ** 1.4
    a = np.array(ref.getchannel("A")).astype(np.float32) * fade[:, None]
    ref.putalpha(Image.fromarray(a.astype(np.uint8)))
    base.alpha_composite(ref.filter(ImageFilter.GaussianBlur(3)), (x, bottom - 6))
    if dim:
        rgb = ImageEnhance.Color(c.convert("RGB")).enhance(1 - dim * 0.7)
        rgb = ImageEnhance.Brightness(rgb).enhance(1 - dim)
        c2 = rgb.convert("RGBA"); c2.putalpha(c.getchannel("A")); c = c2
    base.alpha_composite(c, (x, y))
    return x, y


def text_c(d, y, s, f, fill, x=None):
    tw = d.textlength(s, font=f); d.text(((W - tw) / 2 if x is None else x, y), s, font=f, fill=fill); return tw


def spaced(d, cx, y, s, f, fill, track):
    widths = [d.textlength(ch, font=f) for ch in s]; total = sum(widths) + track * (len(s) - 1)
    x = cx - total / 2
    for ch, w in zip(s, widths):
        d.text((x, y), ch, font=f, fill=fill); x += w + track


def glass_tag(base, cx, y, line1, line2):
    f1, f2 = font(26, b"Bold"), font(24, b"Medium")
    d0 = ImageDraw.Draw(base)
    w = int(max(d0.textlength(line1, font=f1), d0.textlength(line2, font=f2)) + 56); h = 86
    x = int(cx - w / 2)
    blur = base.crop((x, y, x + w, y + h)).filter(ImageFilter.GaussianBlur(14))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=255)
    base.paste(blur, (x, y), m)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=NAVY + (175,), outline=(247, 245, 242, 70), width=2)
    base.alpha_composite(ov, (x, y))
    d = ImageDraw.Draw(base)
    dot = 12; d.ellipse((x + 22, y + 21, x + 22 + dot, y + 21 + dot), fill=ORANGE)
    d.text((x + 42, y + 13), line1, font=f1, fill=WARM)
    d.text((x + 22, y + 48), line2, font=f2, fill=(247, 245, 242, 210))


def stamp(base, cx, cy, text="PRE-BOOKED"):
    f = font(46, b"ExtraBold")
    d0 = ImageDraw.Draw(base); tw = d0.textlength(text, font=f)
    w, h = int(tw + 60), 84
    s = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
    sd.rounded_rectangle((10, 10, w + 9, h + 9), 12, fill=ORANGE + (235,))
    sd.text((10 + 30, 10 + 14), text, font=f, fill=WARM)
    s = s.rotate(8, resample=Image.BICUBIC, expand=True)
    shadow = Image.new("RGBA", s.size, (0, 0, 0, 0)); shadow.putalpha(s.getchannel("A").point(lambda v: int(v * 0.5)))
    base.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)), (int(cx - s.width / 2) + 4, int(cy - s.height / 2) + 8))
    base.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def main(cuts, out, layout="row"):
    im = background()
    d = ImageDraw.Draw(im)
    logo = Image.open(LOGO).convert("RGBA"); lw = 270
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, ((W - lw) // 2, 54))
    spaced(d, W / 2, 158, "C-HR HYBRIDS · STRAIGHT FROM JAPANESE AUCTION", font(24, b"Bold"), ORANGE, 3)
    fh = font(132, b"ExtraBold")
    text_c(d, 196, "1 BOOKED.", fh, WARM)
    text_c(d, 334, "2 LEFT.", fh, ORANGE)

    # Photos are never mirrored. The Mode-Bruno and the black car face right, the
    # white/black-roof faces left, so left-hand slots get a right-facing car.
    # Depth: a car further back sits higher AND is scaled down by the same perspective.
    HZ = 640  # perspective reference line used for scaling
    def persp(base_w, bottom):
        return int(base_w * (bottom - HZ) / (FLOOR - HZ))
    SC = 1.16  # overall car scale: fills the space under the headline
    P = lambda n, w, e=0: car(os.path.join(cuts, n), int(w * SC), erode=e)
    tagB = ("Mode-Bruno", "Japan-only · 106,000 km")
    tagW = ("2018 C-HR Hybrid", "White · black roof · body kit")
    if layout == "row":            # showroom line-up, booked car in the middle, one floor
        bb = FLOOR - 28
        black = P("black_cut.png", persp(430, bb), 3)
        bx, by = place(im, black, 540, bb, dim=0.08)
        bruno = P("bruno_cut.png", 430); place(im, bruno, 236, FLOOR)
        wb = P("wbroof_cut.png", 430, 4); place(im, wb, 844, FLOOR)
        stamp(im, 540, by - 18)
        glass_tag(im, 236, FLOOR + 18, *tagB); glass_tag(im, 844, FLOOR + 18, *tagW)
    elif layout == "v":            # two available up front facing in, booked behind in true depth
        bb = 905
        black = P("black_cut.png", persp(560, bb), 3)
        bx, by = place(im, black, 540, bb, dim=0.08)
        bruno = P("bruno_cut.png", 470); place(im, bruno, 262, FLOOR)
        wb = P("wbroof_cut.png", 470, 4); place(im, wb, 818, FLOOR)
        stamp(im, 540, by - 10)
        glass_tag(im, 262, FLOOR + 18, *tagB); glass_tag(im, 818, FLOOR + 18, *tagW)
    else:                          # "aside": two available as the heroes, booked one back left
        bb = 890
        black = P("black_cut.png", persp(560, bb), 3)
        bx, by = place(im, black, 250, bb, dim=0.08)
        bruno = P("bruno_cut.png", 470); place(im, bruno, 440, FLOOR - 8)
        wb = P("wbroof_cut.png", 460, 4); place(im, wb, 815, FLOOR + 6)
        stamp(im, 230, by - 12)
        glass_tag(im, 420, FLOOR + 14, *tagB); glass_tag(im, 840, FLOOR + 22, *tagW)

    d = ImageDraw.Draw(im)
    d.line((90, 1150, W - 90, 1150), fill=(247, 245, 242, 40), width=2)
    text_c(d, 1170, "Refundable deposit  ·  See the auction sheet before you pay", font(29, b"SemiBold"), WARM)
    num = "0434 137 393"; fn = font(56, b"Bold")
    icon = Image.open(PHONE).convert("RGBA").resize((60, 60), Image.LANCZOS)
    tw = d.textlength(num, font=fn); x0 = (W - (60 + 18 + tw)) / 2; yy = 1222
    im.alpha_composite(icon, (int(x0), yy)); d = ImageDraw.Draw(im)
    l, t, r, b = fn.getbbox(num); d.text((x0 + 78, yy + 30 - (t + b) / 2), num, font=fn, fill=WARM)
    text_c(d, 1300, "530 Albany Hwy, Victoria Park  ·  MV Dealership Licence MD32748", font(20, b"Medium"), (247, 245, 242))
    im.convert("RGB").save(out, quality=95)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "row")
