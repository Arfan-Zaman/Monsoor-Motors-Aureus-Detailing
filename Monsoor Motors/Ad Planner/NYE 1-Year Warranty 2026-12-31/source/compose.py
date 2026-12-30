"""Compose the 19 s test: python -I compose.py raw.mp4 logo.png font.ttf cut1 cut2"""
import subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
raw, logo, font = sys.argv[1:4]; c1, c2 = float(sys.argv[4]), float(sys.argv[5])
D = __import__('os').environ['HD_WORK'].rstrip('/')+'/'
W, H, OR, WH, NV = 1080, 1920, (255, 95, 21), (247, 245, 242), (10, 27, 51)

def F(s, w=900):
    f = ImageFont.truetype(font, s); f.set_variation_by_axes([w]); return f

def layer(name, lines, y, extra=None):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    for t, s, col, w in lines:
        f = F(s, w)
        while d.textlength(t, f) > 930: s -= 2; f = F(s, w)
        d.text((W / 2, y), t, font=f, fill=col, anchor='ma'); y += int(s * 1.08)
    if extra: extra(im)
    im.save(D + name)

layer('t1.png', [('WATCH THIS', 104, WH, 900), ('WARRANTY GROW', 104, OR, 900)], 275)
layer('t2.png', [('MONTHS WARRANTY?', 92, WH, 900)], 1405)
layer('t3.png', [('MONTHS WARRANTY', 96, WH, 900)], 1385)
layer('t4.png', [("EVERYTHING'S INFLATED", 80, WH, 900), ('THIS YEAR.', 80, WH, 900)], 258)
layer('t5.png', [('SO WE INFLATED', 70, WH, 900), ('THE WARRANTY.', 74, OR, 900)], 254)

def end(im):
    lg = Image.open(logo).convert('RGBA'); lg.thumbnail((560, 260)); im.alpha_composite(lg, ((W - lg.width) // 2, 285))
shade = Image.new('RGBA', (W, H), NV + (205,)); shade.save(D + 'shade.png')
layer('t6.png', [('1-YEAR', 190, WH, 900), ('WARRANTY', 164, OR, 900), ('', 34, WH, 700), ('Buy or book today, 31 December only', 58, WH, 700), ('', 46, WH, 700),
                 ('0434 137 393', 104, WH, 900), ('', 28, WH, 700), ('530 Albany Highway, Victoria Park', 42, WH, 600), ('', 10, WH, 700), ('MD32748. Conditions apply.', 34, WH, 500)], 590, end)

def bug(im):
    lg = Image.open(logo).convert('RGBA'); lg = lg.crop(lg.getbbox()); lg.thumbnail((400, 90), Image.LANCZOS); print('logo', lg.size)
    im.alpha_composite(lg, ((W - lg.width) // 2, 210 - lg.height))
layer('bug.png', [], 0, bug); layer('bug2.png', [], 0, bug)

# original bass and clap loop, plus the closing air hiss
sr, T = 48000, 19.0; n = int(sr * T); t = np.arange(n) / sr; mus = np.zeros(n); rng = np.random.default_rng(7)
beat = 60 / 112; start = 6.05
def add(at, sig, g):
    i = int(at * sr)
    if 0 <= i < n: s = sig[:n - i]; mus[i:i + len(s)] += g * s
def bass(fr, dur):
    x = np.arange(int(sr * dur)) / sr
    return np.tanh(2.2 * np.sin(2 * np.pi * fr * x + 1.5 * np.sin(2 * np.pi * fr * x) * np.exp(-x * 14))) * np.exp(-x * 5) * np.minimum(1, x * 300)
def kick():
    x = np.arange(int(sr * .28)) / sr; return np.sin(2 * np.pi * (48 * x + 9 * (1 - np.exp(-x * 32)))) * np.exp(-x * 14)
def clap():
    x = np.arange(int(sr * .16)) / sr; z = np.diff(rng.standard_normal(len(x) + 1)); return z * np.exp(-x * 30)
b = 0
while start + b * beat < 16.9:
    at = start + b * beat; add(at, kick(), .55)
    if b % 2: add(at, clap(), .13)
    for off, fr in [[(0, 55), (.75, 65.4)], [(.5, 82.4)], [(0, 55), (.5, 98), (.75, 82.4)], [(.25, 73.4), (.75, 65.4)]][b % 4]: add(at + off * beat, bass(fr, .34), .42)
    b += 1
x = np.arange(int(sr * 2.1)) / sr; add(16.9, np.convolve(rng.standard_normal(len(x)), np.ones(3) / 3, 'same') * np.minimum(1, x * 25) * np.exp(-x * 1.7), .22)
with wave.open(D + 'mus.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(mus, -1, 1) * 30000).astype('<i2').tobytes())

swap = c1 + (c2 - c1) * .5
if len(sys.argv) > 6: swap = float(sys.argv[6])
base = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps=24,format=yuv420p"
g = (f"[0:v]{base},split=3[m][r][z];[m]trim=0:14,setpts=PTS-STARTPTS[a];"
     f"[r]trim=11:13.9,setpts=PTS-STARTPTS,reverse,setpts=PTS-STARTPTS[b];[z]trim=0:2.1,setpts=PTS-STARTPTS,reverse,setpts=PTS-STARTPTS[c];"
     f"[a][b][c]concat=n=3:v=1,tpad=stop_mode=clone:stop_duration=1[v0];")
win = [('t1', .1, 2.65), ('t2', c1, 4.95), ('t3', swap, c2), ('t4', c2, c2 + 2.3), ('t5', c2 + 2.3, 14), ('shade', 14, 17.4), ('t6', 14, 17.6), ('bug', 0, 14), ('bug2', 17.6, 19.1)]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', raw]
for i, (nm, s, e) in enumerate(win, 1):
    cmd += ['-loop', '1', '-t', '19', '-i', D + nm + '.png']
    rise = '0' if nm in ('shade', 'bug', 'bug2') else f"'if(lt(t,{s}+.28),70*pow(1-(t-{s})/.28,2),0)'"
    g += f"[{i}:v]format=rgba[p{i}];[v{i-1}][p{i}]overlay=0:{rise}:enable='between(t,{s},{e - .001})'[v{i}];"
k = len(win) + 1
g += f"[0:a]atrim=0:14,afade=t=out:st=13.4:d=0.6,apad=whole_dur=19,aresample=48000[s];[{k}:a]apad=whole_dur=19[u];[s][u]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[au]"
cmd += ['-i', D + 'mus.wav', '-filter_complex', g, '-map', f'[v{len(win)}]', '-map', '[au]', '-t', '19', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', D + 'warranty-hd-19s.mp4']
subprocess.run(cmd, check=True)
