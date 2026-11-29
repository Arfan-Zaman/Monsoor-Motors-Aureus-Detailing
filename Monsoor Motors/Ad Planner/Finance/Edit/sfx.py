"""Sound effects for the finance reel, synthesised so nothing is copied from anyone.
Usage: python sfx.py out.wav
Everything is short and sits well under the voice; whooshes land on transitions (pauses in speech)."""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR, DUR = 48000, 32.5
rng = np.random.default_rng(11)
mix = np.zeros((int(SR * DUR), 2))

def db(x): return 10 ** (x / 20)
def bp(x, lo, hi, order=2): return sosfilt(butter(order, [lo / (SR / 2), hi / (SR / 2)], btype='band', output='sos'), x)
def lp(x, f, order=2): return sosfilt(butter(order, f / (SR / 2), btype='low', output='sos'), x)
def hp(x, f, order=2): return sosfilt(butter(order, f / (SR / 2), btype='high', output='sos'), x)
def tt(d): return np.arange(int(SR * d)) / SR

def put(sig, t, gain_db, pan=0.0):
    """pan -1 (left) .. 1 (right)"""
    sig = sig / (np.max(np.abs(sig)) + 1e-9) * db(gain_db)
    i = int(t * SR); n = min(len(sig), len(mix) - i)
    if n <= 0: return
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    mix[i:i + n, 0] += sig[:n] * l * 1.414
    mix[i:i + n, 1] += sig[:n] * r * 1.414

def whoosh(d=0.42, lo=350, hi=5200, up=True):
    """Airy swept noise: overlapping band-passed noise grains whose centre frequency glides."""
    n = int(SR * d); t = tt(d); out = np.zeros(n); x = rng.standard_normal(n)
    bands = 14
    for k in range(bands):
        u = (k + .5) / bands
        fc = lo * (hi / lo) ** (u if up else 1 - u)
        g = np.exp(-0.5 * ((t / d - (0.18 + 0.6 * u)) / 0.16) ** 2)
        out += bp(x, fc * 0.72, min(fc * 1.38, SR / 2 - 200)) * g
    return out * np.sin(np.pi * t / d) ** 1.5

def pop(f0=640, f1=300, d=0.09):
    t = tt(d); f = f0 * (f1 / f0) ** (t / d)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 48)
    return (body + 0.25 * hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 400)) * np.minimum(1, t * 1500)

def click(d=0.045):
    t = tt(d)
    return bp(rng.standard_normal(len(t)), 1800, 6500) * np.exp(-t * 260) + 0.6 * np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 180)

def key(d=0.06):
    """One mechanical key press: bright click plus a soft low thock."""
    t = tt(d); f = 2600 + 1800 * rng.random()
    return (bp(rng.standard_normal(len(t)), f * .6, f * 1.6) * np.exp(-t * 330)
            + 0.8 * np.sin(2 * np.pi * (170 + 60 * rng.random()) * t) * np.exp(-t * 95)) * (0.75 + 0.25 * rng.random())

def chime(notes=(1046.5, 1568.0), d=0.75, gap=0.085):
    """Soft two-note success ding."""
    out = np.zeros(int(SR * (d + gap * len(notes))))
    for i, f in enumerate(notes):
        t = tt(d)
        s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 9) + 0.15 * np.sin(2 * np.pi * f * 3.02 * t) * np.exp(-t * 14)) * np.exp(-t * 6.5) * np.minimum(1, t * 600)
        a = int(i * gap * SR); out[a:a + len(s)] += s
    return out

def thump(d=0.22, f0=120, f1=48):
    """Low hit for camera punch-ins."""
    t = tt(d); f = f0 * (f1 / f0) ** (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 20) * np.minimum(1, t * 800)

def buzz(d=0.62):
    """Phone vibrating on a desk: two pulses."""
    t = tt(d)
    carrier = np.sign(np.sin(2 * np.pi * 165 * t)) + 0.5 * np.sin(2 * np.pi * 330 * t)
    gate = ((t % 0.33) < 0.22).astype(float)
    return lp(carrier * gate, 1200) * np.minimum(1, t * 60)

def riser(d=0.6):
    t = tt(d); n = len(t); x = rng.standard_normal(n); out = np.zeros(n)
    for k in range(10):
        u = (k + .5) / 10; fc = 500 * 12 ** u
        out += bp(x, fc * .75, min(fc * 1.35, SR / 2 - 200)) * np.exp(-0.5 * ((t / d - u) / 0.2) ** 2)
    return out * (t / d) ** 2

# ---- cue sheet (seconds on the edit timeline) ----
# key words landing
for t, pan in [(0.30, -.2), (0.54, .1), (1.52, -.1), (1.98, .1), (5.48, -.3), (6.14, .3), (7.04, -.1), (9.18, 0), (9.40, 0),
               (11.42, 0), (13.54, -.1), (13.78, .1), (16.06, 0), (26.54, -.1), (26.92, .1), (29.18, -.1), (29.46, .1)]:
    put(pop(), t, -17, pan)
# plates, pills and rows popping in
for t, pan in [(2.86, 0), (12.56, 0), (15.44, -.2), (15.62, 0), (15.80, .2), (16.78, 0), (18.86, 0), (23.80, -.2), (25.32, .2),
               (27.98, -.2), (28.38, .2), (30.44, 0), (30.58, 0), (30.72, 0)]:
    put(click(), t, -18, pan)
# camera punch-ins to the tight shot
for t in [7.04, 26.54, 29.18]: put(thump(), t, -15)
# success dings on the ticks
put(chime(), 2.12, -22)
put(chime(), 7.60, -20)
put(chime((1318.5, 1975.5)), 29.50, -21)
put(chime((784.0, 1174.7, 1568.0), d=1.2, gap=0.11), 30.28, -19)      # end card
put(pop(900, 500, 0.12), 6.56, -18)                                    # the big question mark
# transitions (they sit in the gaps between sentences)
put(whoosh(up=True), 10.90, -13, -.3)
put(thump(0.26, 150, 55), 11.27, -14)                                  # pin lands
put(whoosh(up=False), 12.32, -14, .3)
put(whoosh(0.5, up=True), 18.42, -13, 0)                               # phone slides up
put(whoosh(0.4, up=False), 23.44, -14, 0)
put(riser(0.55), 29.72, -18)
put(whoosh(0.5, up=False), 29.96, -13)
# cars drive in, left to right
put(whoosh(0.6, 250, 2600, up=True), 13.84, -17, -.6)
put(whoosh(0.6, 250, 2600, up=False), 14.02, -19, .6)
# typing the web address: 20 key presses, slightly uneven
tk = 19.08
for i in range(20):
    put(key(), tk, -19 + 2 * rng.random(), rng.uniform(-.25, .25)); tk += 0.046 * rng.uniform(0.8, 1.2)
put(click(), 20.84, -19)                                               # logo highlight
put(whoosh(1.0, 300, 1800, up=True), 22.36, -22)                       # page scroll
# phone call
put(buzz(), 24.64, -19, .1)

peak = np.max(np.abs(mix)); print('sfx peak dBFS', round(20 * np.log10(peak), 1))
wavfile.write(sys.argv[1], SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
