#!/opt/miniconda3/bin/python -I
"""Original slap-house soundtrack for a car sale carousel reel (10_carousel_animated.mp4).

Usage: /opt/miniconda3/bin/python -I Tools/car_sale_soundtrack.py "Cars/<car folder>" ["Output name.mp4"]

Composed and synthesised here from scratch (numpy/scipy): no samples, no downloads, so no
copyright or Content ID claims on Instagram, Facebook or TikTok. 137 BPM, F minor, i-VI-III-VII.
Timed to the reel: hit on frame one, pops on the punch-in facts, drop when the title lands,
whoosh on every card slide, outro hit on the last card. Mixed to -14 LUFS, AAC 192k.
Writes "<out>/<Output name>.mp4" (default: "<year> <make> <model_full> <folder rego> - Reel with music.mp4").
Same synth as Ready Posts/2026-12-09-chr-carousel-animation/make_soundtrack.py.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_carousel_video as cv

FOLDER = Path(sys.argv[1]).resolve()
CFG = json.loads((FOLDER / "cards.json").read_text())
OUTDIR = FOLDER / CFG.get("out", "Final - Ready to Post")
REEL = OUTDIR / "10_carousel_animated.mp4"
probe = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
HERO = probe(OUTDIR / "01_hero_animated.mp4")
n_cards = sum(1 for c in CFG["cards"] if not c.get("hero"))
durs = [cv.HOLDS[i % len(cv.HOLDS)] for i in range(n_cards)]; durs[-1] = max(durs[-1], 3.4)
STARTS, tot = [0.0], HERO                                  # time each card starts sliding in
for d in durs:
    STARTS.append(tot - cv.T); tot = tot - cv.T + d
SR, DUR, BPM = 44100, probe(REEL), 137.0
BEAT = 60 / BPM; BAR = 4 * BEAT
N = int(SR * DUR)
rng = np.random.default_rng(7)
PUNCH = [0.9 + i * 0.62 for i in range(len(CFG["car"].get("punch", [])))]   # as in car_sale_card_video_v2.py
DROP = 0.9 + len(PUNCH) * 0.62 if PUNCH else 1.2          # the title lands
OUTRO = STARTS[-1] + cv.T                                 # last card in place


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "bandpass", fs=SR, output="sos"), x)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, "lowpass", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, "highpass", fs=SR, output="sos"), x)


def add(buf, sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i + len(sig) <= 0: return
    s = sig[: N - i] * gain
    l, r = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
    buf[i:i + len(s), 0] += s * l * 1.414; buf[i:i + len(s), 1] += s * r * 1.414


def tt(d): return np.arange(int(d * SR)) / SR


def kick():
    t = tt(0.45); f = 45 + 110 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * np.exp(-t / 0.22)
    k[:200] += rng.normal(0, 0.5, 200) * np.exp(-np.arange(200) / 40)
    return np.tanh(k * 1.6)


def clap():
    t = tt(0.3); n = rng.normal(0, 1, len(t))
    env = np.exp(-t / 0.09)
    for o in (0.0, 0.011, 0.022):
        j = int(o * SR); env[j:j + 300] += np.exp(-np.arange(min(300, len(t) - j)) / 70) * 0.8
    return bp(n, 900, 5000) * env * 1.6


def hat(open_=False):
    t = tt(0.25 if open_ else 0.06); n = rng.normal(0, 1, len(t))
    return hp(n, 7000) * np.exp(-t / (0.08 if open_ else 0.018))


def slap_bass(freq, d):
    t = tt(d)
    glide = freq * (1 + 0.5 * np.exp(-t / 0.012))           # quick pitch drop = "slap"
    ph = 2 * np.pi * np.cumsum(glide) / SR
    idx = 3.5 * np.exp(-t / 0.07) + 0.6                       # FM brightness decays
    s = np.sin(ph + idx * np.sin(2 * ph))
    s = np.tanh(s * 1.8) * np.minimum(1, t / 0.003) * np.exp(-t / (d * 0.9))
    return lp(s, 2400)


def saw_stack(freqs, d):
    t = tt(d); s = np.zeros_like(t)
    for f in freqs:
        for det in (-0.12, 0, 0.12):
            s += 2 * ((t * f * 2 ** (det / 12)) % 1) - 1
    s = lp(s / (len(freqs) * 3), 2600)
    return s * np.minimum(1, t / 0.01) * np.exp(-t / 0.35)


def whoosh(d=0.45, up=True):
    t = tt(d); n = rng.normal(0, 1, len(t)); out = np.zeros_like(t)
    seg = int(0.03 * SR)
    for i in range(0, len(t), seg):  # stepped band-pass sweep
        u = i / len(t); fc = 400 * (12 ** (u if up else 1 - u))
        out[i:i + seg] = bp(n[i:i + seg + 2000], fc * 0.6, min(fc * 1.8, 18000))[:len(out[i:i + seg])]
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    return out * env


def impact():
    t = tt(1.4); f = 30 + 60 * np.exp(-t / 0.08)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.5)
    crack = lp(rng.normal(0, 1, len(t)), 3000) * np.exp(-t / 0.12) * 0.5
    return np.tanh((boom + crack) * 1.4)


def riser(d):
    t = tt(d); n = rng.normal(0, 1, len(t)); out = np.zeros_like(t); seg = int(0.04 * SR)
    for i in range(0, len(t), seg):
        u = i / len(t); fc = 300 * 25 ** u
        out[i:i + seg] = bp(n[i:i + seg + 2000], fc * 0.7, min(fc * 1.5, 18000))[:len(out[i:i + seg])]
    tone = np.sin(2 * np.pi * np.cumsum(200 * 4 ** (t / d)) / SR) * 0.25
    return (out + tone) * (t / d) ** 2


def pop():
    t = tt(0.12); f = 900 * np.exp(-t / 0.03) + 500
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.035)


def main(out):
    drums = np.zeros((N, 2)); music = np.zeros((N, 2)); fx = np.zeros((N, 2))
    K, C = kick(), clap()
    F = 43.65  # F1
    prog = [(1, [0, 3, 7]), (2 ** (8 / 12), [0, 4, 7]), (2 ** (3 / 12), [0, 4, 7]), (2 ** (10 / 12), [0, 4, 7])]
    kicks = []
    # intro: filtered pulse from 0 to the drop, 8 beats
    t0 = DROP - 8 * BEAT
    b = 0
    while True:
        t = t0 + b * BEAT
        if t >= DUR - 0.05: break
        bar = int(b // 4); beat = b % 4
        root, chord = prog[bar % 4]
        intro, outro = t < DROP - 1e-6, t >= OUTRO - 1e-6
        if t >= -0.02:
            t = max(t, 0.0)
            if not intro and t < DUR - 1.2:
                add(drums, K, t, 0.95); kicks.append(t)
                if beat in (1, 3): add(drums, C, t, 0.45, 0.05)
                add(drums, hat(), t + BEAT / 2, 0.22, 0.3)
                add(drums, hat(), t + BEAT / 4, 0.08, -0.3)
                add(drums, hat(), t + 3 * BEAT / 4, 0.08, -0.3)
            elif intro:  # filtered kick from frame one so the hook has energy
                add(drums, lp(K, 400), t, 0.75); kicks.append(t)
                add(drums, hat(), t + BEAT / 2, 0.14, 0.3)
                if beat in (1, 3): add(drums, lp(C, 1500), t, 0.3)
            # slap bass: off-beat bounce with octave jumps
            if not intro and not outro:
                f = F * 2 * root
                add(music, slap_bass(f, BEAT * 0.45), t + BEAT / 2, 0.55)
                add(music, slap_bass(f * 2, BEAT * 0.22), t + 3 * BEAT / 4, 0.35)
            # chord stabs on the off-beat of beats 0 and 2 (on beat 0 in intro, filtered)
            if beat in (0, 2):
                fr = [F * 8 * root * 2 ** (s / 12) for s in chord]
                st = saw_stack(fr, BEAT * 0.9)
                if intro: st = lp(st, 900)
                add(music, st, t + (0 if intro else BEAT / 2), 0.4 if not intro else 0.3, -0.15)
                add(music, st, t + (0 if intro else BEAT / 2) + 0.012, 0.22, 0.35)
        b += 1
    # outro: last chord hit + kick + impact on the end card
    add(drums, K, OUTRO, 0.9); add(fx, impact(), OUTRO, 0.5)
    fr = [F * 8 * 2 ** (s / 12) for s in (0, 3, 7, 12)]
    tail = saw_stack(fr, 3.5); tail *= np.exp(-tt(3.5) / 1.2) / np.exp(-tt(3.5) / 0.35)
    add(music, lp(tail, 1800), OUTRO, 0.3)
    # hook: hit on frame one so the reel never opens silent
    add(fx, impact(), 0.0, 0.55); add(drums, K, 0.0, 0.9)
    # FX: riser into the drop, impact on drop, whoosh on every swipe, pop per checklist card
    add(fx, riser(DROP - 0.4), 0.4, 0.35)
    add(fx, impact(), DROP, 0.75)
    for k in range(1, len(STARTS)):
        add(fx, whoosh(0.5), STARTS[k] - 0.05, 0.28, 0.4 if k % 2 else -0.4)
    for t in PUNCH:
        add(fx, pop(), t + 0.02, 0.3)
    # sidechain pump on music from every kick
    sc = np.ones(N)
    for t in kicks:
        i = int(t * SR); j = min(N, i + int(0.3 * SR))
        sc[i:j] = np.minimum(sc[i:j], 1 - 0.65 * np.exp(-np.arange(j - i) / SR / 0.09))
    music *= sc[:, None]
    mix = drums * 0.9 + music + fx
    fade = np.ones(N); fl = int(1.0 * SR); fade[-fl:] = np.linspace(1, 0, fl) ** 2
    mix *= fade[:, None]
    mix = np.tanh(mix / np.abs(mix).max() * 1.6) * 0.89
    car = CFG["car"]
    name = out or f"{car['year']} {car['make']} {car['model_full']} {FOLDER.name.split()[-1]} - Reel with music.mp4"
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "track.wav"
        wavfile.write(wav, SR, (mix * 32767).astype(np.int16))
        dst = OUTDIR / name
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(REEL), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", str(dst)], check=True)
    print("wrote", dst, f"{DUR:.1f}s drop {DROP:.2f}s")


if __name__ == "__main__":
    main(sys.argv[2] if len(sys.argv) > 2 else None)
