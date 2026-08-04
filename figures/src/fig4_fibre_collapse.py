#!/usr/bin/env python3
"""fibre_collapse.png -- THE HORIZON FORMULA'S OUTSIDE FACE.

Lambda_max(w) = the largest fibre of the width-w syndrome map (power-sum
rows j = 1..w over F_p) on t-subsets of Z/n -- the worst-case list size an
observer with a w-row budget cannot resolve.  Mirrors r148 A1's measurement
("Lambda_max by w"), extended in w until the collapse to 1.

Cells: (n=16, t=6, p=97) and (n=16, t=4, p=97).  Plotted as hidden bits
log2 Lambda_max(w); the collapse level (first w with Lambda_max = 1) is
marked."""
import math
import os
from collections import defaultdict
from itertools import combinations

import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "fibre_collapse.png")

n, p = 16, 97
z, POW = crystal.pow_table(n, p)

curves = {}
for t in (6, 4):
    dom = [pow(z, k, p) for k in range(n)]
    lam = []
    for w in range(1, n):
        fib = defaultdict(int)
        for M in combinations(range(n), t):
            fib[tuple(sum(pow(dom[x], j, p) for x in M) % p
                      for j in range(1, w + 1))] += 1
        lam.append(max(fib.values()))
        if lam[-1] == 1:
            break
    curves[t] = lam
    print(f"t={t}: Lambda_max(w) = {lam}")

fig, ax = plt.subplots(figsize=(7.6, 5.0))
for t, col in ((6, style.BLUE), (4, style.ORANGE)):
    lam = curves[t]
    ws = list(range(1, len(lam) + 1))
    bits = [math.log2(v) for v in lam]
    ax.plot(ws, bits, marker="o", ms=5, lw=1.8, color=col,
            label=f"t = {t}   (C(16,{t}) = {math.comb(16, t)} configurations)")
    for w, v, b in zip(ws, lam, bits):
        ax.annotate(str(v), (w, b), textcoords="offset points",
                    xytext=(6, 5), fontsize=8, color=col)
    wstar = lam.index(1) + 1
    ax.plot([wstar], [0], marker="o", ms=11, mfc="none", mec=col, mew=1.6)
wstars = {t: curves[t].index(1) + 1 for t in curves}
assert set(wstars.values()) == {4}, wstars
ax.annotate("collapse level: Λ$_{max}$(4) = 1 for both cells\n"
            "(log$_2$ Λ$_{max}$ hits 0 — the fibre is a single "
            "configuration)", xy=(3.97, 0.06), xytext=(1.6, 0.85),
            fontsize=9, color=style.INK2,
            arrowprops=dict(arrowstyle="->", color=style.MUTED, lw=1.0))
ax.axhline(0, color=style.BASELINE, lw=1.0)
ax.set_xlabel("syndrome window width w  (rows j = 1..w)")
ax.set_ylabel("hidden bits   log$_2$ Λ$_{max}$(w)")
ax.set_xticks(range(1, max(len(v) for v in curves.values()) + 1))
ax.set_title("Λ$_{max}$(w): the largest syndrome fibre vs window width, "
             "n = 16, p = 97\nevery added row shrinks the worst-case list; "
             "it reaches exactly 1")
ax.legend(loc="upper right")

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
