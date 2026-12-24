"""Monsoor Motors Christmas closure post (4:5, 2160x2700).

Real logo from Monsoor Motors/Brand Kit/01 Logo, Montserrat type, festive scene from
Higgsfield job 7b7d2c4a (scene-v1.png, no text). Run:
  /opt/miniconda3/bin/python -I christmas-2026/build_post.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
LOGO = Path("/Users/mdarfanuzzaman/Documents/Monsoor Motors PTY LTD/Monsoor Motors/Brand Kit/01 Logo/Monsoor-Logo-White.png")
FONT = "/Users/mdarfanuzzaman/Library/Fonts/Montserrat-Variable.ttf"
W, H = 2160, 2700
NAVY = (15, 39, 71)
ORANGE = (255, 95, 21)
WARM = (247, 245, 242)


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_axes([weight])
    return f


def centre_text(d, y, text, f, fill, x=W // 2, spacing=0):
    if spacing:
        widths = [d.textlength(c, font=f) for c in text]
        total = sum(widths) + spacing * (len(text) - 1)
        cx = x - total / 2
        for c, w in zip(text, widths):
            d.text((cx, y), c, font=f, fill=fill)
            cx += w + spacing
        return
    w = d.textlength(text, font=f)
    d.text((x - w / 2, y), text, font=f, fill=fill)


scene = Image.open(HERE / "scene-v1.png").convert("RGB")
SW, SH = scene.size

# Background: the scene's own sky colour, darkening towards the bottom (navy night).
sky = scene.getpixel((SW // 2, int(SH * 0.30)))
bg = Image.new("RGB", (W, H))
bd = ImageDraw.Draw(bg)
bottom = (10, 27, 51)
for y in range(H):
    t = max(0.0, (y - H * 0.45) / (H * 0.55))
    bd.line([(0, y), (W, y)], fill=tuple(int(sky[i] * (1 - t) + bottom[i] * t) for i in range(3)))

# Fairy-light strip from the top of the scene, full width.
band = scene.crop((0, 0, SW, int(SH * 0.14)))
band = band.resize((W, int(band.height * W / SW)))
bm = Image.new("L", band.size, 255)
bmd = ImageDraw.Draw(bm)
for y in range(band.height):
    if y > band.height * 0.7:
        bmd.line([(0, y), (W, y)], fill=int(255 * (1 - (y - band.height * 0.7) / (band.height * 0.3))))
bg.paste(band, (0, -40), bm)

# Main scene (below the lights), scaled down with feathered edges.
main = scene.crop((0, int(SH * 0.37), SW, int(SH * 0.93)))
MW = 1640
main = main.resize((MW, int(main.height * MW / SW)), Image.LANCZOS)
mx, my = (W - MW) // 2, 1262
mask = Image.new("L", main.size, 0)
md = ImageDraw.Draw(mask)
f = 240
md.rectangle([f, f, main.width - f, main.height - f // 2], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(f / 2))
bg.paste(main, (mx, my), mask)

img = bg.convert("RGBA")
d = ImageDraw.Draw(img)

# Licence line (top, over the lights, with a soft dark backing).
lic = "MV DEALERSHIP LICENCE MD32748"
lf = font(40, 600)
lw = d.textlength(lic, font=lf) + 9 * len(lic)
shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
ImageDraw.Draw(shade).rounded_rectangle([W / 2 - lw / 2 - 40, 44, W / 2 + lw / 2 + 40, 116], 36, fill=(10, 27, 51, 190))
img.alpha_composite(shade)
d = ImageDraw.Draw(img)
centre_text(d, 56, lic, lf, WARM, spacing=9)

# Real logo, large and central.
logo = Image.open(LOGO).convert("RGBA")
LW = 700
logo = logo.resize((LW, int(logo.height * LW / logo.width)), Image.LANCZOS)
img.alpha_composite(logo, ((W - LW) // 2, 160))
y = 160 + logo.height + 10

# Headline: fun, warm, slightly tilted.
hl = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
hd = ImageDraw.Draw(hl)
hf = font(176, 800)
w1 = hd.textlength("Merry ", font=hf)
w2 = hd.textlength("Christmas!", font=hf)
x0 = (W - w1 - w2) / 2
hd.text((x0 + 6, 56), "Merry ", font=hf, fill=(5, 15, 30, 150))
hd.text((x0 + w1 + 6, 56), "Christmas!", font=hf, fill=(5, 15, 30, 150))
hl = hl.filter(ImageFilter.GaussianBlur(6))
hd = ImageDraw.Draw(hl)
hd.text((x0, 48), "Merry ", font=hf, fill=WARM)
hd.text((x0 + w1, 48), "Christmas!", font=hf, fill=ORANGE)
hl = hl.rotate(2, resample=Image.BICUBIC, center=(W / 2, 150))
img.alpha_composite(hl, (0, y - 60))
y += 215

# Closure card: frosted navy, hairline border.
cw, ch = 1480, 290
cx0 = (W - cw) // 2
card = Image.new("RGBA", img.size, (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([cx0, y, cx0 + cw, y + ch], 48, fill=(10, 27, 51, 205), outline=(247, 245, 242, 120), width=3)
img.alpha_composite(card)
d = ImageDraw.Draw(img)
centre_text(d, y + 26, "WE'RE CLOSED", font(108, 800), WARM)
centre_text(d, y + 160, "FRI 25 – MON 28 DECEMBER", font(72, 700), ORANGE)
# Reopening pill straddling the card's lower edge.
pt = "OPEN AGAIN TUESDAY 29 DECEMBER"
pf = font(58, 800)
pw = d.textlength(pt, font=pf) + 120
py = y + ch - 40
d.rounded_rectangle([W / 2 - pw / 2, py, W / 2 + pw / 2, py + 96], 48, fill=WARM)
centre_text(d, py + 16, pt, pf, NAVY)

# Bottom: calls line, phone pill, website and address.
by = H - 330
centre_text(d, by, "Happy to answer your calls over the break!", font(62, 600), WARM)
ph = "Call 0434 137 393"
phf = font(104, 800)
phw = d.textlength(ph, font=phf) + 160
d.rounded_rectangle([W / 2 - phw / 2, by + 92, W / 2 + phw / 2, by + 232], 70, fill=ORANGE)
centre_text(d, by + 104, ph, phf, WARM)
centre_text(d, by + 256, "monsoormotors.com.au  •  530 Albany Highway, Victoria Park", font(50, 600), WARM)

out = img.convert("RGB")
out.save(HERE / "monsoor-christmas-post.png")
out.resize((1080, 1350), Image.LANCZOS).save(HERE / "monsoor-christmas-post-1080.jpg", quality=92)
print("saved")
