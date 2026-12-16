"""Business card options for Monsoor Motors and Aureus Detailing.

Builds one self-contained HTML per brand (10 designs, front + back), renders every
card face to PNG with headless Chrome (90 x 55 mm at 2x = 1800 x 1100 px) and makes
contact sheets for review.

Run:  /opt/miniconda3/bin/python -I Tools/business_cards.py        (all 20 options)
      /opt/miniconda3/bin/python -I Tools/business_cards.py --m3   (M3 refined only)
      /opt/miniconda3/bin/python -I Tools/business_cards.py --a9   (A9 refined only)
      /opt/miniconda3/bin/python -I Tools/business_cards.py --a9-final   (A9 print PDF, 3 mm bleed)
      /opt/miniconda3/bin/python -I Tools/business_cards.py --m3-final   (M3 print PDF, 3 mm bleed)
"""
import base64, io, subprocess, pathlib, sys
import qrcode, qrcode.image.svg
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
MLOGO = ROOT / "Monsoor Motors/Brand Kit/01 Logo"
ALOGO = ROOT / "Aureus Detailing/02 Logo/SVG"
OUT_M = ROOT / "Monsoor Motors/Brand Kit/04 Print/Business Card Options Dec 2026"
OUT_A = ROOT / "Aureus Detailing/10 Print/Business Card Options Dec 2026"
FONT = pathlib.Path.home() / "Library/Fonts/Montserrat-Variable.ttf"


def uri(p):
    return "data:image/svg+xml;base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def qr(data, color):
    img = qrcode.make(data, image_factory=qrcode.image.svg.SvgPathImage, border=0, box_size=10)
    s = img.to_string().decode().replace('fill="#000000"', f'fill="{color}"')
    return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()


ICONS = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 4 10 15 15 0 0 1-4 10 15 15 0 0 1-4-10 15 15 0 0 1 4-10z"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "insta": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.4" r="1.1" fill="currentColor" stroke="none"/>',
    "shield": '<path d="M12 2l8 4v6c0 5-3.5 9-8 10-4.5-1-8-5-8-10V6z"/><path d="m9 12 2 2 4-4"/>',
}


def ic(name, color, size=22, sw=2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="color:{color};flex:none">{ICONS[name]}</svg>')


def rows(items, color, icolor, size=23, gap=13, isize=22, circle=None, weight=500):
    out = []
    for name, text in items:
        icon = ic(name, icolor, isize)
        if circle:
            icon = (f'<span style="width:{isize+16}px;height:{isize+16}px;border-radius:50%;background:{circle};'
                    f'display:flex;align-items:center;justify-content:center;flex:none">{ic(name, icolor, isize-4)}</span>')
        out.append(f'<div style="display:flex;align-items:center;gap:14px;color:{color};font-size:{size}px;'
                   f'font-weight:{weight};line-height:1.25">{icon}<span>{text}</span></div>')
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px">{"".join(out)}</div>'


BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#d9dde3;font-family:Montserrat,sans-serif}
.card{width:900px;height:550px;position:relative;overflow:hidden;font-family:Montserrat,sans-serif}
.card.p{width:550px;height:900px}
.abs{position:absolute}
.serif{font-family:'Cormorant Garamond',serif}
.solo body{background:none}
.wrap{display:flex;flex-direction:column;gap:30px;padding:30px}
.pair{display:flex;gap:30px;align-items:flex-start}
.lbl{font:600 20px Montserrat;color:#333}
"""

SOLO_JS = """
<script>
const id=location.hash.slice(1);
if(id){document.documentElement.classList.add('solo');
 document.querySelectorAll('.lbl').forEach(e=>e.remove());
 document.querySelectorAll('.card').forEach(c=>{if(c.id!==id)c.remove();});
 document.querySelector('.wrap').style.padding='0';document.querySelector('.wrap').style.gap='0';}
</script>"""


def page(title, designs):
    blocks = []
    for key, name, front, back, portrait in designs:
        cls = "card p" if portrait else "card"
        blocks.append(f'<div class="lbl">{key} · {name}</div><div class="pair">'
                      f'<div class="{cls}" id="{key}F">{front}</div><div class="{cls}" id="{key}B">{back}</div></div>')
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap" rel="stylesheet">'
            f'<style>{BASE_CSS}</style></head><body><div class="wrap">{"".join(blocks)}</div>{SOLO_JS}</body></html>')


# ---------------------------------------------------------------- Monsoor Motors
N, O, W, SL, DO = "#0F2747", "#FF5F15", "#F7F5F2", "#5B6675", "#C2410C"
M_NAME, M_TITLE = "Mohammod Monsor", "Owner &amp; Director"
PHONE, EMAIL, WEB = "0434 137 393", "info@monsoormotors.com.au", "monsoormotors.com.au"
ADDR, ADDR1, ADDR2 = "530 Albany Hwy, Victoria Park WA 6100", "530 Albany Highway", "Victoria Park WA 6100"
LIC = "Dealer Licence MD32748"
SERV = ["Buy", "Sell", "Import", "Finance"]


def m3_refined(L, QRN, B=0):
    """M3 Split Panel, refined (16 Dec 2026, owner's pick). 10 px = 1 mm.
    Print-size type (contacts >= 6.5 pt, fine print >= 5 pt), phone as the primary line,
    top-aligned icons, footer anchored by a hairline, licence with a trust icon,
    monochrome watermark and a QR tile on the back."""
    X, R = 410, 60                      # right column start, right margin

    def line(icon, text, size=23, weight=500, color=N):
        return (f'<div style="display:flex;align-items:flex-start;gap:16px;color:{color};font-size:{size}px;'
                f'font-weight:{weight};line-height:1.25">'
                f'<span style="height:{size*1.25:.0f}px;display:flex;align-items:center">{ic(icon, DO, 23, 2.1)}</span>'
                f'<span>{text}</span></div>')

    f = (f'<div class="abs" style="inset:-{B}px;background:{W}"></div>'
         f'<div class="abs" style="left:-{B}px;top:-{B}px;bottom:-{B}px;width:{340+B}px;background:{N}"></div>'
         f'<div class="abs" style="left:340px;top:-{B}px;bottom:-{B}px;width:8px;background:{O}"></div>'
         f'<img class="abs" src="{L["Logo-White"]}" style="left:40px;top:162px;width:260px">'
         # name block
         f'<div class="abs" style="left:{X}px;top:62px;right:{R}px">'
         f'<div style="font-size:40px;font-weight:700;color:{N};letter-spacing:-.6px;line-height:1.1;white-space:nowrap">{M_NAME}</div>'
         f'<div style="margin-top:10px;font-size:18px;font-weight:600;letter-spacing:4px;color:{DO}">{M_TITLE.upper()}</div></div>'
         # contacts: phone is the primary line
         f'<div class="abs" style="left:{X}px;top:198px;display:flex;flex-direction:column;gap:15px">'
         + line("phone", PHONE, 27, 700)
         + line("mail", EMAIL)
         + line("globe", WEB)
         + line("pin", ADDR1 + "<br>" + ADDR2) +
         '</div>'
         # footer
         f'<div class="abs" style="left:{X}px;right:{R}px;top:448px;height:2px;background:{N};opacity:.14"></div>'
         f'<div class="abs" style="left:{X}px;top:468px;display:flex;align-items:center;gap:10px;'
         f'font-size:17px;font-weight:600;letter-spacing:2.5px;color:{SL}">{ic("shield", SL, 20, 2.2)}<span>{LIC.upper()}</span></div>')

    mono = "filter:brightness(0) invert(1)"
    b = (f'<div class="abs" style="inset:-{B}px;background:{N}"></div>'
         f'<img class="abs" src="{L["Icon-White"]}" style="right:-70px;bottom:-12px;width:520px;opacity:.045;{mono}">'
         f'<div class="abs" style="left:70px;top:120px;font-size:50px;font-weight:800;color:#fff;line-height:1.12;'
         f'letter-spacing:-.8px;text-wrap:balance">Built on trust.<br>Driven by <span style="color:{O}">community!</span></div>'
         f'<div class="abs" style="left:70px;top:270px;width:72px;height:5px;background:{O}"></div>'
         f'<div class="abs" style="left:70px;top:296px;font-weight:700;font-size:19px;letter-spacing:5px;color:#c9d1dc">BUY · SELL · IMPORT · FINANCE</div>'
         # footer: web address bottom left; QR tile top right
         f'<div class="abs" style="left:70px;bottom:62px;display:flex;align-items:center;gap:12px;color:#fff;font-size:21px;font-weight:600">'
         f'{ic("globe", O, 22, 2.1)}<span>{WEB}</span></div>'
         f'<div class="abs" style="right:60px;top:60px;width:132px;height:132px;background:{W};border-radius:14px;'
         f'display:flex;align-items:center;justify-content:center"><img src="{QRN}" style="width:104px;height:104px"></div>'
         f'<div class="abs" style="right:36px;top:206px;width:180px;text-align:center;font-size:14px;font-weight:700;letter-spacing:2px;line-height:1.35;color:#c9d1dc">SCAN TO<br>BROWSE CARS</div>')
    return ("M3R", "Split Panel · Refined", f, b, False)


def monsoor():
    L ={k: uri(MLOGO / f"Monsoor-{k}.svg") for k in
         ["Logo-White", "Logo-Navy", "Logo-Horizontal-White", "Logo-Horizontal-Navy", "Icon-White", "Icon-Navy"]}
    QRN = qr("https://monsoormotors.com.au", N)
    ALL4 = [("phone", PHONE), ("mail", EMAIL), ("globe", WEB), ("pin", ADDR)]
    lic = lambda c, x=60, y=500: f'<div class="abs" style="left:{x}px;top:{y}px;font-size:15px;letter-spacing:2px;color:{c};font-weight:600">{LIC.upper()}</div>'
    serv_row = lambda c, dot, size=19, ls=5: ('<div style="display:flex;gap:18px;align-items:center;justify-content:center;'
                                              f'font-weight:700;font-size:{size}px;letter-spacing:{ls}px;color:{c}">' +
                                              f'<span style="color:{dot}">•</span>'.join(f'<span>{s.upper()}</span>' for s in SERV) + '</div>')
    name = lambda c, tc, size=46, x=60, y=60: (f'<div class="abs" style="left:{x}px;top:{y}px"><div style="font-size:{size}px;font-weight:700;color:{c};letter-spacing:-.5px">{M_NAME}</div>'
                                              f'<div style="margin-top:8px;font-size:17px;font-weight:600;letter-spacing:4px;color:{tc}">{M_TITLE.upper()}</div></div>')
    d = []

    # M1 Classic refresh: evolves the old card (curved navy panel, three-column back)
    f = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550"><path d="M612 0 C 528 170 528 380 612 550" stroke="{O}" stroke-width="7" fill="none"/>'
         f'<path d="M640 0 C 556 170 556 380 640 550 L900 550 L900 0Z" fill="{N}"/></svg>'
         f'<img class="abs" src="{L["Logo-White"]}" style="left:640px;top:150px;width:250px">'
         + name(N, DO) +
         f'<div class="abs" style="left:60px;top:178px;width:60px;height:4px;background:{O}"></div>'
         f'<div class="abs" style="left:60px;top:212px">{rows(ALL4[:2]+[("pin", ADDR1+"<br>"+ADDR2)], N, "#fff", 22, 16, 22, circle=N)}</div>' + lic(SL, 60, 488))
    tri = lambda icon, h, t: (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center">'
                              f'{ic(icon, O, 26)}<div style="font-size:14px;letter-spacing:2px;color:{SL};font-weight:600">{h}</div>'
                              f'<div style="font-size:18px;font-weight:700;color:{N}">{t}</div></div>')
    sep = f'<div style="width:2px;height:90px;background:{O};opacity:.7"></div>'
    b = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<img class="abs" src="{L["Logo-White"]}" style="left:315px;top:28px;width:270px">'
         f'<div class="abs" style="left:0;right:0;top:262px">{serv_row("#fff", O)}</div>'
         f'<div class="abs" style="left:0;right:0;bottom:0;height:200px;background:{W};display:flex;align-items:center;padding:0 40px">'
         f'{tri("phone","PHONE",PHONE)}{sep}{tri("pin","LOCATION",ADDR1+"<br>"+ADDR2)}{sep}{tri("globe","WEBSITE",WEB)}</div>')
    d.append(("M1", "Classic Refresh", f, b, False))

    # M2 Navy with orange base bar (current card, evolved)
    f = (f'<div class="abs" style="inset:0;background:{N}"></div>' + name("#fff", O, 48, 60, 64) +
         f'<img class="abs" src="{L["Icon-White"]}" style="right:56px;top:58px;width:170px">'
         f'<div class="abs" style="left:60px;top:220px">{rows(ALL4, "#fff", O, 23, 15)}</div>'
         f'<div class="abs" style="left:0;right:0;bottom:0;height:56px;background:{O};display:flex;align-items:center;justify-content:space-between;padding:0 60px;color:{N};font-weight:700;font-size:16px;letter-spacing:3px">'
         f'<span>{LIC.upper()}</span><span>BUY · SELL · IMPORT · FINANCE</span></div>')
    b = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<img class="abs" src="{L["Logo-Navy"]}" style="left:285px;top:70px;width:330px">'
         f'<div class="abs" style="left:0;right:0;bottom:0;height:18px;background:{O}"></div>')
    d.append(("M2", "Orange Base Bar", f, b, False))

    # M3 Split panel
    f = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<div class="abs" style="left:0;top:0;bottom:0;width:340px;background:{N}"></div>'
         f'<div class="abs" style="left:340px;top:0;bottom:0;width:7px;background:{O}"></div>'
         f'<img class="abs" src="{L["Logo-White"]}" style="left:35px;top:155px;width:270px">'
         + name(N, DO, 40, 400, 62) +
         f'<div class="abs" style="left:400px;top:196px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], N, DO, 21, 15, 21)}</div>'
         + lic(SL, 400, 495))
    b = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<img class="abs" src="{L["Icon-White"]}" style="right:-110px;bottom:-40px;width:620px;opacity:.07">'
         f'<div class="abs" style="left:70px;top:150px;font-size:50px;font-weight:800;color:#fff;line-height:1.15;letter-spacing:-.5px">Built on trust.<br>Driven by <span style="color:{O}">community!</span></div>'
         f'<div class="abs" style="left:70px;top:330px;width:70px;height:4px;background:{O}"></div>'
         f'<div class="abs" style="left:70px;top:362px;font-weight:700;font-size:19px;letter-spacing:5px;color:#c9d1dc">BUY · SELL · IMPORT · FINANCE</div>')
    d.append(("M3", "Split Panel", f, b, False))

    # M4 Minimal luxe
    f = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<img class="abs" src="{L["Logo-Horizontal-Navy"]}" style="left:58px;top:58px;width:300px">'
         f'<div class="abs" style="left:60px;bottom:60px"><div style="font-size:40px;font-weight:700;color:{N}">{M_NAME}</div>'
         f'<div style="width:56px;height:4px;background:{O};margin:14px 0"></div>'
         f'<div style="font-size:16px;font-weight:600;letter-spacing:4px;color:{SL}">{M_TITLE.upper()}</div></div>'
         f'<div class="abs" style="right:60px;bottom:60px;text-align:right;color:{N};font-size:20px;font-weight:500;line-height:1.7">'
         f'<div style="font-size:30px;font-weight:700;margin-bottom:4px">{PHONE}</div>{EMAIL}<br>{WEB}<br>{ADDR}</div>')
    b = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<img class="abs" src="{L["Logo-White"]}" style="left:290px;top:110px;width:320px">'
         f'<div class="abs" style="left:430px;bottom:56px;width:40px;height:4px;background:{O}"></div>')
    d.append(("M4", "Minimal Luxe", f, b, False))

    # M5 Sunrise ring
    f = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550"><circle cx="790" cy="600" r="250" stroke="{O}" stroke-width="10" fill="none"/>'
         f'<circle cx="790" cy="600" r="300" stroke="#fff" stroke-opacity=".08" stroke-width="2" fill="none"/></svg>'
         f'<img class="abs" src="{L["Icon-White"]}" style="right:65px;top:60px;width:150px">'
         + name("#fff", O, 46, 60, 64) +
         f'<div class="abs" style="left:60px;top:214px">{rows(ALL4, "#fff", O, 22, 15)}</div>' + lic("#8e9aab", 60, 488))
    b = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550"><circle cx="110" cy="-50" r="230" stroke="{O}" stroke-width="10" fill="none"/></svg>'
         f'<img class="abs" src="{L["Logo-Navy"]}" style="left:290px;top:72px;width:320px">'
         f'<div class="abs" style="left:0;right:0;bottom:56px">{serv_row(N, O, 17, 5)}</div>')
    d.append(("M5", "Sunrise Ring", f, b, False))

    # M6 Lane lines
    lanes = "".join(f'<rect x="{560+i*80}" y="-40" width="26" height="640" fill="#fff" fill-opacity=".06" transform="skewX(-22)"/>' for i in range(6))
    f = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550">{lanes}'
         f'<rect x="770" y="-40" width="26" height="640" fill="{O}" transform="skewX(-22)"/></svg>'
         f'<img class="abs" src="{L["Logo-Horizontal-White"]}" style="left:58px;top:56px;width:270px">'
         f'<div class="abs" style="left:60px;top:170px"><div style="font-size:42px;font-weight:700;color:#fff">{M_NAME}</div>'
         f'<div style="margin-top:8px;font-size:16px;font-weight:600;letter-spacing:4px;color:{O}">{M_TITLE.upper()}</div></div>'
         f'<div class="abs" style="left:60px;top:290px">{rows(ALL4, "#fff", O, 21, 13, 21)}</div>')
    pill = lambda s: f'<div style="border:2.5px solid {N};border-radius:40px;padding:14px 0;width:170px;text-align:center;font-weight:700;font-size:19px;letter-spacing:3px;color:{N}">{s.upper()}</div>'
    b = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<img class="abs" src="{L["Logo-Navy"]}" style="left:330px;top:40px;width:240px">'
         f'<div class="abs" style="left:0;right:0;top:300px;display:flex;gap:22px;justify-content:center">{"".join(pill(s) for s in SERV)}</div>'
         f'<div class="abs" style="left:0;right:0;top:400px;text-align:center;font-size:20px;font-weight:600;color:{SL}">Your local Perth car dealer · Victoria Park</div>'
         f'<div class="abs" style="left:0;right:0;bottom:0;height:14px;background:{N}"></div>')
    d.append(("M6", "Lane Lines", f, b, False))

    # M7 Number plate
    f = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<img class="abs" src="{L["Logo-Horizontal-White"]}" style="right:58px;top:58px;width:250px">'
         + name("#fff", O, 44, 60, 170) +
         f'<div class="abs" style="left:60px;top:300px;display:grid;grid-template-columns:auto auto;gap:16px 40px">'
         + "".join(f'<div style="display:flex;gap:12px;align-items:center;color:#fff;font-size:20px;font-weight:500">{ic(i, O, 20)}{t}</div>' for i, t in ALL4[:3] + [("shield", LIC)]) +
         f'</div><div class="abs" style="left:60px;top:410px;display:flex;gap:12px;align-items:center;color:#fff;font-size:20px;font-weight:500">{ic("pin", O, 20)}{ADDR}</div>')
    b = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<div class="abs" style="left:70px;top:95px;right:70px;bottom:95px;border:6px solid {N};border-radius:26px;display:flex;flex-direction:column;align-items:center;justify-content:center">'
         f'<div style="font-size:15px;font-weight:700;letter-spacing:8px;color:{N}">WESTERN AUSTRALIA</div>'
         f'<div style="font-size:104px;font-weight:800;letter-spacing:10px;color:{N};line-height:1.05">MONSOOR</div>'
         f'<div style="font-size:17px;font-weight:700;letter-spacing:7px;color:{DO}">BUY · SELL · IMPORT · FINANCE</div></div>'
         f'<div class="abs" style="left:96px;top:121px;width:12px;height:12px;border-radius:50%;background:{SL}"></div>'
         f'<div class="abs" style="right:96px;top:121px;width:12px;height:12px;border-radius:50%;background:{SL}"></div>')
    d.append(("M7", "Number Plate", f, b, False))

    # M8 Diagonal cut + QR back
    f = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550"><polygon points="560,550 900,215 900,550" fill="{N}"/>'
         f'<polygon points="520,550 900,175 900,199 544,550" fill="{O}"/></svg>'
         f'<img class="abs" src="{L["Icon-White"]}" style="right:48px;bottom:46px;width:150px">'
         + name(N, DO, 44, 60, 60) +
         f'<div class="abs" style="left:60px;top:190px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], N, DO, 21, 14, 21)}</div>')
    b = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<img class="abs" src="{L["Logo-White"]}" style="left:55px;top:105px;width:330px">'
         f'<div class="abs" style="left:580px;top:95px;width:250px;height:250px;background:{W};border-radius:18px;padding:22px"><img src="{QRN}" style="width:100%;height:100%"></div>'
         f'<div class="abs" style="left:580px;top:365px;width:250px;text-align:center;color:#fff;font-weight:700;font-size:18px;letter-spacing:2px">SCAN TO SEE<br><span style="color:{O}">OUR CARS</span></div>'
         f'<div class="abs" style="left:483px;top:110px;width:2px;height:330px;background:#fff;opacity:.15"></div>')
    d.append(("M8", "Diagonal Cut + QR", f, b, False))

    # M9 Typographic labels / big outlined word
    lab = lambda l, t: f'<div><div style="font-size:14px;font-weight:700;letter-spacing:4px;color:{O}">{l}</div><div style="font-size:21px;font-weight:600;color:#fff;margin-top:6px;line-height:1.3">{t}</div></div>'
    f = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         + name("#fff", "#aab4c3", 46, 60, 60) +
         f'<div class="abs" style="left:60px;top:200px;right:60px;display:grid;grid-template-columns:1fr 1fr;gap:28px 30px">'
         f'{lab("CALL", PHONE)}{lab("EMAIL", EMAIL)}{lab("VISIT", ADDR1+"<br>"+ADDR2)}{lab("WEB", WEB)}</div>'
         f'<div class="abs" style="left:60px;bottom:40px;font-size:14px;letter-spacing:3px;color:#8e9aab;font-weight:600">{LIC.upper()}</div>'
         f'<img class="abs" src="{L["Icon-White"]}" style="right:60px;bottom:36px;width:110px">')
    b = (f'<div class="abs" style="inset:0;background:{W}"></div>'
         f'<div class="abs" style="left:-20px;bottom:-62px;font-size:250px;font-weight:900;letter-spacing:-6px;color:transparent;-webkit-text-stroke:2.5px {N};opacity:.13;white-space:nowrap">MOTORS</div>'
         f'<img class="abs" src="{L["Logo-Horizontal-Navy"]}" style="left:220px;top:150px;width:460px">'
         f'<div class="abs" style="left:0;right:0;top:300px;text-align:center;font-size:21px;font-weight:600;color:{SL}">Built on trust. Driven by community!</div>'
         f'<div class="abs" style="left:420px;top:350px;width:60px;height:4px;background:{O}"></div>')
    d.append(("M9", "Type Labels", f, b, False))

    # M10 Tagline hero front, details + QR back
    f = (f'<div class="abs" style="inset:0;background:{N}"></div>'
         f'<div class="abs" style="left:60px;top:120px;font-size:60px;font-weight:800;color:#fff;line-height:1.12;letter-spacing:-1px">Built on trust.<br>Driven by<br><span style="color:{O}">community!</span></div>'
         f'<img class="abs" src="{L["Logo-Horizontal-White"]}" style="right:58px;bottom:56px;width:240px">'
         f'<div class="abs" style="left:60px;bottom:62px;width:70px;height:4px;background:{O}"></div>')
    b = (f'<div class="abs" style="inset:0;background:{W}"></div>' + name(N, DO, 42, 60, 60) +
         f'<div class="abs" style="left:60px;top:190px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], N, DO, 21, 14, 21)}</div>'
         f'<div class="abs" style="right:60px;top:170px;width:200px;height:200px"><img src="{QRN}" style="width:100%"></div>'
         f'<div class="abs" style="right:60px;top:386px;width:200px;text-align:center;font-size:14px;font-weight:700;letter-spacing:2px;color:{N}">SEE OUR STOCK</div>'
         + lic(SL, 60, 490) +
         f'<div class="abs" style="left:0;top:0;bottom:0;width:12px;background:{O}"></div>')
    d.append(("M10", "Tagline Hero", f, b, False))
    return d


# ---------------------------------------------------------------- Aureus Detailing
AN, AQ, PK, IW = "#071A33", "#00A8A8", "#FF4D8D", "#F5F8FC"
A_NAME, A_TITLE = M_NAME, "Director"
HANDLE = "@aureusdetailing.com.au"
A_SERV = "Mobile &amp; Workshop Car Detailing"
A_TAG = "The gold standard of car care."
SUB = "by Monsoor Motors Pty Ltd"
A_EMAIL = "aureusdetailingperth@gmail.com"   # Aureus email (owner, 17 Dec 2026)


def a9_refined(L, B=0):
    """A9 Aqua Band, refined (17 Dec 2026, owner's pick). 10 px = 1 mm.
    Front: logo group optically centred in the navy field, legible subline, pink accent
    between logo and subline. Back: phone as the primary line, lighter icon discs,
    symbol centred in the open right field, footer hairline with the service line,
    pink cap on the aqua band (pink stays under 10%).
    B = bleed in px (30 = 3 mm): full-bleed shapes extend B past the trim edge."""
    bl = f"top:-{B}px;bottom:-{B}px"
    SLATE = "#4b5d75"
    f = (f'<div class="abs" style="inset:-{B}px;background:{AN}"></div>'
         f'<div class="abs" style="top:0;bottom:0;right:0;left:110px;background:radial-gradient(ellipse 55% 65% at 50% 42%, #10294d 0%, {AN} 72%)"></div>'
         f'<div class="abs" style="left:-{B}px;{bl};width:{110+B}px;background:{AQ}"></div>'
         f'<div class="abs" style="left:-{B}px;bottom:-{B}px;width:{110+B}px;height:{64+B}px;background:{PK}"></div>'
         f'<div class="abs" style="left:55px;top:243px;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;'
         f'font-weight:800;font-size:22px;letter-spacing:8px;color:{AN}">MOBILE DETAILING</div>'
         f'<img class="abs" src="{L["stacked-3d-chrome"]}" style="left:325px;top:70px;width:360px">'
         f'<div class="abs" style="left:485px;top:388px;width:40px;height:3px;background:{PK}"></div>'
         f'<div class="abs" style="left:110px;right:0;top:414px;text-align:center;font-size:17px;letter-spacing:3.5px;'
         f'font-weight:600;color:#a9b8cc">{SUB.upper()}</div>')

    def line(icon, text, size=22, weight=500):
        disc = (f'<span style="width:34px;height:34px;border-radius:50%;background:{AQ};flex:none;'
                f'display:flex;align-items:center;justify-content:center">{ic(icon, AN, 18, 2.2)}</span>')
        return (f'<div style="display:flex;align-items:flex-start;gap:16px;color:{AN};font-size:{size}px;'
                f'font-weight:{weight};line-height:1.25"><span style="height:{max(34, size*1.25):.0f}px;display:flex;align-items:center">{disc}</span>'
                f'<span style="padding-top:{max(0,(34-size*1.25)/2):.0f}px">{text}</span></div>')

    b = (f'<div class="abs" style="inset:-{B}px;background:{IW}"></div>'
         f'<div class="abs" style="right:-{B}px;{bl};width:{40+B}px;background:{AQ}"></div>'
         f'<div class="abs" style="right:-{B}px;bottom:-{B}px;width:{40+B}px;height:{64+B}px;background:{PK}"></div>'
         f'<div class="abs" style="left:60px;top:60px"><div style="font-size:40px;font-weight:700;color:{AN};letter-spacing:-.6px;line-height:1.1;white-space:nowrap">{A_NAME}</div>'
         f'<div style="margin-top:10px;font-size:17px;font-weight:600;letter-spacing:4px;color:{SLATE}">{A_TITLE.upper()} · AUREUS DETAILING</div></div>'
         f'<div class="abs" style="left:60px;top:186px;display:flex;flex-direction:column;gap:13px">'
         + line("phone", PHONE, 27, 700) + line("insta", HANDLE) + line("mail", A_EMAIL)
         + line("pin", ADDR1 + "<br>" + ADDR2) + '</div>'
         f'<img class="abs" src="{L["symbol-3d-navy"]}" style="left:630px;top:178px;width:190px">'
         f'<div class="abs" style="left:60px;right:100px;top:452px;height:2px;background:{AN};opacity:.12"></div>'
         f'<div class="abs" style="left:60px;top:472px;font-size:16px;font-weight:700;letter-spacing:3px;color:{SLATE}">'
         f'{A_SERV.upper()}</div>')
    return ("A9R", "Aqua Band · Refined", f, b, False)


def aureus():
    L = {k: uri(ALOGO / f"aureus-{k}.svg") for k in
         ["stacked-3d-chrome", "stacked-3d-navy", "horizontal-3d-chrome", "horizontal-3d-navy", "symbol-3d-chrome",
          "symbol-3d-navy", "horizontal-flat-reverse"]}
    ALL4 = [("phone", PHONE), ("insta", HANDLE), ("mail", A_EMAIL), ("pin", ADDR)]
    sub = lambda c, x, y, w, size=15: f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;text-align:center;font-size:{size}px;letter-spacing:3px;font-weight:600;color:{c}">{SUB.upper()}</div>'
    name = lambda c, tc, size=42, x=60, y=60, serif=False: (
        f'<div class="abs" style="left:{x}px;top:{y}px"><div class="{"serif" if serif else ""}" style="font-size:{size + (8 if serif else 0)}px;font-weight:{600 if serif else 700};color:{c};letter-spacing:{0 if serif else -.5}px">{A_NAME}</div>'
        f'<div style="margin-top:8px;font-size:16px;font-weight:600;letter-spacing:4px;color:{tc}">{A_TITLE.upper()} · AUREUS DETAILING</div></div>')
    glow = f'<div class="abs" style="inset:0;background:radial-gradient(ellipse 60% 70% at 50% 45%, #12305a 0%, {AN} 70%)"></div>'
    d = []

    # A1 Chrome hero
    f = glow + (f'<img class="abs" src="{L["stacked-3d-chrome"]}" style="left:270px;top:60px;width:360px">'
                + sub("#9fb0c6", 0, 380, 900) +
                f'<div class="abs" style="left:420px;top:428px;width:60px;height:3px;background:{PK}"></div>')
    b = (f'<div class="abs" style="inset:0;background:{AN}"></div>' + name(IW, AQ) +
         f'<img class="abs" src="{L["symbol-3d-chrome"]}" style="right:44px;top:30px;width:130px">'
         f'<div class="abs" style="left:60px;top:200px">{rows(ALL4, IW, AQ, 22, 15)}</div>'
         f'<div class="abs" style="left:0;right:0;bottom:0;height:10px;background:{AQ}"></div>'
         f'<div class="abs" style="right:0;bottom:0;height:10px;width:90px;background:{PK}"></div>')
    d.append(("A1", "Chrome Hero", f, b, False))

    # A2 Ice white
    f = (f'<div class="abs" style="inset:0;background:{IW}"></div>'
         f'<img class="abs" src="{L["stacked-3d-navy"]}" style="left:280px;top:62px;width:340px">'
         + sub(AN, 0, 370, 900) +
         f'<div class="abs" style="left:0;right:0;top:420px;text-align:center;font-size:17px;font-weight:600;letter-spacing:5px;color:#4b5d75">{A_SERV.upper()}</div>')
    b = (f'<div class="abs" style="inset:0;background:{AN}"></div>' + name(IW, AQ, 44, 60, 64, serif=True) +
         f'<div class="abs" style="left:60px;top:200px">{rows(ALL4, IW, AQ, 22, 15)}</div>'
         f'<div class="abs serif" style="right:60px;bottom:56px;font-style:italic;font-size:30px;color:{AQ}">Every car deserves gold.</div>')
    d.append(("A2", "Ice White", f, b, False))

    # A3 Reflection split
    f = (glow + f'<img class="abs" src="{L["symbol-3d-chrome"]}" style="left:40px;top:120px;width:300px">'
         f'<div class="abs" style="left:350px;top:80px;bottom:80px;width:2px;background:linear-gradient({AN},{AQ},{AN})"></div>'
         + name(IW, AQ, 38, 400, 84) +
         f'<div class="abs" style="left:400px;top:210px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], IW, AQ, 20, 14, 20)}</div>')
    b = (glow + f'<img class="abs" src="{L["horizontal-3d-chrome"]}" style="left:150px;top:150px;width:600px">'
         + sub("#9fb0c6", 0, 340, 900) +
         f'<div class="abs serif" style="left:0;right:0;top:390px;text-align:center;font-style:italic;font-size:30px;color:{IW}">{A_TAG}</div>')
    d.append(("A3", "Mirror Split", f, b, False))

    # A4 Water line
    wave = lambda y, c, op, amp=26: (f'<path d="M0 {y} C 150 {y-amp} 300 {y+amp} 450 {y} S 750 {y-amp} 900 {y} L900 560 L0 560Z" fill="{c}" fill-opacity="{op}"/>')
    f = (f'<div class="abs" style="inset:0;background:{AN}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550">{wave(470, AQ, .35)}{wave(495, AQ, 1)}</svg>'
         f'<img class="abs" src="{L["horizontal-3d-chrome"]}" style="left:50px;top:52px;width:330px">'
         f'<div class="abs" style="right:60px;top:64px;text-align:right">'
         f'<div style="font-size:36px;font-weight:700;color:{IW}">{A_NAME}</div><div style="margin-top:8px;font-size:15px;font-weight:600;letter-spacing:4px;color:{AQ}">{A_TITLE.upper()}</div></div>'
         f'<div class="abs" style="left:60px;top:190px">{rows(ALL4, IW, AQ, 21, 13, 21)}</div>')
    b = (f'<div class="abs" style="inset:0;background:{IW}"></div>'
         f'<svg class="abs" style="inset:0" width="900" height="550">{wave(480, AQ, .5)}{wave(505, AN, 1)}</svg>'
         f'<img class="abs" src="{L["stacked-3d-navy"]}" style="left:315px;top:40px;width:270px">'
         + sub(AN, 0, 300, 900, 14) +
         f'<div class="abs" style="left:0;right:0;top:345px;text-align:center;font-size:17px;font-weight:600;letter-spacing:5px;color:#4b5d75">WE COME TO YOU</div>')
    d.append(("A4", "Water Line", f, b, False))

    # A5 Packages back
    f = (glow + f'<img class="abs" src="{L["stacked-3d-chrome"]}" style="left:40px;top:100px;width:330px">'
         + sub("#9fb0c6", 40, 400, 330, 12) +
         f'<div class="abs" style="left:410px;top:80px;bottom:80px;width:2px;background:#ffffff22"></div>'
         + name(IW, AQ, 34, 450, 90) +
         f'<div class="abs" style="left:450px;top:212px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], IW, AQ, 19, 13, 19)}</div>')
    pk = lambda n, p, hi=False: (f'<div style="flex:1;border:2px solid {AQ if hi else "#ffffff30"};border-radius:16px;padding:26px 0;text-align:center">'
                                 f'<div style="font-size:16px;font-weight:700;letter-spacing:4px;color:{AQ}">{n}</div>'
                                 f'<div style="font-size:46px;font-weight:800;color:{PK if hi else IW};margin-top:8px">${p}</div></div>')
    b = (f'<div class="abs" style="inset:0;background:{AN}"></div>'
         f'<div class="abs" style="left:0;right:0;top:62px;text-align:center;font-size:18px;font-weight:700;letter-spacing:6px;color:{IW}">DETAIL PACKAGES</div>'
         f'<div class="abs" style="left:70px;right:70px;top:120px;display:flex;gap:26px">{pk("SILVER",149)}{pk("GOLD",199,True)}{pk("AUREUS",299)}</div>'
         f'<div class="abs" style="left:0;right:0;top:340px;text-align:center;font-size:20px;font-weight:600;color:#9fb0c6">{A_SERV}</div>'
         f'<div class="abs" style="left:250px;right:250px;top:395px;background:{PK};border-radius:40px;padding:16px 0;text-align:center;font-size:22px;font-weight:800;color:{AN};letter-spacing:1px">BOOK · {PHONE}</div>')
    d.append(("A5", "Packages", f, b, False))

    # A6 Gold standard serif
    f = (f'<div class="abs" style="inset:0;background:{IW}"></div>'
         f'<div class="abs serif" style="left:60px;top:70px;font-size:72px;font-weight:600;color:{AN};line-height:1.0">The gold<br>standard of<br><i style="color:{AQ}">car care.</i></div>'
         f'<img class="abs" src="{L["horizontal-3d-navy"]}" style="right:56px;bottom:72px;width:300px">'
         f'<div class="abs" style="right:56px;bottom:50px;font-size:12px;letter-spacing:3px;font-weight:600;color:{AN}">{SUB.upper()}</div>'
         f'<div class="abs" style="left:60px;bottom:60px;width:60px;height:3px;background:{PK}"></div>')
    b = (f'<div class="abs" style="inset:0;background:{AN}"></div>' + name(IW, AQ, 44, 60, 64, serif=True) +
         f'<div class="abs" style="left:60px;top:200px">{rows(ALL4, IW, AQ, 22, 15)}</div>'
         f'<img class="abs" src="{L["symbol-3d-chrome"]}" style="right:50px;bottom:40px;width:130px;opacity:.9">')
    d.append(("A6", "Gold Standard Serif", f, b, False))

    # A7 Portrait
    f = (f'<div class="abs" style="inset:0;background:radial-gradient(ellipse 80% 50% at 50% 28%, #12305a 0%, {AN} 75%)"></div>'
         f'<img class="abs" src="{L["stacked-3d-chrome"]}" style="left:95px;top:80px;width:360px">'
         + sub("#9fb0c6", 0, 385, 550, 13) +
         f'<div class="abs" style="left:245px;top:430px;width:60px;height:3px;background:{PK}"></div>'
         f'<div class="abs" style="left:0;right:0;top:490px;text-align:center"><div style="font-size:36px;font-weight:700;color:{IW}">{A_NAME}</div>'
         f'<div style="margin-top:8px;font-size:15px;font-weight:600;letter-spacing:4px;color:{AQ}">{A_TITLE.upper()}</div></div>'
         f'<div class="abs" style="left:60px;top:640px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], IW, AQ, 21, 15, 21)}</div>')
    b = (f'<div class="abs" style="inset:0;background:{IW}"></div>'
         f'<img class="abs" src="{L["symbol-3d-navy"]}" style="left:135px;top:230px;width:280px">'
         f'<div class="abs serif" style="left:0;right:0;top:560px;text-align:center;font-style:italic;font-size:36px;color:{AN};line-height:1.15">The gold standard<br>of car care.</div>'
         f'<div class="abs" style="left:0;right:0;bottom:60px;text-align:center;font-size:15px;font-weight:700;letter-spacing:4px;color:{AN}">{HANDLE.upper()}</div>')
    d.append(("A7", "Portrait", f, b, True))

    # A8 Chrome sheen
    sheen = f'<div class="abs" style="inset:-200px;background:linear-gradient(115deg, transparent 42%, rgba(255,255,255,.07) 48%, rgba(255,255,255,.13) 50%, rgba(255,255,255,.07) 52%, transparent 58%)"></div>'
    f = (f'<div class="abs" style="inset:0;background:linear-gradient(160deg,#0c2546,{AN} 65%)"></div>' + sheen +
         f'<img class="abs" src="{L["horizontal-3d-chrome"]}" style="left:150px;top:160px;width:600px">' + sub("#9fb0c6", 0, 350, 900))
    b = (f'<div class="abs" style="inset:0;background:linear-gradient(160deg,#0c2546,{AN} 65%)"></div>' + sheen + name(IW, AQ) +
         f'<div class="abs" style="left:60px;top:200px">{rows(ALL4, IW, AQ, 22, 15)}</div>'
         f'<div class="abs" style="right:0;top:56px;background:{PK};color:{AN};font-weight:800;font-size:17px;letter-spacing:3px;padding:14px 34px 14px 28px;border-radius:30px 0 0 30px">BOOK A DETAIL</div>')
    d.append(("A8", "Chrome Sheen", f, b, False))

    # A9 Aqua band
    f = (f'<div class="abs" style="inset:0;background:{AN}"></div>'
         f'<div class="abs" style="left:0;top:0;bottom:0;width:110px;background:{AQ}"></div>'
         f'<div class="abs" style="left:55px;top:275px;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;font-weight:800;font-size:20px;letter-spacing:8px;color:{AN}">MOBILE DETAILING</div>'
         f'<img class="abs" src="{L["stacked-3d-chrome"]}" style="left:330px;top:70px;width:350px">' + sub("#9fb0c6", 110, 390, 790) +
         f'<div class="abs" style="left:485px;top:438px;width:40px;height:3px;background:{PK}"></div>')
    b = (f'<div class="abs" style="inset:0;background:{IW}"></div>'
         f'<div class="abs" style="right:0;top:0;bottom:0;width:22px;background:{AQ}"></div>' + name(AN, "#4b5d75", 42, 60, 60) +
         f'<div class="abs" style="left:60px;top:196px">{rows(ALL4[:3]+[("pin", ADDR1+"<br>"+ADDR2)], AN, AN, 21, 14, 26, circle=AQ)}</div>'
         f'<img class="abs" src="{L["symbol-3d-navy"]}" style="right:70px;bottom:60px;width:150px">')
    d.append(("A9", "Aqua Band", f, b, False))

    # A10 Water beading
    import random
    random.seed(7)
    beads = "".join(f'<circle cx="{random.randint(560, 920)}" cy="{random.randint(-20, 260)}" r="{random.choice([3,4,5,6,8,10,13])}" fill="url(#bd)"/>' for _ in range(70))
    bead_svg = (f'<svg class="abs" style="inset:0" width="900" height="550"><defs><radialGradient id="bd" cx="35%" cy="30%" r="70%">'
                f'<stop offset="0" stop-color="#ffffff" stop-opacity=".55"/><stop offset=".4" stop-color="{AQ}" stop-opacity=".25"/>'
                f'<stop offset="1" stop-color="{AQ}" stop-opacity=".05"/></radialGradient></defs>{beads}</svg>')
    f = (f'<div class="abs" style="inset:0;background:{AN}"></div>' + bead_svg +
         f'<img class="abs" src="{L["stacked-3d-chrome"]}" style="left:60px;top:110px;width:330px">' + sub("#9fb0c6", 60, 405, 330, 12) +
         f'<div class="abs" style="right:60px;bottom:64px;text-align:right;font-size:17px;font-weight:700;letter-spacing:4px;color:{AQ}">WASH · POLISH · PROTECT</div>')
    b = (f'<div class="abs" style="inset:0;background:{AN}"></div>' + bead_svg + name(IW, AQ) +
         f'<div class="abs" style="left:60px;top:200px">{rows(ALL4, IW, AQ, 22, 15)}</div>'
         f'<div class="abs" style="left:60px;bottom:48px;width:60px;height:3px;background:{PK}"></div>')
    d.append(("A10", "Water Beading", f, b, False))
    return d


# ---------------------------------------------------------------- render
def render(html_path, designs, out_dir):
    png_dir = out_dir / "PNG"
    png_dir.mkdir(parents=True, exist_ok=True)
    for key, _, _, _, portrait in designs:
        w, h = (550, 900) if portrait else (900, 550)
        for side in "FB":
            out = png_dir / f"{key}-{'front' if side == 'F' else 'back'}.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                            "--force-device-scale-factor=2", "--virtual-time-budget=5000", f"--screenshot={out}",
                            f"{html_path.as_uri()}#{key}{side}"], check=True, capture_output=True)
    return png_dir


def sheet(designs, png_dir, out_path, title):
    font = lambda s, wght=700: ImageFont.truetype(str(FONT), s) if not hasattr(ImageFont, "x") else None
    f_title, f_lbl = ImageFont.truetype(str(FONT), 46), ImageFont.truetype(str(FONT), 30)
    try:
        f_title.set_variation_by_name("Bold"); f_lbl.set_variation_by_name("SemiBold")
    except Exception:
        pass
    cw, ch, gap, pad = 760, 465, 40, 60
    rows_h = []
    for _, _, _, _, p in designs:
        rows_h.append(int(cw * 900 / 550) if p else ch)
    H = pad + 80 + sum(h + 70 + gap for h in rows_h) + pad
    W_ = pad * 2 + cw * 2 + gap
    img = Image.new("RGB", (W_, H), "#e6e8ec")
    dr = ImageDraw.Draw(img)
    dr.text((pad, pad), title, fill="#111", font=f_title)
    y = pad + 90
    for (key, name, _, _, p), h in zip(designs, rows_h):
        dr.text((pad, y), f"{key}  ·  {name}" + ("   (portrait card)" if p else ""), fill="#222", font=f_lbl)
        y += 52
        for i, side in enumerate(["front", "back"]):
            im = Image.open(png_dir / f"{key}-{side}.png").convert("RGB")
            tw = int(h * 550 / 900) if p else cw
            im = im.resize((tw, h), Image.LANCZOS)
            x = pad + i * (cw + gap)
            img.paste(Image.new("RGB", (tw + 6, h + 6), "#c3c7cd"), (x - 3 + 3, y - 3 + 3))
            img.paste(im, (x, y))
        y += h + gap + 18
    img.save(out_path, optimize=True)


def main_m3():
    """Render only M3 and its refined version, plus a before/after sheet."""
    designs = [x for x in monsoor() if x[0] == "M3"]
    L = {k: uri(MLOGO / f"Monsoor-{k}.svg") for k in ["Logo-White", "Icon-White"]}
    designs.append(m3_refined(L, qr("https://monsoormotors.com.au", N)))
    out_dir = OUT_M / "M3 Refined"
    out_dir.mkdir(parents=True, exist_ok=True)
    html = out_dir / "Monsoor-M3-Refined.html"
    html.write_text(page("Monsoor Motors · M3 refined", designs), encoding="utf-8")
    png_dir = render(html, designs, out_dir)
    sheet(designs, png_dir, out_dir / "M3-Before-After.png", "Monsoor Motors · M3 before (top) and refined (bottom)")
    print("M3 refined ->", out_dir)


def main_a9():
    """Render only A9 and its refined version, plus a before/after sheet."""
    designs = [x for x in aureus() if x[0] == "A9"]
    L = {k: uri(ALOGO / f"aureus-{k}.svg") for k in ["stacked-3d-chrome", "symbol-3d-navy"]}
    designs.append(a9_refined(L))
    out_dir = OUT_A / "A9 Refined"
    out_dir.mkdir(parents=True, exist_ok=True)
    html = out_dir / "Aureus-A9-Refined.html"
    html.write_text(page("Aureus Detailing · A9 refined", designs), encoding="utf-8")
    png_dir = render(html, designs, out_dir)
    sheet(designs, png_dir, out_dir / "A9-Before-After.png", "Aureus Detailing · A9 before (top) and refined (bottom)")
    print("A9 refined ->", out_dir)


def print_pdf(front, back, out_pdf, bleed_mm=3, title="Business card"):
    """Two-page print PDF: trim 90 x 55 mm + bleed each side. Card faces are built in
    900 x 550 design px (10 px = 1 mm) and scaled to real millimetres.
    Print preflight (same fixes as the v3 flyer): static Montserrat weights from Tools/fonts
    so fonts embed as real TrueType (not Type 3), page drawn 0.5 mm oversize so Chrome's
    rounding never makes it short, and TrimBox / BleedBox set for the printer."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    B = bleed_mm * 10
    W_, H_ = 900 + 2 * B + 5, 550 + 2 * B + 5          # +0.5 mm spare on right/bottom (outside BleedBox)
    fonts = "".join(
        f"@font-face{{font-family:MontserratPrint;font-weight:{w};src:url(data:font/ttf;base64,"
        f"{base64.b64encode((ROOT / 'Tools/fonts' / f'Montserrat-{w}.ttf').read_bytes()).decode()}) format('truetype')}}"
        for w in (500, 600, 700, 800, 900))
    pg = lambda inner: (f'<div class="sheet"><div class="card" style="left:{B}px;top:{B}px">{inner}</div></div>')
    css = fonts + BASE_CSS + (f"@page{{size:{W_/10}mm {H_/10}mm;margin:0}}"
                      "html,body{background:none;-webkit-print-color-adjust:exact;print-color-adjust:exact}"
                      f".sheet{{width:{W_}px;height:{H_}px;position:relative;overflow:hidden;zoom:{3.7795275591/10};break-after:page}}"
                      ".sheet .card{position:absolute;overflow:visible;font-family:MontserratPrint,sans-serif}")
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{out_pdf.stem}</title>'
            f'<style>{css}</style></head><body>{pg(front)}{pg(back)}</body></html>')
    src = out_pdf.with_suffix(".html")
    src.write_text(html, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=5000",
                    f"--print-to-pdf={out_pdf}", src.as_uri()], check=True, capture_output=True)
    mm = 72 / 25.4
    r = PdfReader(str(out_pdf)); w = PdfWriter(clone_from=r)
    for pg_ in w.pages:
        H = float(pg_.mediabox.height)
        trim = [bleed_mm * mm, H - bleed_mm * mm - 55 * mm, bleed_mm * mm + 90 * mm, H - bleed_mm * mm]
        assert float(pg_.mediabox.width) >= trim[2] + bleed_mm * mm - .01 and trim[1] >= bleed_mm * mm - .01
        pg_.trimbox = RectangleObject(trim)
        pg_.bleedbox = RectangleObject([trim[0] - bleed_mm * mm, trim[1] - bleed_mm * mm,
                                        trim[2] + bleed_mm * mm, trim[3] + bleed_mm * mm])
    w.add_metadata({"/Title": title, "/Author": "Monsoor Motors Pty Ltd"})
    w.write(str(out_pdf))
    return src


def main_a9_final():
    """Finalised A9 Aqua Band: print PDF with 3 mm bleed + trim-size proof PNGs."""
    L = {k: uri(ALOGO / f"aureus-{k}.svg") for k in ["stacked-3d-chrome", "symbol-3d-navy"]}
    out_dir = OUT_A.parent / "Business Card Final - A9 Aqua Band"
    out_dir.mkdir(parents=True, exist_ok=True)
    _, _, f, b, _ = a9_refined(L, B=30)
    print_pdf(f, b, out_dir / "Aureus-Business-Card-90x55-3mm-bleed.pdf", title="Aureus Detailing business card (print, 90 x 55 mm + 3 mm bleed)")
    proof = [("A9R", "Aqua Band · Final", *a9_refined(L)[2:])]
    html = out_dir / "Aureus-Business-Card-proof.html"
    html.write_text(page("Aureus Detailing · business card final proof", proof), encoding="utf-8")
    png_dir = render(html, proof, out_dir)
    for side in ("front", "back"):
        (png_dir / f"A9R-{side}.png").rename(out_dir / f"Aureus-Business-Card-{side}-proof.png")
    png_dir.rmdir()
    print("A9 final ->", out_dir)


def main_m3_final():
    """Finalised M3 Split Panel: print PDF with 3 mm bleed + trim-size proof PNGs."""
    L = {k: uri(MLOGO / f"Monsoor-{k}.svg") for k in ["Logo-White", "Icon-White"]}
    QRN = qr("https://monsoormotors.com.au", N)
    out_dir = OUT_M.parent / "Business Card Final - M3 Split Panel"
    out_dir.mkdir(parents=True, exist_ok=True)
    _, _, f, b, _ = m3_refined(L, QRN, B=30)
    print_pdf(f, b, out_dir / "Monsoor-Business-Card-90x55-3mm-bleed.pdf", title="Monsoor Motors business card (print, 90 x 55 mm + 3 mm bleed)")
    proof = [("M3R", "Split Panel · Final", *m3_refined(L, QRN)[2:])]
    html = out_dir / "Monsoor-Business-Card-proof.html"
    html.write_text(page("Monsoor Motors · business card final proof", proof), encoding="utf-8")
    png_dir = render(html, proof, out_dir)
    for side in ("front", "back"):
        (png_dir / f"M3R-{side}.png").rename(out_dir / f"Monsoor-Business-Card-{side}-proof.png")
    png_dir.rmdir()
    print("M3 final ->", out_dir)


def main():
    for brand, designs, out_dir, title in [("Monsoor", monsoor(), OUT_M, "Monsoor Motors · business card options (front | back)"),
                                           ("Aureus", aureus(), OUT_A, "Aureus Detailing · business card options (front | back)")]:
        out_dir.mkdir(parents=True, exist_ok=True)
        html = out_dir / f"{brand}-Business-Cards.html"
        html.write_text(page(title, designs), encoding="utf-8")
        png_dir = render(html, designs, out_dir)
        sheet(designs[:5], png_dir, out_dir / f"{brand}-Card-Options-1-5.png", title + "  1–5")
        sheet(designs[5:], png_dir, out_dir / f"{brand}-Card-Options-6-10.png", title + "  6–10")
        print(brand, "done ->", out_dir)


if __name__ == "__main__":
    main_m3() if "--m3" in sys.argv else main_a9() if "--a9" in sys.argv else main_a9_final() if "--a9-final" in sys.argv else main_m3_final() if "--m3-final" in sys.argv else main()
