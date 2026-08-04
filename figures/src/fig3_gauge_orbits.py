#!/usr/bin/env python3
"""gauge_orbits.png -- ENERGY INVARIANT, BAND NOT (the r166 C1 fact drawn).

Unit twists u in (Z/16)^* act by relabelling positions i -> u*i, i.e.
c_u(x) = c(u^{-1} x); on the spectrum this permutes rows: |c_u^(r)|^2 =
|c^(ur)|^2.

TOP LEFT:  one configuration c = {0,1,3,7,10,12} at n = 16; |DFT|^2 by row
           for each of the 8 twists (heatmap) -- the rows are permuted.
TOP RIGHT: the same 8 spectra SORTED (as multisets) -- all 8 curves
           coincide exactly (max pointwise spread printed on the panel).
BOTTOM:    the band {r < D}, D = 4, on r166 B1's honest codeword
           w(x) = sum_{d<4} f_d zeta^{dx} (spectral support exactly
           {0,1,2,3}): which rows are hit after each twist.  The support is
           carried to u^{-1}{0,1,2,3}: the in-band pattern changes with u.

Complex DFT; exact row-permutation checked (multiset equality asserted)."""
import os

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "gauge_orbits.png")

n, D = 16, 4
units = [u for u in range(1, n) if u % 2 == 1]
CONF = (0, 1, 3, 7, 10, 12)
c = np.zeros(n)
c[list(CONF)] = 1.0


def dft2(v):
    return np.abs(np.fft.fft(v)) ** 2


def twist(v, u):
    ui = pow(u, -1, n)
    return v[[(ui * x) % n for x in range(n)]]


spectra = np.array([dft2(twist(c, u)) for u in units])
sorted_spectra = np.sort(spectra, axis=1)
spread = float(np.max(sorted_spectra.max(0) - sorted_spectra.min(0)))
assert spread < 1e-9, spread          # the multiset is exactly invariant

# honest codeword (r166 B1): degree < D coefficients, support = the band
zeta = np.exp(2j * np.pi / n)
fcoef = np.array([2.0, 1.0, 3.0, 1.0])
w = np.array([sum(fcoef[d] * zeta ** (d * x) for d in range(D))
              for x in range(n)])
hit = []
for u in units:
    sp = np.abs(np.fft.fft(twist(w, u))) ** 2
    hit.append(sp > 1e-9 * sp.max())
hit = np.array(hit)
assert hit[0].nonzero()[0].tolist() == [0, 1, 2, 3]   # untwisted = the band

# ------------------------------------------------------------------- layout
fig = plt.figure(figsize=(11.6, 8.6))
gs = fig.add_gridspec(2, 2, height_ratios=(1.15, 1.0), hspace=0.42,
                      wspace=0.28)
axA = fig.add_subplot(gs[0, 0])
axB = fig.add_subplot(gs[0, 1])
axC = fig.add_subplot(gs[1, :])
fig.suptitle("unit twists i ↦ u·i:  the energy spectrum is a gauge "
             "invariant, the band {r < D} is not", y=0.97)

cmap = LinearSegmentedColormap.from_list(
    "seq", ["#ffffff", style.SEQ_100, style.SEQ_250, style.SEQ_400,
            style.SEQ_550])
im = axA.imshow(spectra, aspect="auto", cmap=cmap, interpolation="nearest")
axA.set_xticks(range(n))
axA.set_yticks(range(len(units)))
axA.set_yticklabels([f"u = {u}" for u in units], fontsize=8)
axA.set_xlabel("spectral row r")
axA.grid(False)
axA.set_title("|DFT|² of c = {0,1,3,7,10,12} under each twist\n"
              "rows permuted: |c$_u$^(r)|² = |c^(ur)|²", fontsize=10)
cb = fig.colorbar(im, ax=axA, shrink=0.9)
cb.set_label("|ĉ(r)|²", fontsize=8)

for i, u in enumerate(units):
    axB.plot(range(n), sorted_spectra[i], lw=1.4, alpha=0.85,
             color=style.SERIES[i % 5] if False else style.BLUE)
axB.plot([], [], color=style.BLUE, label="all 8 twists (coincide)")
axB.set_xlabel("rank (values sorted ascending)")
axB.set_ylabel("|ĉ(r)|²")
axB.set_title("the same 8 spectra sorted, i.e. as multisets:\n"
              f"identical — max pointwise spread {spread:.1e}", fontsize=10)
axB.legend(loc="upper left", fontsize=8.5)

# band panel
axC.set_xlim(-0.5, n - 0.5)
axC.set_ylim(len(units) - 0.5, -0.5)
axC.set_xticks(range(n))
axC.set_yticks(range(len(units)))
axC.set_yticklabels([f"u = {u}" for u in units], fontsize=8)
axC.grid(False)
for i in range(len(units)):
    for r in range(n):
        if hit[i, r]:
            inband = r < D
            axC.add_patch(plt.Rectangle((r - 0.42, i - 0.36), 0.84, 0.72,
                                        color=style.BLUE if inband
                                        else style.ORANGE, zorder=3))
axC.axvspan(-0.5, D - 0.5, color=style.SEQ_100, alpha=0.45, zorder=1)
axC.axvline(D - 0.5, color=style.INK2, lw=1.2, ls="--", zorder=2)
axC.text(D + 0.15, 0, "← band edge D = 4", fontsize=8.5,
         color=style.INK2, va="center")
for i, u in enumerate(units):
    k = int(hit[i, :D].sum())
    axC.text(n - 0.2, i, f"{k}/4 in band", fontsize=8, va="center",
             color=style.INK2)
axC.set_xlabel("spectral row r")
axC.set_title("band membership of the honest codeword (support exactly "
              "{0,1,2,3}) after each twist:  support ↦ u$^{-1}$·{0,1,2,3} — "
              "only u = 1 stays in the band", fontsize=10)
axC.add_patch(plt.Rectangle((0, 0), 0, 0, color=style.BLUE,
                            label="hit row, inside band"))
axC.add_patch(plt.Rectangle((0, 0), 0, 0, color=style.ORANGE,
                            label="hit row, outside band"))
axC.legend(loc="lower left", bbox_to_anchor=(0.0, -0.52), ncol=2,
           fontsize=8.5)

fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
print("in-band hit counts by twist:",
      {u: int(hit[i, :D].sum()) for i, u in enumerate(units)})
