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
def pop(im):  # cover A only, asked for 12 Dec: richer colour, a bit more punch and local contrast
    import numpy as np
    x = np.asarray(im).astype(float)/255
    mx, mn = x.max(2, keepdims=True), x.min(2, keepdims=True); sat = (mx-mn)
    L = x.mean(2, keepdims=True); k = 0.5*(1-sat)        # vibrance: lift muted colours more than strong ones
    x = L + (x-L)*(1+k); x = np.clip(x,0,1)
    x = 0.5 + (x-0.5)*1.10                                 # contrast
    x = np.clip(x,0,1)**0.82                               # brighter midtones (asked 12 Dec)
    im = Image.fromarray((np.clip(x,0,1)*255).astype("uint8"))
    im = ImageEnhance.Color(im).enhance(1.18)
    im = ImageEnhance.Brightness(im).enhance(1.04)
    # keep the printed sign on brand orange (#FF5F15, hue ~19 deg): camera rendered it red; cap its saturation
    import cv2
    hsv = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2HSV).astype(float)
    h, s_, v = hsv[...,0], hsv[...,1], hsv[...,2]
    w = np.clip((s_-110)/60, 0, 1) * ((h < 14) | (h > 176))      # strong reds/oranges only
    h2 = np.where(h > 176, h-180, h)
    hsv[...,0] = np.mod(h2 + w*np.clip(9.5-h2, 0, 7), 180)          # move towards hue 9.5 (opencv) = 19 deg
    hsv[...,1] = s_ - w*np.clip(s_-215, 0, None)*0.9
    hsv[...,2] = v + w*np.clip(245-v, 0, None)*0.25
    im = Image.fromarray(cv2.cvtColor(np.clip(hsv,0,255).astype("uint8"), cv2.COLOR_HSV2RGB))
    return im.filter(ImageFilter.UnsharpMask(radius=40, percent=18, threshold=2))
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
a = pop(grade_a(Image.open(A).convert("RGB"))).crop((240, 40, 1960, 2190)).resize((1080,1350), Image.LANCZOS)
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
