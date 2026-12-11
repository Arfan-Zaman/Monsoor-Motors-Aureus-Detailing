"""Reel cover options (1080x1920) for the new sign reel. Key content sits inside the 4:5 grid crop (y 285-1635).
Usage: python -I make_cover.py <a_up_frame.png> <b_up_frame.png> <outdir>"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
A, B, OUT = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]); OUT.mkdir(parents=True, exist_ok=True)
ROOT = pathlib.Path(__file__).resolve().parents[2]
FONT = str(ROOT/"Brand Kit/00 Fonts/Montserrat-Variable.ttf")
NAVY, ORANGE, WHITE = (15,39,71), (255,95,21), (247,245,242)
def font(sz, wt):
    f = ImageFont.truetype(FONT, sz); f.set_variation_by_axes([wt]); return f
def grade_a(im):  # same correction as the reel (clip a)
    r,g,b = im.split(); im = Image.merge("RGB",(r.point(lambda v:min(255,v*1.032)),g.point(lambda v:min(255,v*1.007)),b.point(lambda v:v*0.965)))
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.04)).enhance(1.10)
def grade_b(im):
    r,g,b = im.split(); im = Image.merge("RGB",(r.point(lambda v:min(255,v*1.036)),g,b.point(lambda v:v*0.968)))
    im = im.point(lambda v: 255*((v/255)**(1/1.06)))
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.03)).enhance(0.93)
def watermark(c):
    wm = Image.open(ROOT/"Brand Kit/01 Logo/Watermark/Watermark-Navy.png").convert("RGBA")
    wm = wm.resize((300, int(300*wm.height/wm.width)), Image.LANCZOS); wm.putalpha(wm.getchannel("A").point(lambda v:int(v*.55)))
    c.paste(wm, (60,300), wm)
def strip(c, y, h=230, l1="OUR NEW SIGN", l2=("IS ","UP")):
    ov = Image.new("RGBA", c.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    for i in range(h+120):  # soft navy fade up into the photo
        a = int(215*min(1, i/120)) if i < 120 else 215
        d.line([(0,y-120+i),(1080,y-120+i)], fill=(*NAVY,a))
    c.alpha_composite(ov); d = ImageDraw.Draw(c)
    f1 = font(92,800); w1 = d.textlength(l1, font=f1)
    d.text(((1080-w1)/2, y+8), l1, font=f1, fill=WHITE)
    f2 = font(92,800); s2a, s2b = l2; w2 = d.textlength(s2a+s2b, font=f2); x = (1080-w2)/2
    d.text((x, y+105), s2a, font=f2, fill=WHITE); d.text((x+d.textlength(s2a,font=f2), y+105), s2b, font=f2, fill=ORANGE)
    f3 = font(34,600); s3 = "530 Albany Hwy, Victoria Park"; w3 = d.textlength(s3, font=f3)
    d.text(((1080-w3)/2, y+212), s3, font=f3, fill=(205,214,226))

# Option A: finished sign, 4:5 photo in the grid zone, navy above and below
a = grade_a(Image.open(A).convert("RGB")).crop((240, 40, 1960, 2190)).resize((1080,1350), Image.LANCZOS)
ca = Image.new("RGBA", (1080,1920), (*NAVY,255)); ca.paste(a, (0,285))
strip(ca, 1340, 295)
logo = Image.open(ROOT/"Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.png").convert("RGBA")
logo = logo.resize((420, int(420*logo.height/logo.width)), Image.LANCZOS)
ca.paste(logo, ((1080-420)//2, 1635+(285-logo.height)//2), logo)
ca.convert("RGB").save(OUT/"Cover-A-Finished-Sign.jpg", quality=95)

# Option B: install action, full bleed, white logo above the headline
b = grade_b(Image.open(B).convert("RGB")).resize((1080,1920), Image.LANCZOS).convert("RGBA")
strip(b, 1300, 260, "NEW SIGN", ("GOING ","UP")); watermark(b)
b.convert("RGB").save(OUT/"Cover-B-Install.jpg", quality=95)
print("ok")
