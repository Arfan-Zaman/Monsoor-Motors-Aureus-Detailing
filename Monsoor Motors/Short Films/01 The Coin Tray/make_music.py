"""Original piano score for "The Coin Tray" (synthesised here, so it is ours: no licence needed).

Run:  /opt/miniconda3/bin/python -I "Short Films/01 The Coin Tray/make_music.py"
Writes audio/score.wav (60 s, 48 kHz stereo). D major, 72 bpm, 18 bars of 4 beats.
"""
import numpy as np, wave, pathlib
SR, BPM = 48000, 72
BEAT = 60 / BPM
OUT = pathlib.Path(__file__).resolve().parent / "audio"; OUT.mkdir(exist_ok=True)
N = int(SR * 62)
L, Rr = np.zeros(N), np.zeros(N)
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def f(name):
    return 440 * 2 ** ((NOTE[name[:-1]] + 12 * (int(name[-1]) + 1) - 69) / 12)


def note(name, beat, vel=0.5, dur=4.0, pan=0.0):
    fr, t0 = f(name), int(beat * BEAT * SR)
    n = int(min(dur * BEAT + 2.5, 7) * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for h in range(1, 9):
        fh = fr * h * (1 + 0.0004 * h * h)                      # slight piano inharmonicity
        if fh > SR / 2: break
        s += np.sin(2 * np.pi * fh * t) * (1 / h ** 1.6) * np.exp(-t * (0.9 + 0.55 * h) * (fr / 220) ** 0.35)
    s *= np.minimum(t / 0.004, 1)                               # soft hammer attack
    rel = int(dur * BEAT * SR)
    if rel < n: s[rel:] *= np.exp(-(t[rel:] - t[rel]) * 5)
    s *= vel * 0.22
    e = min(N, t0 + n)
    L[t0:e] += s[:e - t0] * (1 - 0.5 * pan); Rr[t0:e] += s[:e - t0] * (1 + 0.5 * pan)


CH = {"D": ["D2", "A2", "D3", "F#3", "A3"], "A": ["C#2", "A2", "C#3", "E3", "A3"],
      "Bm": ["B1", "F#2", "B2", "D3", "F#3"], "G": ["G1", "D2", "G2", "B2", "D3"]}
PROG = ["D", "A", "Bm", "G"] * 4 + ["D", "D"]
# (bars are 0-based) melody: (bar, beat, note, velocity)
MEL = [(0, 0, "F#4", .5), (1, 0, "E4", .45), (2, 0, "D4", .45), (2, 2, "F#4", .4),
       (3, 0, "B4", .55), (3, 2, "A4", .5), (4, 0, "F#4", .55), (4, 2, "A4", .5), (5, 0, "E4", .5), (5, 3, "F#4", .45),
       (6, 0, "D5", .6), (6, 2, "B4", .5), (7, 0, "B4", .55), (7, 1.5, "A4", .5), (7, 3, "G4", .45),
       (8, 0, "A4", .6), (8, 2, "D5", .6), (9, 0, "E5", .65), (9, 2, "C#5", .55), (10, 0, "D5", .5), (10, 2, "B4", .45),
       (11, 0, "B4", .4), (12, 0, "A4", .35), (13, 0, "E4", .3), (13, 2.5, "C#4", .28),
       (14, 0, "D4", .45), (14, 2, "F#4", .5), (15, 0, "B4", .6), (15, 2, "A4", .55),
       (16, 0, "F#4", .55), (16, 2, "A4", .5), (17, 0, "D5", .55)]
for b, ch in enumerate(PROG):
    c, t0 = CH[ch], b * 4
    if b < 3 or b in (12, 13):                                   # sparse: bass and one fifth
        note(c[0], t0, .45, 4); note(c[2], t0 + 2, .3, 2, -.2)
    elif b in (10, 11):                                          # thinning out
        note(c[0], t0, .45, 4); note(c[2], t0 + 1, .3, 3); note(c[3], t0 + 2, .28, 2, .2)
    elif b >= 17:
        for i, n_ in enumerate(c): note(n_, t0 + i * 0.12, .5, 8, (i - 2) * .15)
    else:                                                        # rolling arpeggio
        v = .42 + .03 * min(b - 3, 6)
        note(c[0], t0, v + .08, 4, -.2)
        for i, k in enumerate([1, 2, 3, 4, 3, 2, 3]):
            note(c[k], t0 + .5 + i * .5, v * (.78 if i % 2 else .9), 1.5, (-.3, .3)[i % 2])
for b, bt, n_, v in MEL:
    note(n_, b * 4 + bt, v * 1.15, 2.5, .1)
# small room reverb
rng = np.random.default_rng(3)
ir = rng.standard_normal(int(SR * 1.8)) * np.exp(-np.arange(int(SR * 1.8)) / SR * 3.2)
ir[:int(SR * .012)] = 0
def wet(x):
    n = 1 << int(np.ceil(np.log2(len(x) + len(ir))))
    return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n))[:len(x)]
L2, R2 = L + .012 * wet(L), Rr + .012 * wet(Rr[::-1])[::-1] * 0 + .012 * wet(Rr)
st = np.stack([L2, R2], 1)[:SR * 60]
fade = np.ones(len(st)); k = int(SR * 2.5); fade[-k:] = np.linspace(1, 0, k) ** 1.5
st = st * fade[:, None]; st = st / np.abs(st).max() * 0.8
with wave.open(str(OUT / "score.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype("<i2").tobytes())
print("score.wav", len(st) / SR, "s")
