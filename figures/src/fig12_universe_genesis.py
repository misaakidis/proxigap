#!/usr/bin/env python3
"""universe_genesis.png -- THE UNIVERSE'S INITIAL DATA IS EXACTLY THIS
FINITE SET.

The chosen universe: n = 64, t = 4, initial configuration A = {0,1,3,7}
(fig10's shifted-pair base set transplanted to n = 64; the choice is
stated in universe.py and in the README).  Both faces shown: the lit
positions on the ring mu_64, and the spectrum |Ahat(r)| over all 64
rows.  A's DFT is zero-free -- every row nonzero, asserted by the exact
integer criterion before drawing."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import universe

style.apply()
OUT = os.path.join(universe.FIGDIR, "universe_genesis.png")

universe.validate_banked()

n, A = universe.N, universe.A
cfg = np.array([1 if x in A else 0 for x in range(n)])
spec = np.abs(np.fft.fft(cfg.astype(float)))
assert len(universe.dual_support(A, n)) == n              # zero-free, exact
assert spec.min() > 1e-12

fig, (axr, axs) = plt.subplots(
    1, 2, figsize=(10.6, 4.6), gridspec_kw={"width_ratios": [1, 1.5]})
fig.suptitle("universe genesis — the initial data: the weight-4 configuration "
             "A = {0, 1, 3, 7} on μ₆₄, both faces", y=0.98)

# ------------------------------------------------------------ face 1: ring
ang = 2 * np.pi * np.arange(n) / n
axr.plot(np.cos(np.linspace(0, 2 * np.pi, 400)),
         np.sin(np.linspace(0, 2 * np.pi, 400)),
         color=style.BASELINE, lw=1.0, zorder=1)
dark = [x for x in range(n) if x not in A]
axr.scatter(np.cos(ang[dark]), np.sin(ang[dark]), s=12,
            color=style.GRID, zorder=2)
axr.scatter(np.cos(ang[list(A)]), np.sin(ang[list(A)]), s=90,
            color=style.BLUE, zorder=3, label="lit (4 sites)")
for x in A:
    axr.annotate(str(x), (1.17 * np.cos(ang[x]), 1.17 * np.sin(ang[x])),
                 ha="center", va="center", fontsize=9, color=style.INK)
axr.set_aspect("equal")
axr.set_xlim(-1.35, 1.35)
axr.set_ylim(-1.35, 1.35)
axr.grid(False)
axr.set_xticks([])
axr.set_yticks([])
for sp in axr.spines.values():
    sp.set_visible(False)
axr.set_title("position face: 4 lit sites of 64", fontsize=10)
axr.legend(loc="lower left", fontsize=8)

# -------------------------------------------------------- face 2: spectrum
axs.bar(range(n), spec, width=0.65, color=style.SEQ_400)
axs.axhline(spec.min(), color=style.ORANGE, lw=1.0, ls="--")
axs.text(0.98, 0.88,
         f"zero-free: all 64 rows ≠ 0 (exact integer criterion)\n"
         f"min |Â| = {spec.min():.3f} (dashed)", transform=axs.transAxes,
         ha="right", va="top", fontsize=8.5, color=style.INK2)
axs.set_xlabel("row r")
axs.set_ylabel("|Â(r)|")
axs.set_xlim(-0.8, n - 0.2)
axs.set_title("spectral face: |Â(r)|, all 64 rows occupied", fontsize=10)
axs.text(0.02, 0.95, "|Â(0)| = t = 4", transform=axs.transAxes,
         fontsize=8.5, color=style.INK2, va="top")

fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
print(f"A = {A}; |supp Â| = {len(universe.dual_support(A, n))} of {n}; "
      f"min |Â| = {spec.min():.4f}")
