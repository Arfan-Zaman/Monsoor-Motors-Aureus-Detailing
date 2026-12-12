"""Sound bed for E05, all synthesised (no outside audio): room tone, indicator tick-tock synced to the
blink in road.html, soft ticks on label pops, rewind sweep, whooshes, a low thump when the trailer
reaches the ghost car. Writes audio/sfx-bed.wav. Run after tools/build.py --audio."""
import json, math, wave, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
SR = 48000
B = json.loads((HERE / "beats.json").read_text())["beats"]
T = B["total"]; N = int(T * SR)
rng = np.random.default_rng(7)
bed = np.zeros(N, np.float32)

def add(sig, t, gain=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N: bed[i:j] += sig[: j - i] * gain

def env(n, a, d):
    e = np.ones(n); na = max(1, int(a * SR)); nd = max(1, int(d * SR))
    e[:na] = np.linspace(0, 1, na); e[-nd:] *= np.linspace(1, 0, nd) ** 2; return e

def lp(x, a):  # one-pole low-pass
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += a * (v - acc); y[i] = acc
    return y

# room tone: brown-ish noise, very quiet
room = np.cumsum(rng.standard_normal(N)).astype(np.float32); room -= lp(room, 0.0005); room /= np.abs(room).max() + 1e-9
bed += room * 0.012

def click(freq, dur=0.035):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * math.pi * freq * t) * np.exp(-t * 140) + rng.standard_normal(n) * np.exp(-t * 400) * 0.3).astype(np.float32)

# indicator: tick when the lamp comes on, softer tock when it goes off (period 0.66 s from 0.15 s)
k, t = 0, 0.15
while t < B["end"] - 1.2:
    add(click(2300), t, 0.16); add(click(1500), t + 0.36, 0.11); k += 1; t = 0.15 + 0.66 * k

def tick(t, g=0.22): add(click(3200, 0.03), t, g)
for tt in [0.25, B["s3"] + 0.6, B["s4"] + 0.2, B["s5"] + 0.8, B["s6"] + 0.5, B["s8"] + 0.2, B["s9"] + 1.5, B["s10"] + 1.0]:
    tick(tt)

def whoosh(dur, rise=0.6, g=0.5, rev=False):
    n = int(dur * SR); x = rng.standard_normal(n).astype(np.float32)
    lo = lp(x, 0.02); hi = lp(x, 0.25) - lo
    e = env(n, dur * rise, dur * (1 - rise))
    mix = (lo * 0.6 + hi * np.linspace(0.2, 1, n)) * e
    if rev: mix = mix[::-1]
    return mix / (np.abs(mix).max() + 1e-9) * g

# rewind: warbling reverse sweep
n = int(1.1 * SR); tt = np.arange(n) / SR
f = 900 - 650 * tt / 1.1 + 80 * np.sin(2 * math.pi * 9 * tt)
sweep = np.sin(2 * math.pi * np.cumsum(f) / SR) * env(n, 0.05, 0.3) * 0.18
add(sweep.astype(np.float32) + whoosh(1.1, 0.3, 0.25, rev=True), B["rw"])
add(whoosh(0.7, 0.6, 0.35), B["tt"] - 0.2)
add(whoosh(0.8, 0.7, 0.35), B["end"] - 0.6)
add(whoosh(0.45, 0.5, 0.22), B["s2"] - 0.05)      # punch-in on "Wrong."

# thump when the trailer reaches the ghost car: replay road.html's path and keyframe
L, R = 300, 190; pts = []
def line(a, b):
    d = math.dist(a, b); n = max(2, int(d / 2))
    for i in range(n): u = i / n; pts.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
def bez(p0, p1, p2, p3):
    for i in range(200):
        u = i / 200; v = 1 - u
        pts.append((v**3*p0[0]+3*v*v*u*p1[0]+3*v*u*u*p2[0]+u**3*p3[0], v**3*p0[1]+3*v*v*u*p1[1]+3*v*u*u*p2[1]+u**3*p3[1]))
line((330, 2600), (330, 1800)); line((330, 1800), (330, 1760)); bez((330, 1760), (330, 1640), (470, 1660), (470, 1520)); line((470, 1520), (470, 1180))
cx, cy = 470 - R, 1180
for i in range(300): a = math.pi / 2 * i / 300; pts.append((cx + R * math.cos(a), cy - R * math.sin(a)))
line((cx, cy - R), (-1500, cy - R))
S = [0.0]; PH = [-math.pi / 2]; phi = -math.pi / 2
for i in range(1, len(pts)):
    dx, dy = pts[i][0] - pts[i-1][0], pts[i][1] - pts[i-1][1]; ds = math.hypot(dx, dy); S.append(S[-1] + ds)
    if ds: phi += math.sin(math.atan2(dy, dx) - phi) * ds / L
    PH.append(phi)
SW = next(S[i] for i, p in enumerate(pts) if p[1] <= 1180)
def at(s):
    i = min(range(len(S)), key=lambda k: abs(S[k] - s)); return pts[i], PH[i]
SHIT = None
s = SW
while s < S[-1]:
    (x, y), ph = at(s); a = ph + math.pi / 2
    if any(abs(x + (-34) * math.cos(a) - ly * math.sin(a) - 330) < 30 and abs(y + (-34) * math.sin(a) + ly * math.cos(a) - 1262) < 58 for ly in range(-20, 351, 10)):
        SHIT = s; break
    s += 4
s0, s1, t0, t1 = SW, SHIT + 520, B["s7"], B["tt"] - 0.3
target = (SHIT - s0) / (s1 - s0)
u = math.acos(1 - 2 * target) / math.pi          # inverse of sine.inOut
thit = t0 + u * (t1 - t0)
n = int(0.6 * SR); tt = np.arange(n) / SR
thump = (np.sin(2 * math.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 7) + lp(rng.standard_normal(n).astype(np.float32), 0.05) * np.exp(-tt * 12) * 2).astype(np.float32)
add(thump / np.abs(thump).max() * 0.55, thit)
print("hit at", round(thit, 2), "s")

bed = np.clip(bed, -1, 1)
with wave.open(str(HERE / "audio/sfx-bed.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bed * 32767).astype(np.int16).tobytes())
print("bed", round(T, 2), "s")
