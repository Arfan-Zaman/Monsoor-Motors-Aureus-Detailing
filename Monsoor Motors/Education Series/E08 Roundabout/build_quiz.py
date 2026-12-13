"""Fills quiz.tpl.html with the simulated paths from track.json -> video/compositions/quiz.html"""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(H, "track.json")))
def clip(pts, stop):
    out = []
    for p in pts:
        out.append(p)
        if stop(p): break
    return out
B = clip(d["paths"]["B"], lambda p: p[0] > 1010)                    # to the east exit
AX = clip(d["paths"]["AX"], lambda p: p[0] > 1010)
ds = lambda P: "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in P)
ln = lambda P: sum(math.dist(P[i - 1], P[i]) for i in range(1, len(P)))
s = open(os.path.join(H, "quiz.tpl.html")).read()
for k, v in {"__AX__": ds(AX), "__B__": ds(B), "__LA__": f"{ln(AX):.0f}", "__LB__": f"{ln(B):.0f}",
             "__CX__": f"{d['cross'][0]:.0f}", "__CY__": f"{d['cross'][1]:.0f}"}.items():
    s = s.replace(k, v)
assert "__" not in s.replace("__timelines", "")
open(os.path.join(H, "video", "compositions", "quiz.html"), "w").write(s)
print("quiz.html written", len(B), len(AX), round(ln(B)), round(ln(AX)))
