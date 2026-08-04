#!/usr/bin/env python3
"""shell_law.png -- THE CYCLOTOMIC-SHELL LAW.

For each sporadic difference delta, the accidental-zero count predicted by
char-0 cyclotomic divisibility alone (r226's shell law):

    count(delta) = sum over e in tau(delta) of |shell(e) \\ window|,
    tau(delta) = { e | n, e > 1 : Phi_e divides delta^ over Z }.

LEFT:  n = 16, cell (16,6,2,97), all 264 distinct sporadic differences --
       level sets {0:128, 1:16, 3:64, 4:32, 6:24}; 2 and 5 are holes
       (each bar labelled by its tau types).  Shell addends: Phi_2 -> 1,
       Phi_4 -> 2, Phi_8 -> 3.
RIGHT: n = 32, cell (32,8,2,193), support <= 12 (the builder's slice),
       3 036 064 sporadic differences -- the {2,5} holes are populated
       (tau = {4} and {2,8}/{4,8} exist here); 13 is the one unrealized
       subset sum below the char-0 ceiling 14.  Addends: Phi_2 -> 1,
       Phi_4 -> 2, Phi_8 -> 4, Phi_16 -> 7.

At n = 16 the shell-law counts equal the direct syndrome counts exactly
(0 mismatches, asserted in crystal.census16)."""
import os
from collections import Counter, defaultdict

import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "shell_law.png")

c16 = crystal.census16()
c32 = crystal.census32()

# tau composition per level at n = 16 (recomputed from the cached deltas)
sh16 = crystal.shells(16)
window = {1, 2}
tau_by_level = defaultdict(Counter)
for d in c16["sporadic_deltas"]:
    tt = crystal.tau_2power(tuple(d), 16)
    lvl = sum(len(sh16[e] - window) for e in tt)
    tau_by_level[lvl][tuple(sorted(tt))] += 1

fig, (axL, axR) = plt.subplots(1, 2, figsize=(11.8, 5.2))
fig.suptitle("the cyclotomic-shell law: accidental-zero counts are subset "
             "sums of shell addends", y=1.00)

# ------------------------------------------------------------------- n = 16
lv16 = {int(k): v for k, v in c16["shell_law"].items()}
xs = list(range(0, 7))
ys = [lv16.get(x, 0) for x in xs]
axL.bar(xs, ys, width=0.62, color=style.BLUE, zorder=3)
for x, y in zip(xs, ys):
    if y:
        taus = tau_by_level[x]
        lab = " / ".join("τ={" + ",".join(str(e) for e in k) + "}"
                         for k in sorted(taus)) or "τ=∅"
        lab = lab.replace("τ={}", "τ=∅")
        axL.text(x, y + 3, f"{y}\n{lab}", ha="center", va="bottom",
                 fontsize=7.5, color=style.INK2)
    else:
        axL.plot([x], [3], marker="x", ms=8, color=style.MUTED, mew=1.8,
                 zorder=3)
        axL.text(x, 8, "hole", ha="center", va="bottom", fontsize=8,
                 color=style.MUTED)
axL.set_xticks(xs)
axL.set_xlabel("accidental-zero count (char-0 shell law)")
axL.set_ylabel("distinct sporadic differences")
axL.set_ylim(0, 165)
axL.set_title("n = 16, cell (16,6,2,97) — 264 differences\n"
              "addends: Φ$_2$→1, Φ$_4$→2, Φ$_8$→3;  holes {2,5}")
axL.text(0.98, 0.97, "shell law = direct syndrome count:\n0 mismatches / 264",
         transform=axL.transAxes, ha="right", va="top", fontsize=8,
         color=style.INK2)

# ------------------------------------------------------------------- n = 32
lv32 = {int(k): v for k, v in c32["shell_law"].items()}
xs2 = list(range(0, 15))
ys2 = [lv32.get(x, 0) for x in xs2]
cols = [style.ORANGE if x in (2, 5) else style.BLUE for x in xs2]
axR.bar(xs2, ys2, width=0.66, color=cols, zorder=3)
axR.set_yscale("log")
axR.set_ylim(50, 1.1e7)
for x, y in zip(xs2, ys2):
    if y:
        axR.text(x, y * 1.25, str(y), ha="center", va="bottom", fontsize=6.6,
                 color=style.INK2, rotation=90)
    else:
        axR.plot([x], [70], marker="x", ms=8, color=style.MUTED, mew=1.8,
                 zorder=3)
        axR.text(x, 100, "hole", ha="center", va="bottom", fontsize=8,
                 color=style.MUTED, rotation=90)
axR.set_xticks(xs2)
axR.set_xlabel("accidental-zero count (char-0 shell law)")
axR.set_ylabel("distinct sporadic differences (log)")
axR.set_title("n = 32, cell (32,8,2,193), support ≤ 12 — 3 036 064 "
              "differences\naddends: Φ$_2$→1, Φ$_4$→2, Φ$_8$→4, Φ$_{16}$→7")
axR.bar([-10], [1], color=style.ORANGE,
        label="counts 2 and 5 — the n = 16 holes, populated here")
axR.plot([], [], marker="x", ls="none", color=style.MUTED, mew=1.8,
         label="unrealized subset sum")
axR.legend(loc="upper right", fontsize=8)
axR.set_xlim(-0.8, 14.8)

fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
