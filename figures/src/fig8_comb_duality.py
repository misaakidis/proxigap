#!/usr/bin/env python3
"""comb_duality.png -- COMBS ARE EXACTLY SELF-DUAL (Donoho-Stark saturated).

The comb on mu_d (d | n) is the 0/1 indicator of the subgroup: in position
coordinates x in Z/n it is supported on the multiples of n/d (d spikes,
spacing n/d).  Its DFT is supported EXACTLY on the dual subgroup -- the
multiples of d (n/d spikes), with constant value d there:

    f = sum_k e_{k(n/d)}   =>   f^(r) = d * [d | r].

So |supp f| * |supp f^| = d * (n/d) = n at every divisor pair: the
Donoho-Stark uncertainty bound |supp f| * |supp f^| >= n holds with
EQUALITY (the equality cases banked in Uncertainty.lean).  Four (d, n/d)
pairs at n = 16 are drawn, position next to frequency, the product
annotated at each pair; every product is asserted equal to n before
rendering.

Validation gates (asserted before rendering):
  * crystal.census16() -- the banked (16,6,2,97) cell: 168/4520 pairs,
    264 distinct sporadic deltas, direct distribution {0:128, 1:16,
    3:64, 4:32, 6:24};
  * every comb's DFT support is exactly the multiples of d;
  * Donoho-Stark holds (>= n) on all 264 banked sporadic deltas; the
    minimum product over the deltas is printed and shown on the figure
    (all strict -- no sporadic delta is a comb)."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "comb_duality.png")

n = 16
DS_PAIRS = [2, 4, 8, 16]                       # d values; dual sizes n/d
TOL = 1e-8

# ---- validation gate 1: the banked n=16 census (asserts inside census16,
#      re-asserted here against the banked distribution)
c16 = crystal.census16()
banked = {"0": 128, "1": 16, "3": 64, "4": 32, "6": 24}
assert c16["direct"] == banked, c16["direct"]
assert c16["distinct_sporadic"] == 264 and c16["pairs_block"] == 168 \
    and c16["pairs_sporadic"] == 4520


def supp_sizes(v):
    """(|supp v|, |supp v^|) with a relative threshold on the DFT."""
    v = np.asarray(v, dtype=float)
    vh = np.fft.fft(v)
    m = np.abs(vh).max()
    return int(np.count_nonzero(v)), int(np.count_nonzero(np.abs(vh) > TOL * m))


# ---- validation gate 2: DS >= n on all 264 banked sporadic deltas
products = []
for d in c16["sporadic_deltas"]:
    a, b = supp_sizes(d)
    products.append(a * b)
min_prod = min(products)
assert all(p >= n for p in products), min_prod
assert min_prod > n                           # all strict: no delta is a comb

# ---- the combs and their exact dual supports
combs = {}
for d in DS_PAIRS:
    f = np.zeros(n)
    f[::n // d] = 1.0
    fh = np.fft.fft(f)
    supp_f = np.flatnonzero(f).tolist()
    supp_fh = np.flatnonzero(np.abs(fh) > TOL * np.abs(fh).max()).tolist()
    assert supp_f == list(range(0, n, n // d))            # comb on mu_d
    assert supp_fh == list(range(0, n, d))                # exact dual comb
    assert np.allclose(np.abs(fh[supp_fh]), d)            # constant value d
    assert len(supp_f) * len(supp_fh) == n                # DS equality
    combs[d] = (f, np.abs(fh))

# ------------------------------------------------------------------- layout
fig, axes = plt.subplots(len(DS_PAIRS), 2, figsize=(9.6, 8.6), sharex=True)
fig.suptitle("combs are exactly self-dual:  |supp f| · |supp f̂| = n = 16 at "
             "every divisor pair\n(the Donoho–Stark uncertainty bound "
             "SATURATED)", y=0.985)

for i, d in enumerate(DS_PAIRS):
    f, fha = combs[d]
    axp, axf = axes[i]
    axp.bar(range(n), f, width=0.55, color=style.BLUE)
    axf.bar(range(n), fha, width=0.55, color=style.ORANGE)
    axp.set_ylim(0, 1.35)
    axf.set_ylim(0, max(fha) * 1.28)
    axp.set_yticks([0, 1])
    axf.set_yticks([0, d])
    axp.set_ylabel(f"d = {d}", fontsize=10, color=style.INK)
    axp.text(0.99, 0.86, f"|supp f| = {d}  (spacing {n // d})",
             transform=axp.transAxes, ha="right", va="top", fontsize=8.5,
             color=style.INK2)
    axf.text(0.99, 0.86, f"|supp f̂| = {n // d}  (multiples of {d})",
             transform=axf.transAxes, ha="right", va="top", fontsize=8.5,
             color=style.INK2)
    axf.text(0.99, 0.60, f"{d} · {n // d} = {n}  ✓ equality",
             transform=axf.transAxes, ha="right", va="top", fontsize=8.5,
             color=style.AQUA, fontweight="bold")
axes[0][0].set_title("position:  comb on μ_d  (indicator of the subgroup)",
                     fontsize=10)
axes[0][1].set_title("frequency:  |f̂|  (support = the dual comb, "
                     "value d on it)", fontsize=10)
axes[-1][0].set_xlabel("position x")
axes[-1][1].set_xlabel("spectral row r")
for ax in axes.flat:
    ax.set_xticks(range(0, n, 2))

fig.text(0.5, 0.012,
         f"contrast: all 264 banked sporadic deltas of (16,6,2,97) satisfy "
         f"the bound strictly — min |supp δ|·|supp δ̂| = {min_prod} > {n}",
         ha="center", fontsize=8.5, color=style.INK2)

fig.tight_layout(rect=(0, 0.03, 1, 0.955))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
print("DS products at (d, n/d):",
      {d: len(np.flatnonzero(combs[d][0])) * (n // d) for d in DS_PAIRS})
print("min DS product over 264 sporadic deltas:", min_prod)
