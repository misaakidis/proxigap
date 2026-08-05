#!/usr/bin/env python3
"""comb_resonance.png -- THE MEASURED MERGER STAIRCASE: death step =
v - v_2(j) = rho(delta) + 1 (the two dual 2-adic depths; feeds R257,
whose banked product is exactly this tie).

The banked merger schedule (R239): under the fold tower on Z/2^v a
difference dies at step k = v - v_2(delta).  Here delta is realized as a
PAIR of configurations and the death step is MEASURED, not asserted: the
death step of the pair (A, B) is the smallest k with
fold^k(1_A) = fold^k(1_B) (R159's fold, crystal.foldvec verbatim).

At n = 32 (v = 5), for every offset j = 1..31 two pair families are
measured:
  * elementary pairs  A = {0}, B = {j}          (31 pairs);
  * shifted weight-4 pairs  A = {0,1,3,7}, B = A + j   (31 pairs; A's DFT
    is checked zero-free first, so no spectral row is accidentally lost).

Both families land on the SAME exact staircase: death step = v - v_2(j),
0 mismatches over all 62 pairs.

The dual reading drawn on the top axis: the measured spectral 2-adic
depth rho(delta) = max{v_2(r) : r in supp delta^} satisfies death step =
rho + 1 for every pair (also 0 mismatches) -- for these pairs rho =
v - 1 - v_2(j).  The two depths run in OPPOSITE directions: deeper
offset dies sooner, deeper spectral content dies later.  The two limits
annotated: the pair with offset j = 16 (v_2 = 4) has delta^ supported on
the ODD rows only (rho = 0) and dies on the FIRST tick; the mu_8 comb
itself (spectral row 0 occupied) is measured nonzero at every level
k = 0..5 of the tower -- it never merges to zero, descending as a comb
(comb_tower.png shows the descent)."""
import os

import numpy as np
import matplotlib.pyplot as plt
import style
import crystal

style.apply()
OUT = os.path.join(crystal.FIGDIR, "comb_resonance.png")

n, v = 32, 5
TOL = 1e-8


def v2(x):
    w = 0
    while x % 2 == 0:
        x //= 2
        w += 1
    return w


def death_step(a, b):
    """smallest k >= 1 with fold^k(a) == fold^k(b); None if never
    (checked through the full tower, domain 1 included)."""
    for k in range(1, v + 1):
        a, b = crystal.foldvec(a), crystal.foldvec(b)
        if a == b:
            return k
    return None


def spectral_depth(delta):
    """max v_2(r) over supp delta^ (r = 0 counts as depth v)."""
    dh = np.fft.fft(np.asarray(delta, dtype=float))
    supp = np.flatnonzero(np.abs(dh) > TOL * np.abs(dh).max())
    return max((v if r == 0 else v2(int(r))) for r in supp)


def ind(S):
    return tuple(1 if x in S else 0 for x in range(n))


A4 = {0, 1, 3, 7}
a4h = np.fft.fft(np.asarray(ind(A4), dtype=float))
assert np.abs(a4h).min() > 1e-6            # zero-free spectrum: no row lost

elementary, shifted = [], []
mismatch_sched = mismatch_rho = 0
for j in range(1, n):
    w = v2(j)
    for fam, (A, B) in (("elem", ({0}, {j})),
                        ("shift", (A4, {(x + j) % n for x in A4}))):
        da, db = ind(A), ind(B)
        delta = tuple(x - y for x, y in zip(da, db))
        k = death_step(da, db)
        rho = spectral_depth(delta)
        assert k is not None
        mismatch_sched += (k != v - w)
        mismatch_rho += (k != rho + 1)
        (elementary if fam == "elem" else shifted).append((j, w, k, rho))
assert mismatch_sched == 0 and mismatch_rho == 0, \
    (mismatch_sched, mismatch_rho)

# the comb direction: fold^k of the mu_8 comb is nonzero at EVERY level
comb = ind(set(range(0, n, 4)))
ck, alive = comb, []
for k in range(v + 1):
    alive.append(any(ck))
    if len(ck) >= 2:
        ck = crystal.foldvec(ck)
assert all(alive)                          # never dies within the tower

staircase = {w: sorted({k for (j, ww, k, _) in elementary + shifted
                        if ww == w}) for w in range(v)}
assert all(len(ks) == 1 and ks[0] == v - w
           for w, ks in staircase.items())

# ------------------------------------------------------------------- layout
rng = np.random.default_rng(0)             # deterministic jitter
fig, ax = plt.subplots(figsize=(8.6, 6.0))

ax.step([w - 0.5 for w in range(v)] + [v - 0.5],
        [v - w for w in range(v)] + [1],
        where="post", color=style.BASELINE, lw=1.6, zorder=1,
        label="banked schedule:  death step = v − v₂(δ)  (R239)")
for (pts, col, mk, lab) in ((elementary, style.BLUE, "o",
                             "measured: elementary pairs {0} vs {j}"),
                            (shifted, style.ORANGE, "x",
                             "measured: shifted weight-4 pairs A vs A+j")):
    xs = [w + (0.13 if mk == "x" else -0.13) + rng.uniform(-0.05, 0.05)
          for (_, w, _, _) in pts]
    ys = [k for (_, _, k, _) in pts]
    ax.scatter(xs, ys, s=34, marker=mk, color=col, zorder=3, label=lab,
               alpha=0.85, linewidths=1.4)

# the comb direction, measured through the whole tower
ax.scatter([v + 0.35], [v + 0.9], marker="^", s=70, color=style.AQUA,
           zorder=3)
ax.annotate("comb direction (μ₈ comb, row 0 occupied):\nfold$^k$ ≠ 0 at "
            "every level k = 0..5 — never merges\nto zero; descends as a "
            "comb (comb_tower)",
            xy=(v + 0.28, v + 0.9), xytext=(2.55, 6.35), fontsize=8.5,
            color=style.INK2, va="top",
            arrowprops=dict(arrowstyle="->", color=style.MUTED, lw=1.0))
ax.annotate("offset j = 16 (v₂ = 4):  δ̂ lives on the ODD rows\nonly "
            "(spectral depth ρ = 0) — dies on the first tick",
            xy=(4, 1), xytext=(1.7, 1.6), fontsize=8.5, color=style.INK2,
            arrowprops=dict(arrowstyle="->", color=style.MUTED, lw=1.0))
ax.annotate("odd offset (v₂ = 0):  δ̂ reaches depth ρ = 4\n— survives all "
            "v = 5 steps", xy=(0, 5), xytext=(0.35, 4.35), fontsize=8.5,
            color=style.INK2,
            arrowprops=dict(arrowstyle="->", color=style.MUTED, lw=1.0))

ax.set_xticks(range(v))
ax.set_xlim(-0.6, v + 0.8)
ax.set_ylim(0.4, 6.9)
ax.set_yticks(range(1, 7))
ax.set_xlabel("offset 2-adic depth  v₂(j)   (δ = 1_A − 1_B, B = A + j)")
ax.set_ylabel("measured death step  (first k with fold$^k$1_A = fold$^k$1_B)")
sec = ax.secondary_xaxis("top")
sec.set_xticks(range(v))
sec.set_xticklabels([str(v - 1 - w) for w in range(v)])
sec.set_xlabel("measured spectral 2-adic depth  ρ(δ) = max v₂ over "
               "supp δ̂   (death step = ρ + 1)", fontsize=9)
ax.set_title("the measured merger staircase at n = 32 (v = 5):  all 62 "
             "pairs land exactly on death step = v − v₂(j) = ρ(δ) + 1  "
             "(0 mismatches)\ntwo dual 2-adic depths, opposite directions: "
             "deeper offset dies sooner — deeper spectral content dies "
             "later", fontsize=10.5)
ax.legend(loc="lower left", fontsize=8.2)

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
print("wrote", OUT)
print("staircase (v2 -> death step):", {w: ks[0]
                                        for w, ks in staircase.items()})
print("mismatches vs schedule / vs rho+1:", mismatch_sched, mismatch_rho)
print("comb alive at every level:", alive)
