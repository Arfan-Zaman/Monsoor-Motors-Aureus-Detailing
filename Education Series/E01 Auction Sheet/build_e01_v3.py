"""E01 v3 "3 checks": tighten the voice take and print the phrase table.

Run:  /opt/miniconda3/bin/python -I "Education Series/E01 Auction Sheet/build_e01_v3.py"

The take has long pauses (the model stretched every "..."). This keeps every spoken chunk
untouched (no retiming) and only shortens the silences between them:
pauses inside a sentence -> IN_GAP, the pauses before each numbered check -> STEP_GAP.
Output: audio/E01-v3-voice-edit.wav and E01-v3-chunks.json (new start/end of every chunk).
"""
import json
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "audio" / "E01-v3-voice-take1.wav"
OUT = HERE / "audio" / "E01-v3-voice-edit.wav"
LEAD = 0.30       # silence before the first word
IN_GAP = 0.26     # longest pause kept inside a section
STEP_GAP = 0.55   # pause before "One", "Two", "Three" and the close
PAD = 0.04        # keep a little air each side of a chunk
STEP_SILENCE = 1.5  # an original silence this long marks a new section


def silences():
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(SRC), "-af", "silencedetect=n=-38dB:d=0.30",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    return list(zip(st, en))


def main():
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(SRC)],
                               capture_output=True, text=True).stdout)
    sil = silences()
    chunks, cur = [], 0.0
    for s, e in sil:
        if s - cur > 0.05:
            chunks.append([cur, s, e - s])  # start, end, silence after
        cur = e
    if dur - cur > 0.05:
        chunks.append([cur, dur, 0])
    parts, table, t = [], [], LEAD
    for i, (a, b, gap_after) in enumerate(chunks):
        a2, b2 = max(0, a - PAD), min(dur, b + PAD)
        parts.append(f"[0:a]atrim={a2:.3f}:{b2:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b2 - a2 - 0.03:.3f}:d=0.03[c{i}]")
        table.append({"i": i, "src": [round(a, 2), round(b, 2)], "s": round(t + PAD, 2), "e": round(t + (b2 - a2) - PAD, 2),
                      "step": gap_after >= STEP_SILENCE})
        gap = 0 if i == len(chunks) - 1 else (STEP_GAP if gap_after >= STEP_SILENCE else min(gap_after, IN_GAP))
        g = max(0.0, gap - 2 * PAD)
        parts.append(f"anullsrc=r=48000:cl=mono,atrim=0:{g:.3f}[g{i}]")
        t += (b2 - a2) + g
    seq = "".join(f"[c{i}][g{i}]" for i in range(len(chunks)))
    fc = (f"anullsrc=r=48000:cl=mono,atrim=0:{LEAD}[lead];" + ";".join(parts)
          + f";[lead]{seq}concat=n={2 * len(chunks) + 1}:v=0:a=1,aformat=sample_rates=48000:channel_layouts=mono[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-filter_complex", fc, "-map", "[a]", str(OUT)], check=True)
    (HERE / "E01-v3-chunks.json").write_text(json.dumps(table, indent=1), encoding="utf-8")
    print(f"{len(chunks)} chunks, edited voice {t:.2f} s")
    for r in table:
        print(r)


if __name__ == "__main__":
    main()
