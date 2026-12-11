#!/opt/miniconda3/bin/python -I
"""Animated reel for the v7 "tacho" sale cards (1080x1350, 30 fps).

Usage:
  car_sale_reel_v7.py "Cars/<folder>"                 silent reel
  car_sale_reel_v7.py "Cars/<folder>" <music file>    reel with music and sound effects
  car_sale_reel_v7.py "Cars/<folder>" preview <clip index> <times...>   check frames (clip 0 = hero)

Hero: the tacho dial revs up tick by tick, the model name lands, the car drives in, the price counts up,
then phone and specs arrive. Each photo card drifts while its headline and price come in; the photos
change with quick wipes. Ends on the Call Us card.
Sound effects: put CC0 files named rev.mp3, whoosh.mp3, thud.mp3 and chching.mp3 in "<folder>/Music/sfx/".
They are placed on the animation beats (dial, name, car, price, every photo change). Missing files are skipped.
Final mix is levelled to -14 LUFS.
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_cards_v5 as k5
import car_sale_cards_v7 as k7
import car_sale_reel_v3 as v3
import car_sale_reel_v4 as v4
import car_sale_reel_v5 as r5
import car_sale_card_video as v1

HERO_DUR, END_DUR = 6.6, 5.0
SLIDE_DUR = r5.SLIDE_DUR
HELPERS = r5.HELPERS
# beats inside the hero, in seconds (also where the sound effects land)
B_DIAL, B_NAME, B_CAR, B_PRICE = 0.25, 1.25, 1.55, 3.45

HERO_JS = HELPERS + f"""
const BD={B_DIAL},BN={B_NAME},BC={B_CAR},BP={B_PRICE};
$('#card').style.transformOrigin='50% 46%';$('#card').style.transform=`scale(${{1+0.035*io(p(0,D))}})`;
// dial revs up tick by tick, then settles with a small flick back
document.querySelectorAll('.tk').forEach((e)=>{{const i=+e.dataset.i, b=p(BD+i*0.011,BD+0.07+i*0.011);
  e.style.opacity=cl(b*3);e.style.transform=e.style.transform.replace(/ scaleX\\([^)]*\\)/,'')+` scaleX(${{0.2+0.8*back(b)}})`;}});
let a=p(0.05,0.5); $('#logo').style.opacity=a;$('#logo').style.transform=`translateY(${{-(1-out3(a))*40}}px)`;
a=p(0.15,0.6); $('#yr').style.opacity=a;$('#yr').style.transform=`translateY(${{-(1-out3(a))*40}}px)`;
// model name lands
a=p(BN-0.3,BN); $('#name').style.opacity=cl(a*4);$('#name').style.transform=`scale(${{1.9-0.9*out5(a)}})`;
const u=t-BN; if(u>0&&u<0.4)$('#name').style.transform=`scale(${{1+0.03*Math.sin(u*40)*(1-u/0.4)}})`;
// car drives in from the left and settles on its springs
a=p(BC,BC+0.85); const sx=-(1-out5(a))*1500, w=t-(BC+0.6);
const rock=w>0&&w<0.6?Math.sin(w*20)*0.5*(1-w/0.6):0;
$('#carw').style.transformOrigin='50% 66%';$('#carw').style.transform=`translateX(${{sx}}px) rotate(${{rock}}deg)`;
$('#shadow').style.opacity=out3(p(BC+0.3,BC+0.9));$('#shadow').style.transform=`translateX(${{sx}}px)`;
// price counts up
a=out3(p(2.45,2.85)); $('#kick').style.clipPath=`inset(0 ${{100-a*100}}% 0 0)`;
a=p(2.55,2.9); $('#amt').style.opacity=cl(a*3);$('#amt').style.transform=`translateY(${{(1-out3(a))*50}}px) scale(${{1+0.06*Math.sin(p(BP,BP+0.35)*Math.PI)}})`;$('#amt').style.transformOrigin='0 60%';
num($('#amt'),out3(p(2.6,BP)));
a=p(BP,BP+0.3); $('#note').style.opacity=a;
a=p(3.3,3.75); $('#call').style.opacity=a;$('#call').style.transform=`translateX(${{(1-out5(a))*120}}px)`;
a=out3(p(3.6,4.3)); $('#road').style.clipPath=`inset(-4px ${{100-a*100}}% -4px 0)`;
document.querySelectorAll('.sp7 > div').forEach((e,i)=>{{const b=p(3.9+i*0.14,4.3+i*0.14);
  e.style.opacity=cl(b*4);e.style.transform=`translateY(${{(1-back(b))*46}}px)`;}});
a=p(4.6,5.1); $('#foot').style.opacity=a;
"""

SLIDE_JS = HELPERS + """
const z=IDX%2?1.08-0.07*io(p(0,D)):1+0.07*io(p(0,D));
$('#pw').style.transformOrigin='50% 40%';$('#pw').style.transform=`scale(${z}) translateX(${(IDX%2?-1:1)*(1-io(p(0,D)))*14}px)`;
document.querySelectorAll('.pg b').forEach((e,i)=>{e.style.width=(i<IDX?100:i==IDX?100*p(0,D):0)+'%';});
document.querySelectorAll('.st').forEach((e,i)=>{const b=p(0.45+i*0.42,0.85+i*0.42);
  e.style.opacity=cl(b*6);e.style.transform=`translateX(${-(1-back(b))*420}px)`;});
let a=out3(p(0.3,0.65)); $('#count').style.opacity=a;$('#count').style.transform=`translateY(${-(1-a)*60}px)`;
a=out3(p(0.4,0.75)); $('#kick').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
document.querySelectorAll('.w').forEach((e,i)=>{const b=p(0.5+i*0.11,0.9+i*0.11);
  e.style.opacity=cl(b*5);e.style.transform=`translateY(${(1-back(b))*70}px)`;});
a=p(0.8,1.2); $('#sp').style.opacity=cl(a*5);$('#sp').style.transformOrigin='100% 50%';$('#sp').style.transform=`scale(${0.6+0.4*back(a)})`;
const pu=p(1.7,2.3); $('#ph').style.transform=`scale(${1+0.07*Math.sin(pu*Math.PI)})`;
"""

END_JS = HELPERS + """
document.querySelectorAll('.pg b').forEach((e,i)=>{e.style.width=(i<IDX?100:i==IDX?100*p(0,D):0)+'%';});
let a=p(0.2,0.65); $('#logo').style.opacity=a;$('#logo').style.transform=`translateY(${-(1-out3(a))*60}px)`;
a=p(0.35,0.8); $('#yr').style.opacity=a;$('#yr').style.transform=`translateY(${-(1-out3(a))*60}px)`;
const ecs=[...document.querySelectorAll('.ec')], m=ecs[ecs.length-1];
a=p(0.4,0.8); m.style.opacity=cl(a*4);m.style.transform=`scale(${1.8-0.8*out5(a)})`;
a=p(0.95,1.45); $('#eph').style.opacity=cl(a*5);
const ringT=t-2.05, shake=ringT>0&&ringT<0.9?Math.sin(ringT*52)*1.8*(1-ringT/0.9):0;
$('#eph').style.transform=`translateX(${-(1-back(a))*900}px) rotate(${shake}deg) scale(${1+0.03*Math.sin(Math.max(0,t-3.2)*3.4)})`;
document.querySelectorAll('.dg').forEach((e,i)=>{const b=p(1.3+i*0.055,1.5+i*0.055);e.style.opacity=cl(b*3);e.style.transform=`translateY(${(1-back(b))*46}px)`;});
['#r1','#r2'].forEach((s,i)=>{const b=p(2.05+i*0.32,2.95+i*0.32);const e=$(s);e.style.width=$('#eph').offsetWidth+'px';e.style.height=$('#eph').offsetHeight+'px';
  e.style.opacity=b>0&&b<1?(1-b)*0.9:0;e.style.transform=`scale(${1+0.12*out3(b)},${1+0.4*out3(b)})`;});
$('#shine').style.opacity=0;
a=p(1.75,2.25); $('#em').style.opacity=cl(a*5);$('#em').style.transform=`translateX(${(1-back(a))*900}px)`;
a=p(2.15,2.65); $('#adr').style.opacity=cl(a*5);$('#adr').style.transform=`translateX(${-(1-back(a))*900}px)`;
a=out3(p(2.6,3.1)); $('#eline').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
a=out3(p(2.85,3.35)); $('#eline2').style.clipPath=`inset(0 ${100-a*100}% 0 0)`;
a=out3(p(0.6,1.1)); $('#ebot').style.transform=`translateY(${(1-a)*110}px)`;
"""


def page(body, js, idx, dur, n, bars=True):
    if bars:
        body = body[:body.rindex("</div>")] + r5.bars(n) + "</div>"
    return (f"<!doctype html><meta charset=utf-8><style>{k7.CSS.replace('FONTURL', k.FONT.as_uri())}</style>"
            f"{body}<script>const IDX={idx},D={dur};{js}</script>")


def clips(cfg, srcdir, work):
    """[(html, seconds, path)] for the hero, every photo card and the Call Us card."""
    car = cfg["car"]
    hero = next(x for x in cfg["cards"] if x.get("hero"))
    slides = [(n, c) for n, c in enumerate(cfg["cards"], 1) if not c.get("hero")]
    total, nseg = len(cfg["cards"]), len(slides) + 1
    out = [(page(k7.hero_body(car, hero, srcdir / hero["file"], srcdir / hero["cutout"]), HERO_JS, 0, HERO_DUR, nseg, bars=False),
            HERO_DUR, work / "hero.mp4")]
    for i, (n, c) in enumerate(slides):
        d = SLIDE_DUR[i % len(SLIDE_DUR)]
        out.append((page(k5.slide_body(car, c, srcdir / c["file"], n, total), SLIDE_JS, i, d, nseg), d, work / f"s{i:02d}.mp4"))
    out.append((page(k7.end_body(car), END_JS, nseg - 1, END_DUR, nseg), END_DUR, work / "end.mp4"))
    return out


def join(parts, dst):
    """Cross the clips with quick wipes. Returns (path, total seconds, [start time of each clip])."""
    cmd, f = ["ffmpeg", "-v", "error", "-y"], ""
    for i, (path, _) in enumerate(parts):
        cmd += ["-i", str(path)]
        f += f"[{i}:v]fps=30,format=yuv420p,setsar=1[v{i}];"
    cur, tot, starts = "v0", parts[0][1], [0.0]
    for i, (_, d) in enumerate(parts[1:], 1):
        off = tot - v4.T
        f += f"[{cur}][v{i}]xfade=transition={v4.TRANS[(i - 1) % len(v4.TRANS)]}:duration={v4.T}:offset={off:.3f}[x{i}];"
        cur, tot = f"x{i}", off + d
        starts.append(off)
    cmd += ["-filter_complex", f.rstrip(";"), "-map", f"[{cur}]", "-t", f"{tot:.3f}", "-c:v", "libx264", "-crf", "17",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    print(dst.name, f"{tot:.1f}s")
    return dst, tot, starts


def add_sound(video, length, starts, music, sfxdir, dst):
    """Music under, sound effects on the beats, levelled to -14 LUFS."""
    cues = [("rev", B_DIAL, 0.55), ("thud", B_NAME - 0.03, 0.9), ("whoosh", B_CAR, 0.8), ("chching", B_PRICE - 0.1, 0.6)]
    cues += [("whoosh", s - 0.05, 0.6) for s in starts[1:]]
    cues += [("thud", starts[-1] + 0.78, 0.7)]
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(music)]
    f = (f"[1:a]atrim=0:{length:.3f},aformat=sample_rates=48000:channel_layouts=stereo,volume=0.5,"
         f"afade=t=in:d=0.3,afade=t=out:st={length - 1.6:.2f}:d=1.6[m];")
    labels, n = ["[m]"], 2
    for name, at, vol in cues:
        src = next((p for p in (sfxdir / f"{name}.mp3", sfxdir / f"{name}.wav") if p.exists()), None)
        if not src: continue
        cmd += ["-i", str(src)]
        f += f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},adelay={int(max(at, 0) * 1000)}:all=1[s{n}];"
        labels.append(f"[s{n}]"); n += 1
    f += f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{length:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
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
        with tempfile.TemporaryDirectory() as td:
            html = Path(td) / "anim.html"
            html.write_text(html_text)
            for s in args[2:]:
                v1.shot((html, round(float(s) * v3.FPS), td)).rename(out.parent / f"_preview_{args[1]}_{float(s):04.1f}.png")
        return
    with tempfile.TemporaryDirectory() as work:
        parts = clips(cfg, srcdir, Path(work))
        for html, d, dst in parts:
            r5.render_clip(html, d, dst)
        vid, length, starts = join([(dst, d) for _, d, dst in parts], out / "10_carousel_animated.mp4")
    if args:
        rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
        name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
        add_sound(vid, length, starts, Path(args[0]).resolve(), folder / "Music" / "sfx", out / f"{name} - Reel with music.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
