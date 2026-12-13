#!/opt/miniconda3/bin/python -I
"""Animated version of the hero sale card: text and graphics come out from behind the car.

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_card_video.py "Cars/<car folder>"

Needs in cards.json: the hero card (as for car_sale_cards.py) plus "cutout": a PNG of the
same hero photo with the background removed (same pixel size), in the source folder.
Layers, back to front: studio photo, behind-the-car graphics and text, car cut-out,
front panels. Each frame is a headless-Chrome screenshot of the page at time t; ffmpeg
joins them. Output: <out>/01_hero_animated.mp4 (1080x1350, 30 fps, silent).
"""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards as k

FPS, DUR, WORKERS = 30, 8.0, 4

EXTRA_CSS = """
.layer{position:absolute;left:0;top:0;width:1080px;height:1350px}
.ghost{position:absolute;left:0;top:215px;white-space:nowrap;font-weight:900;font-style:italic;font-size:430px;line-height:1;
  letter-spacing:-8px;color:rgba(247,245,242,.42)}
.stripe{position:absolute;top:-200px;height:1900px;transform-origin:50% 50%}
.shine{position:absolute;top:0;left:0;width:90px;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-24deg)}
.price{overflow:hidden}
"""

JS = """
const t=parseFloat(location.hash.slice(1)||'0');
const cl=(x)=>Math.max(0,Math.min(1,x));
const p=(a,b)=>cl((t-a)/(b-a));
const out3=(x)=>1-Math.pow(1-x,3);
const back=(x)=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const io=(x)=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const $=(s)=>document.querySelector(s);
const tf=(s,v)=>{$(s).style.transform=v};
const op=(s,v)=>{$(s).style.opacity=v};
// slow push-in on the photo and the cut-out together
const z=1+0.035*io(p(0,8));
for(const s of ['#bg','#cut']){$(s).style.transformOrigin='540px 700px';$(s).style.transform=`translateY(${SHIFT}px) scale(${z})`;}
// mirrored copy below the photo continues the floor where the photo was moved up
$('#bg2').style.transformOrigin='540px 700px';$('#bg2').style.transform=`translateY(${SHIFT}px) scale(${z}) translateY(1299px) scaleY(-1)`;
// stripes sweep across behind the car
let a=io(p(0.35,1.5)); tf('#s1',`translateX(${-500+a*2100}px) rotate(24deg)`);
a=io(p(0.5,1.7)); tf('#s2',`translateX(${-500+a*2100}px) rotate(24deg)`);
// big outline word drifts behind the car
a=io(p(0.55,2.1)); tf('#ghost',`translateX(${1150-a*2700}px)`);
// logo panel from the left
a=out3(p(0.15,0.85)); for(const s of ['#lg1','#lg2']) tf(s,`translateX(${-470*(1-a)}px)`);
// title rises from behind the roof
a=back(p(1.2,2.0)); tf('#l1',`translateY(${(1-a)*330}px)`); op('#l1',cl(p(1.2,1.4)));
a=back(p(1.4,2.3)); tf('#l2',`translateY(${(1-a)*330}px)`); op('#l2',cl(p(1.4,1.6)));
a=out3(p(2.0,2.7)); tf('#band',`translate(${-(1-a)*300}px,${(1-a)*130}px)`); op('#band',cl(p(2.0,2.2)));
// price flag drops out from behind the body
a=back(p(2.7,3.5)); tf('#price',`translate(${-(1-a)*220}px,${-(1-a)*190}px)`); op('#price',cl(p(2.7,2.9)));
a=p(4.6,5.5); tf('#shine',`translateX(${-150+a*900}px) skewX(-24deg)`); op('#shine',a>0&&a<1?1:0);
// bottom panels rise, icons pop one by one
a=out3(p(3.2,3.9)); tf('#feat',`translateY(${(1-a)*360}px)`);
a=out3(p(3.35,4.05)); tf('#model',`translateY(${(1-a)*260}px)`);
a=out3(p(3.5,4.2)); tf('#foot',`translateY(${(1-a)*160}px)`);
document.querySelectorAll('#feat .f').forEach((e,i)=>{const b=p(3.9+i*0.14,4.35+i*0.14);
  e.style.opacity=cl(b*2);e.style.transform=`translateY(${(1-out3(b))*26}px) scale(${0.8+0.2*back(b)})`;});
"""


def page(car, c, src, cut):
    shift = c.get("shift", 0)
    feats = "".join(f'<div class="f">{k.ICONS[i]}{t}</div>' for i, t in car["features"])
    note = f'<div class="note">{car["price_note"]}</div>' if car.get("price_note") else ""
    word = car["model"].upper()
    foot = k.FOOT.replace('<div class="foot">', '<div class="foot" id="foot">', 1)
    return f"""<!doctype html><meta charset=utf-8><style>{k.CSS % {"font": k.FONT.as_uri()}}{EXTRA_CSS}</style>
<div class="card">
<img class="photo" id="bg" src="{src.as_uri()}"><img class="photo" id="bg2" src="{src.as_uri()}">
<div class="layer" id="behind">
 <div class="stripe" id="s1" style="left:0;width:150px;background:#0F2747;opacity:.92"></div>
 <div class="stripe" id="s2" style="left:-90px;width:46px;background:#FF5F15"></div>
 <div class="ghost" id="ghost">{word}</div>
 <div class="title"><div class="l1" id="l1">{car['year']} {car['make'].upper()}</div><div class="l2" id="l2" style="font-size:{min(128, int(780 / max(len(word), 1)))}px"><span>{word}</span></div></div>
 <div class="band" id="band">{car['tagline'].upper()}</div>
 <div class="price" id="price" style="bottom:{106 + 84 + 150 + 14}px"><div class="only">ONLY</div><div class="amt">{car['price']}</div>{note}<div class="shine" id="shine"></div></div>
</div>
<img class="photo" id="cut" src="{cut.as_uri()}">
<div class="layer" id="front">
 <div class="logoedge" id="lg1"></div><div class="logo" id="lg2"><img src="{k.LOGO.as_uri()}"><div class="svc">{car['services']}</div></div>
 <div class="feat" id="feat" style="bottom:{106 + 84}px">{feats}</div>
 <div class="model" id="model" style="bottom:106px"><div class="yr">{car['year']}</div><div class="nm">{car['make'].upper()} {car['model_full'].upper()}</div><div class="sp">{car['spec']}</div></div>
 {foot}
</div></div><script>const SHIFT={shift};{JS}</script>"""


def shot(args):
    html, i, td = args
    png = Path(td) / f"f{i:04d}.png"
    for attempt in range(4):  # Chrome sometimes aborts under load; retry the frame
        try:
            r = subprocess.run([k.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            f"--user-data-dir={td}/p{i % WORKERS}", "--window-size=1080,1350", "--virtual-time-budget=1500",
                            f"--screenshot={png}", f"{html.as_uri()}#{i / FPS:.4f}"], capture_output=True, timeout=60)
        except subprocess.TimeoutExpired:  # a hung Chrome: kill and retry
            continue
        if r.returncode == 0 and png.exists():
            return png
    raise RuntimeError(f"frame {i} failed")


def main(folder, only=None):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    c = next(x for x in cfg["cards"] if x.get("hero"))
    srcdir = folder / cfg.get("source", "Generated")
    out = folder / cfg.get("out", "Final - Ready to Post")
    with tempfile.TemporaryDirectory() as td:
        html = Path(td) / "anim.html"
        html.write_text(page(car, c, srcdir / c["file"], srcdir / c["cutout"]))
        if only:  # preview stills: seconds given on the command line
            for s in only:
                p = shot((html, round(float(s) * FPS), td))
                p.rename(out.parent / f"_preview_{float(s):04.1f}.png")
            return
        n = int(FPS * DUR)
        # parallel workers, each with its own Chrome profile
        chunks = [list(range(w, n, WORKERS)) for w in range(WORKERS)]
        def run(ch):
            for i in ch:
                shot((html, i, td))
        with ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(run, chunks))
        mp4 = out / "01_hero_animated.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{td}/f%04d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", "-movflags", "+faststart",
                        str(mp4)], check=True)
        print(mp4, n, "frames")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or None)
