"""Trim narration: cut lead/tail silence, shorten pauses over 0.5 s to 0.35 s. Speech is never retimed.
Run: /opt/miniconda3/bin/python -I tools/trim_vo.py   (audio/raw/NN.wav -> audio/NN.wav, 48 kHz mono)"""
import subprocess, numpy as np, wave
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
SR = 48000
for i in range(1, 12):
    src = HERE / f"audio/raw/{i:02d}.wav"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = SR // 100
    rms = np.array([np.sqrt(np.mean(x[k:k + hop] ** 2) + 1e-12) for k in range(0, len(x), hop)])
    db = 20 * np.log10(rms)
    loud = db > (db.max() - 38)
    idx = np.where(loud)[0]
    a, b = max(0, idx[0] - 4), min(len(loud), idx[-1] + 8)
    keep, k = [], a
    while k < b:
        if not loud[k]:
            j = k
            while j < b and not loud[j]: j += 1
            run = j - k
            if run > 50: keep += list(range(k, k + 17)) + list(range(j - 18, j))
            else: keep += list(range(k, j))
            k = j
        else:
            keep.append(k); k += 1
    segs = np.concatenate([x[f * hop:(f + 1) * hop] for f in keep])
    # 8 ms fades at the ends
    f = int(0.008 * SR); segs[:f] *= np.linspace(0, 1, f); segs[-f:] *= np.linspace(1, 0, f)
    out = HERE / f"audio/{i:02d}.wav"
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(segs, -1, 1) * 32767).astype(np.int16).tobytes())
    print(f"{i:02d} {len(x)/SR:.2f}s -> {len(segs)/SR:.2f}s")
