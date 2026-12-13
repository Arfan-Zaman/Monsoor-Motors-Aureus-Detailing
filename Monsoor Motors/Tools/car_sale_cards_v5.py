#!/opt/miniconda3/bin/python -I
"""Monsoor Motors sale cards, design v5 "speed" (1080x1350, rendered at 2x).

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards_v5.py "Cars/<car folder>"

Same cards.json as car_sale_cards_v3.py. Design (chosen by the owner on the Volvo S60, 11 Dec 2026):
the model name as a leaning white outline with a motion-echo trail behind the car (needs the hero
"cutout"), diagonal orange / white / navy racing stripes, a slanted navy base with an orange edge,
a slanted italic price block and slanted spec chips. Slides get the same slanted base.
Monsoor colours only: navy #0F2747, orange #FF5F15 accent, warm white #F7F5F2, Montserrat.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k

N, O, W, DK, MID = "#0F2747", "#FF5F15", "#F7F5F2", "#0A1C35", "#1B3A66"
ECHO = ((132, .12), (96, .2), (62, .34), (30, .55), (0, 1))   # x offset to the left, opacity; last is the main outline

CSS = f"""
@font-face{{font-family:M;src:url('FONTURL');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:{N};font-family:M,sans-serif;color:{W}}}
.card{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.photo{{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}}
.layer{{position:absolute;left:0;top:0;width:1080px;height:1350px}}
#stage{{position:absolute;left:0;top:0;width:1080px;height:1350px;transform-origin:540px 760px}}
.x{{position:absolute;font-weight:900}}
.bar{{position:absolute;left:-300px;width:1700px;transform:rotate(-24deg)}}
.ec{{position:absolute;left:0;top:96px;width:1080px;text-align:center;font-weight:900;line-height:1;letter-spacing:-12px;
  color:transparent;white-space:nowrap;transform:skewX(-11deg)}}
.pan{{position:absolute;left:0;width:1080px;background:{N};clip-path:polygon(0 86px,100% 0,100% 100%,0 100%)}}
.edge{{position:absolute;left:0;width:1080px;height:110px;background:{O};clip-path:polygon(0 86px,100% 0,100% 14px,0 100px)}}
.logo{{position:absolute;left:40px;top:34px;height:100px;filter:drop-shadow(0 2px 10px rgba(10,28,53,.55))}}
.sk{{position:absolute;transform:skewX(-12deg);font-weight:900}}
.sk>span{{display:block;transform:skewX(12deg)}}
.yr{{right:44px;top:44px;background:{W};color:{N};padding:10px 24px;font-size:30px;letter-spacing:2px;white-space:nowrap}}
.yr b{{color:{O}}}
.price{{background:{O};padding:10px 40px 14px 34px;box-shadow:14px 14px 0 {DK};overflow:hidden;white-space:nowrap}}
.price i{{font-style:normal;display:block;font-size:23px;letter-spacing:6px;color:{N}}}
.price b{{display:block;font-size:136px;line-height:.98;letter-spacing:-5px;font-style:italic;font-variant-numeric:tabular-nums}}
.price small{{display:block;font-weight:700;font-size:16px;color:{N};letter-spacing:.3px}}
.shine{{position:absolute;top:0;left:0;width:90px;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:translateX(-200px) skewX(-24deg)}}
.tagl{{right:44px;top:986px;font-weight:800;font-size:19px;letter-spacing:4px;white-space:nowrap;text-align:right}}
.chev{{right:60px;top:1010px;font-size:120px;font-style:italic;letter-spacing:-14px;line-height:1;white-space:nowrap}}
.c{{top:1150px;height:92px;display:flex;flex-direction:column;align-items:center;justify-content:center;white-space:nowrap;font-variant-numeric:tabular-nums}}
.c i{{font-style:normal;display:block;text-align:center;font-size:13px;letter-spacing:3px;color:{O};margin-top:3px}}
.ph{{left:46px;bottom:24px;font-size:52px;font-style:italic;color:{O};letter-spacing:-1px;transform-origin:0 50%;white-space:nowrap}}
.ad{{right:40px;bottom:30px;font-weight:600;font-size:16.5px;text-align:right;line-height:1.35;white-space:nowrap}}
.count{{right:44px;top:44px;background:{W};color:{N};padding:10px 22px;font-size:26px;letter-spacing:2px}}
.count b{{color:{O}}}
.kick{{left:52px;font-weight:800;font-size:21px;letter-spacing:4px;color:{O};white-space:nowrap}}
.head{{left:50px;font-style:italic;line-height:1.02;letter-spacing:-1px;white-space:nowrap}}
.sp{{right:48px;background:{O};padding:8px 30px 10px 26px;box-shadow:10px 10px 0 {DK};text-align:right;white-space:nowrap}}
.sp i{{font-style:normal;display:block;font-size:17px;letter-spacing:3px;color:{N}}}
.sp b{{display:block;font-size:66px;line-height:1;letter-spacing:-2px;font-style:italic}}
.head .w{{display:inline-block;margin-right:.26em}}
.st{{left:40px;background:{N};border-left:10px solid {O};padding:9px 24px 11px 18px;font-size:33px;font-style:italic;letter-spacing:-.3px;white-space:nowrap;box-shadow:8px 8px 0 rgba(10,28,53,.45)}}
.pg{{position:absolute;left:40px;top:14px;width:1000px;height:6px;display:flex;gap:8px}}
.pg div{{flex:1;background:rgba(247,245,242,.35);border-radius:3px;overflow:hidden}}
.pg div b{{display:block;height:100%;background:{W}}}
.end{{background:linear-gradient(160deg,{N} 0%,{DK} 100%)}}
.dots{{position:absolute;left:0;top:0;width:1080px;height:1350px;background-image:radial-gradient(rgba(255,95,21,.22) 3px,transparent 3.4px);background-size:28px 28px}}
.lab{{font-style:normal;display:block;font-size:21px;letter-spacing:6px}}
.eph{{left:52px;top:520px;background:{O};padding:12px 44px 18px 36px;box-shadow:16px 16px 0 {DK};white-space:nowrap;overflow:hidden}}
.eph .lab{{color:{N}}}
.eph b{{display:block;line-height:1;letter-spacing:-3px;font-style:italic;font-variant-numeric:tabular-nums}}
.eph .dg{{display:inline-block;white-space:pre}}
.ring{{position:absolute;left:52px;top:520px;border:6px solid {O};transform:skewX(-12deg);opacity:0}}
.ech{{white-space:nowrap;padding:12px 34px 14px 28px;box-shadow:10px 10px 0 {DK}}}
.ech .lab{{color:{O};font-size:18px}}
.ech b{{display:block;line-height:1.05;letter-spacing:-.5px}}
.eline{{left:52px;font-size:30px;font-style:italic;letter-spacing:.5px;color:{O};white-space:nowrap}}
.ebot{{left:0;bottom:0;width:1080px;height:96px;background:{DK};border-top:8px solid {O};display:flex;align-items:center;justify-content:space-between;padding:0 40px;font-size:16.5px;letter-spacing:.5px;white-space:nowrap}}
.ebot b{{color:{O};letter-spacing:2.5px}}
"""

EMAIL = "info@monsoormotors.com.au"
PHONE = "0434 137 393"
ADDRESS = "530 Albany Highway, Victoria Park WA"

FOOT = ('<div class="x ph" id="ph">0434 137 393</div>'
        '<div class="x ad" id="ad">530 Albany Highway, Victoria Park WA<br>monsoormotors.com.au · MV Dealer Licence MD32748</div>')


def hero_body(car, c, src, cut, pre="", mid="", post=""):
    """Hero card. `pre`, `mid`, `post` are extra stage layers the animation adds (room plate, dust)."""
    word = car["model"].upper()
    size = k.fit(word, 1000, 0.72, car.get("name_cap5", 430))
    st = k.photo_style(c)
    echo = "".join(f'<div class="ec" style="left:{-x}px;font-size:{size}px;-webkit-text-stroke:6px rgba(247,245,242,{a})" data-x="{x}">{word}</div>'
                   for x, a in ECHO)
    stats = car.get("stats", [])
    n = max(len(stats), 1)
    cw = (976 - (n - 1) * 12) / n
    vs = k.fit(max((s[0] for s in stats), key=len), cw - 44, 0.68, 27) if stats else 25
    chips = "".join(f'<div class="sk c" style="left:{52 + i * (cw + 12):.0f}px;width:{cw:.0f}px;font-size:{vs}px;'
                    f'background:{W if i % 2 == 0 else MID};color:{N if i % 2 == 0 else W}">'
                    f'<span><span class="v" data-v="{v}">{v}</span><i>{l}</i></span></div>' for i, (v, l) in enumerate(stats))
    variant = car.get("model_full", word).upper().replace(word, "", 1).strip()
    kick = " · ".join(x for x in (variant, "ONLY") if x)
    note = f'<small>{car["price_note"]}</small>' if car.get("price_note") else ""
    cutimg = f'<div class="layer" id="carw"><img class="photo" id="cut" src="{cut.as_uri()}" style="{st}"></div>' if cut else ""
    return f"""<div class="card"><div id="stage">{pre}
<img class="photo" id="bg2" src="{src.as_uri()}" style="transform:translateY({c.get('shift', 0) + 1349}px) scaleY(-1)">
<img class="photo" id="bg" src="{src.as_uri()}" style="{st}">
<div class="bar" id="b1" style="top:470px;height:96px;background:{O}"></div>
<div class="bar" id="b2" style="top:592px;height:26px;background:{W}"></div>
<div class="bar" id="b3" style="top:640px;height:12px;background:{N}"></div>
{mid}<div class="layer" id="echo">{echo}</div>
{cutimg}{post}</div>
<div class="pan" id="pan" style="top:850px;height:500px"></div><div class="edge" id="edge" style="top:836px"></div>
<img class="logo" id="logo" src="{k.LOGO.as_uri()}">
<div class="sk yr" id="yr"><span>{car['year']} <b>{car['make'].upper()}</b></span></div>
<div class="sk price" id="price" style="left:52px;top:960px"><span><i>{kick}</i><b id="amt" data-v="{car['price']}">{car['price']}</b>{note}</span><div class="shine" id="shine"></div></div>
<div class="x tagl" id="tag">{car['tagline'].upper()}</div>
<div class="x chev" id="chev"><span class="ch">›</span><span class="ch" style="color:{O}">›</span><span class="ch">›</span></div>
{chips}{FOOT}</div>"""


def slide_body(car, c, src, n, total):
    a, _, b = c.get("info", "").rpartition("|")
    head = (b or c["label"]).upper()
    kick = " · ".join(x for x in (c["label"].upper(), a.upper()) if x and x != head)
    words = "".join(f'<span class="w">{w}</span>' for w in head.split())
    story = "".join(f'<div class="sk st" style="top:{168 + i * 74}px"><span>{ln.strip()}</span></div>'
                    for i, ln in enumerate(c.get("story", "").split("|")) if ln.strip())
    return f"""<div class="card"><div class="layer" id="pw"><img class="photo" src="{src.as_uri()}" style="{k.photo_style(c)}"></div>
{story}<div class="pan" style="top:1010px;height:340px"></div><div class="edge" style="top:996px"></div>
<img class="logo" src="{k.LOGO.as_uri()}">
<div class="sk count" id="count"><span><b>{n:02d}</b> / {total:02d}</span></div>
<div class="x kick" id="kick" style="top:1118px">{kick}</div>
<div class="x head" style="top:1148px;font-size:{k.fit(head, 600, 0.7, 64)}px">{words}</div>
<div class="sk sp" id="sp" style="top:1100px"><span><i>{car['year']} {car['model'].upper()}</i><b>{car['price']}</b></span></div>
{FOOT}</div>"""


def end_body(car):
    """Last card: Call us, phone, email, address, all big and bold."""
    word = car.get("end_word", "CALL US")
    size = k.fit(word, 1000, 0.68, 230)
    echo = "".join(f'<div class="ec" style="top:176px;left:{-x * 0.6:.0f}px;font-size:{size}px;letter-spacing:-6px;'
                   f'-webkit-text-stroke:5px rgba(247,245,242,{a});{"color:#F7F5F2;text-shadow:7px 7px 0 #0A1C35;" if x == 0 else ""}" data-x="{x * 0.6:.0f}">{word}</div>' for x, a in ECHO)
    digits = "".join(f'<span class="dg">{ch}</span>' for ch in PHONE)
    return f"""<div class="card end"><div class="dots"></div>
<div class="bar" id="b1" style="top:250px;height:96px;background:{O}"></div>
<div class="bar" id="b2" style="top:372px;height:26px;background:{W}"></div>
<div class="bar" id="b3" style="top:420px;height:12px;background:{MID}"></div>
<div class="layer" id="echo">{echo}</div>
<img class="logo" id="logo" src="{k.LOGO.as_uri()}">
<div class="sk yr" id="yr"><span>{car['year']} <b>{car['make'].upper()} {car['model'].upper()}</b></span></div>
<div class="ring" id="r1"></div><div class="ring" id="r2"></div>
<div class="sk eph" id="eph"><span><i class="lab">PHONE · CALL OR TEXT</i><b style="font-size:{k.fit(PHONE, 900, 0.62, 124)}px">{digits}</b></span><div class="shine" id="shine"></div></div>
<div class="sk ech" id="em" style="left:52px;top:760px;background:{W};color:{N}"><span><i class="lab">EMAIL</i><b style="font-size:{k.fit(EMAIL, 880, 0.6, 50)}px">{EMAIL}</b></span></div>
<div class="sk ech" id="adr" style="left:52px;top:912px;background:{MID};color:{W}"><span><i class="lab">VISIT US</i><b style="font-size:{k.fit(ADDRESS, 900, 0.58, 42)}px">{ADDRESS}</b></span></div>
<div class="x eline" id="eline" style="top:1092px">{car['year']} {car['make'].upper()} {car.get('model_full', car['model']).upper()} · {car['price']}</div>
<div class="x eline" id="eline2" style="top:1140px;color:{W};font-size:23px;font-style:normal;letter-spacing:3px">{car.get('end_line', 'BOOK YOUR TEST DRIVE TODAY')}</div>
<div class="x ebot" id="ebot"><span>monsoormotors.com.au · MV Dealer Licence MD32748</span><b>{car.get('services', '')}</b></div></div>"""


def page(body):
    return f"<!doctype html><meta charset=utf-8><style>{CSS.replace('FONTURL', k.FONT.as_uri())}</style>{body}"


def main(folder):
    k.hero_body, k.slide_body, k.page = hero_body, slide_body, page
    k.main(folder)
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    out = folder / cfg.get("out", "Final - Ready to Post")
    name = f"{len(cfg['cards']) + 1:02d}_call_us.jpg"
    with tempfile.TemporaryDirectory() as td:
        h = Path(td) / "card.html"
        h.write_text(page(end_body(cfg["car"])))
        png = Path(td) / "card.png"
        subprocess.run([k.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--user-data-dir={td}/p", "--force-device-scale-factor=2", "--window-size=1080,1350",
                        "--virtual-time-budget=4000", f"--screenshot={png}", h.as_uri()], check=True, capture_output=True, timeout=120)
        Image.open(png).convert("RGB").save(out / name, quality=93, subsampling=0)
        print(name)


if __name__ == "__main__":
    main(sys.argv[1])
