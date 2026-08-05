#!/usr/bin/env python3
"""comb_tower.png -- COMBS ARE FOLD-STABLE, A GENERIC CONFIGURATION IS NOT.

R159's fold, verbatim (crystal.foldvec): fold(a)(y) = a(y) + a(y + m/2).
Left pair of columns: the comb on mu_8 at n = 32 (weight 8, spacing 4)
tracked through fold levels k = 0..4 (domains 32, 16, 8, 4, 2).  At EVERY
level the folded vector is asserted to be a constant multiple of the comb
on the surviving subgroup (support = the multiples of 4 in Z/(n/2^k); the
constant is 8 / #spikes, mass conserved), and its DFT support is exactly
a comb with
|supp| * |supp^| = domain size at every level -- the Donoho-Stark product
stays saturated all the way down the tower.

Right pair of columns: a generic weight-8 configuration under the SAME
folds: its folded values spread over several levels, its spectrum changes
shape at every level, and its measured DS product stays strictly above
the domain size until the domain is exhausted.  The per-level products
are annotated on every row."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "comb_tower.png")

n, v = 32, 5
LEVELS = 5                                   # k = 0..4, domains 32..2
TOL = 1e-8

comb = tuple(1 if x % 4 == 0 else 0 for x in range(n))         # mu_8 comb
gen = tuple(1 if x in {0, 1, 3, 7, 12, 18, 24, 26} else 0 for x in range(n))
assert sum(comb) == sum(gen) == 8                              # same weight
assert crystal.period(gen, n) == n                             # not periodic


def ds_product(vec):
    a = np.asarray(vec, dtype=float)
    ah = np.fft.fft(a)
    sf = int(np.count_nonzero(a))
    sh = int(np.count_nonzero(np.abs(ah) > TOL * np.abs(ah).max()))
    return sf, sh, np.abs(ah)


rows = []                                    # (k, m, comb_k, gen_k, stats)
c_k, g_k = comb, gen
for k in range(LEVELS):
    m = len(c_k)
    # --- comb-shape assertion: a constant multiple of the subgroup
    #     indicator (mass 8 conserved: value = 8 / #spikes)
    supp = [y for y in range(m) if c_k[y]]
    assert supp == list(range(0, m, min(4, m))), (k, supp)
    val = 8 // len(supp)
    assert all(c_k[y] == val for y in supp), (k, c_k)
    csf, csh, cspec = ds_product(c_k)
    gsf, gsh, gspec = ds_product(g_k)
    assert csf * csh == m                    # DS saturated at every level
    rows.append((k, m, c_k, g_k, (csf, csh), (gsf, gsh), cspec, gspec))
    if m >= 2:
        c_k, g_k = crystal.foldvec(c_k), crystal.foldvec(g_k)

# ------------------------------------------------------------------- layout
fig, axes = plt.subplots(LEVELS, 4, figsize=(11.8, 9.6))
fig.suptitle("the fold tower: the comb on μ₈ (n = 32) descends as a comb at "
             "every level;  a generic weight-8 configuration decoheres\n"
             "(fold(a)(y) = a(y) + a(y + m/2), R159 verbatim — annotated: "
             "|supp f| · |supp f̂| vs the domain size n/2$^k$)", y=0.99)

for (k, m, ck, gk, (csf, csh), (gsf, gsh), cspec, gspec) in rows:
    axcp, axcf, axgp, axgf = axes[k]
    axcp.bar(range(m), ck, width=0.55, color=style.BLUE)
    axcf.bar(range(m), cspec, width=0.55, color=style.SEQ_400)
    axgp.bar(range(m), gk, width=0.55, color=style.ORANGE)
    axgf.bar(range(m), gspec, width=0.55, color=style.YELLOW)
    axcp.set_ylabel(f"k = {k}\nm = {m}", fontsize=9, color=style.INK)
    for ax in (axcp, axcf, axgp, axgf):
        ax.set_xlim(-0.7, 31.7)
        ax.tick_params(labelsize=7)
        if k < LEVELS - 1:
            ax.set_xticklabels([])
    axcf.text(0.98, 0.90, f"{csf}·{csh} = {csf * csh} = m  ✓",
              transform=axcf.transAxes, ha="right", va="top", fontsize=8,
              color=style.AQUA, fontweight="bold")
    axgf.text(0.98, 0.90, f"{gsf}·{gsh} = {gsf * gsh}"
              + (f" > m" if gsf * gsh > m else " = m"),
              transform=axgf.transAxes, ha="right", va="top", fontsize=8,
              color=style.CRITICAL if gsf * gsh > m else style.AQUA)
    axcp.text(0.98, 0.90, f"{max(ck)} × comb", transform=axcp.transAxes,
              ha="right", va="top", fontsize=8, color=style.INK2)

axes[0][0].set_title("comb: position", fontsize=9.5)
axes[0][1].set_title("comb: |DFT|", fontsize=9.5)
axes[0][2].set_title("generic: position", fontsize=9.5)
axes[0][3].set_title("generic: |DFT|", fontsize=9.5)
for j in range(4):
    axes[-1][j].set_xlabel("x" if j % 2 == 0 else "r", fontsize=9)

fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
for (k, m, ck, gk, cds, gds, _, _) in rows:
    print(f"level {k} (m={m}): comb DS {cds[0]}x{cds[1]}={cds[0]*cds[1]}"
          f" (=m), generic DS {gds[0]}x{gds[1]}={gds[0]*gds[1]}")
