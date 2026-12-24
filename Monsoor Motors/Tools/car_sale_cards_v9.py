#!/opt/miniconda3/bin/python -I
"""Car sale cards v9, "Coral Atelier" (24 Dec 2026, Arfan: "coral orange and dark but soft navy, graphic-designer elevation").
1080x1350 design, saved at 2160x2700. Same cards.json as v8 (car.hero_name, car.hero_sub, card.v8 overrides).

Usage:  /opt/miniconda3/bin/python -I Tools/car_sale_cards_v9.py "Cars/<car folder>" [out folder name]

Look: real studio photo full frame. Soft dusk-navy wash at the top, solid coral model name set behind the car
(no neon), a frosted soft-navy panel at the bottom holding price, phone and a hairline spec row.
Colours: soft navy, coral (a warm tint of brand orange) and warm white only.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT / "Brand Kit/00 Fonts/Display (OFL)"
LOGO = ROOT / "Brand Kit/01 Logo/Monsoor-Logo-White.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NV, NV2, NV3 = "#1E3150", "#16263F", "#101C30"      # soft navy, deeper, deepest (never black)
CO, CO2 = "#FF7452", "#FF9B7E"                      # coral, light coral
W = "#F7F5F2"
PHONE, SITE, ADDR, LIC = "0434 137 393", "monsoormotors.com.au", "530 Albany Hwy, Victoria Park WA", "MD32748"


def _ff(name, file, w="400"):
    return f"@font-face{{font-family:{name};src:url('{(FD / file).as_uri()}');font-weight:{w}}}"


CSS = f"""
{_ff('BS', 'BigShoulders-Bold.ttf')}{_ff('IS', 'InstrumentSans-Regular.ttf', '400')}{_ff('IS', 'InstrumentSans-Bold.ttf', '700')}
{_ff('GM', 'GeistMono-Regular.ttf', '400')}{_ff('GM', 'GeistMono-Bold.ttf', '700')}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{NV3}}}
#card{{position:absolute;inset:0;overflow:hidden;background:{NV2};font-family:IS;color:{W}}}
.a{{position:absolute}}
.m{{font-family:GM;font-size:15px;letter-spacing:.18em;text-transform:uppercase}}
.bs{{font-family:BS;line-height:1}}
.panel{{background:linear-gradient(180deg,rgba(30,49,80,.78),rgba(22,38,63,.92));backdrop-filter:blur(22px) saturate(120%);
  border:1px solid rgba(247,245,242,.14);box-shadow:0 30px 80px rgba(8,14,26,.45), inset 0 1px 0 rgba(247,245,242,.12)}}
.btn{{background:linear-gradient(180deg,{CO2} -40%,{CO} 60%);color:{NV3};border-radius:22px;box-shadow:0 14px 34px rgba(255,116,82,.35), inset 0 1px 0 rgba(255,255,255,.35)}}
.spec{{flex:1;padding:0 18px;border-left:1px solid rgba(247,245,242,.16)}}
.spec:first-child{{border-left:0;padding-left:0}}
.spec b{{display:block;font-size:28px;font-weight:700;letter-spacing:-.3px}}
.spec span{{font-family:GM;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:{CO2}}}
.w{{display:inline-block;white-space:pre}}
.pg{{position:absolute;left:60px;right:60px;top:20px;display:flex;gap:8px}}
.pg div{{flex:1;height:4px;border-radius:2px;background:rgba(247,245,242,.25);overflow:hidden}}
.pg b{{display:block;height:100%;width:0;background:{CO}}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;pointer-events:none;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
"""


def _v8(c):
    return {**c, **c.get("v8", {})}


def _top(car, sub):
    return (f'<img id="logo" class="a" src="{LOGO.as_uri()}" style="left:60px;top:46px;height:78px">'
            f'<div id="yr" class="a" style="right:60px;top:54px;display:flex;align-items:center;gap:18px">'
            f'<div class="m" style="text-align:right;line-height:1.75">{car["year"]} {car["make"]}<br>'
            f'<span style="color:{CO2}">{sub}</span></div>'
            f'<div style="width:3px;height:52px;border-radius:2px;background:{CO}"></div></div>')


def _foot(color="rgba(247,245,242,.55)"):
    return (f'<div id="foot" class="a m" style="left:60px;right:60px;bottom:22px;display:flex;justify-content:space-between;'
            f'font-size:11px;color:{color}"><span>{ADDR}</span><span>{SITE} · Lic {LIC}</span></div>')


def hero_body(car, c, photo, cut):
    c = _v8(c)
    tf = (f"transform:translateY({c.get('shift', -70)}px) scale({c.get('zoom', 1.1)});"
          f"transform-origin:{c.get('origin', '540px 780px')}")
    name = car.get("hero_name") or car["model"]
    size = min(330, int(330 * 6 / max(len(name), 6)))
    specs = "".join(f'<div class="spec chip"><b>{a.capitalize() if a.isalpha() else a}</b><span>{b}</span></div>'
                    for a, b in car["stats"])
    note = car.get("price_note", "Excl. govt charges")
    sub = car.get("hero_sub") or car.get("tagline", "")
    return f"""<div id="card">
<div id="stage" class="a" style="inset:0">
<img class="a" src="{Path(photo).as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf}">
<div class="a" style="inset:0;background:linear-gradient(180deg,{NV} 0%,rgba(30,49,80,.86) 16%,rgba(30,49,80,.35) 34%,rgba(30,49,80,0) 50%)"></div>
<div class="a" style="left:-200px;top:-260px;width:900px;height:700px;background:radial-gradient(closest-side,rgba(255,116,82,.16),rgba(255,116,82,0))"></div>
<div id="name" class="a bs" style="left:0;right:0;top:150px;text-align:center;white-space:nowrap;font-size:{size}px;line-height:.9;letter-spacing:4px;
  background:linear-gradient(180deg,{CO2} 0%,{CO} 55%,#F2603F 100%);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 18px 40px rgba(16,28,48,.35))">{name}</div>
<img class="a" src="{Path(cut).as_uri()}" style="left:0;top:0;width:1080px;height:1350px;{tf};filter:drop-shadow(0 30px 40px rgba(10,18,32,.35))">
</div>
<div class="a" style="left:0;right:0;top:960px;height:390px;background:linear-gradient(180deg,rgba(22,38,63,0),rgba(22,38,63,.75) 55%,{NV2})"></div>
{_top(car, sub)}
<div class="a panel" style="left:40px;right:40px;bottom:50px;height:282px;border-radius:34px;padding:26px 34px">
  <div style="display:flex;justify-content:space-between;align-items:flex-start">
    <div><div id="kick" class="m" style="color:{CO2};font-size:13px">Price · {note}</div>
      <div id="amt" class="bs" data-v="{car['price']}" style="font-size:104px;letter-spacing:-1px;margin-top:4px">{car['price']}</div></div>
    <div id="call" class="btn" style="padding:20px 30px 18px;margin-top:8px;text-align:left">
      <div class="m" style="font-size:12px;font-weight:700;letter-spacing:.22em">Call or text</div>
      <div class="bs" style="font-size:54px;margin-top:4px;color:{NV3}">{PHONE}</div></div>
  </div>
  <div style="position:absolute;left:34px;right:34px;bottom:24px;display:flex;border-top:1px solid rgba(247,245,242,.16);padding-top:16px">{specs}</div>
</div>
{_foot()}
<div class="grain"></div>
</div>"""


def slide_body(car, c, photo, n, total):
    c = _v8(c)
    tf = f"transform:translateY({c.get('shift', 0)}px) scale({c.get('zoom', 1)});transform-origin:{c.get('origin', '50% 50%')}"
    small, _, big = c.get("info", "").rpartition("|")
    size = 84 if len(big) <= 16 else 70 if len(big) <= 22 else 58
    words = "".join(f'<span class="w">{w} </span>' for w in big.upper().split())
    sm = f'<div id="small" style="font-weight:700;font-size:24px;opacity:.85;margin-bottom:6px">{small}</div>' if small else ""
    return f"""<div id="card">
<div id="pw" class="a" style="inset:0"><img class="a" src="{Path(photo).as_uri()}" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover;object-position:{c.get('pos', '50% 50%')};{tf}"></div>
<div class="a" style="inset:0;background:linear-gradient(180deg,{NV} 0%,rgba(30,49,80,.6) 12%,rgba(30,49,80,0) 26%)"></div>
<div class="a" style="left:0;right:0;top:1040px;height:310px;background:linear-gradient(180deg,rgba(22,38,63,0),rgba(22,38,63,.7))"></div>
{_top(car, car['model'])}
<div class="a panel" style="left:40px;right:40px;bottom:56px;height:190px;border-radius:30px;padding:28px 32px;display:flex;justify-content:space-between;align-items:center">
  <div><div id="kick" class="m" style="color:{CO2};font-size:13px;margin-bottom:10px">{n:02d} / {total:02d} · {c.get('label', '')}</div>
    {sm}<div id="hl" class="bs" style="font-size:{size}px;letter-spacing:-.5px;line-height:.92">{words}</div></div>
  <div id="sp" class="btn" style="padding:18px 28px 16px;text-align:right">
    <div class="m" style="font-size:11px;font-weight:700">{car.get('price_note', '')}</div>
    <div class="bs" style="font-size:64px;margin-top:2px;color:{NV3}">{car['price']}</div></div>
</div>
{_foot()}
<div class="grain"></div>
</div>"""


def end_body(car):
    svc = "".join(f'<div class="spec sv" style="text-align:center"><b style="font-size:26px">{s.strip().capitalize()}</b></div>'
                  for s in car.get("services", "").split("·") if s.strip())
    digits = "".join(f'<span class="w dg">{ch}</span>' for ch in PHONE)
    return f"""<div id="card" style="background:radial-gradient(900px 700px at 50% 40%,{NV} 0%,{NV2} 60%,{NV3} 100%)">
<div class="a" style="left:50%;top:330px;width:900px;height:900px;margin-left:-450px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,116,82,.20),rgba(255,116,82,0))"></div>
<div id="logo" class="a" style="left:0;right:0;top:110px;text-align:center"><img src="{LOGO.as_uri()}" style="height:220px"></div>
<div id="kick" class="a m" style="left:0;right:0;top:420px;text-align:center;color:{CO2};font-size:20px;letter-spacing:.32em">Call or text</div>
<div id="eph" class="a bs" style="left:0;right:0;top:460px;text-align:center;font-size:196px;letter-spacing:-1px;white-space:nowrap">{digits}</div>
<div id="eline" class="a" style="left:50%;top:688px;width:120px;height:5px;margin-left:-60px;border-radius:3px;background:{CO}"></div>
<div id="ecar" class="a panel" style="left:90px;right:90px;top:740px;border-radius:30px;padding:30px 36px;text-align:center">
  <div style="font-weight:700;font-size:36px">{car['year']} {car['make']} {car['model']}</div>
  <div class="bs" style="font-size:96px;color:{CO};margin-top:8px">{car['price']}</div>
  <div id="enote" class="m" style="font-size:12px;opacity:.7;margin-top:6px">{car.get('price_note', '')}</div>
</div>
<div class="a" style="left:110px;right:110px;top:1080px;display:flex">{svc}</div>
<div id="adr" class="a" style="left:0;right:0;top:1160px;text-align:center;font-weight:700;font-size:28px">530 Albany Highway, Victoria Park WA 6100</div>
<div id="em" class="a m" style="left:0;right:0;top:1210px;text-align:center;font-size:16px;color:{CO2}">{SITE}</div>
<div id="lic" class="a m" style="left:0;right:0;bottom:36px;text-align:center;font-size:11px;opacity:.55">MV Dealer Licence {LIC} · Monsoor Motors Pty Ltd</div>
<div class="grain"></div>
</div>"""


def page(body, extra=""):
    return f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{body}{extra}"


def bodies(cfg, srcdir):
    car, cards = cfg["car"], cfg["cards"]
    total, res = len(cards) + 1, []
    for n, c in enumerate(cards, 1):
        if c.get("hero"):
            res.append((c["out"], hero_body(car, c, srcdir / c["file"], srcdir / c["cutout"])))
        else:
            res.append((c["out"], slide_body(car, c, srcdir / c["file"], n, total)))
    res.append((f"{total:02d}_call_us.jpg", end_body(car)))
    return res


def main(folder, outname=None):
    folder = Path(folder).resolve()
    cfg = json.loads((folder / "cards.json").read_text())
    out = folder / (outname or cfg.get("out", "Final - Ready to Post"))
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
    cols = min(5, len(made))
    rows = -(-len(made) // cols)
    sheet = Image.new("RGB", (cols * 440 + 20, rows * 545 + 20), "white")
    for i, f in enumerate(made):
        sheet.paste(Image.open(f).resize((420, 525)), (20 + (i % cols) * 440, 20 + (i // cols) * 545))
    sheet.save(out / "00_contact_sheet.jpg", quality=88)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
