"""E01 v3 "3 checks": mix the sound and mux it onto the rendered frames.

Run:  /opt/miniconda3/bin/python -I "Education Series/E01 Auction Sheet/mix_e01_v3.py" <silent.mp4>

Bed: the edited voice, quiet room tone, a soft pen tick when a circle or badge lands and a light
whoosh on each camera move. No music (research: music under teaching lowers learning).
Master -14 LUFS, true peak -1.5 dB. Output: E01-Auction-Sheet-Reel-v3.mp4 (kept out of git).
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
VOICE = HERE / "audio" / "E01-v3-voice-edit.wav"
OUT = HERE / "E01-Auction-Sheet-Reel-v3.mp4"
_js = (HERE / "E01-v3-timeline.js").read_text(encoding="utf-8")
CH = json.loads(_js.split("window.CH = ", 1)[1].split(";", 1)[0])
ASK = float(_js.split("window.ASK = ", 1)[1].split(";", 1)[0])
C = lambda i: CH[i][0]
TOTAL = round(CH[28][1] + 2.6, 2)
# same cue points as the timeline in E01-v3.html
TICKS = [C(5) + .35, C(6) + 2.25, C(8), C(10) + .25, C(11) + .1, C(13), C(14), C(16), C(19) + .05, C(20) + .1,
         C(23) + .3, C(24) + 1.55, C(25) + .3, C(28) + .45, C(28) + .67, C(28) + .89]
WHOOSH = [ASK - 0.1, C(4), C(9), C(12), C(18) - .3, C(22), C(26) - .2, C(28) - .2]


def main(silent):
    f = [
        f"anoisesrc=color=pink:amplitude=1:r=48000:d={TOTAL},lowpass=f=900,highpass=f=80,volume=-50dB[room]",
        "anoisesrc=color=white:r=48000:d=0.04,highpass=f=2500,lowpass=f=7000,afade=t=out:st=0:d=0.04,volume=-23dB[tick0]",
        "anoisesrc=color=pink:r=48000:d=0.5,bandpass=f=900:w=1400,afade=t=in:st=0:d=0.22,afade=t=out:st=0.22:d=0.28,volume=-28dB[wh0]",
        f"[tick0]asplit={len(TICKS)}" + "".join(f"[t{i}]" for i in range(len(TICKS))),
        f"[wh0]asplit={len(WHOOSH)}" + "".join(f"[w{i}]" for i in range(len(WHOOSH))),
        "[1:a]aformat=sample_rates=48000:channel_layouts=mono[vo]",
    ]
    labels = ["[vo]", "[room]"]
    for i, t in enumerate(TICKS):
        f.append(f"[t{i}]adelay={int(round(t * 1000))}[td{i}]"); labels.append(f"[td{i}]")
    for i, t in enumerate(WHOOSH):
        f.append(f"[w{i}]adelay={max(0, int(round((t - 0.12) * 1000)))}[wd{i}]"); labels.append(f"[wd{i}]")
    f.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{TOTAL},"
             "pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(VOICE), "-filter_complex", ";".join(f),
                    "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-t", str(TOTAL), str(OUT)], check=True)
    print(f"{OUT.name}: {len(TICKS)} ticks, {len(WHOOSH)} whooshes, {TOTAL} s")


if __name__ == "__main__":
    main(sys.argv[1])
