"""Builds Sunburst-Bold.html: three bold takes on the sunburst display board (602 x 207 cm, 1 cm = 5 px).
Run: /opt/miniconda3/bin/python -I build_sunburst_bold.py   then screenshot with ?c=1..3"""
import re, pathlib
here = pathlib.Path(__file__).parent
icon = (here / "../Brand Kit/01 Logo/Monsoor-Icon-Navy.svg").read_text()
car = [m.group(1) for m in re.finditer(r'<path[^>]*?d="([^"]*)"', icon)][1]   # second path is the car
nums = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', car)]
xs, ys = nums[0::2], nums[1::2]
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
VB = f"{x0-1:.1f} {y0-1:.1f} {x1-x0+2:.1f} {y1-y0+2:.1f}"
AR = (y1 - y0 + 2) / (x1 - x0 + 2)
print("car bbox", x0, x1, y0, y1, "aspect", round(AR, 3))

def car_svg(x, w, base, fill, extra="", flip=False):
    h = w * AR
    y = base - h
    t = f' transform="translate(0 {2*base}) scale(1 -1)"' if flip else ""
    return (f'<g{t}><svg x="{x}" y="{y:.1f}" width="{w}" height="{h:.1f}" viewBox="{VB}" preserveAspectRatio="none">'
            f'<path d="{car}" fill-rule="evenodd" fill="{fill}" {extra}/></svg></g>')

# ---------- 1. Showroom dawn ----------
grid = ""
b1 = f'''
<div class="board" id="c1"><div class="abs rays1"></div>
<svg class="abs full" viewBox="0 0 3010 1035">
 <defs>
  <radialGradient id="bloom"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".45" stop-color="#FFE2B0" stop-opacity=".55"/><stop offset="1" stop-color="#FFB060" stop-opacity="0"/></radialGradient>
  <radialGradient id="disc" cx=".5" cy=".42"><stop offset="0" stop-color="#fff"/><stop offset=".7" stop-color="#FFF6E6"/><stop offset="1" stop-color="#FFE0AE"/></radialGradient>
  <linearGradient id="carg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3f70"/><stop offset=".45" stop-color="#0F2747"/><stop offset="1" stop-color="#06142a"/></linearGradient>
  <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a3c6a"/><stop offset=".25" stop-color="#0F2747"/><stop offset="1" stop-color="#061227"/></linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset=".8" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="refl"><rect x="0" y="800" width="3010" height="235" fill="url(#fade)"/></mask>
  <radialGradient id="glowf"><stop offset="0" stop-color="#FF8A3D" stop-opacity=".75"/><stop offset="1" stop-color="#FF5F15" stop-opacity="0"/></radialGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFB060" stop-opacity="0"/><stop offset=".47" stop-color="#fff"/><stop offset="1" stop-color="#FFB060" stop-opacity="0"/></linearGradient>
  <clipPath id="fl"><rect x="0" y="800" width="3010" height="235"/></clipPath>
 </defs>
 <circle cx="1420" cy="560" r="900" fill="url(#bloom)"/>
 <circle cx="1420" cy="560" r="384" fill="url(#disc)"/>
 <rect x="0" y="800" width="3010" height="235" fill="url(#floor)"/>
 <g clip-path="url(#fl)"><ellipse cx="1420" cy="800" rx="1250" ry="170" fill="url(#glowf)"/></g>
 <g mask="url(#refl)">{car_svg(120, 1780, 800, "#5E86C4", flip=True)}</g>
 {car_svg(120, 1780, 800, "url(#carg)", 'stroke="#FFD9A8" stroke-width=".55" stroke-opacity=".9"')}
 <rect x="0" y="798" width="3010" height="5" fill="url(#edge)"/>
 <text x="140" y="212" class="t9" font-size="88" fill="#0F2747">IMPORT. BUY. SELL.</text>
 <text x="2872" y="330" text-anchor="end" class="t7" font-size="164" fill="#F7F5F2">MONSOOR</text>
 <text x="2872" y="486" text-anchor="end" class="t7" font-size="164" fill="#F7F5F2">MOTORS</text>
 <text x="2868" y="566" text-anchor="end" class="t5" font-size="43" fill="#0F2747">Built on trust. Driven by community!</text>
 <text x="2872" y="930" text-anchor="end" class="t9" font-size="116" fill="#F7F5F2">0434 137 393</text>
 <text x="2870" y="990" text-anchor="end" class="t8" font-size="38" fill="#FFB48C">monsoormotors.com.au</text>
 <text x="140" y="912" class="t7" font-size="40" fill="#F7F5F2">530 Albany Hwy, Victoria Park</text>
 <text x="140" y="966" class="t5" font-size="28" fill="#9FB0C6">Licensed motor vehicle dealer MD32748</text>
</svg></div>'''

# ---------- 2. Poster burst ----------
shadow = ",".join(f"{i}px {i}px 0 #0F2747" for i in range(1, 31))
b2 = f'''
<div class="board" id="c2"><div class="abs rays2"></div><div class="abs dots"></div>
 <div class="abs sunsh"></div><div class="abs sun2"></div>
 <img class="abs logo2" src="../Brand Kit/01 Logo/Monsoor-Logo-Navy.svg" alt="Monsoor Motors">
 <div class="abs stack" style="--sh:{shadow}">
  <b>IMPORT.</b><b>BUY.</b><b>SELL.</b>
  <div class="ribbon"><div class="in"><span class="n">0434 137 393</span><span class="w">monsoormotors.com.au<br><i>530 Albany Hwy, Victoria Park</i></span></div></div>
 </div>
 <div class="abs lic2">Licensed motor vehicle dealer MD32748</div>
</div>'''

# ---------- 3. Dusk drive ----------
VPX, HY = 1505, 760
for i in range(-14, 15):
    grid += f'<line x1="{VPX}" y1="{HY}" x2="{VPX + i*420}" y2="1035"/>'
for i in range(1, 8):
    y = HY + 275 * (i / 7) ** 2.1
    grid += f'<line x1="0" y1="{y:.1f}" x2="3010" y2="{y:.1f}"/>'
slices = "".join(f'<rect x="1000" y="{y}" width="1010" height="{h}"/>' for y, h in [(330, 268), (610, 30), (654, 26), (696, 22), (734, 18)])
b3 = f'''
<div class="board" id="c3">
<svg class="abs full" viewBox="0 0 3010 1035">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#081830"/><stop offset=".3" stop-color="#0F2747"/><stop offset=".56" stop-color="#8A3317"/><stop offset=".76" stop-color="#F0530C"/><stop offset=".92" stop-color="#FF8A3D"/><stop offset="1" stop-color="#FFC27A"/></linearGradient>
  <linearGradient id="sun3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8EA"/><stop offset=".5" stop-color="#FFD08A"/><stop offset="1" stop-color="#FF7A2B"/></linearGradient>
  <radialGradient id="halo"><stop offset="0" stop-color="#FFC27A" stop-opacity=".8"/><stop offset="1" stop-color="#FF5F15" stop-opacity="0"/></radialGradient>
  <linearGradient id="gnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c2140"/><stop offset="1" stop-color="#040c1c"/></linearGradient>
  <clipPath id="sl">{slices}</clipPath>
  <linearGradient id="gfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#fff" stop-opacity=".16"/></linearGradient>
  <mask id="gm"><rect x="0" y="{HY}" width="3010" height="275" fill="url(#gfade)"/></mask>
 </defs>
 <rect width="3010" height="{HY}" fill="url(#sky)"/>
 <circle cx="1505" cy="{HY}" r="900" fill="url(#halo)"/>
 <g clip-path="url(#sl)"><circle cx="1505" cy="{HY}" r="430" fill="url(#sun3)"/></g>
 <rect x="0" y="{HY}" width="3010" height="275" fill="url(#gnd)"/>
 <g stroke="#FF6A1F" stroke-width="2.5" stroke-opacity=".7" mask="url(#gm)">{grid}</g>
 <rect x="0" y="{HY-3}" width="3010" height="6" fill="#FFB060"/>
 {car_svg(1115, 780, HY + 5, "#071529", 'stroke="#FFB060" stroke-width=".7"')}
 <text x="2872" y="232" text-anchor="end" class="t9" font-size="132" fill="#F7F5F2">0434 137 393</text>
 <text x="2870" y="304" text-anchor="end" class="t8" font-size="46" fill="#FF8A3D">monsoormotors.com.au</text>
 <text x="2870" y="360" text-anchor="end" class="t5" font-size="32" fill="#C9D1DC">530 Albany Hwy, Victoria Park</text>
 <text x="520" y="960" text-anchor="middle" class="t9" font-size="128" fill="#F7F5F2">IMPORT.</text>
 <text x="1505" y="960" text-anchor="middle" class="t9" font-size="128" fill="#F7F5F2">BUY.</text>
 <text x="2490" y="960" text-anchor="middle" class="t9" font-size="128" fill="#F7F5F2">SELL.</text>
 <text x="1505" y="1014" text-anchor="middle" class="t5" font-size="24" fill="#9FB0C6">Licensed motor vehicle dealer MD32748</text>
</svg>
<img class="abs logo3" src="../Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.svg" alt="Monsoor Motors">
</div>'''

css = '''
@font-face{font-family:"Montserrat";src:url("../Brand Kit/00 Fonts/Montserrat-Variable.ttf");font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#888;font-family:"Montserrat",sans-serif}
.board{position:relative;width:3010px;height:1035px;overflow:hidden;margin:0 0 40px}
.abs{position:absolute}.full{inset:0;width:3010px;height:1035px}
text{font-family:"Montserrat",sans-serif}
.t9{font-weight:900;letter-spacing:-.015em}.t8{font-weight:800}.t7{font-weight:700}.t5{font-weight:500}
#c1{background:radial-gradient(circle at 1420px 560px,#FFB060 0,#FF7F2E 420px,#FF5F15 1000px,#E24A08 1700px,#C93D04 2300px)}
.rays1{inset:0;background:repeating-conic-gradient(from 2deg at 1420px 560px,rgba(255,240,215,.26) 0 2.4deg,transparent 2.4deg 8deg,rgba(255,240,215,.14) 8deg 9deg,transparent 9deg 15deg);filter:blur(5px);
 -webkit-mask:radial-gradient(circle at 1420px 560px,#000 380px,rgba(0,0,0,.5) 1000px,transparent 1750px);mask:radial-gradient(circle at 1420px 560px,#000 380px,rgba(0,0,0,.5) 1000px,transparent 1750px)}
#c2{background:#FF5F15}
.rays2{inset:0;background:repeating-conic-gradient(from 3deg at 720px 517px,#FF6A1F 0 7.5deg,#EC4D08 7.5deg 15deg)}
.dots{inset:0;background:radial-gradient(circle,#0F2747 0 5px,transparent 6px) 0 0/26px 26px;opacity:.22;-webkit-mask:linear-gradient(115deg,transparent 55%,#000 100%);mask:linear-gradient(115deg,transparent 55%,#000 100%)}
.sunsh{left:278px;top:75px;width:940px;height:940px;border-radius:50%;background:#0F2747}
.sun2{left:250px;top:47px;width:940px;height:940px;border-radius:50%;background:#F7F5F2;box-shadow:inset 0 0 0 14px #F7F5F2,inset 0 0 0 20px #0F2747}
.logo2{left:405px;top:268px;width:630px}
.stack{left:1420px;top:118px;transform:rotate(-4deg);transform-origin:0 50%}
.stack b{display:block;font-size:206px;font-weight:900;line-height:.93;letter-spacing:-.02em;color:#F7F5F2;text-shadow:var(--sh)}
.ribbon{margin-top:58px;width:1440px;height:156px;background:#0F2747;transform:skewX(-14deg);box-shadow:16px 16px 0 #F7F5F2}
.ribbon .in{transform:skewX(14deg);height:100%;display:flex;align-items:center;justify-content:center;gap:46px;color:#F7F5F2}
.ribbon .n{font-size:104px;font-weight:900;letter-spacing:-.015em;white-space:nowrap}
.ribbon .w{font-size:36px;font-weight:800;line-height:1.3;white-space:nowrap}
.ribbon .w i{font-style:normal;font-weight:600;font-size:28px;color:#FFB48C}
.lic2{right:120px;top:968px;font-size:26px;font-weight:700;color:#0F2747}
.logo3{left:120px;top:84px;width:930px}
'''
html = f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><title>Monsoor Motors display board, sunburst bold set</title><style>{css}</style></head><body>
{b1}{b2}{b3}
<script>const c=new URLSearchParams(location.search).get('c');if(c){{document.body.style.background='none';document.querySelectorAll('.board').forEach(b=>{{if(b.id!=='c'+c)b.remove();else b.style.margin='0'}})}}</script>
</body></html>'''
(here / "Sunburst-Bold.html").write_text(html)
