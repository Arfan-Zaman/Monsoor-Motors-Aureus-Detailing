"""Quiet synthesised sound effects for the finance reel. Usage: python sfx.py out.wav"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter

SR, DUR = 48000, 32.5
rng = np.random.default_rng(7)
mix = np.zeros(int(SR * DUR))

def put(sig, t, gain_db):
    i = int(t * SR); sig = sig * 10 ** (gain_db / 20)
    n = min(len(sig), len(mix) - i)
    if n > 0: mix[i:i + n] += sig[:n]

def pop(f0=520, f1=260, d=0.07):
    t = np.arange(int(SR * d)) / SR
    f = f0 * (f1 / f0) ** (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 55) * np.minimum(1, t * 900)

def tick(d=0.02, f=2400):
    t = np.arange(int(SR * d)) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 320)

def whoosh(d=0.34):
    n = int(SR * d); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    out = np.zeros(n)
    for k in range(6):                       # swept band-pass in slices
        a, b = k * n // 6, (k + 1) * n // 6
        fc = 500 + 2600 * np.sin(np.pi * (k + .5) / 6)
        bb, aa = butter(2, [fc * .6 / (SR / 2), fc * 1.6 / (SR / 2)], btype='band')
        out[a:b] = lfilter(bb, aa, x)[a:b]
    return out * np.sin(np.pi * t / d) ** 2 * 0.6

def buzz(d=0.5):
    t = np.arange(int(SR * d)) / SR
    return np.sign(np.sin(2 * np.pi * 150 * t)) * 0.25 * (np.sin(2 * np.pi * 9 * t) > -0.2) * np.sin(np.pi * t / d) ** 0.5

for t in [0.54, 1.52, 1.98, 2.86, 5.48, 6.14, 6.56, 7.04, 7.46, 9.18, 9.40, 11.10, 11.42, 12.56, 13.54, 13.78,
          16.06, 16.78, 23.80, 25.32, 26.54, 26.92, 27.98, 28.38, 29.18, 29.46, 30.44]:
    put(pop(), t, -24)
put(pop(180, 90, 0.12), 11.27, -20)          # pin lands
for t in [15.44, 15.62, 15.80]: put(tick(), t, -24)
for i in range(20): put(tick(0.012, 3000 + 400 * rng.random()), 19.08 + i * 0.046, -32)
for t in [10.96, 12.36, 18.48, 23.48, 29.98]: put(whoosh(), t, -19)
put(whoosh(0.5), 13.84, -25)                 # cars drive in
bb, aa = butter(2, 900 / (SR / 2), btype='low')
put(lfilter(bb, aa, buzz()), 24.64, -24)     # phone vibration

wavfile.write(sys.argv[1], SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
