#!/opt/miniconda3/bin/python -I
"""Monsoor Motors sale cards, design v7 "tacho" (1080x1350, rendered at 2x).

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards_v7.py "Cars/<car folder>" ["Output folder name"]

Same cards.json as v3 / v5 (hero needs the "cutout"). Design chosen by the owner on the Honda Civic,
11 Dec 2026: option B "Tacho", then "instead of navy use more orange". Orange is the main colour here
by the owner's choice (the brand guide's "orange as accent only" does not apply to this template).
Hero: orange ground, a tachometer dial behind the car cut-out (white ticks, navy redline), the model
name in solid warm white, and the price, phone and spec icons straight on the orange, which deepens toward the bottom (one
continuous orange gradient, no separate panel: owner's note "blend the background with the ending").
Grid: 60 px margins, info panel is the bottom third. Slides and the Call Us card reuse the v5 layout,
with the slants removed; the photo fades into an orange gradient base, no hard edge.
Colours: orange #FF5F15 (and darker / lighter shades of it), navy #0F2747, warm white #F7F5F2. Montserrat.
"""
import json, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import car_sale_cards_v3 as k
import car_sale_cards_v5 as v

N, O, W, DK, MID = v.N, v.O, v.W, v.DK, v.MID
OD, OL = "#D9480B", "#FF8A4D"                       # darker and lighter shades of the brand orange
LOGO_WHITE = k.LOGO.parent / "Monsoor-Logo-White.png"

ICONS = {
    "km": '<path d="M6 34a18 18 0 1 1 36 0"/><path d="M24 34l9-12"/><circle cx="24" cy="34" r="2.5" fill="{c}"/>',
    "gear": '<path d="M12 12v24M24 12v24M36 12v12M12 24h24"/><circle cx="12" cy="10" r="3"/><circle cx="24" cy="10" r="3"/>'
            '<circle cx="36" cy="10" r="3"/><circle cx="12" cy="38" r="3"/><circle cx="24" cy="38" r="3"/>',
    "fuel": '<rect x="9" y="8" width="20" height="32" rx="3"/><path d="M13 18h12M29 16l8 6v14a3 3 0 0 1-6 0v-8h-2"/>',
    "svc": '<path d="M30 8a9 9 0 0 0-8 12L8 34l6 6 14-14a9 9 0 0 0 12-8l-6 4-5-5z"/>',
}


def icon_for(value, label):
    t = f"{value} {label}".upper()
    if "KM" in t: return "km"
    if "SERVICE" in t or "LOG" in t: return "svc"
    if any(w in t for w in ("PETROL", "DIESEL", "HYBRID", "CYL", "ELECTRIC")): return "fuel"
    if any(w in t for w in ("AUTO", "MANUAL", "SEAT", "CVT")): return "gear"
    return None


def icon(kind, colour):
    if not kind: return ""
    return (f'<svg width="46" height="46" viewBox="0 0 48 48" fill="none" stroke="{colour}" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[kind].replace("{c}", colour)}</svg>')


def dial(cx, cy, r, major, minor, red):
    """Tachometer ticks on a 270 degree arc; the last 15% is the redline."""
    out = ""
    for i in range(81):
        ang = -225 + i * 270 / 80
        big = i % 10 == 0
        col = red if i >= 68 else (major if big else minor)
        x, y = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
        if y > 890: continue                      # keep the dial clear of the text below the car
        out += (f'<div class="tk" data-i="{i}" style="left:{x:.1f}px;top:{y:.1f}px;width:{44 if big else 22}px;height:{5 if big else 3}px;'
                f'background:{col};transform:rotate({ang + 180:.2f}deg)"></div>')
    return out


CSS = v.CSS + f"""
/* v7: no slants, orange base */
.sk{{transform:none}} .sk>span{{transform:none}}
.head,.ph,.price b,.sp b,.eph b,.eline,.st{{font-style:normal}}
.pan{{clip-path:none;background:linear-gradient({O},{OD})}}
.edge{{clip-path:none;height:110px;transform:translateY(-96px);background:linear-gradient(rgba(255,95,21,0),{O})}}
.kick{{color:{N}}} .ph{{color:{N}}}
.yr,.count{{border-radius:30px}}
.sp{{background:{W};border-radius:18px;box-shadow:none;padding:12px 28px 12px 28px;text-align:center}}
.sp i{{color:{O}}} .sp b{{color:{N}}}
.st{{border-left-color:{W};background:{O}}}
.tk{{position:absolute;transform-origin:0 50%}}
/* end card */
.end{{background:radial-gradient(900px 760px at 50% 30%,{OL},{O} 55%,{OD} 100%)}}
.end .dots{{background-image:radial-gradient(rgba(15,39,71,.13) 3px,transparent 3.4px)}}
.end .bar{{display:none}} .end .ec{{transform:none}} .end .ec:not(:last-child){{display:none}}
.end .eph{{background:{N};border-radius:18px;box-shadow:12px 12px 0 {OD}}} .end .eph .lab{{color:{O}}}
.end .ring{{transform:none;border-color:{W};border-radius:18px}}
.end .ech{{border-radius:18px;box-shadow:10px 10px 0 {OD}}}
.end .eline{{color:{N}}}
.end .ebot{{border-top-color:{W}}}
/* hero */
.h7{{background:radial-gradient(760px 620px at 50% 45%,{OL},rgba(255,138,77,0) 70%),linear-gradient({O} 0%,{O} 55%,{OD} 100%)}}
.a{{position:absolute}}
.lab7{{font-size:15px;letter-spacing:6px;font-weight:700;color:{N};white-space:nowrap}}
.sp7{{position:absolute;left:60px;top:1166px;width:960px;display:grid}}
.sp7 div{{display:flex;align-items:center;gap:12px;padding-left:20px;border-left:1px solid rgba(247,245,242,.4)}}
.sp7 div:first-child{{padding-left:0;border-left:0}}
.sp7 b{{display:block;font-weight:800;font-size:27px;line-height:1.1;color:{W};white-space:nowrap}}
.sp7 i{{font-style:normal;display:block;font-size:12.5px;letter-spacing:2.5px;font-weight:700;margin-top:4px;color:{N};white-space:nowrap}}
.foot7{{position:absolute;left:60px;right:60px;bottom:34px;font-size:15px;font-weight:500;display:flex;justify-content:space-between;color:{W}}}
"""


def hero_body(car, c, src, cut, pre="", mid="", post=""):
    word = car["model"].upper()
    size = k.fit(word, 900, 0.72, car.get("name_cap7", 236))
    st = k.photo_style(c)
    stats = car.get("stats", [])
    cols = "".join(f'<div>{icon(icon_for(val, lab), W)}<span><b>{val.title() if val.isupper() else val}</b><i>{lab}</i></span></div>'
                   for val, lab in stats)
    variant = car.get("model_full", word).upper().replace(word, "", 1).strip().replace("VTI", "VTi")
    kick = " · ".join(x for x in (variant, car.get("tagline", "").upper()) if x)
    note = car.get("price_note", "")
    img = cut if cut else src
    return f"""<div class="card h7" id="card">
{dial(540, 620, 470, W, "rgba(247,245,242,.6)", N)}
<div class="a" style="left:0;top:176px;width:1080px;text-align:center;font-size:{size}px;font-weight:900;letter-spacing:2px;line-height:1;color:{W};white-space:nowrap" id="name">{word}</div>
<div class="a" id="shadow" style="left:70px;top:852px;width:940px;height:70px;border-radius:50%;background:radial-gradient(closest-side,rgba(10,28,53,.55),rgba(10,28,53,0))"></div>
<div class="layer" id="carw"><img class="photo" id="cut" src="{img.as_uri()}" style="{st}"></div>
<img class="a" id="logo" src="{LOGO_WHITE.as_uri()}" style="left:60px;top:44px;height:96px">
<div class="a" id="yr" style="right:60px;top:74px;font-size:22px;letter-spacing:8px;font-weight:700;white-space:nowrap">{car['year']} <span style="color:{N}">{car['make'].upper()}</span></div>
<div class="a lab7" id="kick" style="left:60px;top:946px">{kick}</div>
<div class="a" style="left:56px;top:962px;font-size:124px;font-weight:900;letter-spacing:-4px;line-height:1.12;color:{W}" id="amt" data-v="{car['price']}">{car['price']}</div>
<div class="a" id="note" style="left:62px;top:1102px;font-size:14px;font-weight:600;color:{N}">{note}</div>
<div class="a lab7" id="call" style="right:60px;top:972px;text-align:right">CALL OR TEXT<div style="font-size:50px;letter-spacing:-.5px;color:{W};font-weight:800;margin-top:8px">{v.PHONE}</div></div>
<div class="a" id="road" style="left:60px;top:1140px;width:960px;height:0;border-top:3px dashed {W}"></div>
<div class="sp7" style="grid-template-columns:repeat({max(len(stats), 1)},1fr)">{cols}</div>
<div class="foot7" id="foot"><span>{v.ADDRESS} 6100</span><span>monsoormotors.com.au · MV Dealer Licence MD32748</span></div></div>"""


_end_v5 = v.end_body


def end_body(car):
    return _end_v5(car).replace(k.LOGO.as_uri(), LOGO_WHITE.as_uri())


def main(folder, out_name=None):
    cfg_path = Path(folder).resolve() / "cards.json"
    original = cfg_path.read_text()
    v.CSS, v.hero_body, v.end_body = CSS, hero_body, end_body
    try:
        if out_name:
            cfg = json.loads(original)
            cfg["out"] = out_name
            cfg_path.write_text(json.dumps(cfg, indent=1, ensure_ascii=False))
        v.main(folder)
    finally:
        cfg_path.write_text(original)


if __name__ == "__main__":
    main(*sys.argv[1:3])
