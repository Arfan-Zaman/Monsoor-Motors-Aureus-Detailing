#!/opt/miniconda3/bin/python -I
"""Car sale reel for the v5 "speed" cards: the car drops into the empty studio (squash, dust, floor
ring), racing stripes shoot across, the outlined model name falls in behind the car and fans out
into a motion-echo trail, then the slanted base, price, chevrons and spec chips race in.

Needs on the hero card in cards.json: "cutout" and "plate" (empty-room photo matching the hero).
Run car_sale_cards_v5.py first.

  car_sale_reel_v5.py "Cars/<folder>" [music file]
  car_sale_reel_v5.py "Cars/<folder>" preview 0.9 1.6 2.4      (hero check frames only)
  car_sale_reel_v5.py "Cars/<folder>" storypreview 0 0.6 1.2   (check frames of photo clip 0; the last index is the end card)
  add --reuse-hero to keep an existing 01_hero_animated.mp4

After the hero, every photo is its own animated clip: a story bar fills along the top, one or two
story lines (card "story": "line one|line two") pull in, the headline words punch up and the price
slides in. The reel ends on an animated "Call us" card: phone, email and address.
"""
import json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_cards_v5 as k5
import car_sale_reel_v3 as v3
import car_sale_reel_v4 as v4
import car_sale_card_video as v1

SLIDE_DUR = [2.7, 2.5, 2.8, 2.6, 2.9, 2.7, 3.0, 2.6]   # seconds per photo, not metronomic
END_DUR = 5.0

EXTRA_CSS = v4.EXTRA_CSS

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
$('#stage').style.transform=`translate(${sx}px,${sy}px) scale(${1.04+0.03*io(p(1.3,8))})`;
document.querySelectorAll('.streak').forEach((e,i)=>{const a=p(0.12+i*0.035,0.62+i*0.035);
  e.style.opacity=a>0&&a<1?0.85:0;e.style.transform=`translateY(${-560+a*2000}px)`;});
// the car: gravity fall, squash, two small hops
let a=p(0.28,HIT), y=-(1-a*a)*1560, rot=-3.5*(1-a), s=0;
if(u>0){s=0.095*Math.exp(-u*6.5)*Math.cos(u*21);
  if(u<0.40)y=-28*Math.sin(Math.PI*u/0.40);else if(u<0.66)y=-9*Math.sin(Math.PI*(u-0.40)/0.26);else y=0;rot=0;}
$('#carw').style.transformOrigin=`${CX}px ${BY}px`;
$('#carw').style.transform=`translateY(${y}px) rotate(${rot}deg) scale(${1+s*0.55},${1-s})`;
const real=p(1.55,1.95);
$('#shadow').style.opacity=a*a*0.9*(1-real);$('#shadow').style.transform=`rotate(${SLOPE}deg) scale(${0.45+0.55*a})`;
$('#bg').style.opacity=real;$('#bg2').style.opacity=real;
// floor ring and dust
a=p(HIT,HIT+0.6);$('#ring').style.opacity=a>0?(1-a)*0.9:0;$('#ring').style.transform=`rotate(${SLOPE}deg) scale(${0.25+1.05*out3(a)})`;
document.querySelectorAll('.d').forEach((e,i)=>{const src=PTS[i%PTS.length], life=1.2+rnd(i,1)*1.5, dl=rnd(i,2)*0.14;
  const q=p(HIT+dl,HIT+dl+life); if(q<=0||q>=1){e.style.opacity=0;return;}
  const side=(src[0]<CX?-1:1)*(rnd(i,3)<0.72?1:-1), ang=rnd(i,4)*1.25, v=170+rnd(i,5)*560, g=out3(q);
  const x=src[0]+side*Math.cos(ang)*v*g, yy=src[1]-Math.sin(ang)*v*0.62*g-70*q, sz=110+(230+rnd(i,6)*330)*g;
  e.style.width=sz+'px';e.style.height=sz*0.78+'px';e.style.left=(x-sz/2)+'px';e.style.top=(yy-sz*0.39)+'px';
  e.style.opacity=0.96*Math.pow(1-q,1.15)*cl(q*16);});
// racing stripes shoot across behind the car
['#b1','#b2','#b3'].forEach((s,i)=>{const b=out5(p(1.0+i*0.09,1.5+i*0.09));$(s).style.clipPath=`inset(0 ${100-b*100}% 0 0)`;});
// model name: outlines fall in behind the car (main one first, echoes trailing above), then fan out to the left and breathe
const ecs=[...document.querySelectorAll('.ec')], n=ecs.length;
const fan=out3(p(2.0,2.7))*(1+0.14*Math.sin(Math.max(0,t-2.7)*1.7));
ecs.forEach((e,i)=>{const j=n-1-i, b=p(1.3+j*0.07,1.95+j*0.07);
  e.style.opacity=cl(b*7);e.style.left=(-e.dataset.x*fan)+'px';
  e.style.transform=`translateY(${-(1-bounce(b))*760}px) skewX(-11deg)`;});
// logo and year chip
a=p(1.0,1.5); $('#logo').style.transform=`translateY(${-(1-back(a))*170}px)`;
a=p(2.0,2.5); $('#yr').style.transform=`translateX(${(1-back(a))*640}px) skewX(-12deg)`;
// slanted base wipes up
a=out5(p(1.9,2.45)); for(const s of ['#pan','#edge'])$(s).style.transform=`translateY(${(1-a)*560}px)`;
// price block races in from the left, digits count up, later a shine
a=p(2.45,2.95); $('#price').style.opacity=cl(a*5);
$('#price').style.transform=`translateX(${-(1-back(a))*760}px) skewX(${-12-22*(1-out3(a))}deg)`;
num($('#amt'),out3(p(2.6,3.7)));
a=p(5.0,5.8); $('#shine').style.transform=`translateX(${-150+a*900}px) skewX(-24deg)`;$('#shine').style.opacity=a>0&&a<1?1:0;
a=out3(p(3.0,3.5)); $('#tag').style.clipPath=`inset(0 0 0 ${100-a*100}%)`;
// chevrons arrive then keep running
a=p(3.1,3.6); $('#chev').style.transform=`translateX(${-(1-out5(a))*500}px)`;$('#chev').style.opacity=cl(a*4);
document.querySelectorAll('.ch').forEach((e,i)=>{e.style.opacity=0.3+0.7*Math.max(0,Math.sin(t*6-i*0.95));});
// spec chips race in from the right one by one, numbers count
document.querySelectorAll('.c').forEach((e,i)=>{const b=p(3.4+i*0.13,3.9+i*0.13);
  e.style.opacity=cl(b*4);e.style.transform=`translateX(${(1-back(b))*700}px) skewX(-12deg)`;num(e.querySelector('.v'),out3(p(3.5+i*0.13,4.5+i*0.13)));});
a=out3(p(3.7,4.2)); $('#ph').style.opacity=a;$('#ad').style.opacity=a;
const pu=p(5.9,6.6); $('#ph').style.transform=`translateY(${(1-a)*60}px) scale(${1+0.09*Math.sin(pu*Math.PI)})`;
"""


def hero_page(car, c, srcdir):
    src, cut, plate = srcdir / c["file"], srcdir / c["cutout"], srcdir / c["plate"]
    g = v4.geometry(cut, c.get("shift", 0))
    st = k.photo_style(c)
    mirror = f"transform:translateY({c.get('shift', 0) + 1349}px) scaleY(-1)"
    w = g["x1"] - g["x0"]
    ry = g["by"] - 46
    dust = lambda n: "".join('<div class="d"></div>' for _ in range(n))
    pre = f'<img class="photo" src="{plate.as_uri()}" style="{mirror}"><img class="photo" src="{plate.as_uri()}" style="{st}">'
    mid = (f'<div id="ring" style="left:{g["cx"] - w * 0.5}px;top:{ry - 70}px;width:{w}px;height:140px"></div>'
           f'<div id="shadow" style="left:{g["cx"] - w * 0.5}px;top:{ry - 62}px;width:{w}px;height:124px"></div>'
           f'<div class="layer">{dust(22)}</div>')
    post = f'<div class="layer">{dust(58)}</div>'
    streaks = "".join(f'<div class="streak" style="left:{g["x0"] + int(w * fr)}px;background:{col}"></div>'
                      for fr, col in ((0.12, "#F7F5F2"), (0.3, "#FF5F15"), (0.5, "#F7F5F2"), (0.7, "#FF5F15"), (0.88, "#F7F5F2")))
    body = k5.hero_body(car, c, src, cut, pre, mid, post)
    body = body[:body.rindex("</div>")] + streaks + "</div>"
    consts = f"const CX={g['cx']},BY={g['by']},SLOPE={g['slope']},PTS={json.dumps(g['pts'])};"
    return (f"<!doctype html><meta charset=utf-8><style>{k5.CSS.replace('FONTURL', k.FONT.as_uri())}{EXTRA_CSS}</style>"
            f"{body}<script>{consts}{JS}</script>")


HELPERS = JS[:JS.index("const HIT")]

SLIDE_JS = HELPERS + """
// photo drifts so no slide sits still
const z=IDX%2?1.07-0.07*io(p(0,D)):1+0.07*io(p(0,D));
$('#pw').style.transformOrigin='50% 45%';$('#pw').style.transform=`scale(${z}) translateX(${(IDX%2?-1:1)*(1-io(p(0,D)))*14}px)`;
// story bar at the top: earlier photos full, this one filling
document.querySelectorAll('.pg b').forEach((e,i)=>{e.style.width=(i<IDX?100:i==IDX?100*p(0,D):0)+'%';});
// story lines pull in one after another, each wiping open
document.querySelectorAll('.st').forEach((e,i)=>{const b=p(0.45+i*0.42,0.85+i*0.42), o=out5(b);
  e.style.opacity=cl(b*6);e.style.transform=`translateX(${-(1-back(b))*420}px) skewX(-12deg)`;e.style.clipPath=`inset(-20px ${100-o*100}% -20px -20px)`;});
let a=out3(p(0.35,0.7)); $('#count').style.transform=`translateY(${-(1-a)*120}px) skewX(-12deg)`;
a=out3(p(0.4,0.75)); $('#kick').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
// headline: words punch up one by one
document.querySelectorAll('.w').forEach((e,i)=>{const b=p(0.55+i*0.11,0.95+i*0.11);
  e.style.opacity=cl(b*5);e.style.transform=`translateY(${(1-back(b))*70}px) skewX(${-18*(1-out3(b))}deg)`;});
a=p(0.8,1.25); $('#sp').style.opacity=cl(a*5);$('#sp').style.transform=`translateX(${(1-back(a))*520}px) skewX(-12deg)`;
const pu=p(1.7,2.3); $('#ph').style.transform=`scale(${1+0.07*Math.sin(pu*Math.PI)})`;
"""

END_JS = HELPERS + """
['#b1','#b2','#b3'].forEach((s,i)=>{const b=out5(p(0.15+i*0.09,0.7+i*0.09));$(s).style.clipPath=`inset(0 ${100-b*100}% 0 0)`;});
document.querySelectorAll('.pg b').forEach((e,i)=>{e.style.width=(i<IDX?100:i==IDX?100*p(0,D):0)+'%';});
let a=p(0.25,0.7); $('#logo').style.transform=`translateY(${-(1-back(a))*170}px)`;
a=p(0.45,0.95); $('#yr').style.transform=`translateX(${(1-back(a))*640}px) skewX(-12deg)`;
// CALL US falls in and fans out into its trail
const ecs=[...document.querySelectorAll('.ec')], n=ecs.length;
const fan=out3(p(1.0,1.6))*(1+0.16*Math.sin(Math.max(0,t-1.6)*2.2));
ecs.forEach((e,i)=>{const j=n-1-i, b=p(0.4+j*0.06,0.95+j*0.06);
  e.style.opacity=cl(b*7);e.style.left=(-e.dataset.x*fan)+'px';e.style.transform=`translateY(${-(1-bounce(b))*520}px) skewX(-11deg)`;});
// phone block races in, digits tick on one by one, then it rings
a=p(0.95,1.45); $('#eph').style.opacity=cl(a*5);
const ringT=t-2.05, shake=ringT>0&&ringT<0.9?Math.sin(ringT*52)*2.2*(1-ringT/0.9):0;
$('#eph').style.transform=`translateX(${-(1-back(a))*900}px) rotate(${shake}deg) skewX(${-12-20*(1-out3(a))}deg) scale(${1+0.035*Math.sin(Math.max(0,t-3.2)*3.4)})`;
document.querySelectorAll('.dg').forEach((e,i)=>{const b=p(1.3+i*0.055,1.5+i*0.055);e.style.opacity=cl(b*3);e.style.transform=`translateY(${(1-back(b))*46}px)`;});
const box=$('#eph').getBoundingClientRect?[$('#eph').offsetWidth,$('#eph').offsetHeight]:[900,170];
['#r1','#r2'].forEach((s,i)=>{const b=p(2.05+i*0.32,2.95+i*0.32);const e=$(s);e.style.width=box[0]+'px';e.style.height=box[1]+'px';
  e.style.opacity=b>0&&b<1?(1-b)*0.9:0;e.style.transform=`skewX(-12deg) scale(${1+0.16*out3(b)},${1+0.5*out3(b)})`;});
a=p(3.6,4.4); $('#shine').style.transform=`translateX(${-150+a*1200}px) skewX(-24deg)`;$('#shine').style.opacity=a>0&&a<1?1:0;
// email from the right, address from the left
a=p(1.75,2.25); $('#em').style.opacity=cl(a*5);$('#em').style.transform=`translateX(${(1-back(a))*900}px) skewX(-12deg)`;
a=p(2.15,2.65); $('#adr').style.opacity=cl(a*5);$('#adr').style.transform=`translateX(${-(1-back(a))*900}px) skewX(-12deg)`;
a=out3(p(2.6,3.1)); $('#eline').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
a=out3(p(2.85,3.35)); $('#eline2').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
a=out3(p(0.6,1.1)); $('#ebot').style.transform=`translateY(${(1-a)*110}px)`;
"""


def bars(n):
    return '<div class="pg">' + "<div><b></b></div>" * n + "</div>"


def anim_page(body, js, idx, dur, n):
    body = body[:body.rindex("</div>")] + bars(n) + "</div>"
    return (f"<!doctype html><meta charset=utf-8><style>{k5.CSS.replace('FONTURL', k.FONT.as_uri())}</style>"
            f"{body}<script>const IDX={idx},D={dur};{js}</script>")


def render_clip(html_text, dur, dst):
    """Render one animated page to an mp4, frame by frame (same method as the hero)."""
    with tempfile.TemporaryDirectory() as td:
        html = Path(td) / "anim.html"
        html.write_text(html_text)
        n = int(v3.FPS * dur)
        def run(ch):
            for i in ch:
                v1.shot((html, i, td))
        with ThreadPoolExecutor(v3.WORKERS) as ex:
            list(ex.map(run, [list(range(w, n, v3.WORKERS)) for w in range(v3.WORKERS)]))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(v3.FPS), "-i", f"{td}/f%04d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", str(dst)], check=True)
    print(dst.name, n, "frames")


def story_clips(cfg, srcdir, work, only=None):
    """Animated clip per photo card plus the Call us end card. Returns [(path, seconds)]."""
    car, slides = cfg["car"], [(n, c) for n, c in enumerate(cfg["cards"], 1) if not c.get("hero")]
    total, nseg, clips = len(cfg["cards"]), len(slides) + 1, []
    for i, (n, c) in enumerate(slides):
        d = SLIDE_DUR[i % len(SLIDE_DUR)]
        clips.append((anim_page(k5.slide_body(car, c, srcdir / c["file"], n, total), SLIDE_JS, i, d, nseg), d, work / f"s{i:02d}.mp4"))
    clips.append((anim_page(k5.end_body(car), END_JS, nseg - 1, END_DUR, nseg), END_DUR, work / "end.mp4"))
    if only is not None:
        return clips
    for html, d, dst in clips:
        render_clip(html, d, dst)
    return [(dst, d) for _, d, dst in clips]


def join(hero, clips, dst):
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(hero)]
    f = "[0:v]fps=30,format=yuv420p,setsar=1[v0];"
    for i, (path, _) in enumerate(clips):
        cmd += ["-i", str(path)]
        f += f"[{i+1}:v]fps=30,format=yuv420p,setsar=1[v{i+1}];"
    cur, tot = "v0", v3.DUR
    for i, (_, d) in enumerate(clips):
        off = tot - v4.T
        f += f"[{cur}][v{i+1}]xfade=transition={v4.TRANS[i % len(v4.TRANS)]}:duration={v4.T}:offset={off:.3f}[x{i+1}];"
        cur, tot = f"x{i+1}", off + d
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
    if args and args[0] == "storypreview":          # storypreview <clip index> <times...>
        html_text = story_clips(cfg, srcdir, out, only=True)[int(args[1])][0]
        with tempfile.TemporaryDirectory() as td:
            html = Path(td) / "anim.html"
            html.write_text(html_text)
            for s in args[2:]:
                v1.shot((html, round(float(s) * v3.FPS), td)).rename(out.parent / f"_preview_{args[1]}_{float(s):04.1f}.png")
        return
    reuse = "--reuse-hero" in args and (out / "01_hero_animated.mp4").exists()
    args = [a for a in args if a != "--reuse-hero"]
    if not reuse:
        v3.hero_video(car, c, srcdir, out)
    with tempfile.TemporaryDirectory() as work:
        clips = story_clips(cfg, srcdir, Path(work))
        vid, length = join(out / "01_hero_animated.mp4", clips, out / "10_carousel_animated.mp4")
    if args:
        rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
        name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
        v3.add_music(vid, length, Path(args[0]).resolve(), out / f"{name} - Reel with music.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
