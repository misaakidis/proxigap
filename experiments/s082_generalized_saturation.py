#!/usr/bin/env python3
"""S082: the generalized saturation law and the emission-line skeleton.

 (T0) sieve-freeness: the triple-run reduction (rho_7 etc. reduce) on RANDOM
      multisets -- no sieve, no phase. If it holds, the selection rules are
      pure carry arithmetic (theorems about addition, not about members).
 (T1) parametricity in j: for 5-subsets (carry in {0..4}, 5 states), the
      prediction is: 3-runs (d=7) do NOT universally reduce, 4-runs (d=15)
      DO -- the saturation window grows with the carry-state count.
 (T2) emission quantization: on lemma-scope states, is the parity functional
      realized by gap coordinates on the SKELETON (2-power gap depths +
      first-octave gaps), rather than arbitrary gaps?
"""
import random
from collections import defaultdict

exec(open("experiments/s052_gap_coordinates.py").read().split("tally = ")[0])
import itertools as it


def spanb(gens):
    basis = []
    for v in gens:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return basis


def member(basis, t):
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0


def build_j(Z, H, j):
    """rho_d (bit_kappa-weighted containment rows) and full class rows for j-subsets."""
    n = len(Z)
    rho = [0] * H
    Nfull = [0] * H
    for comb in it.combinations(range(n), j):
        sig = sum(Z[i] for i in comb)
        s = sig % H
        odd_carry = (sig // H) & 1  # bit_kappa of the integer sum
        mask = 0
        for i in comb:
            mask |= 1 << i
        for d in range(H):
            if (s & d) == d:
                if odd_carry:
                    rho[d] ^= mask
                Nfull[d] ^= mask
    return rho, Nfull


random.seed(82)
cnt = defaultdict(int)

# ---- T0 + T1 on random multisets (no sieve, no phase) ----
for trial in range(140):
    H = 8 if trial % 2 == 0 else 16
    n = random.choice([6, 8, 10]) if H == 8 else random.choice([8, 10, 12])
    Z = sorted(random.randrange(H) for _ in range(n))
    # j = 3
    rho3, N3 = build_j(Z, H, 3)
    b7 = spanb([rho3[d] for d in range(7)] + list(N3))
    cnt[f"T0 j=3 d=7 " + ("REDUCES" if member(b7, rho3[7]) else "FAILS")] += 1
    if H == 16:
        for d in (14, 15):
            bb = spanb([rho3[dd] for dd in range(d)] + list(N3))
            cnt[f"T0 j=3 d={d} " + ("REDUCES" if member(bb, rho3[d]) else "FAILS")] += 1
    # j = 5
    if n >= 6:
        rho5, N5 = build_j(Z, H, 5)
        b7_5 = spanb([rho5[d] for d in range(7)] + list(N5))
        cnt[f"T1 j=5 d=7 " + ("reduces" if member(b7_5, rho5[7]) else "FAILS(pred)")] += 1
        if H == 16:
            b15_5 = spanb([rho5[d] for d in range(15)] + list(N5))
            cnt[f"T1 j=5 d=15 " + ("REDUCES(pred)" if member(b15_5, rho5[15]) else "FAILS")] += 1
            # j=3 4-run contrast at same states: d=15 should also reduce (3-run subsumes)
            b15_3 = spanb([rho3[d] for d in range(15)] + list(N3))
            cnt[f"T0 j=3 d=15 " + ("REDUCES" if member(b15_3, rho3[15]) else "FAILS")] += 1

# ---- T2 on lemma-scope states: emission-line skeleton ----
for H, Z in state_iter():
    if H < 8:
        continue
    cols, R, Q1, c = bands(Z, H)
    if any(x % 2 for x in c):
        continue
    bP = span_basis(cols)
    if not in_span(bP, Q1):
        continue
    n = len(Z)
    kb = span_basis(kernel_basis(cols, n))
    if not kb or not any(bin(k).count("1") & 1 for k in kb):
        continue
    eb = echelon_by_depth([digits(cols[i], H) for i in range(n) if cols[i]])
    D = set((b & -b).bit_length() - 1 for b in eb)
    G = [d for d in range(H) if d not in D]
    # gap-coordinate functionals as k-row vectors: g_d(k) = digit_d(gap_reduce(digits(Rk)))
    # build per-basis-k the reduced digit vector, then rows over kernel space:
    # instead build functionals over index space: linear in k, so compute on basis of F2^n?
    # cheaper: represent functionals by their values on the kernel basis (bitmask over kb)
    def redvec(k):
        Rk = 0
        for i in range(n):
            if (k >> i) & 1:
                Rk ^= R[i]
        return gap_reduce(digits(Rk, H), eb)
    vals = [redvec(k) for k in kb]  # per kernel-basis vector
    m = len(kb)
    par_target = sum(((bin(kb[t]).count("1") & 1) << t) for t in range(m))
    def gapfun_row(d):
        return sum((((vals[t] >> d) & 1) << t) for t in range(m))
    all_rows = [gapfun_row(d) for d in G]
    skel_rows = [gapfun_row(d) for d in G if d == 0 or (d & (d - 1)) == 0 or d < 8]
    pure_rows = [gapfun_row(d) for d in G if d == 0 or (d & (d - 1)) == 0]
    cnt["T2 states"] += 1
    if member(spanb(all_rows), par_target):
        cnt["T2 parity in ALL gap rows"] += 1
        if member(spanb(skel_rows), par_target):
            cnt["T2 parity in SKELETON (2-powers + first octave)"] += 1
        if member(spanb(pure_rows), par_target):
            cnt["T2 parity in PURE 2-POWER gaps"] += 1
    else:
        cnt["T2 parity NOT in gap rows ?!"] += 1

print(dict(cnt))
