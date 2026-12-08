"""Cut an Aureus Detailing reel (1080x1920) from existing clips, from a spec file.

Real speed only: plain cuts, glass labels, chrome watermark, end card, levelled sound.
Labels are drawn with Pillow (our ffmpeg has no drawtext) and overlaid with a short fade.

Run: /opt/miniconda3/bin/python -I Tools/aureus_reel.py "<post folder>/reel.json"
Spec: {"out": "Name", "fps": 24, "clips_dir": "...", "audio_dir": "...",
       "shots": [{"clip", "start", "len", "label", "crop": [x, y, w, h] fractions, "sound"}],
       "end_card": 1.8, "music": "file", "cover": {"shot": 0, "t": 0.5, "text": "..."}}
Outputs <out>.mp4, <out>-NO-MUSIC.mp4 and cover.png next to the spec.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Aureus Detailing/04 Fonts/Montserrat-Variable.ttf"
LOGO_H = ROOT / "Aureus Detailing/02 Logo/PNG/aureus-horizontal-3d-chrome.png"
LOGO_S = ROOT / "Aureus Detailing/02 Logo/PNG/aureus-stacked-3d-chrome.png"
NAVY, AQUA, WHITE, MUTED = (7, 26, 51), (0, 168, 168), (247, 245, 242), (176, 190, 208)
W, H = 1080, 1920


def font(size, weight=600):
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_axes([weight])
    return f


def run(args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])


def label_png(path, text, y=1330, size=50):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(size, 600)
    while d.textlength(text, font=f) > W - 180 and size > 30:  # long labels shrink to fit the frame
        size -= 2
        f = font(size, 600)
    tw = d.textlength(text, font=f)
    pw, ph = tw + 76, size + 46
    x0 = (W - pw) / 2
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y + 6, x0 + pw, y + ph + 6], radius=ph / 2, fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y, x0 + pw, y + ph], radius=ph / 2, fill=NAVY + (190,), outline=(255, 255, 255, 70), width=2)
    d.text((x0 + 38, y + 20), text, font=f, fill=WHITE + (255,))
    im.save(path)


def watermark_png(path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    logo = Image.open(LOGO_H).convert("RGBA")
    logo.thumbnail((290, 290), Image.LANCZOS)
    logo.putalpha(logo.getchannel("A").point(lambda a: round(a * 0.55)))
    im.paste(logo, (48, 262), logo)
    im.save(path)


def end_card_png(path):
    im = Image.new("RGB", (W, H), NAVY)
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([W / 2 - 520, 520, W / 2 + 520, 1240], fill=70)
    im.paste(Image.new("RGB", (W, H), (18, 52, 92)), (0, 0), glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(im)
    logo = Image.open(LOGO_S).convert("RGBA")
    logo.thumbnail((560, 560), Image.LANCZOS)
    y = 520
    im.paste(logo, ((W - logo.width) // 2, y), logo)
    y += logo.height + 4

    def centre(text, f, fill, yy):
        d.text(((W - d.textlength(text, font=f)) / 2, yy), text, font=f, fill=fill)

    centre("by Monsoor Motors Pty Ltd", font(30, 500), MUTED, y)
    y += 96
    centre("0434 137 393", font(84, 800), WHITE, y)
    y += 118
    centre("@aureusdetailing.com.au", font(40, 600), AQUA, y)
    y += 96
    fb = font(36, 700)
    t = "Book online · link in bio"
    bw = d.textlength(t, font=fb) + 84
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + 84], radius=42, fill=AQUA)
    d.text(((W - bw) / 2 + 42, y + 19), t, font=fb, fill=NAVY)
    im.save(path)


def main():
    spec_path = Path(sys.argv[1]).resolve()
    s = json.loads(spec_path.read_text())
    out_dir = spec_path.parent
    clips, audio = Path(s["clips_dir"]), Path(s["audio_dir"])
    fps = s.get("fps", 24)
    tmp = Path(tempfile.mkdtemp())
    parts, t = [], 0.0
    labels = []  # (png, start, end)
    sounds = []  # (file, start, len)
    for i, sh in enumerate(s["shots"]):
        cx, cy, cw, ch = sh.get("crop", [0, 0, 1, 1])
        vf = f"crop=iw*{cw}:ih*{ch}:iw*{cx}:ih*{cy},scale={W}:{H}:flags=lanczos,setsar=1,fps={fps}"
        p = tmp / f"s{i}.mp4"
        run(["-ss", str(sh["start"]), "-t", str(sh["len"]), "-i", str(clips / sh["clip"]), "-an", "-vf", vf,
             "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(p)])
        parts.append(p)
        if sh.get("label"):
            png = tmp / f"l{i}.png"
            label_png(png, sh["label"])
            labels.append((png, t + 0.15, t + sh["len"] - 0.1))
        if sh.get("sound"):
            sounds.append((audio / sh["sound"], t, sh["len"]))
        t += sh["len"]
    body = t
    end = s.get("end_card", 1.8)
    card = tmp / "card.png"
    end_card_png(card)
    cardv = tmp / "card.mp4"
    run(["-loop", "1", "-t", str(end), "-i", str(card), "-vf", f"fps={fps},format=yuv420p", "-c:v", "libx264", "-crf", "16", str(cardv)])
    parts.append(cardv)
    total = body + end
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    base = tmp / "base.mp4"
    run(["-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(base)])

    # overlays: watermark over the footage, labels with a short fade
    wm = tmp / "wm.png"
    watermark_png(wm)
    ins, fc, last = ["-i", str(base), "-loop", "1", "-t", str(total), "-i", str(wm)], [], "[0:v]"
    fc.append(f"{last}[1:v]overlay=enable='lt(t,{body})'[v1]")
    last = "[v1]"
    if s.get("tag"):  # small label over all the footage, e.g. "Illustration"
        tg = tmp / "tag.png"
        tim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(tim)
        tf = font(30, 600)
        tw = td.textlength(s["tag"], font=tf)
        td.rounded_rectangle([W - 60 - tw - 44, 268, W - 60, 268 + 56], radius=28, fill=NAVY + (190,), outline=(255, 255, 255, 70), width=2)
        td.text((W - 60 - tw - 22, 268 + 9), s["tag"], font=tf, fill=WHITE + (255,))
        tim.save(tg)
        ins += ["-loop", "1", "-t", str(total), "-i", str(tg)]
        fc.append(f"{last}[2:v]overlay=enable='lt(t,{body})'[vt]")
        last = "[vt]"
    off = 3 if s.get("tag") else 2
    for k, (png, a, b) in enumerate(labels):
        ins += ["-loop", "1", "-t", str(total), "-i", str(png)]
        fc.append(f"[{k + off}:v]format=rgba,fade=in:st={a}:d=0.18:alpha=1,fade=out:st={b - 0.18}:d=0.18:alpha=1[l{k}]")
        fc.append(f"{last}[l{k}]overlay=enable='between(t,{a},{b})'[v{k + off}]")
        last = f"[v{k + off}]"
    video = tmp / "video.mp4"
    run(ins + ["-filter_complex", ";".join(fc), "-map", last, "-t", str(total), "-c:v", "libx264", "-crf", "17",
               "-pix_fmt", "yuv420p", "-r", str(fps), str(video)])

    # sound: activity sounds per shot, room tone under everything, music about 13 dB under
    def mix(with_music, out):
        ins, fc, names = [], [], []
        n = 0
        for f, a, ln in sounds:
            ins += ["-stream_loop", "-1", "-t", str(ln), "-i", str(f)]
            fc.append(f"[{n}:a]afade=in:d=0.08,afade=out:st={ln - 0.12}:d=0.12,adelay={int(a * 1000)}:all=1[a{n}]")
            names.append(f"[a{n}]")
            n += 1
        if s.get("ambience"):
            ins += ["-stream_loop", "-1", "-t", str(total), "-i", str(audio / s["ambience"])]
            fc.append(f"[{n}:a]volume=0.5,afade=out:st={total - 0.8}:d=0.8[a{n}]")
            names.append(f"[a{n}]")
            n += 1
        if with_music and s.get("music"):
            ins += ["-t", str(total), "-i", str(audio / s["music"])]
            fc.append(f"[{n}:a]volume=-13dB,afade=in:d=0.3,afade=out:st={total - 1.2}:d=1.2[a{n}]")
            names.append(f"[a{n}]")
            n += 1
        fc.append("".join(names) + f"amix=inputs={n}:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        wav = tmp / "mix.wav"
        run(ins + ["-filter_complex", ";".join(fc), "-map", "[a]", "-t", str(total), "-ar", "48000", str(wav)])
        # one-pass loudnorm drifts on short clips: measure, then trim the gain to land on -14 LUFS
        r = subprocess.run(["ffmpeg", "-i", str(wav), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
        loud = float(r.stderr.rsplit("I:", 1)[1].split("LUFS")[0])
        run(["-i", str(video), "-i", str(wav), "-af", f"volume={-14 - loud:.2f}dB,alimiter=limit=0.84:level=0", "-map", "0:v", "-map", "1:a",
             "-t", str(total), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(out)])

    mix(True, out_dir / f"{s['out']}.mp4")
    mix(False, out_dir / f"{s['out']}-NO-MUSIC.mp4")

    cv = s.get("cover")
    if cv:
        frame = tmp / "cover.png"
        tt = sum(x["len"] for x in s["shots"][:cv["shot"]]) + cv.get("t", 0.5)
        run(["-ss", str(tt), "-i", str(base), "-frames:v", "1", str(frame)])
        im = Image.open(frame).convert("RGBA")
        lab = tmp / "coverlabel.png"
        label_png(lab, cv["text"], y=1180, size=78)
        im = Image.alpha_composite(im, Image.open(lab))
        im = Image.alpha_composite(im, Image.open(wm))
        im.convert("RGB").save(out_dir / "cover.png", optimize=True)
    print(f"saved {s['out']}.mp4 ({total:.1f} s) in {out_dir}")


if __name__ == "__main__":
    main()
