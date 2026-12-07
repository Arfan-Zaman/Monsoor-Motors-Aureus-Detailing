"""Burn simple reel captions + an "AI-generated" label onto a vertical video, and trim it
to an exact length. Works without ffmpeg's drawtext (not in our build): captions are
drawn as transparent PNGs with Pillow and overlaid with ffmpeg.

Usage:
  /opt/miniconda3/bin/python -I Tools/reel_captions.py IN.mp4 CAPTIONS.json OUT.mp4 \
      --duration 6.0 --fps 30 [--size 1080x1920] [--caption-y 1360] [--no-ai-label] [--ai-label-end 5.8]

CAPTIONS.json: [{"start": 0.08, "end": 1.40, "text": "We are looking to buy cars"}, ...]
Style: white Montserrat SemiBold, soft shadow, centred, inside the reel safe area.
Audio is levelled to -14 LUFS (reel standard).
"""
import argparse, json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "Brand Kit", "00 Fonts", "Montserrat-Variable.ttf")


def font(size, weight=b"SemiBold"):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def text_png(path, text, w, h, size, y, shadow=True, align="center", x=None, alpha=255):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    f = font(size)
    d = ImageDraw.Draw(img)
    tw = d.textlength(text, font=f)
    tx = (w - tw) / 2 if align == "center" else x
    if shadow:
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((tx, y + 3), text, font=f, fill=(0, 0, 0, 150))
        img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(img)
    d.text((tx, y), text, font=f, fill=(255, 255, 255, alpha))
    img.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("captions"); ap.add_argument("out")
    ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--size", default="1080x1920")
    ap.add_argument("--caption-y", type=int, default=1360)
    ap.add_argument("--caption-size", type=int, default=50)
    ap.add_argument("--no-ai-label", action="store_true")
    ap.add_argument("--ai-label-end", type=float, help="hide the AI label after this time (e.g. before an end card)")
    a = ap.parse_args()
    w, h = map(int, a.size.split("x"))
    caps = json.load(open(a.captions))
    tmp = tempfile.mkdtemp()
    inputs, chain, last = [], [], "[base]"
    pre = f"[0:v]scale={w}:{h}:flags=lanczos,fps={a.fps},setsar=1[base]"
    pngs = []
    if not a.no_ai_label:
        p = os.path.join(tmp, "ai.png")
        text_png(p, "AI-generated", w, h, 26, 270, align="left", x=60, alpha=200)
        pngs.append((p, 0, a.ai_label_end or a.duration))
    for i, c in enumerate(caps):
        p = os.path.join(tmp, f"c{i}.png")
        text_png(p, c["text"], w, h, a.caption_size, a.caption_y)
        pngs.append((p, c["start"], c["end"]))
    for i, (p, s, e) in enumerate(pngs, start=1):
        inputs += ["-i", p]
        out = f"[v{i}]"
        chain.append(f"{last}[{i}:v]overlay=0:0:enable='between(t,{s:.3f},{e:.3f})'{out}")
        last = out
    fc = ";".join([pre] + chain)
    frames = round(a.duration * a.fps)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.inp, *inputs, "-filter_complex", fc,
           "-map", last, "-map", "0:a?", "-frames:v", str(frames), "-t", f"{a.duration:.3f}",
           "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
           "-r", str(a.fps), "-c:a", "aac", "-b:a", "192k", "-af", f"loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st={a.duration-0.08:.3f}:d=0.08", "-ar", "48000",
           "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    print("wrote", a.out)


if __name__ == "__main__":
    sys.exit(main())
