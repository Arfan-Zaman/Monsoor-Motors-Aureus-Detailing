#!/usr/bin/env python3
"""Cut a 9:16 walkaround ad from ready clips: small frosted labels, logo mark, end card.

Usage (from "Monsoor Motors/"):
  /opt/miniconda3/bin/python -I Tools/car_walkaround_edit.py "Cars/<car folder>"

Reads <car folder>/walkaround.json:
  {"clips_dir": "Walkaround Ad/clips", "out": "Walkaround Ad/walkaround_9x16.mp4",
   "shots": [{"clip": "03_lift.mp4", "start": 0, "dur": 3, "label": "...", "sub": "..."}],
   "end": {"dur": 4, "title": "...", "lines": ["..."], "price": "...", "price_note": "...",
           "contact": ["..."], "licence": "..."}}

Rules it keeps: clips play at real speed (trim only), hard cuts, labels stay inside the
safe area (below the top 250 px, above the bottom 400 px) and cover about a twelfth of
the frame, Monsoor navy #0F2747 with orange #FF5F15 as accent only, Montserrat.
Generated clip sound is dropped; a quiet ambience bed is added so music can go on top.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.png"
FONT = Path.home() / "Library/Fonts/Montserrat-Variable.ttf"
W, H = 1080, 1920
NAVY, ORANGE, WARM = (15, 39, 71), (255, 95, 21), (247, 245, 242)


def font(size, weight="SemiBold"):
    f = ImageFont.truetype(str(FONT), size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def label_layers(label, sub, tmp, i):
    """Return (mask png, text png): a rounded frosted pill low in the safe area."""
    f1, f2 = font(42), font(29, "Medium")
    d = ImageDraw.Draw(Image.new("RGB", (W, H)))
    w1 = d.textlength(label, font=f1)
    w2 = d.textlength(sub, font=f2) if sub else 0
    pw = int(max(w1, w2) + 76)
    ph = 96 if not sub else 138
    x0, y0 = (W - pw) // 2, 1500 - ph
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 26, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    text = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    t = ImageDraw.Draw(text)
    t.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 26, fill=NAVY + (96,))
    t.text((W / 2, y0 + (48 if not sub else 46)), label, font=f1, fill=WARM + (255,), anchor="mm")
    if sub:
        t.text((W / 2, y0 + 98), sub, font=f2, fill=WARM + (225,), anchor="mm")
    mp, tp = tmp / f"mask{i}.png", tmp / f"text{i}.png"
    mask.save(mp); text.save(tp)
    return mp, tp


def logo_layer(tmp):
    lg = Image.open(LOGO).convert("RGBA")
    h = 46
    lg = lg.resize((int(lg.width * h / lg.height), h), Image.LANCZOS)
    a = lg.getchannel("A").point(lambda v: int(v * 0.8))
    lg.putalpha(a)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", lg.size, (0, 0, 0, 255)); sh.putalpha(a.point(lambda v: int(v * 0.45)))
    shadow.alpha_composite(sh, (49, 268))
    layer = shadow.filter(ImageFilter.GaussianBlur(3))
    layer.alpha_composite(lg, (48, 266))
    p = tmp / "logo.png"; layer.save(p)
    return p


def end_card(e, tmp):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    lg = Image.open(LOGO).convert("RGBA")
    lw = 560
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    im.paste(lg, ((W - lw) // 2, 430), lg)
    y = 430 + lg.height + 120
    for part in e["title"].split("\n"):
        d.text((W / 2, y), part, font=font(62, "Bold"), fill=WARM, anchor="mm"); y += 78
    y += 26
    for ln in e.get("lines", []):
        d.text((W / 2, y), ln, font=font(38, "Medium"), fill=WARM, anchor="mm"); y += 60
    y += 46
    d.text((W / 2, y), e["price"], font=font(92, "ExtraBold"), fill=ORANGE, anchor="mm"); y += 76
    d.text((W / 2, y), e.get("price_note", ""), font=font(34, "Medium"), fill=WARM, anchor="mm"); y += 110
    d.line((W / 2 - 60, y - 40, W / 2 + 60, y - 40), fill=ORANGE, width=4)
    for ln in e.get("contact", []):
        d.text((W / 2, y + 10), ln, font=font(38, "SemiBold"), fill=WARM, anchor="mm"); y += 60
    d.text((W / 2, 1490), e.get("licence", ""), font=font(26, "Medium"), fill=(170, 182, 200), anchor="mm")
    p = tmp / "end.png"; im.save(p)
    return p


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-1500:])


def main():
    car = ROOT / sys.argv[1]
    cfg = json.loads((car / "walkaround.json").read_text())
    clips = car / cfg["clips_dir"]
    out = car / cfg["out"]
    tmp = Path(tempfile.mkdtemp())
    logo = logo_layer(tmp)
    parts = []
    for i, s in enumerate(cfg["shots"]):
        seg = tmp / f"s{i}.mp4"
        base = ["ffmpeg", "-v", "error", "-y", "-ss", str(s.get("start", 0)), "-t", str(s["dur"]), "-i", str(clips / s["clip"])]
        pre = "[0:v]scale=1080:1920,fps=24,setsar=1[v0];"
        if s.get("label"):
            mp, tp = label_layers(s["label"], s.get("sub", ""), tmp, i)
            fc = (pre + "[v0]split[a][b];[b]boxblur=22:3[bl];[bl][1:v]alphamerge[fr];"
                  "[a][fr]overlay=enable='gte(t,0.25)'[bg];[bg][2:v]overlay=enable='gte(t,0.25)'[lb];"
                  "[lb][3:v]overlay,format=yuv420p[v]")
            ins = ["-i", str(mp), "-i", str(tp), "-i", str(logo)]
        else:
            fc = pre + "[v0][1:v]overlay,format=yuv420p[v]"
            ins = ["-i", str(logo)]
        run(base + ins + ["-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "16", "-r", "24", str(seg)])
        parts.append(seg)
    e = cfg["end"]
    endp = tmp / "end.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "24", "-t", str(e["dur"]), "-i", str(end_card(e, tmp)),
         "-vf", "fade=in:st=0:d=0.3,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-r", "24", str(endp)])
    parts.append(endp)
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    silent = tmp / "silent.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent)])
    total = sum(s["dur"] for s in cfg["shots"]) + e["dur"]
    # quiet ambience bed (soft brown noise, band-limited) so the file is not dead silent
    run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-f", "lavfi", "-t", str(total),
         "-i", "anoisesrc=color=brown:amplitude=0.25:sample_rate=48000",
         "-filter_complex", f"[1:a]highpass=f=90,lowpass=f=1800,volume=-30dB,afade=in:d=0.4,afade=out:st={total - 0.8}:d=0.8,aformat=channel_layouts=stereo[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", str(out)])
    print(out, f"{total:.1f} s")


if __name__ == "__main__":
    main()
