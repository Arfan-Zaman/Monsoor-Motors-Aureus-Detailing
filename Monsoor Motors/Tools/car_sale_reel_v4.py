#!/opt/miniconda3/bin/python -I
"""Car sale reel, animation v4 "drop": the car falls into the empty studio, lands with a squash,
dust and a floor shockwave, then the model name falls in behind it. Cards are still design v3.

Needs in cards.json, on the hero card: "plate": an empty-room photo that matches the hero photo.
Optional on the car: "name_style" (CSS for the big model name, e.g. white with a navy hard shadow).

  car_sale_reel_v4.py "Cars/<folder>" [music file]
  car_sale_reel_v4.py "Cars/<folder>" preview 0.6 0.9 1.6      (check frames only)
"""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_reel_v3 as v3

TRANS = ["slideup", "smoothleft", "diagbr", "smoothright", "slideup", "hlslice", "smoothleft", "slideup", "diagtl"]
T = 0.36

EXTRA_CSS = """
#stage{position:absolute;left:0;top:0;width:1080px;height:1350px;transform-origin:540px 760px}
#tiles{perspective:1700px}
.d{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(240,232,216,.98),rgba(214,205,190,.62) 46%,rgba(200,192,180,0) 74%);filter:blur(4px);opacity:0}
#ring{position:absolute;border:7px solid #FF5F15;border-radius:50%;opacity:0}
#shadow{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.62),rgba(0,0,0,.28) 55%,rgba(0,0,0,0) 78%);filter:blur(7px);opacity:0}
.streak{position:absolute;top:0;width:7px;height:520px;border-radius:4px;opacity:0}
#yr{transform-origin:100% 50%}
"""

JS = """
const t=parseFloat(location.hash.slice(1)||'0');
const cl=(x)=>Math.max(0,Math.min(1,x));
const p=(a,b)=>cl((t-a)/(b-a));
const out3=(x)=>1-Math.pow(1-x,3);
const out5=(x)=>1-Math.pow(1-x,5);
const back=(x)=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const io=(x)=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const bounce=(x)=>{const n=7.5625,d=2.75;if(x<1/d)return n*x*x;if(x<2/d)return n*(x-=1.5/d)*x+.75;if(x<2.5/d)return n*(x-=2.25/d)*x+.9375;return n*(x-=2.625/d)*x+.984375};
const rnd=(i,j)=>{const x=Math.sin(i*127.1+j*311.7)*43758.5453;return x-Math.floor(x)};
const $=(s)=>document.querySelector(s);
const num=(el,a)=>{const v=el.dataset.v;if(!/^[$\\d,]+$/.test(v))return;const n=parseInt(v.replace(/\\D/g,''));
  el.textContent=(v[0]=='$'?'$':'')+Math.round(n*a).toLocaleString('en-AU');};
const HIT=0.86;
// camera: slow push in, hard shake on impact
const u=t-HIT, sk=p(HIT,HIT+0.55);
const sx=(u>0&&sk<1)?Math.sin(u*46)*13*(1-sk):0, sy=(u>0&&sk<1)?Math.cos(u*39)*20*(1-sk):0;
$('#stage').style.transform=`translate(${sx}px,${sy}px) scale(${1.04+0.04*io(p(1.3,8))})`;
// speed streaks ahead of the falling car
document.querySelectorAll('.streak').forEach((e,i)=>{const a=p(0.12+i*0.035,0.62+i*0.035);
  e.style.opacity=a>0&&a<1?0.85:0;e.style.transform=`translateY(${-560+a*2000}px)`;});
// the car: gravity fall, squash, two small hops
let a=p(0.28,HIT), y=-(1-a*a)*1560, rot=-3.5*(1-a), s=0;
if(u>0){s=0.095*Math.exp(-u*6.5)*Math.cos(u*21);
  if(u<0.40)y=-28*Math.sin(Math.PI*u/0.40);else if(u<0.66)y=-9*Math.sin(Math.PI*(u-0.40)/0.26);else y=0;rot=0;}
$('#carw').style.transformOrigin=`${CX}px ${BY}px`;
$('#carw').style.transform=`translateY(${y}px) rotate(${rot}deg) scale(${1+s*0.55},${1-s})`;
// contact shadow grows as the car nears the floor, then the real photo (with its own shadow) fades in
const real=p(1.55,1.95);
$('#shadow').style.opacity=a*a*0.9*(1-real);$('#shadow').style.transform=`rotate(${SLOPE}deg) scale(${0.45+0.55*a})`;
$('#bg').style.opacity=real;
// floor shockwave ring and dust
a=p(HIT,HIT+0.6);$('#ring').style.opacity=a>0?(1-a)*0.9:0;$('#ring').style.transform=`rotate(${SLOPE}deg) scale(${0.25+1.05*out3(a)})`;
document.querySelectorAll('.d').forEach((e,i)=>{const src=PTS[i%PTS.length], life=1.2+rnd(i,1)*1.5, dl=rnd(i,2)*0.14;
  const q=p(HIT+dl,HIT+dl+life); if(q<=0||q>=1){e.style.opacity=0;return;}
  const side=(src[0]<CX?-1:1)*(rnd(i,3)<0.72?1:-1), ang=rnd(i,4)*1.25, v=170+rnd(i,5)*560, g=out3(q);
  const x=src[0]+side*Math.cos(ang)*v*g, yy=src[1]-Math.sin(ang)*v*0.62*g-70*q, sz=110+(230+rnd(i,6)*330)*g;
  e.style.width=sz+'px';e.style.height=sz*0.78+'px';e.style.left=(x-sz/2)+'px';e.style.top=(yy-sz*0.39)+'px';
  e.style.opacity=0.96*Math.pow(1-q,1.15)*cl(q*16);});
// logo tab drops
a=p(1.0,1.5); $('#tab').style.transform=`translateY(${-(1-back(a))*170}px)`;
// model name: white letters fall in behind the car and bounce, later a quick wave
document.querySelectorAll('.lt').forEach((e,i)=>{const b=p(1.3+i*0.085,1.95+i*0.085), w=Math.sin(Math.PI*p(4.7+i*0.07,5.15+i*0.07));
  e.style.opacity=cl(b*7);e.style.transform=`translateY(${-(1-bounce(b))*760-22*w}px) rotate(${(1-out3(b))*(i%2?9:-9)}deg) scale(${1+0.06*w})`;});
a=p(2.0,2.5); $('#yr').style.transform=`translateX(${(1-back(a))*640}px) skewX(${-16*(1-out3(a))}deg)`;
// price block stamps down, digits count up
a=p(2.45,3.0); $('#price').style.opacity=cl(a*4);
$('#price').style.transform=`scale(${1+1.4*(1-back(a))}) rotate(${-11*(1-out3(a))}deg)`;$('#price').style.transformOrigin='30% 60%';
num($('#amt'),out3(p(2.6,3.7)));
a=p(5.0,5.8); $('#shine').style.transform=`translateX(${-150+a*800}px) skewX(-24deg)`;$('#shine').style.opacity=a>0&&a<1?1:0;
a=out3(p(3.1,3.6)); $('#tag').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
a=out3(p(3.4,3.9)); $('#tiles').style.transform=`translateY(${(1-a)*300}px)`;
document.querySelectorAll('.tile').forEach((e,i)=>{const b=p(3.7+i*0.15,4.2+i*0.15);
  e.style.transform=`rotateX(${-90*(1-back(b))}deg)`;e.style.opacity=cl(b*3);num(e.querySelector('.v'),out3(p(3.8+i*0.15,4.8+i*0.15)));});
a=out3(p(3.6,4.2)); $('#foot').style.transform=`translateY(${(1-a)*130}px)`;
a=p(5.9,6.6); $('#ph').style.transform=`scale(${1+0.09*Math.sin(a*Math.PI)})`;
"""


def geometry(cut, shift):
    """Where the car touches the floor, in card pixels: centre x, lowest y, wheel points, floor slope."""
    im = Image.open(cut).convert("RGBA")
    f = 1080 / im.width
    al = im.getchannel("A").point(lambda v: 255 if v > 128 else 0)
    x0, y0, x1, y1 = al.getbbox()
    px = al.load()
    pts = []
    for fr in (0.10, 0.33, 0.62, 0.93):
        x = int(x0 + (x1 - x0) * fr)
        y = next(yy for yy in range(y1 - 1, y0, -1) if px[x, yy])
        pts.append([round(x * f), round(y * f + shift)])
    import math
    slope = math.degrees(math.atan2(pts[-1][1] - pts[2][1], pts[-1][0] - pts[2][0]))
    return dict(cx=round((x0 + x1) / 2 * f), by=round(y1 * f + shift), x0=round(x0 * f), x1=round(x1 * f), pts=pts, slope=round(slope * 0.55, 1))


def hero_page(car, c, srcdir):
    src, cut, plate = srcdir / c["file"], srcdir / c["cutout"], srcdir / c["plate"]
    g = geometry(cut, c.get("shift", 0))
    body = k.hero_body(car, c, src, cut)
    st = k.photo_style(c)
    mirror = f"transform:translateY({c.get('shift', 0) + 1349}px) scaleY(-1)"
    w = g["x1"] - g["x0"]
    dust = lambda n: "".join('<div class="d"></div>' for _ in range(n))
    streaks = "".join(f'<div class="streak" style="left:{g["x0"] + int(w * fr)}px;background:{col}"></div>'
                      for fr, col in ((0.12, "#F7F5F2"), (0.3, "#FF5F15"), (0.5, "#F7F5F2"), (0.7, "#FF5F15"), (0.88, "#F7F5F2")))
    # rebuild the layer stack: empty room, real photo (faded in later), dust, name, car, dust
    i0, i1 = body.index('<img class="photo" id="bg2"'), body.index('<div class="layer" id="behind">')
    j0, j1 = body.index('<img class="photo" id="cut"'), body.index('<div class="layer" id="front">')
    behind = body[i1:j0]
    yr0 = behind.index('<div class="yr"'); yr1 = behind.index("</div>", yr0) + 6
    yr, behind = behind[yr0:yr1], behind[:yr0] + behind[yr1:]
    ry = g["by"] - 46
    stage = (f'<div id="stage"><img class="photo" src="{plate.as_uri()}" style="{mirror}"><img class="photo" src="{plate.as_uri()}" style="{st}">'
             f'<img class="photo" id="bg" src="{src.as_uri()}" style="{st};opacity:0">'
             f'<div id="ring" style="left:{g["cx"] - w * 0.5}px;top:{ry - 70}px;width:{w}px;height:140px"></div>'
             f'<div id="shadow" style="left:{g["cx"] - w * 0.5}px;top:{ry - 62}px;width:{w}px;height:124px"></div>'
             f'<div class="layer">{dust(22)}</div>{behind}'
             f'<div class="layer" id="carw">{body[j0:j1]}</div><div class="layer">{dust(58)}</div></div>{streaks}')
    body = body[:i0] + stage + body[j1:].replace('<div class="tab"', yr + '<div class="tab"', 1)
    consts = f"const CX={g['cx']},BY={g['by']},SLOPE={g['slope']},PTS={json.dumps(g['pts'])};"
    return (f"<!doctype html><meta charset=utf-8><style>{k.CSS % {'font': k.FONT.as_uri()}}{EXTRA_CSS}</style>"
            f"{body}<script>{consts}{JS}</script>")


def carousel(cfg, out):
    stills = [c["out"] for c in cfg["cards"] if not c.get("hero")]
    durs = [v3.HOLDS[i % len(v3.HOLDS)] for i in range(len(stills))]
    durs[-1] = max(durs[-1], 3.4)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(out / "01_hero_animated.mp4")]
    f = "[0:v]fps=30,format=yuv420p,setsar=1[v0];"
    for i, (s, d) in enumerate(zip(stills, durs)):
        cmd += ["-i", str(out / s)]
        n = int(d * 30)
        zexp = f"1.05-0.05*on/{n}" if i % 2 == 0 else f"1+0.05*on/{n}"   # punch in then settle, or slow push
        f += (f"[{i+1}:v]zoompan=z='{zexp}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1350:fps=30,"
              f"format=yuv420p,setsar=1[v{i+1}];")
    cur, tot = "v0", v3.DUR
    for i, d in enumerate(durs):
        off = tot - T
        f += f"[{cur}][v{i+1}]xfade=transition={TRANS[i % len(TRANS)]}:duration={T}:offset={off:.3f}[x{i+1}];"
        cur, tot = f"x{i+1}", off + d
    dst = out / "10_carousel_animated.mp4"
    cmd += ["-filter_complex", f.rstrip(";"), "-map", f"[{cur}]", "-t", f"{tot:.3f}", "-c:v", "libx264", "-crf", "17",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    print(dst.name, f"{tot:.1f}s")
    return dst, tot


def main(folder, args):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    c = next(x for x in cfg["cards"] if x.get("hero"))
    srcdir = folder / cfg.get("source", "Generated")
    out = folder / cfg.get("out", "Final - Ready to Post")
    v3.hero_page = hero_page
    if args and args[0] == "preview":
        return v3.hero_video(car, c, srcdir, out, args[1:])
    v3.hero_video(car, c, srcdir, out)
    vid, length = carousel(cfg, out)
    if args:
        rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
        name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
        v3.add_music(vid, length, Path(args[0]).resolve(), out / f"{name} - Reel with music.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
