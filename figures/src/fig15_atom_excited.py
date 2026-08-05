#!/usr/bin/env python3
"""atom_excited.png -- THE EXCITATION ANALOGUES AT THEIR BANKED GRADES.

Three excitation-dictionary objects (R50's dictionary supplies the
family name; the individual grades used here are the banked comb facts):

  * the TRANSLATED comb 1_{mu_8 + 1}: a coset of the nontrivial
    subgroup, so it is in R119's banked intersection (DS equality AND
    Q = 0, both re-asserted at n = 64); its exact spectrum is the SAME
    dual comb (translation leaves |fhat| unchanged; phases move).
  * the MODULATED combs chi_j * 1_{mu_8}, chi_j(x) = e^{2 pi i j x/64},
    j = 1 and j = 4: modulation translates the spectrum exactly
    ((chi_j f)^ = fhat shifted by j), so the lines sit at r = j mod 8;
    position support unchanged, DS product 8 * 8 = 64 = n again.

The family is DISCRETE and NATIVE: the index j in Z/8 steps the
spectral comb line by line.  NO RYDBERG CLAIM: nothing here is, or
approximates, a 1/n^2 ladder (per R263's banked frame -- the caption
law -- the crystal's banked energy ladder is linear in B; what is drawn
here is the discrete modulation family).  Each row: rendered
|render|^2 (band D = 16) and the exact spectrum."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import universe

style.apply()
OUT = os.path.join(universe.FIGDIR, "atom_excited.png")

universe.validate_banked()
n, C = universe.N, universe.COMB
TOL = 1e-9

rows = []
# --- E1: translated comb (coset mu_8 + 1)
T1 = tuple((x + 1) % n for x in C)
v1 = np.array([1.0 if x in T1 else 0.0 for x in range(n)], dtype=complex)
ds1 = universe.dual_support(T1, n)
assert ds1 == list(range(0, n, 8))                        # same dual comb
assert universe.broken_pairs([int(z.real) for z in v1]) == 0    # Q = 0
rows.append(("translated comb  1$_{μ_8+1}$  (coset — R119's "
             "intersection: DS equality and Q = 0)", v1, ds1))

# --- E2, E3: modulated combs chi_j * comb, j = 1, 4
for j in (1, 4):
    vj = np.array([np.exp(2j * np.pi * j * x / n) if x in C else 0.0
                   for x in range(n)], dtype=complex)
    dsj = [(r + j) % n for r in range(0, n, 8)]
    rows.append((f"modulated comb  χ_{j}·1$_{{μ_8}}$  (spectrum translated "
                 f"exactly: lines at r ≡ {j} mod 8)", vj, sorted(dsj)))

fig, axes = plt.subplots(3, 2, figsize=(11.6, 8.6),
                         gridspec_kw={"width_ratios": [1.25, 1]})
fig.suptitle("the excitation analogues (R50's dictionary; comb facts at "
             "their banked grades) — a discrete native family (index "
             "j ∈ Z/8 steps the spectral comb),\nNOT a 1/n² Rydberg ladder "
             "— every DS product stays 8·8 = 64 = n", y=0.99)

th = np.linspace(0, n, 2048, endpoint=False)
for i, (label, v, ds_expect) in enumerate(rows):
    spec = np.abs(np.fft.fft(v))
    supp_pos = int(np.count_nonzero(np.abs(v) > TOL))
    supp_hat = sorted(int(r) for r in np.flatnonzero(spec > TOL * spec.max()))
    assert supp_hat == ds_expect, (label, supp_hat)
    assert supp_pos * len(supp_hat) == n                  # DS equality again
    assert np.allclose(spec[supp_hat], 8.0)               # lines of height 8
    prof = np.abs(universe.render(v, th)) ** 2
    axp, axs = axes[i]
    axp.plot(th, prof, color=style.ORANGE, lw=1.4, zorder=3)
    axp.fill_between(th, prof, color=style.SEQ_100, zorder=2)
    axp.set_xlim(0, n)
    axp.set_ylabel(r"|render|$^2$", fontsize=9)
    axp.set_title(label, fontsize=9.5, loc="left")
    axs.bar(range(n), spec, width=0.7, color=style.SEQ_400)
    axs.set_ylabel("|f̂(r)|", fontsize=9)
    axs.text(0.98, 0.90, f"lines at r ≡ {supp_hat[0] % 8} (mod 8)   "
             f"{supp_pos}·{len(supp_hat)} = {supp_pos*len(supp_hat)} = n ✓",
             transform=axs.transAxes, ha="right", va="top", fontsize=8,
             color=style.AQUA, fontweight="bold")
    if i < 2:
        axp.set_xticklabels([])
        axs.set_xticklabels([])
axes[-1][0].set_xlabel("x (continuous)")
axes[-1][1].set_xlabel("row r")

fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
for (label, v, ds_expect) in rows:
    print(f"  {label.split('(')[0].strip():36s} spectral lines at "
          f"r ≡ {ds_expect[0] % 8} (mod 8), DS = 64")
