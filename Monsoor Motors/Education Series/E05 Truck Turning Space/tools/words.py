"""Word timings for every narration line (whisper-cli, large-v3-turbo) -> words.json.
Script words are kept (spelling, punctuation); whisper only gives the times.
Run after tools/trim_vo.py:  /opt/miniconda3/bin/python -I tools/words.py"""
import json, re, subprocess, tempfile, runpy
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
LINES = runpy.run_path(str(HERE / "tools/build.py"), run_name="lib")["LINES"]
MODEL = Path.home() / ".cache/whisper.cpp/ggml-large-v3-turbo.bin"
out = {}
for i, (k, _, spoken) in enumerate(LINES, 1):
    src = HERE / f"audio/{i:02d}.wav"
    with tempfile.TemporaryDirectory() as td:
        w16 = Path(td) / "a.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ar", "16000", "-ac", "1", str(w16)], check=True)
        txt = subprocess.run(["whisper-cli", "-m", str(MODEL), "-f", str(w16), "-ml", "1", "-sow"], capture_output=True, text=True).stdout
    heard = []
    for m in re.finditer(r"\[(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+)\][ \t]+(\S+)", txt):
        t0 = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]); t1 = int(m[4]) * 3600 + int(m[5]) * 60 + float(m[6])
        if re.search(r"[A-Za-z0-9]", m[7]): heard.append((t0, t1, m[7]))
    script = spoken.split()
    if len(heard) == len(script):
        words = [{"w": s, "t0": round(h[0], 3), "t1": round(h[1], 3)} for s, h in zip(script, heard)]
        how = "whisper"
    else:  # fall back: spread over the heard span
        a = heard[0][0] if heard else 0.0; b = heard[-1][1] if heard else 2.0
        n = len(script); words = [{"w": s, "t0": round(a + (b - a) * j / n, 3), "t1": round(a + (b - a) * (j + 1) / n, 3)} for j, s in enumerate(script)]
        how = f"spread ({len(heard)} heard vs {n})"
    out[k] = words
    print(k, how)
(HERE / "words.json").write_text(json.dumps(out, indent=1))
