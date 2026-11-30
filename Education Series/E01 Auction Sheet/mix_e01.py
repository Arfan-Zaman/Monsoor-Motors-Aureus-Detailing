"""E01 auction sheet reel: mix the sound and mux it onto the rendered frames.

Run:  /opt/miniconda3/bin/python -I "Education Series/E01 Auction Sheet/mix_e01.py" <silent.mp4>

Sound bed: Arfan's edited voice, quiet room tone under everything, a soft paper tick each
time a panel row appears, and a light whoosh on each camera move. No music yet (no licensed
Monsoor track exists). Master: -14 LUFS, true peak -1.5 dB.
Output: E01-Auction-Sheet-Reel.mp4 next to this script (kept out of git by *.mp4).
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
VOICE = HERE / "audio" / "E01-voice-edit.wav"
LIVE = "--live" in sys.argv  # v2 live-sheet version (E01-live-timeline.js)
OUT = HERE / ("E01-Auction-Sheet-Reel-v2.mp4" if LIVE else "E01-Auction-Sheet-Reel.mp4")
TL = json.loads((HERE / ("E01-live-timeline.js" if LIVE else "E01-timeline.js")).read_text(encoding="utf-8")
                .split("=", 1)[1].rstrip().rstrip(";"))


def in_shot(t):
    return any(s["s"] <= t < s["e"] for s in TL.get("shots", []))


def events():
    ticks, whooshes = [], []
    for i, b in enumerate(TL["beats"]):
        if i > 0 and not b["end"] and not in_shot(b["s"] + 0.01):
            whooshes.append(b["s"])
        for r in b.get("rows", []):
            ticks.append(b["s"] + r[0])
    for t, _k in TL.get("keys", []):  # live sheet: a tick each time a value changes
        if not in_shot(t):
            ticks.append(t)
    for s in TL.get("shots", []):  # a soft whoosh on each cut back from live action
        if 0 < s["e"] < TL.get("endCard", 1e9):
            whooshes.append(s["e"])
    return ticks, whooshes


def main(silent):
    total = TL["total"]
    ticks, whooshes = events()
    inputs = ["-i", str(silent), "-i", str(VOICE)]
    f = [
        # room tone: soft pink noise, low-passed, far under the voice
        f"anoisesrc=color=pink:amplitude=1:r=48000:d={total},lowpass=f=900,highpass=f=80,volume=-50dB[room]",
        # one paper tick: short filtered click
        "anoisesrc=color=white:r=48000:d=0.04,highpass=f=2500,lowpass=f=7000,afade=t=out:st=0:d=0.04,volume=-21dB[tick0]",
        # one whoosh: band-passed noise swelling and falling
        "anoisesrc=color=pink:r=48000:d=0.5,bandpass=f=900:w=1400,afade=t=in:st=0:d=0.22,afade=t=out:st=0.22:d=0.28,volume=-27dB[wh0]",
        f"[tick0]asplit={len(ticks)}" + "".join(f"[t{i}]" for i in range(len(ticks))),
        f"[wh0]asplit={len(whooshes)}" + "".join(f"[w{i}]" for i in range(len(whooshes))),
    ]
    mix = ["[1:a]aformat=sample_rates=48000:channel_layouts=mono[vo]", ]
    f += mix
    labels = ["[vo]", "[room]"]
    for i, t in enumerate(ticks):
        ms = int(round(t * 1000))
        f.append(f"[t{i}]adelay={ms}[td{i}]")
        labels.append(f"[td{i}]")
    for i, t in enumerate(whooshes):
        ms = max(0, int(round((t - 0.12) * 1000)))
        f.append(f"[w{i}]adelay={ms}[wd{i}]")
        labels.append(f"[wd{i}]")
    f.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,"
             f"atrim=0:{total},pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(f),
           "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", "-t", str(total), str(OUT)]
    subprocess.run(cmd, check=True)
    print(f"{OUT.name}: {len(ticks)} ticks, {len(whooshes)} whooshes, {total} s")


if __name__ == "__main__":
    main(next(a for a in sys.argv[1:] if not a.startswith("--")))
