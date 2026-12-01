"""E01 v3 cover (thumbnail): builds E01-v3-Cover.html from the sheet in E01-v3.html.

Run:  /opt/miniconda3/bin/python -I "Education Series/E01 Auction Sheet/build_e01_cover.py"
Then: STILLS=0 NODE_PATH=<puppeteer>/node_modules node Tools/render_html_reel.js E01-v3-Cover.html <out>.mp4
      (writes <out>_0.png at 1080x1920)
Key content sits inside the centre area (y 130-520 of 640); logo on top (brand first) so the profile-grid crop keeps it.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "E01-v3.html").read_text(encoding="utf-8")
css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
sheet = re.search(r'(<div id="sheet">.*?)\s*<div id="spot">', src, re.S).group(1)

page = f"""<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><title>E01 v3 cover</title>
<style>{css}
#stage {{ background: radial-gradient(120% 70% at 50% 30%, #1d4275 0%, #0A1B33 72%); }}
#world {{ left: 12px; top: 338px; transform: rotate(-4deg) scale(0.92); transform-origin: 50% 0; }}
#logo {{ position: absolute; left: 0; right: 0; top: 62px; text-align: center; }}
#logo img {{ height: 58px; }}
#kick {{ position: absolute; left: 0; right: 0; top: 136px; text-align: center; font-weight: 700; font-size: 11px; letter-spacing: .22em; text-transform: uppercase; color: #FFB48E; }}
#hl {{ position: absolute; left: 0; right: 0; top: 152px; text-align: center; white-space: nowrap; }}
#hl .n {{ font-weight: 900; font-size: 60px; line-height: 1.05; letter-spacing: -.02em; }}
#hl .n em {{ font-style: normal; color: var(--orange); font-size: 74px; vertical-align: -4px; }}
#hl .s {{ margin-top: 0; font-weight: 800; font-size: 23px; line-height: 1.12; }}
#chips {{ position: absolute; left: 0; right: 0; top: 294px; display: flex; justify-content: center; gap: 7px; }}
#chips span {{ font-weight: 700; font-size: 11.5px; padding: 5px 10px; border-radius: 99px; background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.28); }}
#chips b {{ color: var(--orange); font-weight: 900; margin-right: 4px; }}
#warn {{ position: absolute; left: 136px; top: 478px; transform: rotate(-4deg); background: var(--orange); color: #fff; font-weight: 800; font-size: 17px; line-height: 1.12; padding: 9px 13px; border-radius: 11px; box-shadow: 0 10px 26px rgba(0,0,0,.45); }}
#fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 120px; background: linear-gradient(180deg, rgba(10,27,51,0) 0%, #0A1B33 85%); }}
</style></head><body>
<div id="stage">
  <div id="world">{sheet}
    <svg id="ink" viewBox="0 0 340 470"></svg>
  </div>
  <div id="fade"></div>
  <div id="kick">Japanese auction sheet</div>
  <div id="hl"><div class="n"><em>3</em> CHECKS</div><div class="s">before you buy<br>a Japanese import</div></div>
  <div id="chips"><span><b>1</b>Chassis no.</span><span><b>2</b>Grade + map</span><span><b>3</b>Kilometres</span></div>
  <div id="warn">Don't trust<br>the grade alone</div>
  <div id="logo"><img src="monsoor-logo-white.png" alt="Monsoor Motors"></div>
</div>
<script src="vendor/rough.js"></script>
<script>
(function () {{
  var gen = rough.generator(), ink = document.getElementById("ink"), NS = "http://www.w3.org/2000/svg";
  gen.toPaths(gen.ellipse(58, 169, 74, 76, {{ roughness: 1.3, seed: 12, curveFitting: 0.97 }})).forEach(function (p) {{
    var el = document.createElementNS(NS, "path"); el.setAttribute("d", p.d); el.setAttribute("stroke", "#FF5F15"); el.setAttribute("stroke-width", 3.2); ink.appendChild(el);
  }});
  window.reelDuration = 1; window.renderAt = function () {{}};
}})();
</script></body></html>
"""
(HERE / "E01-v3-Cover.html").write_text(page, encoding="utf-8")
print("wrote E01-v3-Cover.html")
