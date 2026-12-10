"""Original score + sound design for the Monsoor Motors YouTube intro (30 s).

Everything here is synthesised from scratch (no samples, no third-party music),
so the result is wholly owned by Monsoor Motors Pty Ltd and copyright-free.

120 BPM, 1 bar = 2 s. Sections follow the picture:
  0-4  hook       dark pad, sub pulse, ticking hats
  4-8  promise    pad opens, kick enters
  8-20 pillars    full groove: kick, clap, bass, arp pluck
  20-22 promise cards  breakdown (pad + soft pluck)
  22-24 riser
  24   logo impact, pad tail to 30

Run:  /opt/miniconda3/bin/python -I tools/make_audio.py
Writes assets/music_raw.wav and assets/sfx_raw.wav (then loudness-normalise with ffmpeg).
"""
import os
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
DUR = 30.0
N = int(SR * DUR)
BPM = 120
BEAT = 60 / BPM          # 0.5 s
BAR = BEAT * 4           # 2 s
rng = np.random.default_rng(20261211)   # seeded: same file every run

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")


def t_arr(n):
    return np.arange(n) / SR


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def place(buf, x, start, gain=1.0):
    i = int(round(start * SR))
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * gain


def env_adsr(n, a, d, s, r, sustain_len=None):
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    if sustain_len is None:
        sustain_len = max(0, n - a_n - d_n - r_n)
    e = np.concatenate([
        np.linspace(0, 1, max(a_n, 1), endpoint=False),
        np.linspace(1, s, max(d_n, 1), endpoint=False),
        np.full(int(sustain_len), s),
        np.linspace(s, 0, max(r_n, 1)),
    ])
    if len(e) < n:
        e = np.pad(e, (0, n - len(e)))
    return e[:n]


def lp(x, fc, order=2):
    b, a = signal.butter(order, min(fc, SR * 0.45) / (SR / 2), "low")
    return signal.lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = signal.butter(order, fc / (SR / 2), "high")
    return signal.lfilter(b, a, x)


def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), hi / (SR / 2)], "band")
    return signal.lfilter(b, a, x)


def saw(freq, n, phase=0.0):
    # band-limited-ish saw via polyBLEP-free additive (enough harmonics for pads)
    t = t_arr(n)
    out = np.zeros(n)
    kmax = int(min(40, (SR / 2.2) // freq))
    for k in range(1, kmax + 1):
        out += np.sin(2 * np.pi * k * freq * t + phase * k) / k
    return out * (2 / np.pi)


def reverb_ir(seconds=2.4, damp=3.2):
    n = int(seconds * SR)
    t = t_arr(n)
    ir = np.zeros((n, 2))
    for c in range(2):
        noise = rng.standard_normal(n)
        noise = lp(noise, 6500)
        ir[:, c] = noise * np.exp(-damp * t)
    ir[: int(0.012 * SR)] = 0  # pre-delay
    return ir / np.sqrt((ir ** 2).sum(axis=0, keepdims=True))


IR = reverb_ir()


def verb(mono_or_st, wet=0.3):
    x = mono_or_st
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    y = np.zeros_like(x)
    for c in range(2):
        y[:, c] = signal.fftconvolve(x[:, c], IR[:, c])[: len(x)]
    return x * (1 - wet) + y * wet


def stereo(x, pan=0.0):
    l = np.cos((pan + 1) * np.pi / 4)
    r = np.sin((pan + 1) * np.pi / 4)
    return np.stack([x * l, x * r], axis=1)


# ---------------------------------------------------------------- harmony
# One chord per bar (15 bars). MIDI notes, root first.
CHORDS = {
    "Am": [57, 60, 64, 69], "F": [53, 57, 60, 65], "C": [48, 55, 60, 64],
    "G": [55, 59, 62, 67], "Asus": [57, 59, 64, 69], "Fmaj7": [53, 57, 60, 64],
}
PROG = ["Am", "Asus", "F", "G", "Am", "F", "C", "G", "Am", "F", "Fmaj7", "G", "C", "C", "C"]

# ---------------------------------------------------------------- stems
pad = np.zeros(N)
bass = np.zeros(N)
drums = np.zeros(N)
pluck = np.zeros(N)
fx = np.zeros(N)

# Pad: detuned saws, brightness follows the story.
pad_cut = [500, 650, 1100, 1300, 1700, 1700, 1800, 1900, 1800, 1800, 1300, 1600, 3200, 2600, 1800]
pad_gain = [0.55, 0.6, 0.75, 0.8, 0.7, 0.7, 0.72, 0.75, 0.72, 0.72, 0.85, 0.9, 1.0, 0.95, 0.9]
for b, name in enumerate(PROG):
    start = b * BAR
    length = BAR + 0.6 if b < 12 else (DUR - start)
    n = int(length * SR)
    chord = CHORDS[name]
    voice = np.zeros(n)
    for m in chord:
        for det in (-0.09, 0.0, 0.08):
            voice += saw(midi(m + det), n, phase=rng.uniform(0, 6.28))
    voice /= len(chord) * 3
    voice = lp(voice, pad_cut[b], order=2)
    if b >= 12:  # final chord: slow swell then fade out
        e = env_adsr(n, 0.02, 1.2, 0.75, 2.2)
    else:
        e = env_adsr(n, 0.35, 0.4, 0.85, 0.6)
    place(pad, voice * e * pad_gain[b], start)

# Bass: 8th-note pulse on the chord root, from bar 0 (soft) and full from 4 s.
for b, name in enumerate(PROG[:12]):
    root = CHORDS[name][0] - 24 if CHORDS[name][0] > 52 else CHORDS[name][0] - 12
    f = midi(root)
    for k in range(8):
        st = b * BAR + k * BEAT / 2
        if 20 <= st < 22 and k % 2:  # breakdown: half-time
            continue
        n = int(0.24 * SR)
        t = t_arr(n)
        x = np.sin(2 * np.pi * f * t) + 0.35 * saw(f, n)
        x = lp(x, 420 if st >= 4 else 260)
        e = np.exp(-t * 7) * (1 - np.exp(-t * 400))
        g = 0.35 if st < 4 else (0.55 if st < 20 else 0.4)
        place(bass, x * e * g, st)

# Kick
def kick(gain=1.0, length=0.42):
    n = int(length * SR)
    t = t_arr(n)
    f = 46 + 95 * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 7.5)
    click = hp(rng.standard_normal(n), 2500) * np.exp(-t * 300) * 0.25
    return (x + click) * gain

for i in range(int(DUR / BEAT)):
    st = i * BEAT
    if 4 <= st < 20:
        place(drums, kick(0.95), st)
    elif 22 <= st < 24:
        place(drums, kick(0.55), st)

# Clap on 2 and 4 in the groove
def clap(gain=1.0):
    n = int(0.3 * SR)
    t = t_arr(n)
    noise = bp(rng.standard_normal(n), 900, 5200)
    e = np.zeros(n)
    for off in (0, 0.011, 0.022):
        o = int(off * SR)
        e[o:] += np.exp(-t[: n - o] * (60 if off < 0.02 else 18))
    return noise * e * 0.45 * gain

clap_track = np.zeros(N)
for i in range(int(DUR / BEAT)):
    st = i * BEAT
    if 8 <= st < 20 and i % 2 == 1:
        place(clap_track, clap(), st)

# Hats: 16ths in the hook (ticking clock), offbeat 8ths in the groove
def hat(gain, length=0.06):
    n = int(length * SR)
    t = t_arr(n)
    return hp(rng.standard_normal(n), 7000) * np.exp(-t * 70) * gain

for i in range(int(DUR / (BEAT / 4))):
    st = i * BEAT / 4
    if st < 4:
        place(drums, hat(0.10 + 0.05 * (i % 4 == 2)), st)
    elif 4 <= st < 8 and i % 2 == 0:
        place(drums, hat(0.12 if i % 4 else 0.07), st)
    elif 8 <= st < 20 and i % 4 == 2:
        place(drums, hat(0.2, 0.09), st)
    elif 8 <= st < 20 and i % 2 == 1:
        place(drums, hat(0.07), st)

# Arp pluck: 16ths over chord tones an octave up, the "orange energy"
pattern = [0, 1, 2, 3, 2, 1, 2, 3]
for b, name in enumerate(PROG[:12]):
    for k in range(16):
        st = b * BAR + k * BEAT / 4
        if st < 8 or st >= 22:
            continue
        if 20 <= st < 22 and k % 2:
            continue
        m = CHORDS[name][pattern[k % 8]] + 12
        n = int(0.28 * SR)
        t = t_arr(n)
        x = saw(midi(m), n) * 0.6 + np.sign(np.sin(2 * np.pi * midi(m) * t)) * 0.15
        x = lp(x, 2600 + 1400 * (k % 4 == 0))
        e = np.exp(-t * 16) * (1 - np.exp(-t * 900))
        g = 0.17 if st < 20 else 0.12
        place(pluck, x * e * g, st)

# Riser 22 -> 24: noise swell with rising band + rising tone
n = int(2.0 * SR)
t = t_arr(n)
noise = rng.standard_normal(n)
riser = np.zeros(n)
for seg in range(20):
    a, z = seg * n // 20, (seg + 1) * n // 20
    lo = 300 + seg * 260
    riser[a:z] = bp(noise, lo, lo * 2.2)[a:z]
riser *= (t / 2.0) ** 2.2 * 0.55
tone_f = 220 * 2 ** (t / 2.0 * 1.0)
riser += np.sin(2 * np.pi * np.cumsum(tone_f) / SR) * (t / 2.0) ** 3 * 0.12
place(fx, riser, 22.0)

# Impact at 24.0 (+1 frame): sub boom + filtered crash
IMP = 24.0 + 1 / 60
n = int(4.5 * SR)
t = t_arr(n)
f = 34 + 60 * np.exp(-t * 9)
boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6) * 1.0
crash = lp(hp(rng.standard_normal(n), 1800), 9000) * np.exp(-t * 2.3) * 0.32
place(fx, boom, IMP)
place(fx, crash, IMP)
place(drums, kick(1.0, 0.6), IMP)

# ---------------------------------------------------------------- mix
# Sidechain: duck pad and bass on each kick.
duck = np.ones(N)
for i in range(int(DUR / BEAT)):
    st = i * BEAT
    if 4 <= st < 20:
        a = int(st * SR)
        L = int(0.3 * SR)
        tt = t_arr(L)
        d = 1 - 0.45 * np.exp(-tt * 14)
        duck[a:a + L] = np.minimum(duck[a:a + L], d[: max(0, min(L, N - a))])

pad_st = verb(pad * duck, wet=0.35)
# widen pad with a short Haas offset
haas = int(0.011 * SR)
pad_st[:, 1] = np.concatenate([np.zeros(haas), pad_st[:-haas, 1]])
bass_st = stereo(bass * duck)
drums_st = stereo(drums)
clap_st = verb(stereo(clap_track, 0.0), wet=0.3)
# ping-pong the pluck
pl_l = pluck.copy()
pl_r = np.concatenate([np.zeros(int(BEAT * 0.75 * SR)), pluck[: -int(BEAT * 0.75 * SR)]]) * 0.55
pluck_st = verb(np.stack([pl_l + pl_r * 0.3, pl_r + pl_l * 0.7], axis=1), wet=0.3)
fx_st = verb(fx, wet=0.25)

mix = pad_st * 0.55 + bass_st * 0.9 + drums_st * 0.85 + clap_st * 0.55 + pluck_st * 0.8 + fx_st * 0.85

# Master fade in/out
fade_in = int(0.4 * SR)
mix[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
fo_start = int(27.6 * SR)
mix[fo_start:] *= np.linspace(1, 0, N - fo_start)[:, None] ** 1.5
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix /= np.max(np.abs(mix)) / 0.89
wavfile.write(os.path.join(OUT, "music_raw.wav"), SR, (mix * 32767).astype(np.int16))

# ---------------------------------------------------------------- sound effects
sfx = np.zeros((N, 2))


def whoosh(length, lo, hi, pan_from, pan_to, gain, peak=0.55):
    n = int(length * SR)
    t = t_arr(n) / length
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    segs = 24
    for s in range(segs):
        a, z = s * n // segs, (s + 1) * n // segs
        c = lo + (hi - lo) * np.sin(np.pi * min(1.0, (s + 0.5) / segs / peak / 2) )
        out[a:z] = bp(noise, max(80, c * 0.6), c * 1.6)[a:z]
    e = np.where(t < peak, (t / peak) ** 2, ((1 - t) / (1 - peak)) ** 1.6)
    out *= e * gain
    pans = np.linspace(pan_from, pan_to, n)
    l = np.cos((pans + 1) * np.pi / 4)
    r = np.sin((pans + 1) * np.pi / 4)
    return np.stack([out * l, out * r], axis=1)


def place_st(buf, x, start, gain=1.0):
    i = int(round(start * SR))
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i] * gain


def pop(gain=0.5):
    n = int(0.18 * SR)
    t = t_arr(n)
    f = 900 * np.exp(-t * 30) + 260
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28)
    return stereo(lp(x, 3000) * gain)


def thump(gain=0.4):
    n = int(0.25 * SR)
    t = t_arr(n)
    x = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 10) + 60) / SR) * np.exp(-t * 18)
    x += bp(rng.standard_normal(n), 200, 1200) * np.exp(-t * 40) * 0.3
    return stereo(x * gain)


# Light trails on the road (peaks timed to the streak crossing centre frame)
place_st(sfx, whoosh(0.9, 400, 2600, -0.9, 0.9, 0.55, peak=0.5), 0.2)
place_st(sfx, whoosh(1.0, 300, 2000, 0.9, -0.9, 0.45, peak=0.5), 0.47)
place_st(sfx, whoosh(0.7, 500, 3000, -0.8, 0.0, 0.5, peak=0.7), 3.45)
# Whip transitions (three takes, varied)
place_st(sfx, whoosh(0.55, 350, 2400, 0.6, -0.7, 0.5, peak=0.62), 7.5)
place_st(sfx, whoosh(0.5, 450, 2800, 0.7, -0.6, 0.45, peak=0.66), 11.52)
place_st(sfx, whoosh(0.6, 300, 2200, 0.5, -0.8, 0.5, peak=0.6), 15.47)
place_st(sfx, whoosh(0.65, 250, 1800, 0.0, 0.0, 0.42, peak=0.62), 19.45)
# Pops on landings
place_st(sfx, pop(0.35), 10.55 + 1 / 60)          # Perth pin lands on the globe
place_st(sfx, pop(0.3), 17.55 + 1 / 60)            # tick lands on the 3D tag
# Thumps as "Licensed. Local. Honest." land, one per beat
for i, at in enumerate((20.3, 20.8, 21.3)):
    place_st(sfx, thump(0.3 + 0.08 * i), at + 0.05)

sfx /= max(1e-9, np.max(np.abs(sfx))) / 0.7
wavfile.write(os.path.join(OUT, "sfx_raw.wav"), SR, (sfx * 32767).astype(np.int16))
print("wrote music_raw.wav and sfx_raw.wav")
