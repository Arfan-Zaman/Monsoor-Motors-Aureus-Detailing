"""E05: tighten the narrator's pauses and join the 11 lines into one track.

Pauses inside a line longer than MAX_GAP are shortened to MAX_GAP (speech is never sped up).
Writes video/assets/narration.wav (48 kHz mono) and video/assets/lines.json (start/end of each line).
Run: /opt/miniconda3/bin/python -I build_audio.py
"""
import json, os, subprocess, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(HERE, "audio")
OUT = os.path.join(HERE, "video", "assets")
SR = 48000
MAX_GAP = 0.30          # longest pause kept inside a line
LEAD = 0.25             # silence before the first word
FILES = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11b"]
# pause after each line (seconds): breathing room where the picture needs it
AFTER = [0.15, 0.55, 0.45, 0.45, 0.45, 0.45, 0.45, 0.40, 0.55, 0.45, 0.0]


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def tighten(x):
    win = int(0.01 * SR)
    n = len(x) // win
    rms = np.sqrt(np.mean(x[: n * win].reshape(n, win) ** 2, axis=1) + 1e-12)
    loud = 20 * np.log10(rms) > -42
    idx = np.where(loud)[0]
    if not len(idx):
        return x
    first, last = idx[0], idx[-1]
    keep, gap = [], 0
    for i in range(first, last + 1):
        if loud[i]:
            gap = 0
            keep.append(i)
        else:
            gap += 1
            if gap * 0.01 <= MAX_GAP:
                keep.append(i)
    segs = [x[i * win:(i + 1) * win] for i in keep]
    y = np.concatenate(segs)
    # 5 ms fades on the joins are implicit: windows cut in silence, so no clicks
    return y


def main():
    os.makedirs(OUT, exist_ok=True)
    parts, lines, t = [np.zeros(int(LEAD * SR), np.float32)], [], LEAD
    for f, after in zip(FILES, AFTER):
        y = tighten(load(os.path.join(AUD, f + ".wav")))
        lines.append({"line": f[:2], "start": round(t, 3), "end": round(t + len(y) / SR, 3)})
        parts += [y, np.zeros(int(after * SR), np.float32)]
        t += len(y) / SR + after
    y = np.concatenate(parts)
    peak = np.max(np.abs(y))
    y = y * (10 ** (-1.5 / 20) / peak)       # peak at -1.5 dBFS
    with wave.open(os.path.join(OUT, "narration.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes())
    json.dump(lines, open(os.path.join(OUT, "lines.json"), "w"), indent=1)
    print(f"total {len(y)/SR:.2f}s")
    for l in lines:
        print(l)


if __name__ == "__main__":
    main()
