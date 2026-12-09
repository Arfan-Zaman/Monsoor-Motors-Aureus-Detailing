#!/opt/miniconda3/bin/python -I
"""Animated hero sale card, design 2 (10 Dec 2026): same card layout as car_sale_cards.py,
with two ribbons of bold facts running behind the car for the whole clip, big fact words
that punch in before the title, and a price that counts up.

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_card_video_v2.py "Cars/<car folder>" [seconds ...]

cards.json "car" needs, besides the usual fields:
  "ribbon":  facts for the orange ribbon      "ribbon2": facts for the navy ribbon
  "punch":   one to three big facts shown before the title
Give seconds after the folder for preview stills instead of the video.
Output: <out>/01_hero_animated.mp4 (1080x1350, 30 fps, 8 s, silent). Same render engine as
car_sale_card_video.py (headless Chrome per frame, then ffmpeg).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards as k
import car_sale_card_video as v1

EXTRA_CSS = """
.layer{position:absolute;left:0;top:0;width:1080px;height:1350px}
.rib{position:absolute;left:-260px;width:1600px;overflow:hidden;white-space:nowrap;font-weight:900;font-style:italic;line-height:1}
.rib .tr{display:inline-block;white-space:nowrap}
.rib .tr span{display:inline-block}
#r1{top:430px;height:74px;background:#FF5F15;color:#fff;font-size:40px;padding-top:17px;transform:rotate(-13deg);box-shadow:0 10px 26px rgba(15,39,71,.28)}
#r1 i{color:#0F2747;font-style:normal;margin:0 22px}
#r2{top:385px;height:104px;background:#0F2747;color:#F7F5F2;font-size:58px;padding-top:23px;transform:rotate(9deg);box-shadow:0 10px 26px rgba(15,39,71,.28)}
#r2 i{color:#FF5F15;font-style:normal;margin:0 26px}
.punch{position:absolute;right:44px;top:70px;width:640px;text-align:right;color:#0F2747;font-weight:900;font-style:italic;
  font-size:118px;line-height:.95;letter-spacing:-3px;opacity:0;transform-origin:100% 50%}
.punch span{border-bottom:10px solid #FF5F15}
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
const z=1+0.04*io(p(0,8));
for(const s of ['#bg','#cut']){$(s).style.transformOrigin='540px 700px';$(s).style.transform=`translateY(${SHIFT}px) scale(${z})`;}
$('#bg2').style.transformOrigin='540px 700px';$('#bg2').style.transform=`translateY(${SHIFT}px) scale(${z}) translateY(1299px) scaleY(-1)`;
// ribbons: unroll, then keep running behind the car until the end
function rib(id,start,dir,speed){
  const r=$(id), tr=r.querySelector('.tr'), w=tr.querySelector('span').offsetWidth;
  const a=io(p(start,start+0.9));
  r.style.clipPath=dir>0?`inset(0 ${(1-a)*100}% 0 0)`:`inset(0 0 0 ${(1-a)*100}%)`;
  const x=(t*speed)%w;
  tr.style.transform=`translateX(${dir>0?-x:-(w-x)}px)`;
}
rib('#r2',0.25,-1,95); rib('#r1',0.45,1,150);
// logo panel from the left
let a=out3(p(0.15,0.85)); for(const s of ['#lg1','#lg2']) tf(s,`translateX(${-470*(1-a)}px)`);
// big facts punch in one after another, then make way for the title
const P=document.querySelectorAll('.punch'), P0=0.9, PD=0.62;
P.forEach((e,i)=>{const s=P0+i*PD, b=p(s,s+0.22), o=p(s+PD-0.14,s+PD);
  e.style.opacity=cl(b*3)*(1-o);
  e.style.transform=`translateY(${-o*70}px) scale(${1.45-0.45*out3(b)}) rotate(${-2+2*out3(b)}deg)`;});
const T0=P0+P.length*PD;
a=back(p(T0,T0+0.8)); tf('#l1',`translateY(${(1-a)*330}px)`); op('#l1',cl(p(T0,T0+0.2)));
a=back(p(T0+0.18,T0+1.0)); tf('#l2',`translateY(${(1-a)*330}px)`); op('#l2',cl(p(T0+0.18,T0+0.38)));
a=out3(p(T0+0.7,T0+1.3)); tf('#band',`translate(${-(1-a)*300}px,${(1-a)*130}px)`); op('#band',cl(p(T0+0.7,T0+0.9)));
// price flag drops in and counts up
const Q=T0+1.2;
a=back(p(Q,Q+0.75)); tf('#price',`translate(${-(1-a)*220}px,${-(1-a)*190}px)`); op('#price',cl(p(Q,Q+0.2)));
const full=$('#amt').dataset.v, n=parseInt(full.replace(/[^0-9]/g,''))||0, c=out3(p(Q+0.2,Q+1.1));
$('#amt').textContent=c>=1?full:'$'+Math.round(n*c).toLocaleString('en-AU');
a=p(Q+1.9,Q+2.7); tf('#shine',`translateX(${-150+a*900}px) skewX(-24deg)`); op('#shine',a>0&&a<1?1:0);
// bottom panels rise, icons pop one by one
const B=Q+0.5;
a=out3(p(B,B+0.7)); tf('#feat',`translateY(${(1-a)*360}px)`);
a=out3(p(B+0.15,B+0.85)); tf('#model',`translateY(${(1-a)*260}px)`);
a=out3(p(B+0.3,B+1.0)); tf('#foot',`translateY(${(1-a)*160}px)`);
document.querySelectorAll('#feat .f').forEach((e,i)=>{const b=p(B+0.7+i*0.13,B+1.15+i*0.13);
  e.style.opacity=cl(b*2);e.style.transform=`translateY(${(1-out3(b))*26}px) scale(${0.8+0.2*back(b)})`;});
"""


def track(items):
    one = "".join(f"{x.upper()}<i>◆</i>" for x in items)
    reps = max(2, 3600 // max(1, sum(len(x) for x in items) * 26) + 2)
    return f'<div class="tr">{"".join(f"<span>{one}</span>" for _ in range(reps))}</div>'


def page(car, c, src, cut):
    shift = c.get("shift", 0)
    feats = "".join(f'<div class="f">{k.ICONS[i]}{t}</div>' for i, t in car["features"])
    note = f'<div class="note">{car["price_note"]}</div>' if car.get("price_note") else ""
    word = car["model"].upper()
    foot = k.FOOT.replace('<div class="foot">', '<div class="foot" id="foot">', 1)
    r1 = car.get("ribbon") or [car["tagline"], car["price"]]
    r2 = car.get("ribbon2") or [f"{car['year']} {car['model_full']}", car["price"]]
    punch = "".join(f'<div class="punch" style="font-size:{min(118, int(900 / max(len(x), 1)))}px"><span>{x.upper()}</span></div>'
                    for x in car.get("punch", []))
    return f"""<!doctype html><meta charset=utf-8><style>{k.CSS % {"font": k.FONT.as_uri()}}{EXTRA_CSS}</style>
<div class="card">
<img class="photo" id="bg" src="{src.as_uri()}"><img class="photo" id="bg2" src="{src.as_uri()}">
<div class="layer" id="behind">
 <div class="rib" id="r2">{track(r2)}</div>
 <div class="rib" id="r1">{track(r1)}</div>
 {punch}
 <div class="title"><div class="l1" id="l1">{car['year']} {car['make'].upper()}</div><div class="l2" id="l2" style="font-size:{min(128, int(780 / max(len(word), 1)))}px"><span>{word}</span></div></div>
 <div class="band" id="band">{car['tagline'].upper()}</div>
 <div class="price" id="price" style="bottom:{106 + 84 + 150 + 14}px"><div class="only">ONLY</div><div class="amt" id="amt" data-v="{car['price']}">{car['price']}</div>{note}<div class="shine" id="shine"></div></div>
</div>
<img class="photo" id="cut" src="{cut.as_uri()}">
<div class="layer" id="front">
 <div class="logoedge" id="lg1"></div><div class="logo" id="lg2"><img src="{k.LOGO.as_uri()}"><div class="svc">{car['services']}</div></div>
 <div class="feat" id="feat" style="bottom:{106 + 84}px">{feats}</div>
 <div class="model" id="model" style="bottom:106px"><div class="yr">{car['year']}</div><div class="nm">{car['make'].upper()} {car['model_full'].upper()}</div><div class="sp">{car['spec']}</div></div>
 {foot}
</div></div><script>const SHIFT={shift};{JS}</script>"""


if __name__ == "__main__":
    v1.page = page  # same renderer, new page
    v1.main(sys.argv[1], sys.argv[2:] or None)
