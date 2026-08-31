#!/usr/bin/env python3
"""S080: hunt the explicit identity behind the spectral exclusion.

Claim (functional form of v(Rk) mod 8 not in {6,7}):
    rho_6, rho_7  in  span{rho_0..rho_5} + rowspace(A'(Z))
where rho_d(i) = #{middle-band triples through i with class containing d} mod 2
and A' rows are the per-class incidence rows (their digit transforms N_d --
all-band containment counts -- span the same space).

Measured per state (all sieve+phase, H in {8,16}):
 (1) membership of rho_6 and rho_7 (expect YES everywhere -- the exclusion);
 (2) the shape of the representation: which rho_d (d<6) coefficients appear,
     and which digit-rows N_d are used (solve with tags; histogram patterns);
 (3) contrast: membership of rho_12 (bits 2,3 -- expected NO in general,
     since absorbed depth 12 occurs);
 (4) the image-side companion: does span(A'-digit rows) avoid depth 3 --
     i.e. is N_3 in span{N_d: d<3} + ... (records the D-misses-3 law's shape).
"""
import random
from collections import defaultdict, Counter

exec(open("experiments/s052_gap_coordinates.py").read().split("tally = ")[0])
import itertools as it


def solve_with_tags(gens, target, m):
    """gens: list of (vec, tagidx). Return set of tagidx used, or None."""
    basis = []
    for v, t in gens:
        tt = 1 << t
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv
                tt ^= bt
        if v:
            basis.append((v, tt))
            basis.sort(reverse=True)
    v, tt = target, 0
    for bv, bt in basis:
        if v ^ bv < v:
            v ^= bv
            tt ^= bt
    return tt if v == 0 else None


random.seed(80)
cnt = defaultdict(int)
pat6 = Counter()
pat7 = Counter()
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
    # rho_d vectors over index space (bitmask over i)
    rho = [0] * 16
    Nrow = [0] * H  # digit rows of A' (all-band containment counts)
    for (i, j, l) in it.combinations(range(n), 3):
        sig = Z[i] + Z[j] + Z[l]
        s = sig % H
        mid = (sig // H) == 1
        for d in range(16):
            if d < H and (s & d) == d:
                if mid and d < 16:
                    rho[d] ^= (1 << i) | (1 << j) | (1 << l)
        for d in range(H):
            if (s & d) == d:
                Nrow[d] ^= (1 << i) | (1 << j) | (1 << l)
    # wait: rho computed wrong -- fix: accumulate per-triple ONCE per d
    # (the loop above XORs the triple indicator, which is the mod-2 count: OK)
    cnt["states"] += 1
    # generators with tags: rho_0..rho_5 -> tags 0..5; N_d -> tags 16+d
    gens = [(rho[d], d) for d in range(6)] + [(Nrow[d], 16 + d) for d in range(H)]
    t6 = solve_with_tags(list(gens), rho[6], n)
    t7 = solve_with_tags(list(gens), rho[7], n)
    cnt["rho6 member" if t6 is not None else "rho6 NOT member"] += 1
    cnt["rho7 member" if t7 is not None else "rho7 NOT member"] += 1
    if t6 is not None:
        rpart = tuple(d for d in range(6) if (t6 >> d) & 1)
        npart = tuple(d for d in range(H) if (t6 >> (16 + d)) & 1)
        pat6[(rpart, npart)] += 1
    if t7 is not None:
        rpart = tuple(d for d in range(6) if (t7 >> d) & 1)
        npart = tuple(d for d in range(H) if (t7 >> (16 + d)) & 1)
        pat7[(rpart, npart)] += 1
    # contrast: rho_12
    if H > 12:
        t12 = solve_with_tags(list(gens) + [(rho[d], d) for d in range(6, 12)], rho[12], n)
        cnt["rho12 member(of <12)" if t12 is not None else "rho12 NOT member"] += 1

print(dict(cnt))
print("rho6 representation patterns (top 6):", pat6.most_common(6))
print("rho7 representation patterns (top 6):", pat7.most_common(6))
