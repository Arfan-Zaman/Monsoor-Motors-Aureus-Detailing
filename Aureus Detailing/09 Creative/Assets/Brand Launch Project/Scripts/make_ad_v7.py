"""Narrated ad v7, "The Perth sun": the v2 shots rebuilt from the raw clips for a natural look.
Raw colour and real speed (24 fps), detailing sound in front, old-Aussie Voice 3 on every line (all voice-over: no talking shot,
so no lip sync to miss), plain subtitles, one glass end card. Free and local.

    ~/local-ai/.venv/bin/python make_ad_v7.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
AD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "08 Social Media", "Launch Reels", "ad"))
os.environ["AUREUS_SHOOT"] = os.path.join(AD, "clips")
import reelkit as rk
from reelkit import *
rk.FPS = FPS = 24                                             # the shots are 24 fps: no frame doubling
rk.PLATES["reveal"] = (860, 1200, 220, 300); rk.TAKES["L8"] = "links/L8.mp4"
WORK = os.path.join(SCRATCH, "ad-v7"); os.makedirs(WORK, exist_ok=True)
V = lambda n: os.path.join(AUD, "voice-v2-ad", f"{n}.wav"); ASMR = lambda n: os.path.join(AD, "audio", "asmr", f"{n}.mp3")

SEGS = [("hook", 0.3, 3.0, "hook"), ("van", 0.6, 3.4, "van"), ("L8", 0.9, 2.1, None), ("p1", 0.3, 2.5, "p1"), ("p2", 0.3, 2.2, "p2"),
        ("i1", 0.3, 2.3, "i1"), ("i2", 0.3, 1.8, "i2"), ("w1", 0.3, 2.1, "w1"), ("w2", 0.3, 2.0, "w2"), ("macro", 0.5, 2.9, "macro"),
        ("bell", 0.2, 2.8, None), ("reveal", 0.3, 4.4, "macro")]
segs = [dict(clip=c, at=a, d=d) for c, a, d, _ in SEGS]
base, st, T = rk.build_base(segs, WORK, "")
END = st[11]

def fit(name, target=None):
    out = os.path.join(WORK, f"v_{name}.wav"); return out, fit_line(V(name), out, target)
LIPS = []   # no on-camera speech: his lips never have to match (free fix, 18 Nov 2026); every line is voice-over
VO = [("c_01", st[0] + 0.2, "Swirls. Water spots."), ("c_02", st[1] + 1.3, "We come to you."), ("c_03", st[2] + 0.1, "Gold detail, $199."),
      ("c_04", st[9] + 0.3, "Done properly, or it's not done."), ("c_05", st[3] + 0.25, "Polish first. Then wax. No shortcuts."),
      ("c_06", st[5] + 0.25, "Steam gets the muck out of the leather."), ("c_07", st[7] + 0.25, "Every spoke, by hand."),
      ("c_08", st[10] + 1.55, "Yeah. That'll do."), ("c_09", END + 1.0, None)]
lines, SUBS = [], []
for n, off, target, text in LIPS:
    p, d = fit(n, target); lines.append((p, st[2] + off)); SUBS.append((st[2] + off, st[2] + off + d + 0.25, text))
for n, at, text in VO:
    p, d = fit(n); lines.append((p, at))
    if text: SUBS.append((at, min(at + d + 0.3, END), text))

import re
import numpy as np
from PIL import ImageFilter
EMPH = {"swirls", "you", "199", "properly", "shortcuts", "muck", "hand", "do"}
def pace(text, t0, t1):
    ws = text.split(); wt = [len(re.sub(r"[^A-Za-z0-9$]", "", w)) + 2 for w in ws]; tot = sum(wt); out, c = [], 0
    for w, k in zip(ws, wt): out.append((t0 + (t1 - t0) * c / tot, w, re.sub(r"[^a-z0-9]", "", w.lower()) in EMPH)); c += k
    return out
CAPS = [(a0, a1, pace(s, a0, a1 - 0.3)) for a0, a1, s in SUBS]   # words arrive as he says them
wm = logo("aureus-horizontal-flat-white.png", 180, 0.5); cache = {}
shade = Image.new("L", (1, 700)); shade.putdata([int(150 * (y / 699) ** 1.6) for y in range(700)]); shade = shade.resize((W, 700))   # soft shadow under the captions
def wimg(w, em):
    if (w, em) not in cache: cache[(w, em)] = text_img(w, font(SERIF, 66) if em else font(MONT, 46, "Medium"), INK, 0.7, 10)
    return cache[(w, em)]
def draw(fr, t):
    if t >= END + 0.15:                                         # end card: the shot racks out of focus and dims; no box
        q = ease((t - END - 0.15) / 0.7)
        fr = fr.filter(ImageFilter.GaussianBlur(20 * q))
        fr = Image.fromarray((np.asarray(fr).astype(np.float32) * (1 - 0.42 * q)).astype(np.uint8))
        if "e" not in cache:
            cache["lg"] = logo("aureus-stacked-flat-white.png", 300)
            cache["e"] = [text_img(s, f, c, 0.35, 8)[0] for s, f, c in (("Gold Detail", font(MONT, 46, "SemiBold"), INK), ("from $199", font(MONT, 128, "Bold"), INK),
                          ("Polish  ·  wax sealant  ·  interior steam clean", font(MONT, 32, "Medium"), INK), ("2 h 30  ·  we come to you  ·  Perth", font(MONT, 32, "Medium"), (210, 218, 228)),
                          ("Book online · link in bio", font(MONT, 40, "SemiBold"), (255, 77, 141)))]
        a = ease((t - END - 0.5) / 0.5); lg = cache["lg"]
        fr.paste(lg, ((W - lg.width) // 2, int(560 - lg.height / 2 + 24 * (1 - a))), lg.getchannel("A").point(lambda v: int(v * a)))
        for k, (im, yy) in enumerate(zip(cache["e"], (820, 950, 1090, 1146, 1290))):   # lines rise in one after another
            a = ease((t - END - 0.75 - 0.14 * k) / 0.45); paste(fr, im, W / 2, yy + 26 * (1 - a), a)
        return fr
    fr.paste(wm, (60, 280), wm)
    for a0, a1, ws in CAPS:
        vis = env(t, a0 - 0.05, a1, 0.15, 0.2)
        if vis <= 0: continue
        fr.paste((0, 0, 0), (0, H - 700), shade.point(lambda v: int(v * vis)))
        rows, row, rw = [], [], 0
        for tw, w, em in ws:
            im, pad = wimg(w, em); ww = im.width - 2 * pad
            if row and rw + ww + 16 > 880: rows.append(row); row, rw = [], 0
            row.append((im, ww, tw)); rw += ww + 16
        rows.append(row); y = 1500 - (len(rows) - 1) * 76      # below his chest logo, inside the safe area
        for row in rows:
            x = W / 2 - (sum(r[1] for r in row) + 16 * (len(row) - 1)) / 2
            for im, ww, tw in row:
                q = ease((t - tw + 0.04) / 0.16)                # each word fades up into place
                paste(fr, im, x + ww / 2, y + 14 * (1 - q), q * vis); x += ww + 16
            y += 76
    a0, a1 = st[2] + 0.3, st[3] + 1.0                           # the price springs in as he says it, slides out after
    if a0 <= t < a1:
        q = ease((t - a0) / 0.35); o = ease((t - (a1 - 0.3)) / 0.3); a = q * (1 - o); x = W - 60 - 300 + 60 * (1 - q) + 40 * o
        glass(fr, x, 290, 300, 150, a, 34)
        if "p" not in cache: cache["p"] = [text_img("Gold detail", font(MONT, 30, "Medium"), INK, 0, 2)[0], text_img("$199", font(MONT, 70, "Bold"), INK, 0, 2)[0]]
        paste(fr, cache["p"][0], x + 150, 330, a); paste(fr, cache["p"][1], x + 150, 392, a, 0.9 + 0.1 * ease((t - a0 - 0.1) / 0.3))
    return fr
pic = os.path.join(WORK, "pic.mp4"); rk.render(base, pic, T, draw)

nm = Mix()
for k, (c, a, d, sfx) in enumerate(SEGS):                       # real detailing sound, in front
    if sfx: nm.add(ASMR(sfx), st[k], f"loudnorm=I={-36 if k == 11 else -24}:TP=-4,afade=in:d=0.06,afade=out:st={segs[k]['d']-0.15:.2f}:d=0.15", trim=segs[k]["d"])
nm.add(ASMR("amb"), 0, f"loudnorm=I=-34:TP=-8,afade=in:d=0.8,afade=out:st={T-1.2:.2f}:d=1.2", trim=T)
for p, at in lines: nm.add(p, at, VOX)
dg = os.path.join(WORK, "ding.wav"); ding(dg); nm.add(dg, st[10] + 1.3, "volume=0.45")
nmw = os.path.join(WORK, "nomusic.wav"); nm.write(nmw, T)
full = os.path.join(WORK, "full.wav")                          # music well under the sound and the voice
run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(AUD, "music", "m2.wav"), "-i", nmw, "-filter_complex",
     f"[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T},loudnorm=I=-33:TP=-8,volume='if(lt(t,{END}),1,1.5)':eval=frame,afade=in:d=1,afade=out:st={T-1.8:.2f}:d=1.8[m];"
     f"[1:a]asplit[sc][x];[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=450[md];[md][x]amix=inputs=2:normalize=0,{MASTER}[a]", "-map", "[a]", "-t", str(T), full])
finish(pic, [full, nmw], ["Aureus-Ad-The-Perth-Sun-v7.mp4", "Aureus-Ad-The-Perth-Sun-v7-NO-MUSIC.mp4"])
