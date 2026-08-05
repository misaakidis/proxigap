#!/usr/bin/env python3
"""comb_receiver.png -- THE BAND WINDOW'S VIEW OF THE COMBS.

For every divisor d | n at n = 16, the comb on mu_d (position support =
multiples of n/d) has DFT support exactly the dual comb (multiples of d;
asserted).  The band window is gauge_orbits' convention {r < D} at D = 4,
which CONTAINS the DC row r = 0 -- and every comb occupies r = 0 -- so
window visibility is split into the DC row and the non-DC rows:

    d = 1  : spectral rows 0..15, window sees rows {0,1,2,3}  (3 non-DC);
    d = 2  : rows {0,2,4,..,14},  window sees {0,2}           (1 non-DC);
    d = 4  : rows {0,4,8,12},     window sees {0}             (0 non-DC);
    d = 8  : rows {0,8},          window sees {0}             (0 non-DC);
    d = 16 : row  {0},            window sees {0}             (0 non-DC).

Literally shown: a grid of divisor d (rows) vs position support (left
block) and spectral support (right block, window shaded); combs with
d >= D place NO non-DC row inside the window -- inside {r < 4} they are
indistinguishable from one another except by the row-0 value (their
weight d, printed per row)."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "comb_receiver.png")

n, D = 16, 4
DIVS = [1, 2, 4, 8, 16]
TOL = 1e-8

rows = []
for d in DIVS:
    f = np.zeros(n)
    f[::n // d] = 1.0
    fh = np.fft.fft(f)
    pos = np.flatnonzero(f).tolist()
    spec = np.flatnonzero(np.abs(fh) > TOL * np.abs(fh).max()).tolist()
    assert pos == list(range(0, n, n // d))
    assert spec == list(range(0, n, d))            # exact dual comb
    inwin = [r for r in spec if r < D]
    rows.append((d, pos, spec, inwin))

# banked cross-check drawn from the existing suite: the honest codeword's
# untwisted spectral support is exactly the band {0,1,2,3} (gauge_orbits
# gate) -- reproduced here so the window convention matches that figure.
zeta = np.exp(2j * np.pi / n)
fcoef = np.array([2.0, 1.0, 3.0, 1.0])
w = np.array([sum(fcoef[k] * zeta ** (k * x) for k in range(D))
              for x in range(n)])
wsp = np.abs(np.fft.fft(w)) ** 2
assert (wsp > 1e-9 * wsp.max()).nonzero()[0].tolist() == [0, 1, 2, 3]

# ------------------------------------------------------------- fixed layout
fig = plt.figure(figsize=(12.8, 3.9))
axp = fig.add_axes((0.055, 0.24, 0.385, 0.56))
axf = fig.add_axes((0.505, 0.24, 0.335, 0.56))
fig.suptitle("the tuned receiver: which comb spectra the band window "
             "{r < D}, D = 4 intersects  (n = 16, all divisors d | n)",
             y=0.97)

for ax in (axp, axf):
    ax.set_xlim(-0.5, n - 0.5)
    ax.set_ylim(len(DIVS) - 0.5, -0.5)
    ax.set_xticks(range(n))
    ax.set_yticks(range(len(DIVS)))
    ax.grid(False)
    ax.tick_params(labelsize=8)
axp.set_yticklabels([f"d = {d}" for d in DIVS])
axf.set_yticklabels([])

for i, (d, pos, spec, inwin) in enumerate(rows):
    for x in pos:
        axp.add_patch(plt.Rectangle((x - 0.42, i - 0.34), 0.84, 0.68,
                                    color=style.INK2, zorder=3))
    for r in spec:
        if r == 0:
            col = style.SEQ_550
        elif r < D:
            col = style.BLUE
        else:
            col = style.ORANGE
        axf.add_patch(plt.Rectangle((r - 0.42, i - 0.34), 0.84, 0.68,
                                    color=col, zorder=3))
    nondc = len(inwin) - 1
    axf.text(n - 0.1, i,
             f"window: {len(inwin)}/{len(spec)} rows "
             f"({nondc} non-DC)", fontsize=8, va="center",
             color=style.INK2, clip_on=False)

axf.axvspan(-0.5, D - 0.5, color=style.SEQ_100, alpha=0.45, zorder=1)
axf.axvline(D - 0.5, color=style.INK2, lw=1.2, ls="--", zorder=2)
axf.text(D - 0.3, len(DIVS) - 0.62, "window edge D = 4", fontsize=8.5,
         color=style.INK2, va="bottom", ha="left")

axp.set_xlabel("position x   (comb on μ_d = multiples of n/d)")
axf.set_xlabel("spectral row r   (support = multiples of d)")
axp.set_title("position support (weight = d)", fontsize=10)
axf.set_title("spectral support (window shaded)", fontsize=10)

handles = [plt.Rectangle((0, 0), 1, 1, color=style.SEQ_550),
           plt.Rectangle((0, 0), 1, 1, color=style.BLUE),
           plt.Rectangle((0, 0), 1, 1, color=style.ORANGE)]
fig.legend(handles, ["DC row r = 0 (every comb has it)",
                     "non-DC row inside the window",
                     "row outside the window"],
           loc="lower center", bbox_to_anchor=(0.5, 0.055), ncol=3,
           fontsize=8.4)

fig.text(0.5, 0.008,
         "d = 1, 2 place non-DC rows inside the window; d = 4, 8, 16 do "
         "not — inside {r < 4} those three are told apart only by the "
         "row-0 value (their weight d)",
         ha="center", fontsize=8.8, color=style.INK2)

fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
for d, pos, spec, inwin in rows:
    print(f"d={d:2d}: |supp f̂|={len(spec):2d}, window rows {inwin}, "
          f"non-DC in window: {len(inwin) - 1}")
