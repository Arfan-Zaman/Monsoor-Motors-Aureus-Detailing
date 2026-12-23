#!/opt/miniconda3/bin/python -I
"""Animated reel for the v8 "Editorial" sale cards (1080x1350, 30 fps).

Usage:
  car_sale_reel_v8.py "Cars/<folder>"                 silent reel
  car_sale_reel_v8.py "Cars/<folder>" <music file>    reel with music and sound effects
  car_sale_reel_v8.py "Cars/<folder>" preview <clip index> <times...>   check frames (clip 0 = hero)
      preview frames go to $REEL_PREVIEW_DIR if set, else the car folder

Hero: slow push-in on the studio photo, the name rises from behind the car, the price counts up, the phone
pill slides in and the spec chips pop one by one. Photo cards drift slowly while the headline rises word by
word. Ends on the Call Us card with the phone digits landing one at a time. No flashes, no zoom punches.
Sound effects (CC0) come from "<folder>/Music/sfx/": whoosh, thud, chching. Missing files are skipped.
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v8 as k8
import car_sale_reel_v3 as v3
import car_sale_reel_v5 as r5
import car_sale_reel_v7 as r7
import car_sale_card_video as v1

HERO_DUR, END_DUR = 6.4, 4.8
SLIDE_DUR = [2.7, 2.5, 2.9, 2.6, 3.0, 2.7, 3.1, 2.6]   # not metronomic
B_NAME, B_PRICE, B_CALL = 1.5, 3.5, 3.7

HELPERS = """
const t=parseFloat(location.hash.slice(1)||'0'), $=(s)=>document.querySelector(s), $$=(s)=>[...document.querySelectorAll(s)];
const cl=(x)=>Math.max(0,Math.min(1,x)), p=(a,b)=>cl((t-a)/(b-a));
const out3=(x)=>1-Math.pow(1-x,3), out5=(x)=>1-Math.pow(1-x,5);
const back=(x)=>{const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const io=(x)=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const num=(el,a)=>{const n=parseInt(el.dataset.v.replace(/\\D/g,''));el.textContent='$'+Math.round(n*a).toLocaleString('en-AU');};
const bars=()=>$$('.pg b').forEach((e,i)=>{e.style.width=(i<IDX?100:i==IDX?100*p(0,D):0)+'%';});
"""

HERO_JS = HELPERS + f"""
const BN={B_NAME},BP={B_PRICE},BC={B_CALL};
$('#stage').style.transformOrigin='50% 22%';$('#stage').style.transform=`scale(${{1+0.045*io(p(0,D))}})`;
let a=p(0.1,0.6); $('#logo').style.opacity=a;$('#logo').style.transform=`translateY(${{-(1-out3(a))*30}}px)`;
a=p(0.25,0.75); $('#yr').style.opacity=a;$('#yr').style.transform=`translateY(${{-(1-out3(a))*30}}px)`;
a=p(0.55,BN); $('#name').style.opacity=cl(a*2.5);$('#name').style.transform=`translateY(${{(1-out5(a))*330}}px)`;
a=out3(p(2.2,2.6)); $('#kick').style.clipPath=`inset(0 ${{100-a*100}}% 0 0)`;
a=p(2.35,2.75); $('#amt').style.opacity=cl(a*3);$('#amt').style.transformOrigin='0 70%';
$('#amt').style.transform=`translateY(${{(1-out3(a))*40}}px) scale(${{1+0.035*Math.sin(p(BP,BP+0.4)*Math.PI)}})`;
num($('#amt'),out3(p(2.4,BP)));
a=p(BC,BC+0.5); $('#call').style.opacity=cl(a*4);$('#call').style.transform=`translateX(${{(1-out5(a))*160}}px)`;
$$('.chip').forEach((e,i)=>{{const b=p(4.2+i*0.16,4.55+i*0.16);e.style.opacity=cl(b*4);e.style.transform=`translateY(${{(1-back(b))*34}}px)`;}});
a=p(5.0,5.5); $('#foot').style.opacity=a*0.6;
"""

SLIDE_JS = HELPERS + """
bars();
const z=IDX%2?1.07-0.06*io(p(0,D)):1+0.06*io(p(0,D));
$('#pw').style.transformOrigin='50% 45%';$('#pw').style.transform=`scale(${z}) translateX(${(IDX%2?-1:1)*(1-io(p(0,D)))*12}px)`;
let a=out3(p(0.35,0.75)); $('#kick').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
const s=$('#small'); if(s){a=p(0.5,0.9);s.style.opacity=a;s.style.transform=`translateY(${(1-out3(a))*24}px)`;}
$('#hl').style.clipPath='inset(-10% -5% -6% -5%)';
$$('.w').forEach((e,i)=>{const b=p(0.6+i*0.12,1.05+i*0.12);e.style.opacity=cl(b*4);e.style.transform=`translateY(${(1-out5(b))*90}px)`;});
a=p(1.0,1.4); $('#sp').style.opacity=cl(a*4);$('#sp').style.transformOrigin='100% 50%';$('#sp').style.transform=`scale(${0.7+0.3*back(a)})`;
"""

END_JS = HELPERS + """
bars();
let a=p(0.2,0.7); $('#logo').style.opacity=a;$('#logo').style.transform=`translateY(${-(1-out3(a))*50}px)`;
a=out3(p(0.6,1.0)); $('#kick').style.opacity=a;
$$('.dg').forEach((e,i)=>{const b=p(0.8+i*0.05,1.15+i*0.05);e.style.opacity=cl(b*4);e.style.transform=`translateY(${(1-back(b))*80}px)`;});
a=out3(p(1.5,2.0)); $('#eline').style.clipPath=`inset(0 ${50-a*50}% 0 ${50-a*50}%)`;
a=p(1.8,2.3); $('#ecar').style.opacity=a;$('#ecar').style.transform=`translateY(${(1-out3(a))*24}px)`;$('#enote').style.opacity=a*0.7;
$$('.sv').forEach((e,i)=>{const b=p(2.2+i*0.14,2.55+i*0.14);e.style.opacity=cl(b*4);e.style.transform=`translateY(${(1-back(b))*30}px)`;});
a=p(2.8,3.3); $('#adr').style.opacity=a;$('#em').style.opacity=p(3.0,3.5);$('#lic').style.opacity=p(3.2,3.7)*0.6;
$('#eph').style.transformOrigin='50% 60%';$('#eph').style.transform=`scale(${1+0.02*Math.sin(Math.max(0,t-3.2)*3.2)})`;
"""


def page(body, js, idx, dur, n, bars=True):
    if bars:
        body = body[:body.rindex("</div>")] + r5.bars(n) + "</div>"
    return k8.page(body, f"<script>const IDX={idx},D={dur};{js}</script>")


def clips(cfg, srcdir, work):
    """[(html, seconds, path)] for the hero, every photo card and the Call Us card."""
    car = cfg["car"]
    hero = next(x for x in cfg["cards"] if x.get("hero"))
    slides = [(n, c) for n, c in enumerate(cfg["cards"], 1) if not c.get("hero")]
    total, nseg = len(cfg["cards"]) + 1, len(slides) + 1
    out = [(page(k8.hero_body(car, hero, srcdir / hero["file"], srcdir / hero["cutout"]), HERO_JS, 0, HERO_DUR, nseg, bars=False),
            HERO_DUR, work / "hero.mp4")]
    for i, (n, c) in enumerate(slides):
        d = SLIDE_DUR[i % len(SLIDE_DUR)]
        out.append((page(k8.slide_body(car, c, srcdir / c["file"], n, total), SLIDE_JS, i, d, nseg), d, work / f"s{i:02d}.mp4"))
    out.append((page(k8.end_body(car), END_JS, nseg - 1, END_DUR, nseg), END_DUR, work / "end.mp4"))
    return out


def add_sound(video, length, starts, music, sfxdir, dst):
    """Music under, sound effects on the beats, levelled to -14 LUFS."""
    cues = [("whoosh", 0.55, 0.45), ("thud", B_NAME - 0.12, 0.8), ("chching", B_PRICE - 0.1, 0.55)]
    cues += [("whoosh", s - 0.05, 0.5) for s in starts[1:]]
    cues += [("thud", starts[-1] + 1.3, 0.6)]
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(music)]
    f = (f"[1:a]atrim=0:{length:.3f},aformat=sample_rates=48000:channel_layouts=stereo,volume=0.5,"
         f"afade=t=in:d=0.3,afade=t=out:st={length - 1.6:.2f}:d=1.6[m];")
    labels, n = ["[m]"], 2
    for name, at, vol in cues:
        src = next((p for p in (sfxdir / f"{name}.mp3", sfxdir / f"{name}.wav") if p.exists()), None)
        if not src:
            continue
        cmd += ["-i", str(src)]
        f += f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},adelay={int(max(at, 0) * 1000)}:all=1[s{n}];"
        labels.append(f"[s{n}]"); n += 1
    f += f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{length:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false[a]"
    cmd += ["-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-t", f"{length:.3f}", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    print(dst.name, f"({len(labels) - 1} sound effects)")


def main(folder, args):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    srcdir = folder / cfg.get("source", "Generated")
    out = folder / cfg.get("out", "Final - Ready to Post")
    if args and args[0] == "preview":
        html_text = clips(cfg, srcdir, out)[int(args[1])][0]
        dest = Path(os.environ.get("REEL_PREVIEW_DIR", folder))
        with tempfile.TemporaryDirectory() as td:
            html = Path(td) / "anim.html"
            html.write_text(html_text)
            for s in args[2:]:
                v1.shot((html, round(float(s) * v3.FPS), td)).rename(dest / f"_preview_{args[1]}_{float(s):04.1f}.png")
        return
    n = len(cfg["cards"]) + 2
    with tempfile.TemporaryDirectory() as work:
        parts = clips(cfg, srcdir, Path(work))
        for html, d, dst in parts:
            r5.render_clip(html, d, dst)
        vid, length, starts = r7.join([(dst, d) for _, d, dst in parts], out / f"{n:02d}_carousel_animated.mp4")
    if args:
        rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
        name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
        add_sound(vid, length, starts, Path(args[0]).resolve(), folder / "Music" / "sfx", out / f"{name} - Reel with music.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
