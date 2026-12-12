#!/opt/miniconda3/bin/python -I
"""Car sale cards v8, "Editorial" template (owner's pick, 13 Dec 2026). 1080x1350 design, saved at 2160x2700.

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards_v8.py "Cars/<car folder>"

Reads the same cards.json as v7. Extra optional keys:
  car.hero_name   big name behind the car on the hero (default: model)
  car.hero_sub    orange line top right (default: tagline)
  car.stock       stock number
  card.v8         {shift, zoom, origin, pos} overrides for this template only
Look: studio photo full frame, tall condensed name behind the car (needs the hero cut-out), dark base with
the price, pill-shaped spec chips. Fonts: Big Shoulders, Instrument Sans, Geist Mono (OFL, in the Brand Kit).
Colours: navy, orange, warm white only.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT / "Brand Kit/00 Fonts/Display (OFL)"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
N, O, W, INK = "#0F2747", "#FF5F15", "#F7F5F2", "#07111F"
PHONE, SITE, ADDR, LIC = "0434 137 393", "monsoormotors.com.au", "530 Albany Hwy, Victoria Park WA", "MD32748"


def _ff(name, file, w="400"):
    return f"@font-face{{font-family:{name};src:url('{(FD / file).as_uri()}');font-weight:{w}}}"


CSS = f"""
{_ff('BS', 'BigShoulders-Bold.ttf')}{_ff('IS', 'InstrumentSans-Regular.ttf', '400')}{_ff('IS', 'InstrumentSans-Bold.ttf', '700')}
{_ff('GM', 'GeistMono-Regular.ttf', '400')}{_ff('GM', 'GeistMono-Bold.ttf', '700')}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{INK}}}
#card{{position:absolute;left:0;top:0;width:1080px;height:1350px;overflow:hidden;background:{INK};font-family:IS;color:{W}}}
.a{{position:absolute}}
.m{{font-family:GM;font-size:17px;letter-spacing:.14em;text-transform:uppercase}}
.bs{{font-family:BS;line-height:1}}
.chip{{display:inline-flex;align-items:baseline;gap:10px;padding:13px 22px;border-radius:999px;border:1.5px solid rgba(247,245,242,.28);background:rgba(247,245,242,.07);backdrop-filter:blur(14px);font-weight:700;font-size:24px;white-space:nowrap}}
.chip span{{font-family:GM;font-weight:400;font-size:14px;letter-spacing:.12em;text-transform:uppercase;opacity:.7}}
.pill{{background:{O};border-radius:999px;text-align:center}}
.w{{display:inline-block;white-space:pre}}
.pg{{position:absolute;left:56px;right:56px;top:20px;display:flex;gap:8px}}
.pg div{{flex:1;height:4px;border-radius:2px;background:rgba(247,245,242,.25);overflow:hidden}}
.pg b{{display:block;height:100%;width:0;background:{W}}}
"""


def _v8(c):
    return {**c, **c.get("v8", {})}


def _top(car, sub=None):
    sub = sub or car.get("hero_sub") or car.get("tagline", "")
    return (f'<img id="logo" class="a" src="{LOGO.as_uri()}" style="left:56px;top:40px;height:84px">'
            f'<div id="yr" class="a m" style="right:56px;top:58px;text-align:right;line-height:1.7">{car["year"]} {car["make"]}'
            f'<br><span style="color:{O}">{sub}</span></div>')


def _foot():
    return (f'<div id="foot" class="a m" style="left:56px;right:56px;bottom:16px;display:flex;justify-content:space-between;'
            f'font-size:12px;opacity:.6"><span>{ADDR}</span><span>{SITE} · {LIC}</span></div>')


def hero_body(car, c, photo, cut):
    c = _v8(c)
    tf = (f"transform:translateY({c.get('shift', -70)}px) scale({c.get('zoom', 1.1)});"
          f"transform-origin:{c.get('origin', '540px 780px')}")
    name = car.get("hero_name") or car["model"]
    size = min(338, int(338 * 6 / max(len(name), 6)))
    chips = "".join(f'<div class="chip">{a.capitalize() if a.isalpha() else a.replace("MONTH", "month")}<span>{b}</span></div>'
                    for a, b in car["stats"])
    note = car.get("price_note", "Excl. govt charges")
    return f"""<div id="card">
<div id="stage" class="a" style="inset:0">
<img class="a" src="{Path(photo).as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(15,39,71,.95) 0%,rgba(15,39,71,.62) 22%,rgba(15,39,71,.18) 40%,rgba(15,39,71,0) 55%)"></div>
<div id="name" class="a bs" style="left:0;right:0;top:118px;text-align:center;white-space:nowrap;font-size:{size}px;line-height:.9;letter-spacing:2px;color:rgba(255,95,21,.10);-webkit-text-stroke:5px {O};filter:drop-shadow(0 0 10px rgba(255,95,21,.9)) drop-shadow(0 0 34px rgba(255,95,21,.55))">{name}</div>
<img class="a" src="{Path(cut).as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
</div>
<div class="a" style="left:0;right:0;top:900px;height:450px;background:linear-gradient(180deg,rgba(7,17,31,0) 0%,rgba(7,17,31,.92) 36%,{INK} 100%)"></div>
{_top(car)}
<div id="kick" class="a m" style="left:56px;top:1030px;color:{O};font-size:14px">Price · {note}</div>
<div id="amt" class="a bs" data-v="{car['price']}" style="left:52px;top:1050px;font-size:176px;letter-spacing:-2px">{car['price']}</div>
<div id="call" class="a pill" style="right:56px;top:1074px;padding:20px 34px"><div class="m" style="font-size:14px;color:{INK};font-weight:700">Call or text</div><div class="bs" style="font-size:58px;margin-top:4px">{PHONE}</div></div>
<div id="chips" class="a" style="left:56px;right:56px;top:1238px;display:flex;justify-content:space-between">{chips}</div>
{_foot()}
</div>"""


def slide_body(car, c, photo, n, total):
    c = _v8(c)
    tf = f"transform:translateY({c.get('shift', 0)}px) scale({c.get('zoom', 1)});transform-origin:{c.get('origin', '50% 50%')}"
    small, _, big = c.get("info", "").rpartition("|")
    words = "".join(f'<span class="w">{w} </span>' for w in big.upper().split())
    size = 104 if len(big) <= 16 else 84 if len(big) <= 22 else 70
    sm = f'<div id="small" style="font-weight:700;font-size:30px;margin-bottom:8px">{small}</div>' if small else ""
    return f"""<div id="card">
<div id="pw" class="a" style="inset:0"><img src="{Path(photo).as_uri()}" style="position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover;object-position:{c.get('pos', '50% 50%')};{tf}"></div>
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(15,39,71,.95) 0%,rgba(15,39,71,.5) 14%,rgba(15,39,71,0) 30%)"></div>
<div class="a" style="left:0;right:0;top:960px;height:390px;background:linear-gradient(180deg,rgba(7,17,31,0) 0%,rgba(7,17,31,.9) 42%,{INK} 100%)"></div>
{_top(car, f"{car['model']}{' · Stock ' + car['stock'] if car.get('stock') else ''}")}
<div class="a" style="left:56px;right:330px;bottom:60px">
<div id="kick" class="m" style="color:{O};font-size:15px;margin-bottom:14px">{n:02d} / {total:02d} · {c.get('label', '')}</div>
{sm}<div id="hl" class="bs" style="font-size:{size}px;letter-spacing:-1px;line-height:.95">{words}</div></div>
<div id="sp" class="a pill" style="right:56px;bottom:64px;padding:16px 30px 18px"><div class="m" style="font-size:12px;color:{INK};font-weight:700">{car.get('price_note', '')}</div><div class="bs" style="font-size:66px;margin-top:2px">{car['price']}</div></div>
{_foot()}
</div>"""


def end_body(car):
    chips = "".join(f'<div class="chip sv">{s.strip().capitalize()}</div>' for s in car.get("services", "").split("·") if s.strip())
    digits = "".join(f'<span class="w dg">{ch}</span>' for ch in PHONE)
    return f"""<div id="card">
<div class="a" style="inset:0;background:radial-gradient(820px 620px at 50% 46%,#16335c 0%,{INK} 72%)"></div>
<img id="logo" class="a" src="{LOGO.as_uri()}" style="left:50%;top:120px;height:250px;margin-left:-168px">
<div id="kick" class="a m" style="left:0;right:0;top:470px;text-align:center;color:{O};font-size:22px;letter-spacing:.3em">Call or text</div>
<div id="eph" class="a bs" style="left:0;right:0;top:508px;text-align:center;font-size:206px;letter-spacing:-2px;white-space:nowrap">{digits}</div>
<div id="eline" class="a" style="left:120px;right:120px;top:742px;height:6px;border-radius:3px;background:{O}"></div>
<div id="ecar" class="a" style="left:0;right:0;top:790px;text-align:center;font-weight:700;font-size:38px">{car['year']} {car['make']} {car['model']}<span style="color:{O}"> · {car['price']}</span></div>
<div id="enote" class="a m" style="left:0;right:0;top:848px;text-align:center;font-size:14px;opacity:.7">{car.get('price_note', '')}</div>
<div id="chips" class="a" style="left:120px;right:120px;top:940px;display:flex;justify-content:space-between">{chips}</div>
<div id="adr" class="a" style="left:0;right:0;top:1080px;text-align:center;font-weight:700;font-size:30px">530 Albany Highway, Victoria Park WA 6100</div>
<div id="em" class="a m" style="left:0;right:0;top:1136px;text-align:center;font-size:18px;color:{O}">{SITE}</div>
<div id="lic" class="a m" style="left:0;right:0;bottom:44px;text-align:center;font-size:13px;opacity:.6">MV Dealer Licence {LIC} · Monsoor Motors Pty Ltd</div>
</div>"""


def page(body, extra=""):
    return f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{body}{extra}"


def bodies(cfg, srcdir):
    """[(out name, html body)] for the hero, every photo card and the Call Us card."""
    car, cards = cfg["car"], cfg["cards"]
    total, res = len(cards) + 1, []
    for n, c in enumerate(cards, 1):
        if c.get("hero"):
            res.append((c["out"], hero_body(car, c, srcdir / c["file"], srcdir / c["cutout"])))
        else:
            res.append((c["out"], slide_body(car, c, srcdir / c["file"], n, total)))
    res.append((f"{total:02d}_call_us.jpg", end_body(car)))
    return res


def main(folder):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    out = folder / cfg.get("out", "Final - Ready to Post")
    out.mkdir(exist_ok=True)
    made = []
    with tempfile.TemporaryDirectory() as td:
        for name, body in bodies(cfg, folder / cfg.get("source", "Generated")):
            h = Path(td) / "c.html"; h.write_text(page(body)); png = Path(td) / "c.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--force-device-scale-factor=2", "--window-size=1080,1350", f"--screenshot={png}", h.as_uri()],
                           check=True, capture_output=True)
            Image.open(png).convert("RGB").save(out / name, quality=93); made.append(out / name)
            print(name)
    cols = 5
    rows = -(-len(made) // cols)
    sheet = Image.new("RGB", (cols * 440 + 20, rows * 545 + 20), "white")
    for i, f in enumerate(made):
        sheet.paste(Image.open(f).resize((420, 525)), (20 + (i % cols) * 440, 20 + (i // cols) * 545))
    sheet.save(out / "00_contact_sheet.jpg", quality=88)


if __name__ == "__main__":
    main(sys.argv[1])
