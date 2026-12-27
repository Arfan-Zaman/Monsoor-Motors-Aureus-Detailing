#!/opt/miniconda3/bin/python -I
"""Monsoor Motors carousel ad cards from REAL yard photos (1080x1080, rendered at 2x).

Usage:  /opt/miniconda3/bin/python -I Tools/car_carousel_real.py "Cars/<car folder>" [carousel.json]

Reads <car folder>/carousel.json, writes <car folder>/<out>/*.jpg plus 00_contact_sheet.jpg.
The photo is left untouched (no grade, no AI) and fills the square; text is one small strip
(about one seventh of the card) so the car stays visible. Monsoor colours only: navy #0F2747,
orange #FF5F15 accent, warm white #F7F5F2, Montserrat.

carousel.json:
{"car": {"title": "2014 Toyota HiAce Commuter", "tagline": "Wheelchair accessible",
         "price": "$34,990", "price_note": "+ stamp duty"},
 "source": "Original", "out": "Carousel Ad - Real Photos",
 "cards": [{"file": "a.jpg", "out": "01_hero.jpg", "hero": true, "pos": "50% 50%"},
           {"file": "b.jpg", "out": "02_lift.jpg", "label": "Wheelchair lift", "sub": "Rear platform lift"}]}
Optional top level "correct": true runs a white-balance and shadow-lift fix on each photo first
and straightens the perspective (uprights made vertical and parallel), saved in <out>/corrected photos.
Estimates over 3.5 degrees or 0.12 keystone are treated as unreliable and skipped.
Per card "persp": false skips it; "persp": [rotation_deg, keystone] sets it by hand. Optional per card: "pos" (object-position), "zoom", "origin", "bar" (strip height in px; 275 on the
hero keeps a 4:3 photo uncropped). Optional car["title_html"] puts a <br> in the hero title.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "Brand Kit/00 Fonts/Montserrat-Variable.ttf"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@font-face{font-family:M;src:url('%(font)s');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1080px;overflow:hidden;background:#0F2747;font-family:M,sans-serif;color:#F7F5F2}
.card{position:relative;width:1080px;height:1080px;overflow:hidden}
.photo{position:absolute;left:0;top:0;width:1080px;height:%(ph)spx;object-fit:cover}
.logo{position:absolute;left:0;top:0;height:86px;padding:0 54px 0 30px;background:#0F2747;display:flex;align-items:center;
  clip-path:polygon(0 0,100%% 0,calc(100%% - 30px) 100%%,0 100%%)}
.logoedge{position:absolute;left:0;top:0;height:92px;width:%(lw)spx;background:#FF5F15;
  clip-path:polygon(0 0,100%% 0,calc(100%% - 32px) 100%%,0 100%%)}
.logo img{height:46px}
.bar{position:absolute;left:0;bottom:0;width:1080px;height:%(bh)spx;background:#0F2747;border-top:5px solid #FF5F15;
  display:flex;align-items:center;padding:0 0 0 40px}
.txt{flex:1;min-width:0}
.txt .l1{font-weight:900;font-style:italic;font-size:40px;line-height:1.05;letter-spacing:.3px;white-space:nowrap}
.txt .l2{font-weight:600;font-size:21px;letter-spacing:.4px;margin-top:8px;opacity:.9;white-space:nowrap}
.txt .l2 b{color:#FF5F15;font-weight:800;letter-spacing:2px}
.price{height:100%%;background:#FF5F15;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;
  padding:0 40px 0 66px;clip-path:polygon(34px 0,100%% 0,100%% 100%%,0 100%%)}
.price .amt{font-weight:900;font-style:italic;font-size:%(ps)spx;line-height:1;letter-spacing:-1px}
.price .note{font-weight:800;font-size:17px;letter-spacing:2.2px;margin-top:7px;color:#0F2747}
"""


def straighten(a, manual=None, limit_rot=3.5, limit_key=0.12):
    """Perspective fix: find the vanishing point of the upright lines (walls, pillars, door edges),
    rotate so it sits straight above/below, then remove the keystone so uprights are parallel.
    Returns the corrected, cropped image and (rotation degrees, keystone) for the log."""
    import numpy as np, cv2
    h, w = a.shape[:2]
    c, n = np.array([w / 2, h / 2]), h / 2                    # centred coords, half-height = 1
    if manual:
        return _warp(a, float(manual[0]), float(manual[1]), c, n)
    sc = 1400 / max(h, w)
    g = cv2.cvtColor(cv2.resize((a * 255).astype("uint8"), None, fx=sc, fy=sc), cv2.COLOR_RGB2GRAY)
    segs = cv2.createLineSegmentDetector().detect(g)[0]
    if segs is None:
        return a, (0, 0)
    s = segs.reshape(-1, 4) / sc
    p1, p2 = (s[:, :2] - c) / n, (s[:, 2:] - c) / n
    d = p2 - p1
    ln = np.hypot(d[:, 0], d[:, 1])
    ang = np.degrees(np.arctan2(d[:, 0], d[:, 1]))
    ang = (ang + 90) % 180 - 90                                # 0 = upright
    keep = (np.abs(ang) < 22) & (ln > 0.12)
    if keep.sum() < 8:
        return a, (0, 0)
    L = np.cross(np.c_[p1, np.ones(len(p1))], np.c_[p2, np.ones(len(p2))])[keep]
    L /= np.linalg.norm(L[:, :2], axis=1, keepdims=True)
    wt = ln[keep] ** 2
    for _ in range(4):                                         # robust fit of the vanishing point
        v = np.linalg.eigh((L * wt[:, None]).T @ L)[1][:, 0]
        r = np.abs(L @ v) / (np.linalg.norm(v) + 1e-9)
        wt = ln[keep] ** 2 * (r < max(np.percentile(r, 60), 1e-4))
    vx, vy, vw = v
    if abs(vy) < 1e-6:
        return a, (0, 0)
    rot = float(np.degrees(np.arctan2(vx / vy, 1.0)))
    t = np.radians(rot)
    v2 = np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]]) @ v
    key = float(v2[2] / v2[1]) if abs(v2[1]) > 1e-6 else 0.0
    if abs(rot) > limit_rot or abs(key) > limit_key:           # estimate not trustworthy: leave the photo alone
        return a, ("skipped (%.1f" % rot, "%.2f)" % key)
    return _warp(a, rot, key, c, n)


def _warp(a, rot, key, c, n):
    import numpy as np, cv2
    h, w = a.shape[:2]
    t = np.radians(rot)
    R = np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
    Hn = np.array([[1, 0, 0], [0, 1, 0], [0, -key, 1]]) @ R
    T = np.array([[1 / n, 0, -c[0] / n], [0, 1 / n, -c[1] / n], [0, 0, 1]])
    H = np.linalg.inv(T) @ Hn @ T
    cor = cv2.perspectiveTransform(np.float32([[[0, 0]], [[w, 0]], [[w, h]], [[0, h]]]), H)[:, 0]
    x0, x1 = max(cor[0, 0], cor[3, 0]), min(cor[1, 0], cor[2, 0])
    y0, y1 = max(cor[0, 1], cor[1, 1]), min(cor[2, 1], cor[3, 1])
    S = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]])
    out = cv2.warpPerspective(a, S @ H, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LANCZOS4)
    return out, (round(rot, 2), round(key, 3))


def correct(src, dst, persp=True):
    """Honest phone-photo fix: upright, white balance from the near-white pixels (max 8% per channel),
    a small shadow lift on dark frames (max gamma 0.75). No contrast grade, no retouching."""
    import numpy as np
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255
    lum = a.mean(2)
    sel = a[(lum > np.percentile(lum, 90)) & (lum < 0.97)]
    if len(sel) > 1000:
        g = sel.mean(0)
        a = a * np.clip(g.mean() / g, 0.92, 1.08)
    med = float(np.median(a.mean(2)))
    if med < 0.30:
        a = np.clip(a, 0, 1) ** max(0.75, np.log(0.30) / np.log(max(med, 0.02)))
    a = np.clip(a, 0, 1).astype(np.float32)
    if persp:
        a, info = straighten(a, persp if isinstance(persp, (list, tuple)) else None)
        print("  straighten", Path(src).name, "rotation %s deg, keystone %s" % info, a.shape[1::-1])
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype("uint8")).save(dst, quality=95, subsampling=0)
    return dst


def photo_tag(src, c):
    st = f"object-position:{c.get('pos', '50% 50%')};"
    if c.get("zoom"):
        st += f"transform:scale({c['zoom']});transform-origin:{c.get('origin', '50% 50%')};"
    return f'<img class="photo" src="{src.as_uri()}" style="{st}">'


def card_html(car, c, src):
    if c.get("hero"):
        l1, l2 = car.get("title_html", car["title"]).upper().replace("<BR>", "<br>"), f'<b>{car["tagline"].upper()}</b>'
    else:
        l1, l2 = c["label"].upper(), c.get("sub", car["title"])
    note = f'<div class="note">{car["price_note"].upper()}</div>' if car.get("price_note") else ""
    return (f'<div class="card">{photo_tag(src, c)}'
            f'<div class="logoedge"></div><div class="logo"><img src="{LOGO.as_uri()}"></div>'
            f'<div class="bar"><div class="txt"><div class="l1">{l1}</div><div class="l2">{l2}</div></div>'
            f'<div class="price"><div class="amt">{car["price"]}</div>{note}</div></div></div>')


def main(folder, cfgname="carousel.json"):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / cfgname).read_text())
    car = cfg["car"]
    out = folder / cfg.get("out", "Carousel Ad - Real Photos")
    out.mkdir(exist_ok=True)
    made = []
    with tempfile.TemporaryDirectory() as td:
        for c in cfg["cards"]:
            hero = bool(c.get("hero"))
            bh = c.get("bar", 156 if hero else 140)   # a 275 px bar leaves a 4:3 photo uncropped
            css = CSS % {"font": FONT.as_uri(), "bh": bh, "ph": 1080 - bh + 5, "ps": (84 if bh > 200 else 66) if hero else 54, "lw": 372}
            if hero and bh > 200:
                css += (".txt .l1{font-size:58px;line-height:1.02;white-space:normal}.txt .l2{font-size:25px;margin-top:14px}"
                        ".price .note{font-size:21px;margin-top:10px}.price{padding:0 44px 0 84px}")
            src = folder / cfg.get("source", "Original") / c["file"]
            if cfg.get("correct"):
                (out / "corrected photos").mkdir(exist_ok=True)
                src = correct(src, out / "corrected photos" / c["file"], c.get("persp", True))
            h = Path(td) / "card.html"
            h.write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{card_html(car, c, src)}")
            png = Path(td) / "card.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--force-device-scale-factor=2", "--window-size=1080,1080", "--virtual-time-budget=4000",
                            f"--screenshot={png}", h.as_uri()], check=True, capture_output=True)
            im = Image.open(png).convert("RGB")
            im.save(out / c["out"], quality=93, subsampling=0)
            made.append(im)
            print(c["out"], im.size)
    cols = 4
    t = 540
    sheet = Image.new("RGB", (cols * t + (cols + 1) * 12, ((len(made) + cols - 1) // cols) * (t + 12) + 12), "white")
    for i, im in enumerate(made):
        sheet.paste(ImageOps.contain(im, (t, t)), (12 + (i % cols) * (t + 12), 12 + (i // cols) * (t + 12)))
    sheet.save(out / "00_contact_sheet.jpg", quality=88)


if __name__ == "__main__":
    main(*sys.argv[1:3])
