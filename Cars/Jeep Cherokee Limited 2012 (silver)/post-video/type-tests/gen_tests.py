#!/opt/miniconda3/bin/python -I
"""Type-motion tests for the Jeep 4:5 post video: three treatments of the same LIMITED slide, back to back.
A  Mould > pour > punch : a pale imprint of the word, navy pours up into it, then it punches out on the beat.
B  Crack open           : a jagged crack splits across the word and opens, the word pushes forward.
C  Thrown               : letters fly in on the paint's throw line, skewed by speed, and settle.
Shared new grammar on the supporting type: mask-rise reveals, tabular figures on the counter, one contact shadow.
Only transform, opacity and clip-path animate; no blur."""
import importlib.util, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("gen_post", HERE.parent / "gen_post.py")
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

W, H, SEG = 1080, 1350, 3.2
CSS = G.CSS + """
.hero{font-weight:900;letter-spacing:-.045em;line-height:.84;white-space:nowrap;padding:0 .14em 0 .07em;margin-right:-.14em}
.cs{filter:drop-shadow(0 12px 22px rgba(8,21,40,.30))}
.mask{display:inline-block;overflow:hidden;padding:.08em .22em .14em .04em;margin:-.08em -.22em -.14em -.04em;vertical-align:top}
.mask>*{display:inline-block}
.tn{font-variant-numeric:tabular-nums}
.lab{font-size:22px;font-weight:800;letter-spacing:.18em;color:#0F2747}
"""


def poly(points):
    return "polygon(" + ",".join(f"{x:.1f}% {y:.1f}%" for x, y in points) + ")"


def pour(level, amp, phase):
    """liquid top edge at `level`% with a wave, then the bottom corners"""
    top = [(x, level + amp * math.sin(x / 100 * 2 * math.pi * 1.5 + phase)) for x in range(0, 101, 10)]
    return poly(top + [(100, 112), (0, 112)])


JIT = [0, 2.5, -1.5, 3, -2, 1, -3, 2, -1, 2.5, -2, 1.5, 0]   # fixed jitter: a broken edge, same every render


def crack(top, bot, k=1.0):
    xs = [i * 100 / 12 for i in range(13)]
    t = [(x, top + k * JIT[i]) for i, x in enumerate(xs)]
    b = [(x, bot + k * JIT[(i + 5) % 13]) for i, x in reversed(list(enumerate(xs)))]
    return poly(t + b)


SUPPORT = f"""
{G.sp('sp', 2, 250, 1052, 900, 260, 3)}
<div class="a cs" style="right:60px;top:1078px;text-align:right"><span class="mask"><span id="km" class="hero gn tn" style="font-size:112px">141,900<span style="font-size:.5em;letter-spacing:-.02em"> KM</span></span></span></div>
<div class="a" style="right:64px;top:1198px;text-align:right"><span class="mask"><span id="ln" class="line gn nd">AUTOMATIC<i>·</i>PETROL<i>·</i>4X4</span></span></div>
<div class="a fine gn" style="left:64px;top:1288px">Concept image of the actual car</div>
"""
SUPPORT_JS = """
tl.fromTo("#sp",{opacity:0,scale:0.25,rotation:-10},{opacity:1,scale:1,rotation:3,duration:0.22,ease:"back.out(2.2)"},T1);
tl.fromTo("#km",{yPercent:108},{yPercent:0,duration:0.5,ease:"expo.out"},T1+0.04);
(function(){const o={v:0};const el=document.querySelector("#km").firstChild;
 tl.fromTo(o,{v:0},{v:141900,duration:0.7,ease:"expo.out",onUpdate:()=>{const n=Math.round(o.v/100)*100;el.textContent=(n>=141900?141900:n).toLocaleString("en-AU");}},T1+0.04);})();
tl.fromTo("#ln",{yPercent:115},{yPercent:0,duration:0.45,ease:"expo.out"},T1+0.26);
"""

V = {}
V["A"] = dict(label="A · MOULD, POUR, PUNCH", hero="""
<div class="a" style="left:20px;right:20px;top:44px;text-align:center"><div id="h" class="cs" style="position:relative;display:inline-block;font-size:228px">
<span class="hero" id="im" aria-hidden="true" data-layout-allow-occlusion data-layout-decorative style="display:block;color:rgba(15,39,71,.18)">LIMITED</span>
<span class="hero gn" id="fl" style="position:absolute;left:0;top:0;display:block;clip-path:polygon(0% 120%,100% 120%,100% 121%,0% 121%)">LIMITED</span></div></div>""",
js="""
tl.fromTo("#im",{opacity:0,scale:1.05},{opacity:1,scale:1,duration:0.22,ease:"power2.out"},0.22);
// navy pours up into the imprint with a liquid edge (a seek-safe proxy writes the clip each frame)
(function(){const el=document.querySelector("#fl");const o={p:0};
 const f=p=>{const l=114-130*p,a=6*(1-p*p),ph=2.6*p;const s=[];for(let x=0;x<=100;x+=5){s.push(x+"% "+(l+a*Math.sin(x/100*Math.PI*3+ph)).toFixed(2)+"%");}
  s.push("100% 120%","0% 120%");el.style.clipPath="polygon("+s.join(",")+")";};
 tl.fromTo(o,{p:0},{p:1,duration:0.44,ease:"power2.inOut",onUpdate:()=>f(o.p)},0.34);})();
tl.fromTo("#h",{scale:1},{scale:1.045,duration:0.07,ease:"power2.out"},0.8);
tl.to("#h",{scale:1,duration:0.42,ease:"expo.out"},0.87);
""")
XS = [-5 + i * 110 / 12 for i in range(13)]
CR = [(x, 54 + 1.8 * JIT[i]) for i, x in enumerate(XS)]
TOP = poly([(-5, -30), (105, -30)] + list(reversed(CR)))
BOT = poly(CR + [(105, 130), (-5, 130)])
V["B"] = dict(label="B · CRACK AND SNAP", hero=f"""
<div class="a" style="left:20px;right:20px;top:44px;text-align:center"><div id="h" class="cs" style="position:relative;display:inline-block;font-size:228px">
<span class="hero gn" id="ht" style="display:block;clip-path:{TOP}">LIMITED</span>
<span class="hero gn" id="hb" style="position:absolute;left:0;top:0;display:block;clip-path:{BOT}">LIMITED</span></div></div>""",
js="""
// the word arrives broken along a crack, the halves slam together on the beat and keep a hairline offset
tl.fromTo("#ht",{x:-320},{x:-4,duration:0.3,ease:"expo.in"},0.34);
tl.fromTo("#hb",{x:320},{x:4,duration:0.3,ease:"expo.in"},0.34);
tl.fromTo(["#ht","#hb"],{opacity:0},{opacity:1,duration:0.12,ease:"power1.out"},0.34);
tl.fromTo("#h",{scale:1.05},{scale:1,duration:0.45,ease:"expo.out"},0.64);
[[0.64,-8,4],[0.68,7,-4],[0.72,-4,2],[0.77,2,-1],[0.83,0,0]].forEach(([t,x,y],i,a)=>tl.to("#w",{x:x,y:y,duration:(i? t-a[i-1][0]:0.03),ease:"none"},i? a[i-1][0]:0.61));
""")
V["C"] = dict(label="C · THROWN", hero="""
<div class="a" style="left:20px;right:20px;top:44px;text-align:center"><div id="h" class="cs" style="display:inline-block;font-size:228px">""" +
"".join(f'<span class="hero gn ch" style="display:inline-block">{c}</span>' for c in "LIMITED") + "</div></div>",
js="""
tl.fromTo("#h .ch",{opacity:0,x:-190,skewX:-22,scaleX:1.28},{opacity:1,x:0,skewX:0,scaleX:1,duration:0.55,ease:"expo.out",stagger:0.032,transformOrigin:"0% 100%"},0.3);
""")


def scene(k, idx):
    v = V[k]
    return f"""<template>
<style>{CSS}</style>
<div id="root" data-composition-id="t{k}" data-width="{W}" data-height="{H}">
  <div class="wrap" id="w" data-layout-allow-overflow data-layout-allow-overlap>
    <div class="plate" id="pl" style="background-image:url(assets/img/plate-b.jpg)"></div>
{v['hero']}
{SUPPORT}
    <div class="a lab" style="left:64px;top:1238px">{v['label']}</div>
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      const T1 = 1.02;
      tl.fromTo("#pl",{{scale:1.0}},{{scale:1.035,duration:{SEG},ease:"power1.inOut"}},0);
{v['js']}
{SUPPORT_JS}
      window.__timelines["t{k}"] = tl;
    }})();
  </script>
</div>
</template>
"""


def index():
    hosts = "\n".join(
        f'      <div id="t{k}" data-composition-id="t{k}" data-composition-src="compositions/t{k}.html" data-start="{i*SEG}" '
        f'data-duration="{SEG}" data-track-index="{1 + i % 2}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{10+i}"></div>'
        for i, k in enumerate("ABC"))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #F7F5F2; }} #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}</style>
</head><body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{3*SEG}" data-width="{W}" data-height="{H}">
{hosts}
    </div>
    <script>const tl = gsap.timeline({{ paused: true }}); window.__timelines["main"] = tl;</script>
</body></html>
"""


def scoped(k, html):
    """ids are unique across compositions: prefix every one with the variant letter"""
    for n in ("h", "ht", "hb", "im", "fl", "w", "pl", "sp", "km", "ln"):
        html = html.replace(f'id="{n}"', f'id="{k}{n}"').replace(f'"#{n}', f'"#{k}{n}')
    return html


if __name__ == "__main__":
    for i, k in enumerate("ABC"):
        (HERE / "compositions" / f"t{k}.html").write_text(scoped(k, scene(k, i)))
    (HERE / "index.html").write_text(index())
    print("ok")
