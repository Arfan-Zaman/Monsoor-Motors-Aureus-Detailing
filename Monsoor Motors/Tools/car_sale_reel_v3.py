#!/opt/miniconda3/bin/python -I
"""Animated hero card and reel for the v3 "bold block" sale cards.

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_reel_v3.py "Cars/<car folder>" [music file]
        ... "Cars/<car folder>" preview 1.2 3.0 6.0     (stills only, written beside the set)

Run car_sale_cards_v3.py first. Steps:
1. 01_hero_animated.mp4 (8 s): shutters open, camera eases back, the model name drops in
   letter by letter behind the car, the price block stamps down and counts up, number
   tiles flip up and count, contact bar rises.
2. 10_carousel_animated.mp4: hero, then each card pushes up with a slow drift on the photo.
3. With a music file: "<year> <make> <model_full> <rego> - Reel with music.mp4"
   (music trimmed to length, faded, levelled to about -14 LUFS).
"""
import json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_card_video as v1

FPS, DUR, WORKERS = 30, 8.0, 4
HOLDS = [2.3, 2.0, 2.4, 1.9, 2.2, 2.5, 2.0, 2.3, 3.4]  # seconds per card, not metronomic
T = 0.4

EXTRA_CSS = """
.sh{position:absolute;left:-200px;width:1500px;height:1700px;top:-170px}
#tiles{perspective:1700px}
"""

JS = """
const t=parseFloat(location.hash.slice(1)||'0');
const cl=(x)=>Math.max(0,Math.min(1,x));
const p=(a,b)=>cl((t-a)/(b-a));
const out3=(x)=>1-Math.pow(1-x,3);
const out5=(x)=>1-Math.pow(1-x,5);
const back=(x)=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const io=(x)=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const $=(s)=>document.querySelector(s);
const num=(el,a)=>{const v=el.dataset.v;if(!/^[$\\d,]+$/.test(v))return;const n=parseInt(v.replace(/\\D/g,''));
  el.textContent=(v[0]=='$'?'$':'')+Math.round(n*a).toLocaleString('en-AU');};
// shutters: navy then orange slide away upward
let a=io(p(0.05,0.75)); $('#sh1').style.transform=`translateY(${-a*1750}px) rotate(-7deg)`;
a=io(p(0.2,0.95)); $('#sh2').style.transform=`translateY(${-a*1750}px) rotate(-7deg)`;
// camera eases back, then drifts
const z=1.16-0.16*out5(p(0.1,2.4))+0.03*io(p(2.4,8));
for(const s of ['#bg','#cut']){$(s).style.transformOrigin='540px 760px';$(s).style.transform=`translateY(${SHIFT}px) scale(${z})`;}
$('#bg2').style.transformOrigin='540px 760px';$('#bg2').style.transform=`translateY(${SHIFT}px) scale(${z}) translateY(1179px) scaleY(-1)`;
// logo tab drops
a=out3(p(0.5,1.0)); $('#tab').style.transform=`translateY(${-(1-a)*170}px)`;
// model name: letters drop in behind the car
document.querySelectorAll('.lt').forEach((e,i)=>{const b=p(0.75+i*0.09,1.2+i*0.09);
  e.style.opacity=cl(b*3);e.style.transform=`translateY(${-(1-out5(b))*150}px) scale(${1+0.5*(1-out5(b))})`;});
a=out3(p(1.4,1.9)); $('#yr').style.transform=`translateX(${(1-a)*620}px)`;
// price block stamps down, digits count up
a=p(2.3,2.9); $('#price').style.opacity=cl(a*4);
$('#price').style.transform=`scale(${1+1.3*(1-back(a))}) rotate(${-9*(1-out3(a))}deg)`;$('#price').style.transformOrigin='30% 60%';
num($('#amt'),out3(p(2.5,3.6)));
a=p(4.9,5.7); $('#shine').style.transform=`translateX(${-150+a*800}px) skewX(-24deg)`;$('#shine').style.opacity=a>0&&a<1?1:0;
a=out3(p(3.0,3.5)); $('#tag').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
// tiles flip up one by one, numbers count
a=out3(p(3.3,3.8)); $('#tiles').style.transform=`translateY(${(1-a)*300}px)`;
document.querySelectorAll('.tile').forEach((e,i)=>{const b=p(3.6+i*0.16,4.1+i*0.16);
  e.style.transform=`rotateX(${-90*(1-back(b))}deg)`;e.style.opacity=cl(b*3);num(e.querySelector('.v'),out3(p(3.7+i*0.16,4.7+i*0.16)));});
a=out3(p(3.5,4.1)); $('#foot').style.transform=`translateY(${(1-a)*130}px)`;
a=p(5.6,6.3); $('#ph').style.transform=`scale(${1+0.09*Math.sin(a*Math.PI)})`;
"""


def hero_page(car, c, srcdir):
    body = k.hero_body(car, c, srcdir / c["file"], srcdir / c["cutout"])
    sh = ('<div class="sh" id="sh2" style="background:#FF5F15"></div>'
          '<div class="sh" id="sh1" style="background:#0F2747"></div>')
    body = body[:body.rindex("</div>")] + sh + "</div>"
    return (f"<!doctype html><meta charset=utf-8><style>{k.CSS % {'font': k.FONT.as_uri()}}{EXTRA_CSS}</style>"
            f"{body}<script>const SHIFT={c.get('shift', 0)};{JS}</script>")


def hero_video(car, c, srcdir, out, only=None):
    with tempfile.TemporaryDirectory() as td:
        html = Path(td) / "anim.html"
        html.write_text(hero_page(car, c, srcdir))
        if only:
            for s in only:
                v1.shot((html, round(float(s) * FPS), td)).rename(out.parent / f"_preview_{float(s):04.1f}.png")
            return
        n = int(FPS * DUR)
        def run(ch):
            for i in ch:
                v1.shot((html, i, td))
        with ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(run, [list(range(w, n, WORKERS)) for w in range(WORKERS)]))
        mp4 = out / "01_hero_animated.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{td}/f%04d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", "-movflags", "+faststart",
                        str(mp4)], check=True)
        print(mp4.name, n, "frames")


def carousel(cfg, out):
    stills = [c["out"] for c in cfg["cards"] if not c.get("hero")]
    durs = [HOLDS[i % len(HOLDS)] for i in range(len(stills))]
    durs[-1] = max(durs[-1], 3.4)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(out / "01_hero_animated.mp4")]
    f = "[0:v]fps=30,format=yuv420p,setsar=1[v0];"
    for i, (s, d) in enumerate(zip(stills, durs)):
        cmd += ["-i", str(out / s)]
        n = int(d * 30)
        # slow drift in (even cards) or out (odd cards) so no card sits dead still
        zexp = f"1+0.035*on/{n}" if i % 2 == 0 else f"1.035-0.035*on/{n}"
        f += (f"[{i+1}:v]zoompan=z='{zexp}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1350:fps=30,"
              f"format=yuv420p,setsar=1[v{i+1}];")
    cur, tot = "v0", DUR
    for i, d in enumerate(durs):
        off = tot - T
        f += f"[{cur}][v{i+1}]xfade=transition=slideup:duration={T}:offset={off:.3f}[x{i+1}];"
        cur, tot = f"x{i+1}", off + d
    dst = out / "10_carousel_animated.mp4"
    cmd += ["-filter_complex", f.rstrip(";"), "-map", f"[{cur}]", "-t", f"{tot:.3f}", "-c:v", "libx264", "-crf", "17",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    print(dst.name, f"{tot:.1f}s")
    return dst, tot


def add_music(video, length, music, dst):
    fade = f"afade=t=in:d=0.3,afade=t=out:st={length - 1.6:.2f}:d=1.6"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(music), "-filter_complex",
                    f"[1:a]atrim=0:{length:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,{fade}[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                    str(dst)], check=True)
    print(dst.name)


def main(folder, args):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    c = next(x for x in cfg["cards"] if x.get("hero"))
    srcdir = folder / cfg.get("source", "Generated")
    out = folder / cfg.get("out", "Final - Ready to Post")
    if args and args[0] == "preview":
        return hero_video(car, c, srcdir, out, args[1:])
    hero_video(car, c, srcdir, out)
    vid, length = carousel(cfg, out)
    if args:
        rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
        name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
        add_music(vid, length, Path(args[0]).resolve(), out / f"{name} - Reel with music.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
