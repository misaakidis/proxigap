#!/usr/bin/env python3
"""atom_groundstate.png -- THE RESIDENT ATOM: the comb 1_{mu_8} in mu_64.

R119's banked row (MINIMUM.UNCERTAINTY.AND.ZERO.ENERGY.ARE.INDEPENDENT.
AND.THE.COMB.IS.EXACTLY.THEIR.INTERSECTION): the comb family is exactly
the set of configurations playing both Gaussian-ground-state roles --
Donoho-Stark equality (minimum uncertainty) AND Q = nB = 0 (zero
energy).  Both memberships are re-asserted here at n = 64 before
drawing: |supp f| * |supp fhat| = 8 * 8 = 64 = n by the exact integer
criterion, and B = 0 broken antipodal pairs.

Three panels: the comb's lit positions on the ring; its rendered profile
|render|^2 (band D = 16 per universe.py -- smooth, with its 8 largest
values exactly at the comb sites, asserted); its exact spectrum, the
dual comb -- 8 discrete lines at the multiples of 8, height 8."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import universe

style.apply()
OUT = os.path.join(universe.FIGDIR, "atom_groundstate.png")

universe.validate_banked()

n, C = universe.N, universe.COMB
cfg = tuple(1 if x in C else 0 for x in range(n))
ds = universe.dual_support(C, n)
assert ds == list(range(0, n, 8))                         # the dual comb, exact
assert len(C) * len(ds) == n                              # DS equality: 64 = n
assert universe.broken_pairs(cfg) == 0                    # Q = nB = 0
spec = np.abs(np.fft.fft(np.array(cfg, dtype=float)))
assert np.allclose(spec[ds], 8.0) and np.allclose(
    np.delete(spec, ds), 0.0, atol=1e-9)                  # 8 lines, height 8

th = np.linspace(0, n, 2048, endpoint=False)
prof = np.abs(universe.render(cfg, th)) ** 2
assert universe.bernstein_ok(cfg)                         # R261's budget
site_prof = np.abs(universe.render(cfg, np.arange(n))) ** 2
top8 = sorted(np.argsort(site_prof)[-8:])
assert top8 == list(C), top8                              # bumps at comb sites

fig, (axr, axp, axs) = plt.subplots(
    1, 3, figsize=(13.6, 4.2), gridspec_kw={"width_ratios": [1, 1.6, 1.6]})
fig.suptitle("the resident atom: the comb 1$_{μ_8}$ ⊂ μ₆₄ — R119's banked "
             "intersection (Donoho–Stark equality AND Q = 0), re-asserted at "
             "n = 64", y=0.99)

# ------------------------------------------------------------------- ring
ang = 2 * np.pi * np.arange(n) / n
axr.plot(np.cos(np.linspace(0, 2 * np.pi, 400)),
         np.sin(np.linspace(0, 2 * np.pi, 400)),
         color=style.BASELINE, lw=1.0, zorder=1)
dark = [x for x in range(n) if x not in C]
axr.scatter(np.cos(ang[dark]), np.sin(ang[dark]), s=10,
            color=style.GRID, zorder=2)
axr.scatter(np.cos(ang[list(C)]), np.sin(ang[list(C)]), s=70,
            color=style.BLUE, zorder=3)
axr.set_aspect("equal")
axr.grid(False)
axr.set_xticks([])
axr.set_yticks([])
for sp in axr.spines.values():
    sp.set_visible(False)
axr.set_title("positions: 8 lit sites, spacing 8", fontsize=10)

# ------------------------------------------------------- rendered profile
axp.plot(th, prof, color=style.ORANGE, lw=1.5, zorder=3)
axp.fill_between(th, prof, color=style.SEQ_100, zorder=2)
axp.scatter(list(C), site_prof[list(C)], s=28, color=style.BLUE, zorder=4)
axp.set_xlim(0, n)
axp.set_xlabel("x (continuous)")
axp.set_ylabel(r"|render|$^2$")
axp.set_title("rendered profile |render|² (band D = 16): smooth,\n8 bumps "
              "exactly at the comb sites (asserted)", fontsize=10)

# --------------------------------------------------------- exact spectrum
axs.bar(range(n), spec, width=0.7, color=style.SEQ_400)
axs.set_xlabel("row r")
axs.set_ylabel("|f̂(r)|")
axs.set_title("exact spectrum: the dual comb — 8 discrete lines\nat "
              "multiples of 8, height 8 (integer criterion)", fontsize=10)
axs.text(0.98, 0.92, "|supp f|·|supp f̂| = 8·8 = 64 = n  ✓",
         transform=axs.transAxes, ha="right", va="top", fontsize=9,
         color=style.AQUA, fontweight="bold")

fig.tight_layout(rect=(0, 0, 1, 0.92))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
print(f"comb supp {len(C)}, dual supp {len(ds)}, DS product {len(C)*len(ds)}"
      f" = n; B = {universe.broken_pairs(cfg)} (Q = 0); "
      f"profile maxima at {top8}")
