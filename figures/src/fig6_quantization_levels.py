#!/usr/bin/env python3
"""quantization_levels.png -- the DIRECT accidental-zero histograms.

Accidental zeros = zero syndrome rows outside the forced set {0} u window,
counted directly in F_p, per distinct sporadic difference.

LEFT:  n = 16, cell (16,6,2,97): value set {0,1,3,4,6}, holes at 2 and 5.
RIGHT: n = 32, cell (32,8,2,193), support <= 12: the full range 0..15 is
       realized (no holes); 15 exceeds the char-0 ceiling 14, so at least
       one char-p-only zero row is involved there.

Populations validated against the banked builder run before plotting
(crystal.census16 / census32 assertions)."""
import os

import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "quantization_levels.png")

c16 = crystal.census16()
c32 = crystal.census32()

fig, (axL, axR) = plt.subplots(1, 2, figsize=(11.8, 5.0))
fig.suptitle("accidental-zero counts, measured directly in F$_p$: "
             "value sets and populations", y=1.00)

# ------------------------------------------------------------------- n = 16
d16 = {int(k): v for k, v in c16["direct"].items()}
xs = list(range(0, 7))
ys = [d16.get(x, 0) for x in xs]
axL.bar(xs, ys, width=0.62, color=style.BLUE, zorder=3)
for x, y in zip(xs, ys):
    if y:
        axL.text(x, y + 3, str(y), ha="center", va="bottom", fontsize=8.5,
                 color=style.INK2)
    else:
        axL.plot([x], [3], marker="x", ms=8, color=style.MUTED, mew=1.8,
                 zorder=3)
        axL.text(x, 8, "hole", ha="center", va="bottom", fontsize=8,
                 color=style.MUTED)
axL.set_xticks(xs)
axL.set_xlabel("accidental zeros (direct count, rows ∉ {0,1,2})")
axL.set_ylabel("distinct sporadic differences")
axL.set_ylim(0, 150)
axL.set_title("n = 16, cell (16,6,2,97) — 264 differences, 13 available "
              "rows\nvalue set {0,1,3,4,6}")

# ------------------------------------------------------------------- n = 32
d32 = {int(k): v for k, v in c32["direct"].items()}
xs2 = list(range(0, 16))
ys2 = [d32.get(x, 0) for x in xs2]
axR.bar(xs2, ys2, width=0.66, color=style.BLUE, zorder=3)
axR.set_yscale("log")
axR.set_ylim(20, 1.1e7)
for x, y in zip(xs2, ys2):
    axR.text(x, y * 1.25, str(y), ha="center", va="bottom", fontsize=6.6,
             color=style.INK2, rotation=90)
axR.axvline(14.5, color=style.ORANGE, lw=1.2, ls="--", zorder=2)
axR.annotate("count 15 exceeds the char-0 ceiling 14:\nit needs a "
             "char-p-only zero row", xy=(14.5, 2.2e5), xytext=(8.2, 1.1e6),
             color=style.ORANGE, fontsize=8,
             arrowprops=dict(arrowstyle="->", color=style.ORANGE, lw=1.0))
axR.set_xticks(xs2)
axR.set_xlabel("accidental zeros (direct count, rows ∉ {0,1,2})")
axR.set_ylabel("distinct sporadic differences (log)")
axR.set_title("n = 32, cell (32,8,2,193), support ≤ 12 — 3 036 064 "
              "differences, 29 available rows\nfull value set 0..15, "
              "no holes")

fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
