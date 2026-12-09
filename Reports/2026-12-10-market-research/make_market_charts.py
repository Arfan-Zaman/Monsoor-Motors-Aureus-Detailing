"""Charts for the Perth market research. Run from repo root with /opt/miniconda3/bin/python -I."""
import os, tempfile
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts"); os.makedirs(OUT, exist_ok=True)
NAVY, ORANGE, GREY, MID = "#0F2747", "#FF5F15", "#C5CBD3", "#5E7391"
tmp = tempfile.mkdtemp(); F = {}
for name, w in (("r", 400), ("s", 600), ("b", 700)):
    inst = instancer.instantiateVariableFont(TTFont("Brand Kit/00 Fonts/Montserrat-Variable.ttf"), {"wght": w})
    p = os.path.join(tmp, f"M{w}.ttf"); inst.save(p); F[name] = fm.FontProperties(fname=p)
def fp(k, size):
    q = F[k].copy(); q.set_size(size); return q
def clean(ax):
    for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GREY); ax.tick_params(length=0, colors=NAVY); ax.set_xticks([])

# 1. Perth monthly searches by model ("<model> for sale perth"), Ubersuggest, Dec 2026
models = [("Toyota HiLux", 1300, 0), ("Toyota Prado", 1300, 0), ("Toyota RAV4", 880, 0), ("Toyota Corolla", 720, 0),
          ("Toyota Camry", 480, 0), ("Toyota LandCruiser", 480, 0), ("Mercedes-Benz", 480, 1), ("BMW", 480, 0),
          ("Hyundai i30", 480, 0), ("Kia Sportage", 390, 0), ("Mazda CX-5", 390, 0), ("Toyota Kluger", 390, 1),
          ("Lexus", 320, 1), ("Mitsubishi Outlander", 320, 1), ("Kia Carnival", 320, 0), ("Toyota HiAce", 210, 1),
          ("Corolla Hybrid", 170, 0), ("Toyota C-HR", 140, 1)]
models = models[::-1]
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=220)
cols = [ORANGE if s else NAVY for _, _, s in models]
ax.barh(range(len(models)), [v for _, v, _ in models], color=cols, height=0.66)
for i, (_, v, _) in enumerate(models):
    ax.text(v + 18, i, f"{v:,}", va="center", fontproperties=fp("b", 9), color=NAVY)
ax.set_yticks(range(len(models))); ax.set_yticklabels([m for m, _, _ in models], fontproperties=fp("r", 9.5)); clean(ax)
ax.set_xlim(0, 1500)
ax.legend(handles=[Patch(color=NAVY, label="Not in our recent stock"), Patch(color=ORANGE, label="Models we have stocked recently")],
          prop=fp("s", 9), frameon=False, loc="lower right", labelcolor=NAVY)
ax.set_title("Perth Google searches a month: \"[model] for sale Perth\"", loc="left", fontproperties=fp("b", 11.5), color=NAVY, pad=8)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "model_demand.png")); plt.close(fig)

# 2. Perth searches by intent, with cost per ad click
rows = [("\"car sales perth\"", 9900, "A$1.47"), ("\"used cars perth\"", 6600, "A$0.92"), ("Utes for sale", 1000, "A$1.14"),
        ("Japanese import cars", 720, "A$0.72"), ("\"sell my car perth\"", 590, "A$10.69"), ("Car finance Perth", 480, "A$14.19"),
        ("Cheap cars Perth", 480, "A$1.59"), ("Car loans Perth", 320, "A$23.49"), ("Hybrid cars Perth", 140, "A$2.55")][::-1]
fig, ax = plt.subplots(figsize=(10, 3.6), dpi=220)
ax.barh(range(len(rows)), [v for _, v, _ in rows], color=NAVY, height=0.62)
for i, (_, v, c) in enumerate(rows):
    ax.text(v + 120, i, f"{v:,}  ·  {c} a click", va="center", fontproperties=fp("s", 9), color=NAVY)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r for r, _, _ in rows], fontproperties=fp("r", 9.5)); clean(ax)
ax.set_xlim(0, 13500)
ax.set_title("Perth Google searches a month, and what one ad click costs", loc="left", fontproperties=fp("b", 11.5), color=NAVY, pad=8)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "intent_demand.png")); plt.close(fig)

# 3. Website visibility: us vs a large Perth used-car dealer
fig, axs = plt.subplots(1, 3, figsize=(10, 2.3), dpi=220)
for ax, (t, a, b) in zip(axs, [("Google keywords ranked", 10, 17204), ("Visits a month from Google", 0, 147811), ("Authority score (0–100)", 2, 36)]):
    ax.bar([0, 1], [a, b], color=[ORANGE, NAVY], width=0.6)
    for i, v in enumerate((a, b)): ax.text(i, v + b * 0.03, f"{v:,}", ha="center", fontproperties=fp("b", 10), color=NAVY)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Monsoor", "Westside Auto"], fontproperties=fp("r", 9)); ax.set_yticks([])
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GREY); ax.tick_params(length=0, colors=NAVY); ax.set_ylim(0, b * 1.22)
    ax.set_title(t, fontproperties=fp("s", 9.5), color=NAVY)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "web_gap.png")); plt.close(fig)
print("charts ok")
