#!/usr/bin/env python3
"""universe_film.png -- ONE UNIVERSE, RUN BEGINNING TO END.

The filmstrip: A = {0,1,3,7}'s descent under R159's fold (verbatim,
crystal.foldvec), one panel per level k = 0..6, domains 64 -> 1.  Each
panel shows the level's folded values (bars) and the band-limited render
(smooth curve; R261's convention as fixed in universe.py: the low-band
partial Fourier sum over |s| < D = 16, capped at the Nyquist range, so
for m <= 16 the render is the full trigonometric interpolant).  Every
render is checked against Bernstein's budget before drawing.  Panel
annotations are the (64,4) tower's book at that level: remaining budget
ACCESSIBLE(k) and ledger bits LEDGER(k) (R157's columns, computed from
the measured level sizes)."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import crystal
import universe

style.apply()
OUT = os.path.join(universe.FIGDIR, "universe_film.png")

universe.validate_banked()
sizes = universe.tower64()["level_sizes"]
tot, acc, led = universe.book(sizes)

n, A = universe.N, universe.A
levels = []
v = tuple(1 if x in A else 0 for x in range(n))
for k in range(7):
    assert universe.bernstein_ok(v)                       # R261's budget
    levels.append((k, v))
    if len(v) > 1:
        v = crystal.foldvec(v)

fig, axes = plt.subplots(1, 7, figsize=(15.5, 3.4))
fig.suptitle("the film: A = {0,1,3,7} under the fold, k = 0..6 (R159 verbatim)"
             " — bars: the folded values; curve: the band-limited render "
             "(R261 convention, D = 16)\nannotated per level: the (64,4) "
             "tower's remaining budget ACCESSIBLE(k) and ledger LEDGER(k), "
             "in bits", y=1.04)

for (k, vec) in levels:
    ax = axes[k]
    m = len(vec)
    ax.bar(range(m), vec, width=0.6 if m > 8 else 0.35, color=style.BLUE,
           zorder=2, label="folded values" if k == 0 else None)
    th = np.linspace(0, m, 512, endpoint=False)
    f = universe.render(vec, th)                          # real part drawn:
    ax.plot(th, f.real, color=style.ORANGE, lw=1.4, zorder=3,
            label="render" if k == 0 else None)
    ax.set_xlim(-0.9, m - 0.1 if m > 1 else 1.0)
    ax.set_ylim(-0.6, 4.4)
    ax.set_title(f"k = {k}   m = {m}", fontsize=9.5)
    ax.text(0.5, -0.24,
            f"budget {acc[k]:.2f} b\nledger {led[k]:.2f} b",
            transform=ax.transAxes, ha="center", va="top", fontsize=8,
            color=style.INK2)
    ax.tick_params(labelsize=7)
    if k > 0:
        ax.set_yticklabels([])
axes[0].set_ylabel("value  (x-axis: site y)")
axes[0].legend(loc="upper right", fontsize=7)

fig.tight_layout(rect=(0, 0.10, 1, 0.90))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
for (k, vec) in levels:
    print(f"level {k}: m={len(vec):2d}  values={vec}  "
          f"budget={acc[k]:.4f}b ledger={led[k]:.4f}b")
print(f"terminal value = {levels[-1][1][0]} = t (the fold preserves the sum)")
