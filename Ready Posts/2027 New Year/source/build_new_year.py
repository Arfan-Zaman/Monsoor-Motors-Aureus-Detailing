"""Happy New Year 2027 feed posts. Run from repo root: python -I "Ready Posts/2027 New Year/source/build_new_year.py" <chr_cut.png> <kia_cut.png>
With no arguments it reuses car-monsoor.png / car-aureus.png. Hours text is in BRANDS."""
import sys, subprocess, pathlib, base64
from PIL import Image, ImageFilter, ImageChops
import numpy as np
H = pathlib.Path(__file__).resolve().parent; R = H.parents[2]; OUT = H.parent
if len(sys.argv) > 2:
    for src, name, k in ((sys.argv[1], "monsoor", 3), (sys.argv[2], "aureus", 5)):
        im = Image.open(src).convert("RGBA"); a = Image.new("L", (im.width+40, im.height+40)); a.paste(im.getchannel("A"), (20, 20))
        a = a.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: max(0, min(255, int((v-140)*2.6))))
        c = Image.new("RGBA", a.size); c.paste(im, (20, 20)); c.putalpha(a)
        if name == "aureus":  # white balance only: take out the sunset warmth
            r, g, b, al = c.split(); r = r.point(lambda v: int(v*.965)); b = b.point(lambda v: min(255, int(v*1.045))); c = Image.merge("RGBA", (r, g, b, al))
        c.crop(a.getbbox()).save(H/f"car-{name}.png")
def car_layer(name):
    """Car + soft contact shadow + faded floor reflection, following the underside of the car."""
    c = Image.open(H/f"car-{name}.png"); w, h = c.size; p = 160
    a = np.array(c.getchannel("A")) > 100
    bot = np.array([np.max(np.nonzero(a[:, x])[0]) if a[:, x].any() else -1 for x in range(w)])
    L = Image.new("RGBA", (w+2*p, h+p*2+40)); arr = np.array(c); ref = np.zeros((L.height, L.width, 4), np.uint8); sh = np.zeros((L.height, L.width), np.uint8)
    # floor line: straight hull between tyre contacts so reflection and shadow meet the tyres
    xs = np.nonzero(bot >= 0)[0]; pts = [(int(x), int(bot[x])) for x in xs]; hull = []
    for q in pts:
        while len(hull) > 1 and (hull[-1][0]-hull[-2][0])*(q[1]-hull[-2][1])-(hull[-1][1]-hull[-2][1])*(q[0]-hull[-2][0]) >= 0: hull.pop()
        hull.append(q)
    floor = np.interp(np.arange(w), [q[0] for q in hull], [q[1] for q in hull])
    for x in range(w):
        f = int(floor[x]); n = min(170, f, L.height-p-f-1)
        ys = np.arange(1, n); col = arr[f-ys, x].copy(); col[:, 3] = (col[:, 3]*.34*(1-ys/170)**1.5).astype(np.uint8); ref[p+f+ys, x+p] = col
        if bot[x] >= 0: sh[p+max(0, f-26):p+f+12, x+p] = 255
    ref = Image.fromarray(ref).filter(ImageFilter.GaussianBlur(3)); s = Image.fromarray(sh)
    for bl, k in ((34, .75), (9, .9)):
        m = s.filter(ImageFilter.GaussianBlur(bl)).point(lambda v: int(v*k)); L = Image.alpha_composite(L, Image.merge("RGBA", (*[Image.new("L", L.size, v) for v in (3, 9, 20)], m)))
    L = Image.alpha_composite(L, ref); q = Image.new("RGBA", L.size); q.paste(c, (p, p)); L = Image.alpha_composite(L, q)
    L.save(H/f"layer-{name}.png"); return L.width/w, p/w
def uri(p): return pathlib.Path(p).as_uri()
rng = np.random.default_rng(2027)
def confetti(cols, n=70):
    o = ""
    for _ in range(n):
        x, y = rng.uniform(0, 1080), rng.uniform(0, 800)
        if 300 < x < 780 and y < 330: continue
        w, h = rng.uniform(6, 13), rng.uniform(12, 26); b = rng.choice([0, 0, 0, 2.5])
        o += f'<i style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{rng.choice(cols)};transform:rotate({rng.uniform(0,180):.0f}deg) skewX({rng.uniform(-25,25):.0f}deg);filter:blur({b}px);opacity:{rng.uniform(.45,.95):.2f}"></i>'
    return o
BRANDS = {
 "monsoor": dict(file="Monsoor-Motors-Happy-New-Year-2027-1080x1350", logo=R/"Monsoor Motors/Brand Kit/01 Logo/Monsoor-Logo-White.png", lw=330, lt=22, sub="",
   bg="radial-gradient(760px 560px at 50% 42%,#24517f 0,#17385f 45%,transparent 100%),linear-gradient(#0F2747,#0A1B33)", acc="#FF5F15", ptxt="#fff", conf=["#FF5F15", "#FF8A50", "#F7F5F2", "#F7F5F2"],
   car=820, cx=540, cy=608, hours=["Mon–Fri 8am–6pm", "Wed till 7pm", "Sat 8am–1pm"], site="monsoormotors.com.au"),
 "aureus": dict(file="Aureus-Detailing-Happy-New-Year-2027-1080x1350", logo=R/"Aureus Detailing/02 Logo/PNG/aureus-stacked-3d-chrome.png", lw=330, lt=20, sub="by Monsoor Motors Pty Ltd",
   bg="radial-gradient(760px 560px at 50% 42%,#0b5566 0,#0a3350 45%,transparent 100%),linear-gradient(#071A33,#051327)", acc="#00A8A8", ptxt="#fff", conf=["#00A8A8", "#5FD0D0", "#FFFFFF", "#FFFFFF", "#DCE4EC", "#DCE4EC", "#FF4D8D"],
   car=800, cx=540, cy=622, hours=["Mon–Sat 8:30am–6pm"], site="aureusdetailing.com.au"),
}
for n, b in BRANDS.items():
    k, pad = car_layer(n)
    hrs = " <b>·</b> ".join(b["hours"])
    html = f"""<meta charset=utf-8><style>@font-face{{font-family:M;src:url('{uri(R/'Monsoor Motors/Brand Kit/00 Fonts/Montserrat-Variable.ttf')}');font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{b['bg']};font-family:M;color:#F7F5F2;text-align:center}}
body>*{{position:absolute}}i{{border-radius:2px}}.c{{left:0;width:1080px}}
.floor{{left:0;width:1080px;top:930px;height:420px;background:linear-gradient(transparent,rgba(3,10,22,.55) 45%)}}
h1{{top:1078px;font-weight:900;font-size:98px;letter-spacing:-1.5px;line-height:1;white-space:nowrap}}
.h{{top:1192px;font-weight:600;font-size:31px}}.h b{{color:{b['acc']};padding:0 8px}}
.f{{top:1258px;display:flex;justify-content:center;align-items:center;gap:26px;font-size:27px;font-weight:600}}.f span{{background:{b['acc']};color:{b['ptxt']};font-weight:800;font-size:32px;padding:10px 28px;border-radius:40px}}
.s{{font-size:20px;font-weight:500;letter-spacing:.5px;opacity:.9}}</style>
{confetti(b['conf'])}<img src="{uri(b['logo'])}" style="width:{b['lw']}px;left:{540-b['lw']/2}px;top:{b['lt']}px">
{f'<div class="c s" style="top:285px">{b["sub"]}</div>' if b['sub'] else ''}
<div class=floor></div>
<img src="{uri(H/f'balloons-{n}.png')}" style="width:1070px;left:5px;top:296px;filter:drop-shadow(0 24px 30px rgba(2,8,20,.5))">
<img src="{uri(H/f'layer-{n}.png')}" style="width:{b['car']*k:.0f}px;left:{b['cx']-b['car']*k/2:.0f}px;top:{b['cy']-pad*b['car']:.0f}px">
<h1 class=c>HAPPY NEW YEAR</h1><div class="c h">{hrs}</div><div class="c f"><span>0434 137 393</span>{b['site']}</div>"""
    t = H/f"{n}.html"; t.write_text(html)
    png = OUT/(b["file"]+".png")
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1350", "--virtual-time-budget=4000", f"--screenshot={H/'x2.png'}", uri(t)], check=True, capture_output=True, timeout=60)
    Image.open(H/"x2.png").convert("RGB").resize((1080, 1350), Image.LANCZOS).save(png); (H/"x2.png").unlink(); print(png.name)
