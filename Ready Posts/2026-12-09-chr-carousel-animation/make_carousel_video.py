"""C-HR "1 booked. 2 left." animated carousel, 27 s, 1080x1350, 30 fps (9 Dec 2026).

Swipe-style carousel: hook (the static post), the three cars one by one, a 4-point buyer's
checklist, end card. Slow push-in on each slide, eased horizontal swipe between slides,
logo and progress dots stay fixed. Brand colours only. Reuses the C-HR post helpers.

Usage: /opt/miniconda3/bin/python -I make_carousel_video.py OUT.mp4
"""
import os, sys, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "2026-12-08-chr-1-booked-2-left")
sys.path.insert(0, SRC)
import make_post_cards as mpc
from make_post import font, car, text_c, spaced, NAVY, ORANGE, WARM, DEEP, W, H, LOGO, PHONE
CUTS = os.path.join(SRC, "cutouts")
FPS, SWIPE = 30, 12          # 12-frame (0.4 s) swipe
SOFT = (247, 245, 242, 205)


def wrap(d, s, f, width):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]


def car_slide(fn, erode, kicker, chip, name, fact, note, dim=0.0):
    im = mpc.bg(); d = ImageDraw.Draw(im)
    spaced(d, W / 2, 150, kicker, font(24, b"Bold"), ORANGE, 3)
    x0, y0, x1, y1 = 40, 210, 1040, 880
    mpc.card(im, x0, y0, x1, y1)
    c = car(os.path.join(CUTS, fn), 900, erode=erode)
    top, bot = y0 + 110, y1 - 70
    if c.height > bot - top:
        c = c.resize((int(c.width * (bot - top) / c.height), bot - top), Image.LANCZOS)
    mpc.put_car(im, c, W / 2, bot, dim=dim)
    mpc.chip(im, x0 + 28, y0 + 28, chip, ORANGE, size=28)
    d = ImageDraw.Draw(im)
    text_c(d, 920, name, font(62, b"ExtraBold"), WARM)
    text_c(d, 1008, fact, font(38, b"SemiBold"), ORANGE)
    text_c(d, 1074, note, font(30, b"Medium"), SOFT)
    return im


def tip_slide(n, title, body):
    im = mpc.bg(); d = ImageDraw.Draw(im)
    spaced(d, W / 2, 150, "BUYING AN IMPORTED HYBRID?", font(24, b"Bold"), ORANGE, 3)
    mpc.card(im, 40, 210, 1040, 1180, glow=False); d = ImageDraw.Draw(im)
    d.text((100, 250), "CHECKLIST", font=font(28, b"Bold"), fill=SOFT)
    d.text((100, 300), f"0{n}", font=font(220, b"ExtraBold"), fill=ORANGE)
    d.text((880, 262), f"{n} / 4", font=font(28, b"Bold"), fill=SOFT)
    y = 590
    for ln in wrap(d, title, font(70, b"ExtraBold"), 860):
        d.text((100, y), ln, font=font(70, b"ExtraBold"), fill=WARM); y += 84
    d.line((100, y + 24, 260, y + 24), fill=ORANGE, width=6); y += 70
    for ln in wrap(d, body, font(46, b"Medium"), 860):
        d.text((100, y), ln, font=font(46, b"Medium"), fill=SOFT); y += 64
    return im


def end_slide():
    im = mpc.bg(); d = ImageDraw.Draw(im)
    spaced(d, W / 2, 150, "COME SEE THEM IN PERSON", font(24, b"Bold"), ORANGE, 3)
    text_c(d, 240, "2 LEFT.", font(150, b"ExtraBold"), WARM)
    text_c(d, 420, "2019 Toyota C-HR · Victoria Park", font(36, b"SemiBold"), ORANGE)
    mpc.card(im, 90, 520, 990, 1020, glow=False); d = ImageDraw.Draw(im)
    for i, s in enumerate(["Refundable deposit", "See the auction sheet before you pay",
                           "Finance available"]):
        y = 580 + i * 84
        d.ellipse((150, y + 12, 170, y + 32), fill=ORANGE)
        d.text((196, y), s, font=font(36, b"SemiBold"), fill=WARM)
    num = "0434 137 393"; fn_ = font(64, b"Bold")
    icon = Image.open(PHONE).convert("RGBA").resize((70, 70), Image.LANCZOS)
    tw = d.textlength(num, font=fn_); x = (W - (70 + 20 + tw)) / 2; yy = 870
    im.alpha_composite(icon, (int(x), yy)); d = ImageDraw.Draw(im)
    l, t, r, b = fn_.getbbox(num); d.text((x + 90, yy + 35 - (t + b) / 2), num, font=fn_, fill=WARM)
    text_c(d, 1090, "530 Albany Hwy, Victoria Park WA 6100", font(32, b"SemiBold"), WARM)
    text_c(d, 1140, "monsoormotors.com.au", font(30, b"Medium"), SOFT)
    text_c(d, 1200, "MV Dealership Licence MD32748", font(24, b"Medium"), SOFT)
    return im


def hook_slide(tmp):
    blank = os.path.join(tmp, "blank.png"); Image.new("RGBA", (10, 4), (0, 0, 0, 0)).save(blank)
    mpc.LOGO = blank  # the fixed overlay draws the logo
    p = os.path.join(tmp, "hook.png"); mpc.main(CUTS, p)
    return Image.open(p).convert("RGBA")


def overlay(i, n, t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    logo = Image.open(LOGO).convert("RGBA"); lw = 250
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    ov.alpha_composite(logo, ((W - lw) // 2, 46))
    gap, r = 30, 6; x = W / 2 - gap * (n - 1) / 2
    for k in range(n):
        cx = x + k * gap
        if k == i:  # active dot stretches into a pill
            d.rounded_rectangle((cx - 16, 1318 - r, cx + 16, 1318 + r), r, fill=ORANGE)
        else:
            d.ellipse((cx - r, 1318 - r, cx + r, 1318 + r), fill=(247, 245, 242, 90))
    return ov


def ease(u): return u * u * (3 - 2 * u)


def main(out):
    tmp = tempfile.mkdtemp()
    slides = [
        (hook_slide(tmp), 3.5),
        (car_slide("black_cut.png", 3, "1 OF 3 · ALREADY SPOKEN FOR", "PRE-BOOKED",
                   "2019 Black C-HR Hybrid", "101k km · body kit", "Pre-booked. Two more to go.", dim=0.10), 3.0),
        (car_slide("wbroof_cut.png", 4, "2 OF 3 · AVAILABLE NOW", "AVAILABLE",
                   "2019 C-HR Hybrid", "Pearl white · 44k km", "Lowest kilometres of the three"), 3.0),
        (car_slide("bruno_cut.png", 0, "3 OF 3 · AVAILABLE NOW", "AVAILABLE",
                   "2019 C-HR Mode-Bruno", "Japan-only grade · 106k km", "A Japan-market edition, never sold new here"), 3.0),
        (tip_slide(1, "Read the auction sheet",
                   "It shows the grade, kilometres and the inspector's notes from Japan. Ask to see it before you pay."), 2.75),
        (tip_slide(2, "Check the hybrid system",
                   "Ask for the service history and a hybrid health check. A well-kept hybrid is smooth and quiet."), 2.75),
        (tip_slide(3, "Run a PPSR check",
                   "A PPSR search shows money owing, and whether the car is listed as stolen or written off."), 2.75),
        (tip_slide(4, "Buy from a licensed dealer",
                   "In WA, a licensed dealer must give a statutory warranty on cars under 10 years old and 150,000 km."), 2.75),
        (end_slide(), 3.5),
    ]
    n = len(slides); lens = [int(s * FPS) for _, s in slides]
    lens[-1] += 27 * FPS - sum(lens)   # exactly 27 s
    total = sum(lens)
    arrs = [np.array(s.convert("RGB")) for s, _ in slides]
    ovs = [overlay(i, n, 0) for i in range(n)]
    starts = np.cumsum([0] + lens)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def pushed(i, f):  # slow push-in, 1.000 -> 1.03 over the slide's life
        life = starts[i + 1] - starts[i] + SWIPE
        s = 1 + 0.03 * min(max(f, 0), life) / life
        if s == 1: return arrs[i]
        im = Image.fromarray(arrs[i]); w, h = int(W * s), int(H * s)
        im = im.resize((w, h), Image.BICUBIC); l, t = (w - W) // 2, (h - H) // 2
        return np.array(im.crop((l, t, l + W, t + H)))

    for fr in range(total):
        i = int(np.searchsorted(starts, fr, side="right") - 1)
        f = fr - starts[i]
        end = starts[i + 1] - SWIPE if i < n - 1 else 10 ** 9
        if fr >= end:  # swipe to the next slide
            u = ease((fr - end + 1) / SWIPE); off = int(round(u * W))
            a = pushed(i, f); b = pushed(i + 1, -SWIPE + (fr - end))
            frame = np.concatenate([a[:, off:], b[:, :off]], axis=1)
            dot = i + 1 if u > 0.5 else i
        else:
            frame = pushed(i, f + (SWIPE if i else 0)); dot = i
        im = Image.fromarray(frame).convert("RGBA"); im.alpha_composite(ovs[dot])
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    for k, (s, _) in enumerate(slides):
        s.convert("RGB").save(os.path.join(tmp, f"slide{k + 1}.png"))
    print("wrote", out, total, "frames; slide stills in", tmp)


if __name__ == "__main__":
    main(sys.argv[1])
