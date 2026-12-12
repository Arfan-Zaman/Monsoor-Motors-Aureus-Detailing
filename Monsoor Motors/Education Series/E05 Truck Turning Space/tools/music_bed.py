"""Music bed for E05: CC0 "Commercial Music I Guess" by Seth_Makes_Sounds (Freesound 655513).
Source lives in Brand Kit/03 Video/Music/2026-12-13 CC0 Freesound/. Writes audio/music.wav, the length of the film.
About 13 dB under the voice; dips on "Wrong."; plays backwards under the rewind; lifts on the end card."""
import json, subprocess, wave, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
SRC = Path.home() / "Documents/Monsoor Motors PTY LTD/Monsoor Motors/Brand Kit/03 Video/Music/2026-12-13 CC0 Freesound/Commercial-Music-I-Guess_Seth_Makes_Sounds_CC0.mp3"
SR = 48000
B = json.loads((HERE / "beats.json").read_text())["beats"]; T = B["total"]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
m = np.frombuffer(raw, np.int16).astype(np.float32).reshape(-1, 2) / 32768
START = 15.98                                  # open on the full-band downbeat (16.0 s) so music plays from the first frame
src = m[int(START * SR):]
N = int(T * SR)
out = np.zeros((N, 2), np.float32)
# timeline position -> track position: forward, backwards during the rewind, then forward again
rw0, rw1 = B["rw"], B["s3"] + 0.25
pos = np.arange(N) / SR
tpos = pos.copy()
inside = (pos >= rw0) & (pos < rw1)
tpos[inside] = rw0 - (pos[inside] - rw0) * 1.6          # runs back, a bit faster
after = pos >= rw1
tpos[after] = (rw0 - (rw1 - rw0) * 1.6) + (pos[after] - rw1)
idx = np.clip((tpos * SR).astype(int), 0, len(src) - 1)
out = src[idx]
# gain envelope in dB (0 = track level), keyed in seconds
keys = [(0, -40), (0.02, -13), (B["s2"] - 0.05, -13), (B["s2"] + 0.05, -26), (B["s2"] + 1.1, -26), (B["s2"] + 1.8, -14),
        (B["rw"], -14), (B["s3"] + 0.25, -11), (B["s3"] + 0.6, -14),
        (B["tt"] - 0.1, -14), (B["tt"] + 0.4, -10), (B["s9"] + 0.2, -14),
        (B["end"] - 0.5, -14), (B["end"] + 0.3, -7), (T - 1.6, -7), (T, -60)]
kt, kv = zip(*keys)
env = 10 ** ((np.interp(pos, kt, kv) - 3.0) / 20)   # -3 dB: about 13 dB under the voice
out = out * env[:, None]
with wave.open(str(HERE / "audio/music.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
print("music", round(T, 2), "s")
