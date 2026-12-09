"""Charts for the 28-day report, in Monsoor colours (navy, orange accent, greys).
Run from the repo root with /opt/miniconda3/bin/python -I. Data: Meta Business Suite, read 10 Dec 2026."""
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
NAVY, ORANGE, GREY, INK, LIGHT = "#0F2747", "#FF5F15", "#C5CBD3", "#0F2747", "#F2F4F7"

tmp = tempfile.mkdtemp()
F = {}
for name, w in (("r", 400), ("s", 600), ("b", 700)):
    f = TTFont("Brand Kit/00 Fonts/Montserrat-Variable.ttf")
    inst = instancer.instantiateVariableFont(f, {"wght": w})
    p = os.path.join(tmp, f"M{w}.ttf"); inst.save(p); F[name] = fm.FontProperties(fname=p)
def fp(k, size): 
    q = F[k].copy(); q.set_size(size); return q

# 1. headline tiles
tiles = [("Views", "47.1K", "+415%"), ("People reached", "10.6K", "+357%"),
         ("Interactions", "709", "+1,122%"), ("New follows", "40", "+135%")]
fig, ax = plt.subplots(figsize=(10, 2.0), dpi=220); ax.set_xlim(0, 4); ax.set_ylim(0, 1); ax.axis("off")
for i, (lab, val, ch) in enumerate(tiles):
    ax.add_patch(FancyBboxPatch((i + 0.04, 0.04), 0.92, 0.92, boxstyle="round,pad=0,rounding_size=0.06", fc=NAVY, ec="none"))
    ax.text(i + 0.12, 0.78, lab, color="#F7F5F2", fontproperties=fp("s", 11), va="center")
    ax.text(i + 0.12, 0.45, val, color="white", fontproperties=fp("b", 30), va="center")
    ax.text(i + 0.12, 0.15, ch + " on previous 28 days", color=ORANGE, fontproperties=fp("s", 9.5), va="center")
fig.subplots_adjust(0, 0, 1, 1); fig.savefig(os.path.join(OUT, "tiles.png"), transparent=True); plt.close(fig)

# 2. daily views, 14 Oct to 8 Dec
daily = [163,87,81,154,145,85,167,353,2172,849,672,742,274,261,191,84,116,187,103,367,169,136,183,49,527,373,245,218,
         579,579,2536,976,1385,214,224,423,222,7153,3469,1848,4104,1787,2318,1820,981,360,1243,3287,1848,1021,501,2521,1531,365,2315,1537]
fig, ax = plt.subplots(figsize=(10, 3.1), dpi=220)
ax.bar(range(56), daily, color=[GREY] * 28 + [NAVY] * 28, width=0.78)
ax.axvline(27.5, color=ORANGE, lw=1.6)
ax.text(26.9, 7300, "11 Nov: new marketing lead starts", color=ORANGE, fontproperties=fp("s", 9.5), va="center", ha="right")
ax.text(37.8, 7300, "20 Nov: Mercedes-Benz reel, 7,153 views that day", fontproperties=fp("s", 9), color=INK, va="center")
ax.text(13.5, 3300, "Previous 28 days\n9,153 views", ha="center", color="#6B7480", fontproperties=fp("s", 10))
ax.text(50, 4700, "Last 28 days\n47,147 views", ha="center", color=NAVY, fontproperties=fp("b", 10))
ax.set_xticks([0, 14, 28, 42, 55]); ax.set_xticklabels(["14 Oct", "28 Oct", "11 Nov", "25 Nov", "8 Dec"], fontproperties=fp("r", 9))
ax.set_yticks([0, 2000, 4000, 6000]); ax.set_yticklabels(["0", "2K", "4K", "6K"], fontproperties=fp("r", 9))
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GREY); ax.tick_params(length=0, colors="#4A5563"); ax.grid(axis="y", color=LIGHT, lw=1); ax.set_axisbelow(True)
ax.set_ylim(0, 7900); ax.set_xlim(-0.8, 55.8); ax.set_title("Facebook views per day", loc="left", fontproperties=fp("b", 11.5), color=INK, pad=8)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "daily.png")); plt.close(fig)

# 3. before and after, six measures
ms = [("Views", 9153, 47147, "+415%"), ("People reached", 2300, 10600, "+357%"), ("Interactions", 58, 709, "+1,122%"),
      ("Page visits", 1371, 2681, "+96%"), ("New follows", 17, 40, "+135%"), ("Link clicks", 51, 44, "–14%")]
fig, axs = plt.subplots(1, 6, figsize=(10, 2.5), dpi=220)
for ax, (lab, a, b, ch) in zip(axs, ms):
    ax.bar([0, 1], [a, b], color=[GREY, NAVY], width=0.7)
    top = max(a, b)
    for x, v in ((0, a), (1, b)):
        ax.text(x, v + top * 0.03, f"{v:,}", ha="center", va="bottom", fontproperties=fp("s", 8.5), color=INK)
    ax.set_ylim(0, top * 1.28); ax.set_xticks([0, 1]); ax.set_xticklabels(["Before", "After"], fontproperties=fp("r", 8.5))
    ax.set_yticks([]); ax.tick_params(length=0, colors="#4A5563")
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GREY)
    ax.set_title(lab, fontproperties=fp("b", 9.5), color=INK, pad=14)
    ax.text(0.5, 1.02, ch, transform=ax.transAxes, ha="center", fontproperties=fp("b", 9), color=ORANGE if b >= a else "#6B7480")
fig.tight_layout(w_pad=1.2); fig.savefig(os.path.join(OUT, "compare.png")); plt.close(fig)

# 4. top posts by views
posts = [("Mercedes-Benz reel (20 Nov)", 5795), ("Staff admiring the C-HR Hybrid (4 Dec)", 2759), ("Used car finance reel (29 Nov)", 1887),
         ("Two C-HRs inbound: black or white? (26 Nov)", 1817), ("CEO intro film teaser (23 Nov)", 1667), ("Customer visit (21 Nov)", 1343),
         ("We buy cars yard reel (7 Dec)", 1321), ("Trade course community post (8 Dec)", 1233)]
fig, ax = plt.subplots(figsize=(10, 3.0), dpi=220)
ys = list(range(len(posts)))[::-1]
ax.barh(ys, [v for _, v in posts], color=[ORANGE] + [NAVY] * 7, height=0.68)
for y, (lab, v) in zip(ys, posts):
    ax.text(v + 70, y, f"{v:,}", va="center", fontproperties=fp("s", 9), color=INK)
ax.set_yticks(ys); ax.set_yticklabels([l for l, _ in posts], fontproperties=fp("r", 9)); ax.set_xticks([])
for s in ("top", "right", "bottom", "left"): ax.spines[s].set_visible(False)
ax.tick_params(length=0, colors=INK); ax.set_xlim(0, 6500)
ax.set_title("Top posts by views, last 28 days", loc="left", fontproperties=fp("b", 11.5), color=INK, pad=8)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "top.png")); plt.close(fig)
print("charts saved")
