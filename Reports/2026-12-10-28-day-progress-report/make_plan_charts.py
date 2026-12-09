"""Charts for the work overview and lead plan. Run from repo root with /opt/miniconda3/bin/python -I."""
import os, tempfile
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts"); os.makedirs(OUT, exist_ok=True)
NAVY, ORANGE, GREY, MID, LIGHT = "#0F2747", "#FF5F15", "#C5CBD3", "#5E7391", "#F2F4F7"
tmp = tempfile.mkdtemp(); F = {}
for name, w in (("r", 400), ("s", 600), ("b", 700)):
    inst = instancer.instantiateVariableFont(TTFont("Brand Kit/00 Fonts/Montserrat-Variable.ttf"), {"wght": w})
    p = os.path.join(tmp, f"M{w}.ttf"); inst.save(p); F[name] = fm.FontProperties(fname=p)
def fp(k, size):
    q = F[k].copy(); q.set_size(size); return q

# 1. content by type and brand
cats = ["Sale post sets\nand social posts", "Reels and\nvideos", "Print and\nsignage", "Page and\nbrand assets", "Written: SEO,\nads, plans", "Documents\nand reports"]
mon = [22, 12, 3, 2, 10, 4]
aur = [10, 10, 3, 8, 2, 2]
fig, ax = plt.subplots(figsize=(10, 3.0), dpi=220)
x = range(len(cats)); w = 0.38
ax.bar([i - w / 2 for i in x], mon, w, color=NAVY, label="Monsoor Motors")
ax.bar([i + w / 2 for i in x], aur, w, color=MID, label="Aureus Detailing")
for i, (a, b) in enumerate(zip(mon, aur)):
    ax.text(i - w / 2, a + 0.4, str(a), ha="center", fontproperties=fp("b", 10), color=NAVY)
    ax.text(i + w / 2, b + 0.4, str(b), ha="center", fontproperties=fp("b", 10), color=NAVY)
ax.set_xticks(list(x)); ax.set_xticklabels(cats, fontproperties=fp("r", 9)); ax.set_yticks([])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GREY); ax.tick_params(length=0, colors=NAVY); ax.set_ylim(0, 26)
ax.legend(prop=fp("s", 9.5), frameon=False, loc="upper right", labelcolor=NAVY)
ax.set_title("Content projects made, 11 November to 10 December", loc="left", fontproperties=fp("b", 11.5), color=NAVY, pad=8)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "content_count.png")); plt.close(fig)

# 2. roadmap
phases = [("1. Foundation", "11 Nov – 10 Dec", "Done", 0, 30, GREY, NAVY),
          ("2. Launch: ads and website", "11 Dec – 4 Jan", "Ads on 15 Dec, website, tracking, CRM", 30, 25, MID, "white"),
          ("3. Build lead flow", "5 Jan – 1 Feb", "Improve ads, follow up every lead", 55, 28, NAVY, "white"),
          ("4. Grow", "2 Feb – 30 Apr", "SEO leads build, scale what works", 83, 88, NAVY, "white")]
fig, ax = plt.subplots(figsize=(10, 2.7), dpi=220); ax.set_xlim(-1, 172); ax.set_ylim(0, 4.3); ax.axis("off")
for i, (name, dates, note, x0, wd, col, tc) in enumerate(phases):
    y = 3.2 - i * 0.78
    ax.add_patch(FancyBboxPatch((x0, y), wd - 0.8, 0.62, boxstyle="round,pad=0,rounding_size=0.12", fc=col, ec="none"))
    inside = wd > 40
    tx = x0 + 1.5 if inside else x0 + wd + 1
    c = tc if inside else NAVY
    bb = None if inside else dict(fc="white", ec="none", pad=1.5)
    ax.text(tx, y + 0.40, name + "  ·  " + dates, fontproperties=fp("b", 9), color=c, va="center", bbox=bb, zorder=5)
    ax.text(tx, y + 0.15, note, fontproperties=fp("r", 8.3), color=c, va="center", bbox=bb, zorder=5)
for xm, lab, ha, dx in ((34.5, "15–16 Dec\nads on, website live", "right", 1.5), (48, "22–29 Dec\nfirst tracked ad leads", "left", -1.5), (125, "March – April\nsteady search leads", "center", 0)):
    ax.plot([xm, xm], [0.72, 3.95], color=ORANGE, lw=1.3, ls=(0, (3, 2)), zorder=1)
    ax.text(xm + dx, 0.36, lab, ha=ha, va="center", fontproperties=fp("s", 8.5), color=ORANGE)
ax.text(0, 4.12, "Roadmap to lead generation", fontproperties=fp("b", 11.5), color=NAVY, va="center")
fig.subplots_adjust(0.01, 0.0, 0.99, 1); fig.savefig(os.path.join(OUT, "roadmap.png")); plt.close(fig)
print("ok")
