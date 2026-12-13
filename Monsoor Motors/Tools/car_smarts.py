"""Car Smarts education builder: animated 9:16 reels and 4:5 carousel cards.

Run from the repo root:
  /opt/miniconda3/bin/python -I Tools/car_smarts.py reel  "Education Series/E02 PPSR Check"
  /opt/miniconda3/bin/python -I Tools/car_smarts.py still "Education Series/E02 PPSR Check" 1.5 6.2   (preview frames)
  /opt/miniconda3/bin/python -I Tools/car_smarts.py cards "Education Series/E03 Auction Grades"

Each episode folder has episode.py with META (code, title, out) and either SCENES (reel) or CARDS (carousel).
A scene: dict(say=spoken line, cap=caption text if it differs, kicker, head (html, <b> = orange), art (html)).
Voice: audio/01.wav, 02.wav ... one file per scene (preset narrator 30fc8796). Silences are trimmed, speech is
never retimed. In art html: data-at="0.6" (seconds into the scene) or data-w="two dollars" (lands when that
word is spoken) plus class fx-pop / fx-stamp / fx-draw / fx-wipe (default: fade and rise).
Sound: voice, quiet room tone, soft tick on each cue, light whoosh per scene. No music. -14 LUFS.
"""
import json, runpy, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Brand Kit/00 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FPS, WORKERS = 30, 4
LEAD, GAP, END = 0.30, 0.38, 3.6   # voice starts LEAD after the scene; GAP after the voice; end card seconds

CSS = """
@font-face{font-family:M;src:url('FONTURL');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:HHpx;overflow:hidden;background:#0F2747;font-family:M;color:#F7F5F2}
b{font-weight:inherit;color:#FF5F15}
#bg{position:absolute;inset:0;background:radial-gradient(1200px 900px at 50% 42%,#17376380,#0F274700),#0F2747}
#dots{position:absolute;inset:0;background-image:radial-gradient(#F7F5F212 2px,transparent 2.5px);background-size:54px 54px}
#top{position:absolute;left:70px;right:70px;top:272px;height:76px;display:flex;align-items:center;justify-content:space-between}
#top img{height:66px;opacity:.9}
#tag{font-weight:800;font-size:27px;letter-spacing:5px;border:3px solid #FF5F15;border-radius:40px;padding:11px 24px}
#pg{position:absolute;left:70px;right:70px;top:374px;height:8px;display:flex;gap:10px}
#pg div{flex:1;background:#F7F5F224;border-radius:8px;overflow:hidden}
#pg i{display:block;height:100%;width:0;background:#FF5F15}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0}
.kick{position:absolute;left:70px;top:430px;font-weight:800;font-size:36px;letter-spacing:6px;color:#FF5F15;text-transform:uppercase}
.head{position:absolute;left:70px;right:70px;top:486px;font-weight:900;font-size:92px;line-height:1.04;letter-spacing:-2px}
.head span{display:inline-block;white-space:pre}
.art{position:absolute;left:70px;right:70px;top:830px;height:470px}
.paper{position:absolute;inset:0;background:#F7F5F2;border-radius:38px;color:#0F2747;box-shadow:0 30px 70px #0008;overflow:hidden}
.cap{position:absolute;left:70px;right:70px;top:1346px;height:132px;border-radius:30px;background:#F7F5F214;border:2px solid #F7F5F21f;
 display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:44px;padding:0 34px}
.row{position:absolute;left:54px;right:54px;height:112px;display:flex;align-items:center;gap:30px;font-weight:800;font-size:52px}
.box{width:84px;height:84px;border-radius:20px;border:6px solid #0F2747;flex:none;display:flex;align-items:center;justify-content:center}
.box svg{width:60px;height:60px}
.big{font-weight:900;letter-spacing:-4px;line-height:1}
.mono{font-weight:800;letter-spacing:4px}
.pill{display:inline-block;background:#0F2747;color:#F7F5F2;border-radius:60px;padding:16px 34px;font-weight:800;font-size:38px}
.stamp{display:inline-block;border:10px solid #FF5F15;color:#FF5F15;border-radius:22px;padding:8px 34px;font-weight:900;font-size:96px;letter-spacing:6px;background:#F7F5F2e6}
.num{width:150px;height:150px;border-radius:50%;background:#FF5F15;color:#F7F5F2;font-weight:900;font-size:96px;display:flex;align-items:center;justify-content:center;flex:none}
.grey{color:#0F274799}
svg .fx-draw{stroke-dasharray:1;stroke-dashoffset:1}
#end{position:absolute;inset:0;opacity:0;text-align:center}
#end img{position:absolute;left:190px;top:520px;width:700px}
#end .l1{position:absolute;left:0;right:0;top:760px;font-weight:800;font-size:40px;letter-spacing:10px;color:#FF5F15}
#end .ph{position:absolute;left:0;right:0;top:850px;font-weight:900;font-size:128px;letter-spacing:-3px}
#end .l2{position:absolute;left:0;right:0;top:1030px;font-weight:700;font-size:46px}
#end .l3{position:absolute;left:0;right:0;top:1108px;font-weight:600;font-size:36px;opacity:.85}
#end .l4{position:absolute;left:0;right:0;top:1230px;font-weight:800;font-size:40px}
#end .l4 span{background:#FF5F15;border-radius:60px;padding:18px 40px}
#end .l5{position:absolute;left:0;right:0;top:1360px;font-weight:600;font-size:28px;opacity:.7;letter-spacing:2px}
/* carousel cards 1080x1350 */
.card{position:absolute;inset:0}
.card #top{top:70px}
.card .kick{top:210px}
.card .head{top:262px;font-size:96px}
.card .art{top:640px;height:520px}
.card .foot{position:absolute;left:70px;right:70px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:30px}
.card .foot span:last-child{color:#FF5F15;font-weight:800;letter-spacing:2px}
"""

JS = """
const T=parseFloat(location.hash.slice(1))||0, cl=x=>Math.max(0,Math.min(1,x)), ez=x=>1-Math.pow(1-cl(x),3),
 back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
document.querySelectorAll('#pg i').forEach((b,i)=>{const s=SC[i];b.style.width=100*cl((T-s.t0)/(s.t1-s.t0))+'%'});
document.querySelectorAll('.sc').forEach((el,i)=>{const s=SC[i],lt=T-s.t0,on=T>=s.t0&&T<s.t1;
 const p=ez(lt/.38),q=i==SC.length-1?0:ez((T-(s.t1-.24))/.24);
 el.style.opacity=on?p*(1-q):0;el.style.transform=`translateY(${(1-p)*70-q*50}px)`;if(!on)return;
 el.querySelectorAll('.head span').forEach((w,j)=>{const a=back((lt-.08-j*.07)/.42);w.style.opacity=cl((lt-.08-j*.07)/.2);w.style.transform=`translateY(${(1-a)*46}px)`});
 el.querySelectorAll('[data-at]').forEach(e=>{const x=lt-parseFloat(e.dataset.at),c=e.classList;
  if(c.contains('fx-draw')){e.style.strokeDashoffset=1-ez(x/.5);return}
  if(c.contains('fx-wipe')){e.style.clipPath=`inset(0 ${100-100*ez(x/.55)}% 0 0)`;return}
  if(c.contains('fx-stamp')){const a=ez(x/.22);e.style.opacity=cl(x/.08);e.style.transform=`rotate(-8deg) scale(${2.3-1.3*a})`;return}
  if(c.contains('fx-pop')){e.style.opacity=cl(x/.12);e.style.transform=`scale(${.55+.45*back(x/.4)})`;return}
  e.style.opacity=ez(x/.35);e.style.transform=`translateY(${(1-ez(x/.4))*34}px)`});
 const cap=el.querySelector('.cap');if(cap){let k=0;s.caps.forEach((c,j)=>{if(lt>=c[0])k=j});cap.textContent=s.caps[k][1];
  const d=lt-s.caps[k][0];cap.style.opacity=.55+.45*cl(d/.12)}});
const e=document.getElementById('end'),x=T-ENDT;if(x>=0){e.style.opacity=ez(x/.35);
 e.querySelectorAll('[data-e]').forEach(n=>{const d=x-parseFloat(n.dataset.e);n.style.opacity=cl(d/.2);
  n.style.transform=n.classList.contains('ph')?`scale(${.6+.4*back(d/.45)})`:`translateY(${(1-ez(d/.4))*40}px)`})}
"""

END_HTML = """<div id=end><img data-e=0 src="LOGOURL"><div class=l1 data-e=.35>CALL US</div><div class=ph data-e=.6>0434 137 393</div>
<div class=l2 data-e=1.0>monsoormotors.com.au</div><div class=l3 data-e=1.2>530 Albany Highway, Victoria Park WA</div>
<div class=l4 data-e=1.55><span>Send this to a friend buying a car</span></div><div class=l5 data-e=1.8>MONSOOR MOTORS · DEALER LICENCE MD32748</div></div>"""


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def trim(src, dst):
    """Cut silence at both ends and shorten long pauses to 0.25 s. Speech itself is untouched."""
    sr = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03"
    mid = "silenceremove=stop_periods=-1:stop_duration=0.40:stop_threshold=-42dB:stop_silence=0.25"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
                    f"aformat=sample_rates=48000:channel_layouts=mono,{sr},areverse,{sr},areverse,{mid}", str(dst)], check=True)
    return dur(dst)


def word_time(say, phrase, vdur):
    i = say.lower().find(phrase.lower())
    if i < 0:
        raise SystemExit(f"cue phrase not in line: {phrase!r}")
    return round(LEAD + vdur * i / len(say), 2)


def captions(text, vdur):
    words, out, cur, pos = text.split(), [], [], 0
    total = len(text)
    start = 0
    for w in words:
        if not cur:
            start = pos
        cur.append(w); pos += len(w) + 1
        if len(" ".join(cur)) >= 22 or w[-1] in ".?!,:":
            out.append([round(LEAD + vdur * start / total - 0.05, 2), " ".join(cur)]); cur = []
    if cur:
        out.append([round(LEAD + vdur * start / total - 0.05, 2), " ".join(cur)])
    out[0][0] = 0
    return out


def build(folder, work):
    ep = runpy.run_path(str(folder / "episode.py"))
    meta, scenes = ep["META"], ep["SCENES"]
    t, sc, body, voices, ticks = 0.0, [], [], [], []
    import re
    for i, s in enumerate(scenes):
        v = work / f"v{i:02d}.wav"
        vd = trim(folder / "audio" / f"{i + 1:02d}.wav", v)
        art = re.sub(r'data-w="([^"]+)"', lambda m: f'data-at="{word_time(s["say"], m.group(1), vd)}"', s.get("art", ""))
        ticks += [t + float(x) for x in re.findall(r'data-at="([0-9.]+)"', art)]
        t1 = t + LEAD + vd + GAP
        sc.append(dict(t0=round(t, 3), t1=round(t1, 3), caps=captions(s.get("cap", s["say"]), vd)))
        head = "".join(f"<span>{w} </span>" for w in re.findall(r"<b>[^<]*</b>|[^\s<]+", s["head"]))
        kick = f'<div class=kick>{s["kicker"]}</div>' if s.get("kicker") else ""
        body.append(f'<div class=sc>{kick}<div class=head>{head}</div><div class=art>{art}</div><div class=cap></div></div>')
        voices.append((v, t + LEAD)); t = t1
    sc[-1]["t1"] = round(t + END + 1, 3)  # last scene hands over to the end card
    endt, total = round(t - 0.15, 3), round(t + END, 2)
    html = (f"<!doctype html><meta charset=utf-8><style>{CSS.replace('FONTURL', FONT.as_uri()).replace('HH', '1920')}</style>"
            f"<div id=bg></div><div id=dots></div><div id=top><img src='{LOGO.as_uri()}'><div id=tag>CAR SMARTS · {meta['code']}</div></div>"
            f"<div id=pg>{'<div><i></i></div>' * len(scenes)}</div>{''.join(body)}"
            f"<div id=cover style='position:absolute;inset:0;background:#0F2747;opacity:0'></div>{END_HTML.replace('LOGOURL', LOGO.as_uri())}"
            f"<script>const SC={json.dumps(sc)},ENDT={endt};{JS}"
            "const cv=document.getElementById('cover');cv.style.opacity=T>=ENDT?ez((T-ENDT)/.3):0;</script>")
    page = work / "anim.html"
    page.write_text(html)
    return meta, page, total, voices, ticks, [s["t0"] for s in sc] + [endt]


def shot(page, i, td, out=None, size="1080,1920", scale=1):
    png = Path(out) if out else Path(td) / f"f{i:04d}.png"
    for _ in range(4):
        try:
            r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                                f"--user-data-dir={td}/p{i % WORKERS}", f"--window-size={size}", f"--force-device-scale-factor={scale}",
                                "--virtual-time-budget=1500", f"--screenshot={png}", f"{page.as_uri()}#{i / FPS:.4f}"],
                               capture_output=True, timeout=60)
        except subprocess.TimeoutExpired:
            continue
        if r.returncode == 0 and png.exists():
            return png
    raise RuntimeError(f"frame {i} failed")


def mix(silent, total, voices, ticks, whoosh, dst):
    f = [f"anoisesrc=color=pink:amplitude=1:r=48000:d={total},lowpass=f=900,highpass=f=80,volume=-50dB[room]"]
    labels, inputs = ["[room]"], ["-i", str(silent)]
    for i, (v, t) in enumerate(voices):
        inputs += ["-i", str(v)]
        f.append(f"[{i + 1}:a]adelay={int(t * 1000)}[v{i}]"); labels.append(f"[v{i}]")
    if ticks:
        f.append("anoisesrc=color=white:r=48000:d=0.04,highpass=f=2500,lowpass=f=7000,afade=t=out:st=0:d=0.04,volume=-24dB,"
                 f"asplit={len(ticks)}" + "".join(f"[k{i}]" for i in range(len(ticks))))
        for i, t in enumerate(ticks):
            f.append(f"[k{i}]adelay={int(t * 1000)}[kd{i}]"); labels.append(f"[kd{i}]")
    f.append("anoisesrc=color=pink:r=48000:d=0.5,bandpass=f=900:w=1400,afade=t=in:st=0:d=0.22,afade=t=out:st=0.22:d=0.28,volume=-29dB,"
             f"asplit={len(whoosh)}" + "".join(f"[w{i}]" for i in range(len(whoosh))))
    for i, t in enumerate(whoosh):
        f.append(f"[w{i}]adelay={max(0, int((t - 0.1) * 1000))}[wd{i}]"); labels.append(f"[wd{i}]")
    f.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{total},"
             "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(f), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), str(dst)], check=True)


def reel(folder, stills=None):
    folder = Path(folder).resolve()
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        meta, page, total, voices, ticks, starts = build(folder, work)
        print("length", total, "s; scene starts", starts)
        if stills:
            for s in stills:
                shot(page, round(float(s) * FPS), td, out=folder / f"_preview_{float(s):05.1f}.png")
            return
        n = int(FPS * total)
        def run(ch):
            for i in ch:
                shot(page, i, td)
        with ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(run, [list(range(w, n, WORKERS)) for w in range(WORKERS)]))
        silent = work / "silent.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{td}/f%04d.png", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "slow", str(silent)], check=True)
        mix(silent, total, voices, ticks, starts, folder / meta["out"])
        print(folder / meta["out"], n, "frames")


def cards(folder):
    from PIL import Image
    folder = Path(folder).resolve()
    ep = runpy.run_path(str(folder / "episode.py"))
    meta, cs = ep["META"], ep["CARDS"]
    out = folder / "Final - Ready to Post"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        for i, c in enumerate(cs):
            kick = f'<div class=kick>{c["kicker"]}</div>' if c.get("kicker") else ""
            html = (f"<!doctype html><meta charset=utf-8><style>{CSS.replace('FONTURL', FONT.as_uri()).replace('HH', '1350')}"
                    ".card [data-at],.card .head span{opacity:1}svg .fx-draw{stroke-dashoffset:0}</style><div id=bg></div><div id=dots></div>"
                    f"<div class=card><div id=top><img src='{LOGO.as_uri()}'><div id=tag>CAR SMARTS · {meta['code']}</div></div>"
                    f"{kick}<div class=head>{c['head']}</div><div class=art>{c.get('art', '')}</div>"
                    f"<div class=foot><span>{c.get('foot', 'monsoormotors.com.au · 0434 137 393')}</span><span>{i + 1} / {len(cs)}</span></div></div>")
            page = Path(td) / f"c{i}.html"
            page.write_text(html)
            png = shot(page, 0, td, out=Path(td) / f"c{i}.png", size="1080,1350", scale=2)
            dst = out / f"{i + 1:02d}_{c['name']}.jpg"
            Image.open(png).convert("RGB").save(dst, quality=90)
            print(dst.name)


if __name__ == "__main__":
    mode, folder = sys.argv[1], sys.argv[2]
    if mode == "reel":
        reel(folder)
    elif mode == "still":
        reel(folder, sys.argv[3:])
    else:
        cards(folder)
