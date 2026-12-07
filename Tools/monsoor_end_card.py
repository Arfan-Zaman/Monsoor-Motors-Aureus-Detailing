"""Monsoor Motors 9:16 end card (navy, brand colours only), rendered as a short video.

Layout (owner-approved 7 Dec 2026): headline, big stacked logo (white car, orange sun,
tagline), orange phone icon + 0434 137 393, website, address, licence. Elements ease in
gently (fade + small rise/scale), no flashes. Content stays inside the reel safe area.

Usage:
  /opt/miniconda3/bin/python -I Tools/monsoor_end_card.py OUT.mp4 [--seconds 2.0] [--fps 30]
      [--headline "We buy all makes and models."] [--still OUT.png]
"""
import argparse, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "Brand Kit", "00 Fonts", "Montserrat-Variable.ttf")
LOGO = os.path.join(ROOT, "Brand Kit", "01 Logo", "Monsoor-Logo-White.png")
PHONE = os.path.join(ROOT, "Brand Kit", "01 Logo", "Monsoor-Phone-Icon.png")  # cut from the final billboard artwork
NAVY, ORANGE, WARM = (15, 39, 71), (255, 95, 21), (247, 245, 242)
W, H = 1080, 1920


def font(size, weight=b"Bold"):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def ease(t, a, b):
    x = min(max((t - a) / (b - a), 0), 1)
    return 1 - (1 - x) ** 3


def text_layer(text, size, weight, fill, alpha=255):
    f = font(size, weight)
    l, t, r, b = f.getbbox(text)
    im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), text, font=f, fill=fill + (alpha,))
    return im


def phone_icon(d):
    return Image.open(PHONE).convert("RGBA").resize((d, d), Image.LANCZOS)


def paste(base, layer, cx, y, alpha=1.0, scale=1.0):
    if scale != 1.0:
        layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.LANCZOS)
    if alpha < 1.0:
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer = layer.copy(); layer.putalpha(a)
    base.alpha_composite(layer, (int(cx - layer.width / 2), int(y)))


def build_layers(headline):
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.resize((760, int(760 * logo.height / logo.width)), Image.LANCZOS)
    head = text_layer(headline, 58, b"Bold", WARM)
    bar = Image.new("RGBA", (120, 8), ORANGE + (255,))
    num = text_layer("0434 137 393", 92, b"Bold", WARM)
    icon = phone_icon(92)
    phone = Image.new("RGBA", (icon.width + 26 + num.width, max(icon.height, num.height)), (0, 0, 0, 0))
    phone.alpha_composite(icon, (0, (phone.height - icon.height) // 2))
    phone.alpha_composite(num, (icon.width + 26, (phone.height - num.height) // 2))
    web = text_layer("monsoormotors.com.au", 44, b"SemiBold", WARM)
    addr = text_layer("530 Albany Hwy, Victoria Park WA", 38, b"Medium", WARM, 205)
    lic = text_layer("MV Dealership Licence MD32748", 28, b"Medium", WARM, 150)
    return logo, head, bar, phone, web, addr, lic


def frame(t, L):
    logo, head, bar, phone, web, addr, lic = L
    im = Image.new("RGBA", (W, H), NAVY + (255,))
    # soft radial lift in the centre (navy tint only)
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - W / 2) / 700) ** 2 + ((yy - 820) / 900) ** 2))
    base = np.array(im).astype(np.float32)
    base[..., :3] += glow[..., None] * np.array([10, 16, 24])
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    e = ease(t, 0.10, 0.55); paste(im, head, W / 2, 300 + 18 * (1 - e), e)
    e = ease(t, 0.15, 0.60); paste(im, bar, W / 2, 392 + 18 * (1 - e), e)
    e = ease(t, 0.00, 0.60); s = 0.96 + 0.04 * e
    paste(im, logo, W / 2, 450 + logo.height * (1 - s) / 2, e, s)
    e = ease(t, 0.35, 0.80); paste(im, phone, W / 2, 1085 + 18 * (1 - e), e)
    e = ease(t, 0.50, 0.95); paste(im, web, W / 2, 1232 + 14 * (1 - e), e)
    paste(im, addr, W / 2, 1300 + 14 * (1 - e), e)
    e = ease(t, 0.60, 1.05); paste(im, lic, W / 2, 1430, e)
    return im.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=2.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--headline", default="We buy all makes and models.")
    ap.add_argument("--still")
    a = ap.parse_args()
    L = build_layers(a.headline)
    if a.still:
        frame(10, L).save(a.still)
    n = round(a.seconds * a.fps)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-crf", "14",
                          "-preset", "slow", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / a.fps, L).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", a.out, n, "frames")


if __name__ == "__main__":
    main()
