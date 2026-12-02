"""Builds Dusk-Drive-Bright.html: bright dusk-drive display board (602 x 207 cm, 1 cm = 5 px) drawn fully in vector.
Run: /opt/miniconda3/bin/python -I build_dusk_bright.py"""
import re, random, pathlib
here = pathlib.Path(__file__).parent
icon = (here / "../Brand Kit/01 Logo/Monsoor-Icon-Navy.svg").read_text()
car = [m.group(1) for m in re.finditer(r'<path[^>]*?d="([^"]*)"', icon)][1]
nums = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', car)]
x0, x1, y0, y1 = min(nums[0::2]), max(nums[0::2]), min(nums[1::2]), max(nums[1::2])
VB = f"{x0-1:.1f} {y0-1:.1f} {x1-x0+2:.1f} {y1-y0+2:.1f}"; AR = (y1-y0+2)/(x1-x0+2)

def car_svg(x, w, base, fill, extra="", flip=False):
    h = w*AR; t = f' transform="translate(0 {2*base}) scale(1 -1)"' if flip else ""
    return (f'<g{t}><svg x="{x}" y="{base-h:.1f}" width="{w}" height="{h:.1f}" viewBox="{VB}" preserveAspectRatio="none">'
            f'<path d="{car}" fill-rule="evenodd" fill="{fill}" {extra}/></svg></g>')

random.seed(7)
W, HY = 3010, 700
GREENS = ["#1F6B2A", "#2E7D32", "#388E3C", "#43A047", "#558B2F", "#689F38", "#7CB342"]
LIGHT = ["#AED581", "#C5E1A5", "#DCE775", "#FFD27A"]
def grass(y_lo, y_hi, h_lo, h_hi, n, dark=0.0):
    blades = []
    for _ in range(n):
        x = random.uniform(-40, W+40); y = random.uniform(y_lo, y_hi)
        h = random.uniform(h_lo, h_hi) * (0.75 + 0.5*(y-y_lo)/max(1, y_hi-y_lo))
        w = h*random.uniform(0.07, 0.12); lean = random.uniform(-0.45, 0.45)*h
        near = max(0, 1-abs(x-1505)/1300)                      # closer to the sun = more backlit
        col = random.choice(LIGHT) if random.random() < 0.10+0.22*near else random.choice(GREENS)
        blades.append((y, f'<path d="M{x-w/2:.1f} {y:.1f}Q{x-w/2+lean*.3:.1f} {y-h*.6:.1f} {x+lean:.1f} {y-h:.1f}Q{x+w/2+lean*.35:.1f} {y-h*.55:.1f} {x+w/2:.1f} {y:.1f}Z" fill="{col}"/>'))
    blades.sort(key=lambda b: b[0])
    return "".join(b[1] for b in blades)
back  = grass(752, 860, 26, 60, 2600)
mid   = grass(860, 985, 48, 100, 1700)
front = grass(1000, 1075, 70, 135, 1100)

dashes = "".join(f'<rect x="{x}" y="721" width="70" height="5" rx="2" fill="#F7F5F2" opacity=".85"/>' for x in range(20, W, 170))
def plaque(cx, word):
    w, h, y = 640, 164, 768
    x = cx - w/2
    return (f'<rect x="{x+6}" y="{y+18}" width="{w}" height="{h}" rx="30" fill="#030b18" opacity=".55" filter="url(#soft)"/>'
            f'<rect x="{x}" y="{y+12}" width="{w}" height="{h}" rx="30" fill="#050f20"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="url(#plq)"/>'
            f'<rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="26" fill="none" stroke="url(#plqs)" stroke-width="4"/>'
            f'<text x="{cx}" y="{y+118}" text-anchor="middle" class="t9" font-size="112" fill="#F7F5F2">{word}</text>')

svg = f'''<svg class="abs full" viewBox="0 0 {W} 1035">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF5F15"/><stop offset=".4" stop-color="#FF8526"/><stop offset=".75" stop-color="#FFB952"/><stop offset="1" stop-color="#FFE7B0"/></linearGradient>
 <radialGradient id="bloom"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".4" stop-color="#FFF0C8" stop-opacity=".6"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient>
 <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#FFF4D6"/><stop offset="1" stop-color="#FFD98C"/></linearGradient>
 <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4a66"/><stop offset=".35" stop-color="#16263f"/><stop offset="1" stop-color="#0a1526"/></linearGradient>
 <linearGradient id="gloss" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFD98C" stop-opacity="0"/><stop offset=".5" stop-color="#FFF4D6" stop-opacity=".85"/><stop offset="1" stop-color="#FFD98C" stop-opacity="0"/></linearGradient>
 <linearGradient id="carg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b5596"/><stop offset=".3" stop-color="#143362"/><stop offset=".62" stop-color="#0F2747"/><stop offset="1" stop-color="#040e20"/></linearGradient>
 <linearGradient id="carhi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4D6"/><stop offset=".25" stop-color="#FFB952" stop-opacity=".6"/><stop offset=".6" stop-color="#FFB952" stop-opacity="0"/></linearGradient>
 <linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7d32"/><stop offset=".4" stop-color="#1c5a22"/><stop offset="1" stop-color="#0b2e10"/></linearGradient>
 <radialGradient id="warm"><stop offset="0" stop-color="#FFE08A" stop-opacity=".55"/><stop offset="1" stop-color="#FFB952" stop-opacity="0"/></radialGradient>
 <linearGradient id="plq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27508f"/><stop offset=".2" stop-color="#143362"/><stop offset="1" stop-color="#0a1c35"/></linearGradient>
 <linearGradient id="plqs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD98C"/><stop offset=".5" stop-color="#FF8526" stop-opacity=".5"/><stop offset="1" stop-color="#FF5F15" stop-opacity=".15"/></linearGradient>
 <filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
 <filter id="cloud" x="-20%" y="-80%" width="140%" height="260%"><feGaussianBlur stdDeviation="22"/></filter>
 <filter id="pshadow" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#7a2c00" flood-opacity=".35"/></filter>
 <clipPath id="sky-clip"><rect width="{W}" height="{HY}"/></clipPath>
 <linearGradient id="rf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <mask id="rm"><rect x="0" y="{HY}" width="{W}" height="52" fill="url(#rf)"/></mask>
</defs>
<rect width="{W}" height="{HY}" fill="url(#sky)"/>
<g filter="url(#cloud)" fill="#FFF4D6" opacity=".55" clip-path="url(#sky-clip)">
 <ellipse cx="520" cy="520" rx="520" ry="26"/><ellipse cx="860" cy="585" rx="380" ry="18"/><ellipse cx="2420" cy="540" rx="560" ry="24"/><ellipse cx="2150" cy="610" rx="330" ry="16"/><ellipse cx="1505" cy="655" rx="900" ry="20"/>
</g>
<g clip-path="url(#sky-clip)"><circle cx="1505" cy="{HY}" r="1000" fill="url(#bloom)"/><circle cx="1505" cy="{HY}" r="400" fill="url(#sun)"/></g>
<rect x="0" y="{HY+50}" width="{W}" height="{1035-HY-50}" fill="url(#soil)"/>
{back}
<ellipse cx="1505" cy="790" rx="1300" ry="150" fill="url(#warm)"/>
{mid}
<rect x="0" y="{HY}" width="{W}" height="54" fill="url(#road)"/>
<rect x="0" y="{HY}" width="{W}" height="4" fill="url(#gloss)"/>
<rect x="705" y="{HY+2}" width="1600" height="50" fill="url(#gloss)" opacity=".35"/>
{dashes}
<g mask="url(#rm)">{car_svg(1035, 940, HY+12, "#6f8fc7", flip=True)}</g>
<ellipse cx="1505" cy="{HY+14}" rx="470" ry="9" fill="#030b18" opacity=".7"/>
{car_svg(1035, 940, HY+12, "url(#carg)")}
{car_svg(1035, 940, HY+12, "none", 'stroke="url(#carhi)" stroke-width="1.1"')}
{plaque(520, "IMPORT")}{plaque(1505, "BUY")}{plaque(2490, "SELL")}
{front}
<rect x="110" y="64" width="1090" height="318" rx="44" fill="#F7F5F2" filter="url(#pshadow)"/>
<text x="2890" y="262" text-anchor="end" class="t9" font-size="172" fill="#0F2747">0434 137 393</text>
<text x="2886" y="346" text-anchor="end" class="t8" font-size="60" fill="#0F2747">monsoormotors.com.au</text>
<text x="2886" y="412" text-anchor="end" class="t7" font-size="40" fill="#0F2747">530 Albany Hwy, Victoria Park</text>
<text x="2886" y="462" text-anchor="end" class="t6" font-size="28" fill="#0F2747">Licensed motor vehicle dealer MD32748</text>
</svg>
<img class="abs logo" src="../Brand Kit/01 Logo/Monsoor-Logo-Horizontal-Navy.svg" alt="Monsoor Motors">'''

css = '''@font-face{font-family:"Montserrat";src:url("../Brand Kit/00 Fonts/Montserrat-Variable.ttf");font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:"Montserrat",sans-serif;background:#000}
.board{position:relative;width:3010px;height:1035px;overflow:hidden}.abs{position:absolute}.full{inset:0;width:3010px;height:1035px}
text{font-family:"Montserrat",sans-serif}.t9{font-weight:900;letter-spacing:-.015em}.t8{font-weight:800}.t7{font-weight:700}.t6{font-weight:600}
.logo{left:150px;top:100px;width:1010px}'''
(here/"Dusk-Drive-Bright.html").write_text(f'<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><title>Monsoor Motors display board, dusk drive bright</title><style>{css}</style></head><body><div class="board">{svg}</div></body></html>')
print("ok")
