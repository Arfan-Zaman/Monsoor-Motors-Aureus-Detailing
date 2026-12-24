#!/opt/miniconda3/bin/python -I
"""Animated reel for the v9 "Coral Atelier" sale cards. Same motion as the v8 reel (car_sale_reel_v8.py), v9 look.

Usage:
  car_sale_reel_v9.py "Cars/<folder>" <music file> [out folder name]
  car_sale_reel_v9.py "Cars/<folder>" preview <clip index> <times...>

Makes the 4:5 reel (1080x1350) with music + CC0 sound effects from "<folder>/Music/sfx/", then a 9:16 version
(1080x1920) for Reels: the card sits a little above centre on a soft-navy background, so the price panel stays
clear of the app buttons at the bottom.
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v9 as k9
import car_sale_reel_v8 as r8
import car_sale_reel_v5 as r5
import car_sale_reel_v7 as r7

r8.k8 = k9   # the v8 motion drives the v9 card bodies (same element ids)


def to_916(src, dst):
    """1080x1350 -> 1080x1920 on a soft-navy gradient, card top at y=220."""
    f = ("color=c=0x16263F:s=1080x1920:r=30[bg];"
         "[bg]geq=r='22+8*(1-Y/1920)':g='38+11*(1-Y/1920)':b='63+17*(1-Y/1920)'[g];"
         "[g][0:v]overlay=0:220:shortest=1,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex", f, "-map", "[v]", "-map", "0:a?",
                    "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-c:a", "copy", "-movflags", "+faststart", str(dst)],
                   check=True)
    print(dst.name)


def main(folder, args):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    car = cfg["car"]
    srcdir = folder / cfg.get("source", "Generated")
    if args and args[0] == "preview":
        return r8.main(folder, args)
    out = folder / (args[1] if len(args) > 1 else cfg.get("out", "Final - Ready to Post"))
    out.mkdir(exist_ok=True)
    n = len(cfg["cards"]) + 2
    with tempfile.TemporaryDirectory() as work:
        parts = r8.clips(cfg, srcdir, Path(work))
        for html, d, dst in parts:
            r5.render_clip(html, d, dst)
        vid, length, starts = r7.join([(dst, d) for _, d, dst in parts], out / f"{n:02d}_carousel_animated.mp4")
    rego = re.search(r"[0-9][A-Z0-9]{5,6}$", folder.name)
    name = f"{car['year']} {car['make']} {car['model_full']} {rego.group(0) if rego else ''}".strip()
    reel = out / f"{name} - Reel with music (4x5).mp4"
    r8.add_sound(vid, length, starts, Path(args[0]).resolve(), folder / "Music" / "sfx", reel)
    to_916(reel, out / f"{name} - Reel 9x16.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
