#!/usr/bin/env python3
"""ck_flat.png -- C(k) IS A FOLD-INVARIANT (2-power cells).

r231's coherence curve, machinery mirrored verbatim: ensemble = uniform
over t-subsets of Z/n; fold(c)(y) = c(y) + c(y + m/2); at level k the
object is fold^k(c) on Z/(n/2^k), split into halves L_k = first half,
R_k = second half (r231 splits cur[:m//2] / cur[m//2:], which at odd m is
asymmetric -- the variant the existing script uses);

    C(k) = I(L_k ; R_k) = H(L_k) + H(R_k) - H(L_k, R_k)   [bits],

exact joint distribution over all C(n,t) subsets.  Cells (8,4), (16,8),
(16,6), (12,6); the 12-cell's fold tower halts at domain 3 (odd)."""
import os
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, log2

import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "ck_flat.png")


def fold_vec(vec):
    m = len(vec)
    h = m // 2
    return tuple(vec[y] + vec[y + h] for y in range(h))


def entropy(counter, total):
    h = 0.0
    for v in counter.values():
        p = v / total
        h -= p * log2(p)
    return h


def coherence_curve(n, t):
    """r231's coherence_curve, verbatim logic."""
    subsets = list(combinations(range(n), t))
    total = len(subsets)
    levels_L = defaultdict(Counter)
    levels_R = defaultdict(Counter)
    levels_LR = defaultdict(Counter)
    for s in subsets:
        ss = set(s)
        vec = tuple(1 if i in ss else 0 for i in range(n))
        m, k, cur = n, 0, vec
        while m >= 2:
            half = m // 2
            L, R = cur[:half], cur[half:]
            levels_L[k][L] += 1
            levels_R[k][R] += 1
            levels_LR[k][(L, R)] += 1
            cur = fold_vec(cur)
            m = half
            k += 1
    out = []
    for k in range(max(levels_L) + 1):
        HL = entropy(levels_L[k], total)
        HR = entropy(levels_R[k], total)
        HLR = entropy(levels_LR[k], total)
        out.append((k, HL + HR - HLR))
    return out


CELLS = [(8, 4), (16, 8), (16, 6), (12, 6)]
COLS = {(8, 4): style.BLUE, (16, 8): style.ORANGE, (16, 6): style.AQUA,
        (12, 6): style.MAGENTA}

fig, ax = plt.subplots(figsize=(7.8, 5.0))
for (n, t) in CELLS:
    curve = coherence_curve(n, t)
    ks = [k for k, _ in curve]
    cs = [c for _, c in curve]
    print(f"(n={n},t={t}): C(k) = {[round(c, 4) for c in cs]}")
    lab = f"(n,t) = ({n},{t})"
    if n & (n - 1):
        lab += "  — non-2-power, tower halts at domain 3"
    ax.plot(ks, cs, marker="o", ms=5.5, lw=1.8, color=COLS[(n, t)],
            label=lab)
    for k, c in zip(ks, cs):
        ax.annotate(f"{c:.3f}", (k, c), textcoords="offset points",
                    xytext=(7, 6), fontsize=7.5, color=COLS[(n, t)])
# mark the (12,6) halt
c12 = coherence_curve(12, 6)
ax.plot([c12[-1][0]], [c12[-1][1]], marker="s", ms=11, mfc="none",
        mec=style.MAGENTA, mew=1.6)
ax.annotate("drop at the tower halt:\ndomain 3 is odd — no further\n"
            "symmetric fold exists",
            xy=(c12[-1][0], c12[-1][1]), xytext=(2.35, 1.82),
            fontsize=8.5, color=style.INK2,
            arrowprops=dict(arrowstyle="->", color=style.MUTED, lw=1.0))
ax.set_xlabel("fold level k   (domain size n / 2$^k$)")
ax.set_ylabel("C(k) = I(L$_k$ ; R$_k$)   [bits]")
ax.set_xticks(range(0, 4))
ax.set_title("between-halves mutual information under successive folds\n"
             "(uniform weight-t ensemble, exact joint distributions)")
ax.set_ylim(1.55, 2.16)
ax.legend(loc="lower left", fontsize=8.5)

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
