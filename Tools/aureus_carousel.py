"""Aureus Detailing feed posts and carousels (1080x1350) from a spec file.

Photo fills the slide; text sits on a frosted navy glass panel at the bottom;
chrome logo watermark top left. All text is drawn here (never by AI) so prices are exact.

Run: /opt/miniconda3/bin/python -I Tools/aureus_carousel.py "<post folder>/spec.json"
Spec: {"slides": [{"out", "photo", "y" (crop offset 0-1), "zoom", "x" (0-1), "panel" (height px),
       "kicker", "title", "price", "meta", "pill", "bullets", "sub", "button", "lines", "footer", "swipe", "tag", "labels"}]}
"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Aureus Detailing/04 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Aureus Detailing/02 Logo/PNG/aureus-horizontal-3d-chrome.png"
NAVY, AQUA, PINK, WHITE, MUTED = (7, 26, 51), (0, 168, 168), (255, 77, 141), (245, 248, 252), (176, 190, 208)
W, H, M = 1080, 1350, 64  # M = side margin


def font(size, weight=700):
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_axes([weight])
    return f


def cover(photo, y=0.0, zoom=1.0, x=0.5, size=(W, H)):
    w, h = size
    im = Image.open(photo).convert("RGB")
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    left = round((im.width - w) * x)
    top = round((im.height - h) * y)
    return im.crop((left, top, left + w, top + h))


def pill(im, text, cx, y, size=26):
    """Small glass label centred on cx."""
    d = ImageDraw.Draw(im, "RGBA")
    f = font(size, 600)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([cx - tw / 2 - 24, y, cx + tw / 2 + 24, y + size + 26], radius=(size + 26) / 2,
                        fill=NAVY + (200,), outline=(255, 255, 255, 80), width=2)
    d.text((cx - tw / 2, y + 11), text, font=f, fill=WHITE)


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for word in text.split():
        if d.textlength((cur + " " + word).strip(), font=f) <= maxw:
            cur = (cur + " " + word).strip()
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def glass(im, top):
    """Frosted navy panel from `top` to the bottom, with a soft fade above it."""
    blur = im.filter(ImageFilter.GaussianBlur(26))
    tint = Image.blend(blur, Image.new("RGB", im.size, NAVY), 0.80)
    mask = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(mask)
    fade = 70
    for i in range(fade):
        d.line([(0, top - fade + i), (W, top - fade + i)], fill=round(255 * (i / fade) ** 1.6))
    d.rectangle([0, top, W, H], fill=255)
    im.paste(tint, (0, 0), mask)
    ImageDraw.Draw(im).rectangle([M, top, M + 96, top + 5], fill=AQUA)


def watermark(im):
    # soft navy fade across the top so the chrome logo reads on any photo
    shade = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(shade)
    for i in range(230):
        d.line([(0, i), (W, i)], fill=round(150 * (1 - i / 230) ** 1.5))
    im.paste(Image.new("RGB", im.size, NAVY), (0, 0), shade)
    logo = Image.open(LOGO).convert("RGBA")
    logo.thumbnail((300, 300), Image.LANCZOS)
    logo.putalpha(logo.getchannel("A").point(lambda a: round(a * 0.9)))
    im.paste(logo, (M - 18, 44), logo)
    ImageDraw.Draw(im).text((M + 4, 44 + logo.height - 2), "by Monsoor Motors Pty Ltd", font=font(19, 500), fill=WHITE)


def tick(d, x, y, size=30):
    d.ellipse([x, y, x + size, y + size], fill=AQUA)
    d.line([(x + 8, y + 16), (x + 13, y + 21), (x + 22, y + 10)], fill=NAVY, width=4, joint="curve")


def fit(d, text, size, weight, maxw):
    f = font(size, weight)
    while d.textlength(text, font=f) > maxw and size > 20:
        size -= 2
        f = font(size, weight)
    return f


def render(s, base):
    top = H - s.get("panel", 520)
    if s.get("photos"):  # two photos side by side above the panel
        im = Image.new("RGB", (W, H), NAVY)
        ph = top + 40
        for k, p in enumerate(s["photos"]):
            part = cover(base / p["photo"], p.get("y", 0.5), p.get("zoom", 1.0), p.get("x", 0.5), (W // 2, ph))
            im.paste(part, (k * W // 2, 0))
        ImageDraw.Draw(im).rectangle([W // 2 - 2, 0, W // 2 + 1, ph], fill=AQUA)
    else:
        im = cover(base / s["photo"], s.get("y", 0.0), s.get("zoom", 1.0), s.get("x", 0.5))
    top = H - s.get("panel", 520)
    glass(im, top)
    watermark(im)
    for k, p in enumerate(s.get("photos", [])):
        if p.get("label"):
            pill(im, p["label"], W // 4 + k * W // 2, top - 150)
    if s.get("tag"):  # small glass tag top right, e.g. "Illustration"
        ft = font(22, 600)
        tw = ImageDraw.Draw(im).textlength(s["tag"], font=ft)
        pill(im, s["tag"], W - M - tw / 2 - 24, 62, 22)
    for lab in s.get("labels", []):  # glass labels on a single photo: {"text", "x" (0-1), "y" (px)}
        pill(im, lab["text"], round(W * lab["x"]), lab["y"], 30)
    d = ImageDraw.Draw(im)
    y = top + 36
    if s.get("kicker"):
        d.text((M, y), s["kicker"].upper(), font=font(24, 700), fill=AQUA)
        y += 46
    if s.get("title"):
        for line in s["title"].split("\n"):
            f = fit(d, line, s.get("title_size", 74), 800, W - 2 * M)
            d.text((M, y), line, font=f, fill=WHITE)
            y += round(f.size * 1.12)
        y += 6
    if s.get("price"):
        fp = font(92, 800)
        # price sits on the title row, right aligned
        ty = top + 36 + (46 if s.get("kicker") else 0)
        pw = d.textlength(s["price"], font=fp)
        d.text((W - M - pw, ty - 12), s["price"], font=fp, fill=WHITE)
    if s.get("meta") or s.get("pill"):
        inline = s.get("meta_inline") and s.get("title")
        if inline:  # time and pill sit on the title row, keeping the panel short
            x = M + d.textlength(s["title"], font=font(s.get("title_size", 74), 800)) + 26
            my = y - 12 - round(s.get("title_size", 74) * 0.62)
        else:
            x, my = M, y
        if s.get("meta"):
            fm = font(28, 600)
            d.text((x, my + 6), s["meta"], font=fm, fill=MUTED)
            x += d.textlength(s["meta"], font=fm) + 22
        if s.get("pill"):
            fpill = font(22, 700)
            pw = d.textlength(s["pill"].upper(), font=fpill)
            d.rounded_rectangle([x, my, x + pw + 36, my + 44], radius=22, fill=PINK)
            d.text((x + 18, my + 9), s["pill"].upper(), font=fpill, fill=NAVY)
        y += 14 if inline else 68
    if s.get("sub"):
        f = fit(d, s["sub"], 34, 600, W - 2 * M)
        y += 12
        d.text((M, y), s["sub"], font=f, fill=WHITE)
        y += 62
    bullets = list(s.get("bullets", []))
    if bullets and s.get("lead"):
        d.text((M, y), bullets.pop(0), font=font(30, 700), fill=AQUA)
        y += 52
    cols = s.get("cols", 1)
    colw = (W - 2 * M) // cols
    size = 28 if cols > 1 else 33
    for i, b in enumerate(bullets):
        x = M + (i % cols) * colw
        f = fit(d, b, size, 500, colw - 62)
        tick(d, x, y + 3)
        d.text((x + 46, y), b, font=f, fill=WHITE)
        if i % cols == cols - 1 or i == len(bullets) - 1:
            y += 54
    if s.get("lines"):
        y += 14
    for line in s.get("lines", []):
        f = fit(d, line, 36, 600, W - 2 * M)
        d.text((M, y), line, font=f, fill=WHITE)
        y += 58
    if s.get("button"):
        fb = font(32, 700)
        bw = d.textlength(s["button"], font=fb)
        y += 10
        d.rounded_rectangle([M, y, M + bw + 72, y + 76], radius=38, fill=AQUA)
        d.text((M + 36, y + 17), s["button"], font=fb, fill=NAVY)
        y += 96
    if s.get("cards"):
        n = len(s["cards"])
        gap = 24
        cw = (W - 2 * M - gap * (n - 1)) // n
        chh = s.get("card_h", 250)
        y += 8
        dd = ImageDraw.Draw(im, "RGBA")
        for k, c in enumerate(s["cards"]):
            x = M + k * (cw + gap)
            dd.rounded_rectangle([x, y, x + cw, y + chh], radius=22, fill=(255, 255, 255, 22), outline=AQUA + (150,), width=2)
            dd.text((x + 26, y + 22), c["name"], font=font(34, 700), fill=WHITE)
            fp = font(46, 800)
            dd.text((x + cw - 26 - dd.textlength(c["price"], font=fp), y + 14), c["price"], font=fp, fill=AQUA)
            fd = font(25, 500)
            for j, line in enumerate(wrap(dd, c["text"], fd, cw - 52)):
                dd.text((x + 26, y + 88 + j * 35), line, font=fd, fill=WHITE)
        y += chh + 20
    if s.get("footer"):
        f = fit(d, s["footer"], 22, 500, W - 2 * M)
        d.text((M, H - 58 - s.get("lift", 0)), s["footer"], font=f, fill=MUTED)  # lift raises the text block off the bottom edge
    if s.get("swipe"):
        fs = font(26, 700)
        t = s["swipe"]
        tw = d.textlength(t, font=fs)
        x0 = W - M - tw - 46
        d.text((x0, H - 62), t, font=fs, fill=AQUA)
        ax, ay = W - M - 34, H - 46
        d.line([(ax, ay), (ax + 30, ay)], fill=AQUA, width=4)
        d.line([(ax + 18, ay - 11), (ax + 30, ay), (ax + 18, ay + 11)], fill=AQUA, width=4, joint="curve")
    if y > H - (70 if s.get("footer") or s.get("swipe") else 30):
        print("  WARNING: text overflows on", s["out"], "y =", y)
    return im


def main():
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    out = spec_path.parent
    for s in spec["slides"]:
        im = render(s, ROOT)
        im.save(out / s["out"], optimize=True)
        print("saved", out / s["out"])


if __name__ == "__main__":
    main()
