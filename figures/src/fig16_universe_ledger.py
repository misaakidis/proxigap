#!/usr/bin/env python3
"""universe_ledger.png -- THE UNIVERSE'S CONSERVATION LAW, EXACT AT
EVERY STEP.

The bookkeeping panel for the same (64,4) run as the film: R157's two
columns computed from the measured level sizes of the fold tower on the
uniform weight-4 ensemble (universe.tower64, exhaustive over all
C(64,4) = 635 376 configurations).  Left: the stacked budget --
ACCESSIBLE(k) + LEDGER(k) = log2 C(64,4) = 19.2773 bits at all seven
levels, drawn as bars against the constant line; the tower ends fully
erased (terminal ACCESSIBLE = 0.0000 bits; n = 2^6, so R170's two
hypotheses hold).  Right: the per-level erased bits,
LEDGER(k+1) - LEDGER(k), which sum to the whole book."""
import os
from math import log2

import numpy as np
import matplotlib.pyplot as plt
import style
import universe

style.apply()
OUT = os.path.join(universe.FIGDIR, "universe_ledger.png")

universe.validate_banked()
sizes = universe.tower64()["level_sizes"]
tot, acc, led = universe.book(sizes)
K = len(sizes)
inc = [led[k + 1] - led[k] for k in range(K - 1)]
assert abs(sum(inc) - tot) < 1e-9                         # increments sum to all
assert acc[-1] == 0.0                                     # complete erasure

fig, (axb, axi) = plt.subplots(
    1, 2, figsize=(11.4, 4.6), gridspec_kw={"width_ratios": [1.35, 1]})
fig.suptitle("the universe's book, (64,4): ACCESSIBLE(k) + LEDGER(k) = "
             "log₂ C(64,4) = %.4f bits, exact at every level (R157's "
             "columns, measured level sizes)" % tot, y=0.98)

ks = np.arange(K)
axb.bar(ks, acc, width=0.62, color=style.BLUE, label="ACCESSIBLE(k)")
axb.bar(ks, led, width=0.62, bottom=acc, color=style.ORANGE,
        label="LEDGER(k)")
axb.axhline(tot, color=style.INK, lw=1.2, ls="--")
axb.text(K - 0.55, tot + 0.25, f"log₂ C(64,4) = {tot:.4f} b (const)",
         ha="right", fontsize=8.5, color=style.INK)
for k in range(K):
    axb.text(k, acc[k] / 2, f"{acc[k]:.2f}", ha="center", va="center",
             fontsize=7.5, color="white" if acc[k] > 1.2 else style.INK)
    if led[k] > 1.2:
        axb.text(k, acc[k] + led[k] / 2, f"{led[k]:.2f}", ha="center",
                 va="center", fontsize=7.5, color="white")
axb.set_xticks(ks)
axb.set_xticklabels([f"k={k}\nm={64 >> k}\n{sizes[k]} obj" for k in ks],
                    fontsize=7.5)
axb.set_ylabel("bits")
axb.set_ylim(0, tot + 1.6)
axb.legend(loc="upper left", fontsize=8.5, ncol=2)
axb.set_title("the stacked budget: the two columns sum to the constant\n"
              "at every level; terminal ACCESSIBLE = 0.0000 b", fontsize=10)

axi.bar(np.arange(1, K), inc, width=0.6, color=style.AQUA)
for k, x in enumerate(inc, start=1):
    axi.text(k, x + 0.05, f"{x:.2f}", ha="center", fontsize=8,
             color=style.INK2)
axi.set_xticks(np.arange(1, K))
axi.set_xticklabels([f"tick {k}" for k in range(1, K)], fontsize=8)
axi.set_ylabel("bits erased on the tick")
axi.set_ylim(0, max(inc) + 0.6)
axi.set_title("per-level erased bits LEDGER(k+1) − LEDGER(k)\n"
              f"(sum = {sum(inc):.4f} b = the whole book)", fontsize=10)

fig.tight_layout(rect=(0, 0, 1, 0.90))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
print("level sizes:", sizes)
print("ACCESSIBLE:", [round(a, 4) for a in acc])
print("LEDGER    :", [round(l, 4) for l in led])
print("increments:", [round(x, 4) for x in inc], "sum", round(sum(inc), 4))
