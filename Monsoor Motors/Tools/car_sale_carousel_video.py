#!/usr/bin/env python
"""Animated carousel for a car sale set.

Usage: python -I Tools/car_sale_carousel_video.py "Cars/<car folder>"

Needs the cards and the animated hero card to exist first
(car_sale_cards.py, then car_sale_card_video.py). Opens on
01_hero_animated.mp4, then the other cards slide in from the right
with varied hold times. Writes 10_carousel_animated.mp4 (1080x1350,
silent) in the set's output folder. No credits: ffmpeg only.
"""
import json, subprocess, sys
from pathlib import Path

HOLDS = [2.6, 2.2, 2.5, 2.2, 2.9, 2.4, 2.4, 3.4]  # seconds per card, not metronomic
T = 0.45  # slide time


def main(folder):
    folder = Path(folder)
    cfg = json.loads((folder / "cards.json").read_text())
    out = folder / cfg.get("out", "Final - Ready to Post")
    stills = [c["out"] for c in cfg["cards"] if not c.get("hero")]
    durs = [HOLDS[i % len(HOLDS)] for i in range(len(stills))]
    durs[-1] = max(durs[-1], 3.4)
    hero = out / "01_hero_animated.mp4"
    hero_len = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(hero)]))
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(hero)]
    for s, d in zip(stills, durs):
        cmd += ["-loop", "1", "-t", str(d), "-r", "30", "-i", str(out / s)]
    f = "[0:v]fps=30,format=yuv420p,setsar=1[v0];"
    for i in range(len(stills)):
        f += f"[{i+1}:v]scale=1080:1350:flags=lanczos,fps=30,format=yuv420p,setsar=1[v{i+1}];"
    cur, tot = "v0", hero_len
    for i, d in enumerate(durs):
        off = tot - T
        f += f"[{cur}][v{i+1}]xfade=transition=slideleft:duration={T}:offset={off:.3f}[x{i+1}];"
        cur, tot = f"x{i+1}", off + d
    dst = out / "10_carousel_animated.mp4"
    cmd += ["-filter_complex", f.rstrip(";"), "-map", f"[{cur}]", "-c:v", "libx264", "-crf", "17",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    print(dst, f"{tot:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
