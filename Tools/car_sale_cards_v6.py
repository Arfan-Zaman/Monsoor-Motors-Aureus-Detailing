#!/opt/miniconda3/bin/python -I
"""REJECTED by the owner on 11 Dec 2026 ("cheap"). Do not use; kept for reference only.

Monsoor Motors sale cards, design v6 "arch" (1080x1350, rendered at 2x).

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards_v6.py "Cars/<car folder>" ["Output folder name"]

Same cards.json as v3 / v5. Design (chosen by the owner on the Honda Civic, 11 Dec 2026):
funky architectural shapes, like a Bauhaus poster. Hero: warm white ground, a big orange arch
"doorway" behind the car cut-out, navy stairs, quarter circles, a ring and a dot grid, the model
name in solid navy, and a flat navy base with arch-topped price and spec tabs. Slides and the
Call Us card reuse the v5 layout with the slants removed and arch-topped tabs.
Default output folder: "Final - Ready to Post (Arch)", so the v5 set is kept.
Monsoor colours only: navy #0F2747, orange #FF5F15 accent, warm white #F7F5F2, Montserrat.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_cards_v5 as v

N, O, W, DK, MID = v.N, v.O, v.W, v.DK, v.MID

CSS = v.CSS + f"""
/* v6: no slants, arch tops */
.sk{{transform:none}} .sk>span{{transform:none}}
.head,.ph,.price b,.sp b,.eph b,.eline,.st{{font-style:normal}}
.pan{{clip-path:none}} .edge{{clip-path:none;height:14px}}
.pan::before{{content:'';position:absolute;right:0;top:-150px;width:150px;height:150px;background:{N};border-radius:150px 0 0 0}}
.pan::after{{content:'';position:absolute;right:150px;top:-60px;width:120px;height:60px;background:{O};border-radius:60px 60px 0 0}}
.yr,.count{{border-radius:26px 26px 0 0}}
.count{{border-radius:50%;width:104px;height:104px;padding:0;display:flex;align-items:center;justify-content:center;font-size:21px;letter-spacing:0}}
.sp{{border-radius:60px 60px 0 0;padding:20px 34px 10px 34px;box-shadow:none;text-align:center}}
.ech,.eph{{border-radius:0 60px 0 0;box-shadow:12px 12px 0 {DK}}}
.ring{{transform:none;border-radius:0 60px 0 0}}
.end .bar{{display:none}} .end .ec{{transform:none}} .end .ec:not(:last-child){{display:none}}
.end::before{{content:'';position:absolute;right:60px;top:110px;width:360px;height:420px;background:{O};border-radius:180px 180px 0 0}}
.end::after{{content:'';position:absolute;right:0;top:330px;width:200px;height:200px;background:{MID};border-radius:200px 0 0 0}}
/* v6 hero */
.h6{{background:{W}}}
.shp{{position:absolute}}
.word{{position:absolute;left:44px;top:196px;font-weight:900;line-height:.9;letter-spacing:-8px;color:{N};white-space:nowrap}}
.base{{position:absolute;left:0;top:930px;width:1080px;height:420px;background:{N};border-top:14px solid {O}}}
.h6 .price{{left:52px;top:880px;border-radius:0 90px 0 0;box-shadow:14px 14px 0 {DK};padding:26px 70px 14px 34px}}
.h6 .price b{{font-size:128px}}
.h6 .tagl{{top:968px}}
.h6 .c{{top:1136px;height:106px;border-radius:40px 40px 0 0}}
.h6 .yr{{background:{O};color:{W}}} .h6 .yr b{{color:{N}}}
.h6 .logo{{filter:none}}
"""


def stairs(x, y, step, n, colour):
    """n steps rising to the left, bottom-left corner at (x, y)."""
    return "".join(f'<div class="shp" style="left:{x}px;top:{y - (n - i) * step}px;width:{(i + 1) * step}px;height:{step + 1}px;background:{colour}"></div>'
                   for i in range(n))


def hero_body(car, c, src, cut, pre="", mid="", post=""):
    word = car["model"].upper()
    size = k.fit(word, 700, 0.72, car.get("name_cap6", 300))
    st = k.photo_style(c)
    stats = car.get("stats", [])
    n = max(len(stats), 1)
    cw = (976 - (n - 1) * 12) / n
    vs = k.fit(max((s[0] for s in stats), key=len), cw - 44, 0.68, 27) if stats else 25
    chips = "".join(f'<div class="sk c" style="left:{52 + i * (cw + 12):.0f}px;width:{cw:.0f}px;font-size:{vs}px;'
                    f'background:{W if i % 2 == 0 else MID};color:{N if i % 2 == 0 else W}">'
                    f'<span><span class="v">{val}</span><i>{lab}</i></span></div>' for i, (val, lab) in enumerate(stats))
    variant = car.get("model_full", word).upper().replace(word, "", 1).strip()
    kick = " · ".join(x for x in (variant, "ONLY") if x)
    note = f'<small>{car["price_note"]}</small>' if car.get("price_note") else ""
    car_img = cut if cut else src
    dots = f"background-image:radial-gradient({N} 4px,transparent 4.4px);background-size:30px 30px"
    return f"""<div class="card h6">
<div class="shp" style="left:0;top:0;width:330px;height:176px;background:{N};border-radius:0 0 176px 0"></div>
<div class="shp" style="left:476px;top:300px;width:540px;height:640px;background:{O};border-radius:270px 270px 0 0"></div>
<div class="shp" style="left:536px;top:360px;width:420px;height:580px;background:{W};border-radius:210px 210px 0 0;opacity:.16"></div>
<div class="shp" style="right:0;top:150px;width:210px;height:210px;background:{N};border-radius:210px 0 0 0"></div>
<div class="shp" style="right:36px;top:400px;width:150px;height:150px;border:16px solid {N};border-radius:50%"></div>
<div class="shp" style="left:52px;top:470px;width:180px;height:150px;{dots}"></div>
<div class="shp" style="left:290px;top:520px;width:150px;height:75px;background:{MID};border-radius:75px 75px 0 0"></div>
{stairs(0, 931, 62, 4, N)}
<div class="shp" style="right:0;top:770px;width:96px;height:160px;background:{MID}"></div>
<div class="word" style="font-size:{size}px">{word}</div>
<div class="shp" style="left:70px;top:842px;width:940px;height:74px;border-radius:50%;background:radial-gradient(closest-side,rgba(10,28,53,.5),rgba(10,28,53,0))"></div>
<div class="layer" id="carw"><img class="photo" id="cut" src="{car_img.as_uri()}" style="{st}"></div>
<div class="base"></div>
<img class="logo" id="logo" src="{k.LOGO.as_uri()}">
<div class="sk yr" id="yr"><span>{car['year']} <b>{car['make'].upper()}</b></span></div>
<div class="sk price" id="price"><span><i>{kick}</i><b id="amt">{car['price']}</b>{note}</span></div>
<div class="x tagl" id="tag">{car['tagline'].upper()}</div>
<div class="x chev" id="chev" style="top:992px;font-style:normal"><span class="ch">›</span><span class="ch" style="color:{O}">›</span><span class="ch">›</span></div>
{chips}{v.FOOT}</div>"""


def main(folder, out_name="Final - Ready to Post (Arch)"):
    cfg_path = Path(folder).resolve() / "cards.json"
    original = cfg_path.read_text()
    cfg = json.loads(original)
    cfg["out"] = out_name
    v.CSS, v.hero_body = CSS, hero_body
    try:
        cfg_path.write_text(json.dumps(cfg, indent=1, ensure_ascii=False))
        v.main(folder)
    finally:
        cfg_path.write_text(original)


if __name__ == "__main__":
    main(*sys.argv[1:3])
