#!/opt/miniconda3/bin/python -I
"""Car sale reel for the v5 "speed" cards: the car drops into the empty studio (squash, dust, floor
ring), racing stripes shoot across, the outlined model name falls in behind the car and fans out
into a motion-echo trail, then the slanted base, price, chevrons and spec chips race in.

Needs on the hero card in cards.json: "cutout" and "plate" (empty-room photo matching the hero).
Run car_sale_cards_v5.py first.

  car_sale_reel_v5.py "Cars/<folder>" [music file]
  car_sale_reel_v5.py "Cars/<folder>" preview 0.9 1.6 2.4      (check frames only)
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_cards_v5 as k5
import car_sale_reel_v3 as v3
import car_sale_reel_v4 as v4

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
    vid, length = v4.carousel(cfg, out)
    if args:
        rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
        name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
        v3.add_music(vid, length, Path(args[0]).resolve(), out / f"{name} - Reel with music.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
