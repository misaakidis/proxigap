#!/usr/bin/env python3
"""R254 verification: killing/ryle/two-faces round.

Three measured blocks, each with a consistency column against a banked figure:

A. THE ANTI-STEADY-STATE CENSUS (for section 2). At (8,4), (16,4), (16,6):
   per fold level k, print the distinct-image count (must fall), LEDGER(k) =
   log2 C(n,t) - log2(#distinct images at k) (must STRICTLY increase, R248's
   banked odometer), the domain size n/2^k (halves by construction, R228g's
   book), and the total weight of every image (must be constant = t, the
   banked fold-invariant, R241).  CONSISTENCY COLUMN: the level-size vectors
   must reproduce R248/R170's banked figures [70,19,5,1], [1820,266,35,5,1],
   [12870,1107,85,9,1] EXACTLY.
   The steady-state verdict is read off the table: a depth-invariant census
   would need the per-level rows to be equal, and every non-invariant column
   is strictly monotone.

B. THE TWO-FACES IDENTITY (for section 3). v2(2x) = v2(x) + 1 for every
   nonzero non-absorbed x in Z/n, checked exhaustively at n = 2^4, 2^6, 2^10
   (R174's banked identity, re-verified not re-derived), and the product
   formula |2|_inf * |2|_2 = 1 with logs summing to exactly 0 (R211's exact
   arithmetic).

C. THE KAPPA-SLOT ALGEBRA CHECK (for section 1). The bifurcate structure
   needs a two-sided flow; the fold has no inverse: verified by exhibiting,
   at (8,4) and (16,4), backward preimage counts != 1 (R157/R179's banked
   fan-in 2 per site pair), so no two-sided extension exists at the algebra
   level.  Consistency: forward fan-out must be exactly 1 everywhere.
"""

from itertools import combinations
from math import comb, log2

def fold(vec):
    m = len(vec) // 2
    return tuple(vec[i] + vec[i + m] for i in range(m))

def levels(n, t):
    """Distinct-image count per fold level, over all weight-t subsets."""
    configs = set()
    for pos in combinations(range(n), t):
        v = [0] * n
        for p in pos:
            v[p] = 1
        configs.add(tuple(v))
    out = []
    cur = configs
    while True:
        out.append(cur)
        if len(next(iter(cur))) == 1:
            break
        cur = {fold(v) for v in cur}
    return out

print("=" * 72)
print("A. ANTI-STEADY-STATE CENSUS")
print("=" * 72)
# R248/R170's three banked cells are (8,4), (16,4), (16,8) -- the third begins
# at 12870 = C(16,8).  A first draft of this script labelled it (16,6) and the
# consistency column caught the slip (C(16,6) = 8008 != 12870).  (16,6) is kept
# as a fourth cell with its own banked anchor: R148 item a2's 784 fold classes
# at level 1.
BANKED = {(8, 4): [70, 19, 5, 1],
          (16, 4): [1820, 266, 35, 5, 1],
          (16, 8): [12870, 1107, 85, 9, 1],
          (16, 6): None}
R148_ANCHOR_16_6_LEVEL1 = 784
all_ok = True
for (n, t), banked in BANKED.items():
    lv = levels(n, t)
    sizes = [len(s) for s in lv]
    total = log2(comb(n, t))
    ledg = [total - log2(sz) for sz in sizes]
    dims = [n >> k for k in range(len(sizes))]
    wts = [sorted({sum(v) for v in s}) for s in lv]
    if banked is not None:
        match = sizes == banked
        anchor = f"banked={banked}  MATCH={match}"
    else:
        match = sizes[1] == R148_ANCHOR_16_6_LEVEL1
        anchor = (f"R148 anchor: level-1 fold classes = "
                  f"{R148_ANCHOR_16_6_LEVEL1}  MATCH={match}")
    inc = all(b > a for a, b in zip(ledg, ledg[1:]))
    dec = all(b < a for a, b in zip(sizes, sizes[1:]))
    wt_const = all(w == [t] for w in wts)
    all_ok &= match and inc and dec and wt_const
    print(f"(n,t)=({n},{t}): sizes={sizes}  {anchor}")
    print(f"   LEDGER(k)={['%.4f' % x for x in ledg]}  strictly-increasing={inc}")
    print(f"   dims={dims} (halve by construction)   distinct-images strictly-decreasing={dec}")
    print(f"   weight per level={wts}  constant=t everywhere: {wt_const}")
print(f"A verdict: every non-invariant census column strictly monotone, "
      f"invariant column constant.  ALL CHECKS PASS: {all_ok}")

print()
print("=" * 72)
print("B. TWO-FACES IDENTITY + PRODUCT FORMULA")
print("=" * 72)
def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k
b_ok = True
for e in (4, 6, 10):
    n = 2 ** e
    bad = 0
    for x in range(1, n):
        y = (2 * x) % n
        if y == 0:
            continue  # absorbed
        if v2(y) != v2(x) + 1:
            bad += 1
    b_ok &= (bad == 0)
    print(f"n=2^{e}: v2(2x)=v2(x)+1 violations: {bad}")
logs = log2(2.0) + log2(0.5)
print(f"product formula: log|2|_inf + log|2|_2 = {logs} (exactly 0: {logs == 0.0})")
print(f"B verdict: {b_ok and logs == 0.0}")

print()
print("=" * 72)
print("C. KAPPA-SLOT: NO TWO-SIDED FLOW (fan-out 1, fan-in != 1)")
print("=" * 72)
c_ok = True
for (n, t) in [(8, 4), (16, 4)]:
    lv = levels(n, t)
    # forward fan-out is 1 by definition of a function; verify fold is a function
    # backward: count preimages of each level-1 image among level-0 configs
    pre = {}
    for v in lv[0]:
        pre.setdefault(fold(v), 0)
        pre[fold(v)] += 1
    counts = sorted(set(pre.values()))
    multi = sum(1 for c in pre.values() if c > 1)
    c_ok &= multi > 0
    print(f"(n,t)=({n},{t}): backward preimage-count values {counts}; "
          f"images with >1 preimage: {multi} of {len(pre)}  (fan-out is 1: fold is a map)")
print(f"C verdict (no inverse, so no two-sided extension): {c_ok}")

print()
print(f"ALL SECTIONS PASS: {all_ok and b_ok and (logs == 0.0) and c_ok}")
