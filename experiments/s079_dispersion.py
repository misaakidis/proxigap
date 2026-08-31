#!/usr/bin/env python3
"""S079: the dispersion / band-structure scout for the survival law.

Dictionary: D(Z) = allowed bands (image depths), G(Z) = band gaps, the three
operator channels = three dispersion relations:
  channel (e2+1):  v -> v(e2+1) + v      (linear shift)
  channel e1*F:    v -> v(e1) + 2v       (Frobenius doubling)
  channel c=s3+1:  y^j -> depth 2^{v2(j)+1}   (pure 2-power supply)  [assert]
Survival law = odd moves always radiate into a band gap.

Measured:
 (a) [assert] the coboundary 2-power law: v(c(y^j)) = 2^{v2(j)+1} for all j
     with 2^{v2(j)+1} < H (record the wrap cases);
 (b) the depth spectrum of windings: histogram of v(R_Zk) mod 8 for odd k,
     split by rho-orthogonality and absorbed (v in D) vs gap (v in G);
 (c) the odd-depth law recheck: absorbed odd depths (expect none);
 (d) D(Z) parity/mod-8 histogram; state constants v(e2+1), v(e1);
 (e) band-edge data: (absorbed depth d, v(e2+1), v(e1)) triples, top counts;
 (f) digit1 of rho-orthogonal windings (is the depth-1 digit ever set?).
"""
import random
from collections import defaultdict, Counter

exec(open("experiments/s052_gap_coordinates.py").read().split("tally = ")[0])
import itertools as it


def MASK(h):
    return (1 << h) - 1


def rot(u, s, h):
    s %= h
    if not s:
        return u
    return ((u << s) | (u >> (h - s))) & MASK(h)


def f2mul(u, v, h):
    out = 0
    s = 0
    while v:
        if v & 1:
            out ^= rot(u, s, h)
        v >>= 1
        s += 1
    return out


def subk(f, k, h):
    out = 0
    for s in range(h):
        if (f >> s) & 1:
            out ^= 1 << ((s * k) % h)
    return out


def vdepth(vec, h):
    if vec == 0:
        return None
    d = digits(vec, h)
    return (d & -d).bit_length() - 1


def v2(j):
    return (j & -j).bit_length() - 1


random.seed(79)
cnt = defaultdict(int)
edge = Counter()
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
    e1 = 0
    for a in Z:
        e1 ^= 1 << a
    e2 = 0
    for i in range(n):
        for j in range(i + 1, n):
            e2 ^= 1 << ((Z[i] + Z[j]) % H)
    # (a) coboundary 2-power law
    for j in range(1, H):
        cj = subk(1 << j, 3, H) ^ (1 << j)
        pred = 1 << (v2(j) + 1)
        if pred < H:
            assert vdepth(cj, H) == pred, ("c-law", H, j)
            cnt["c-law asserted"] += 1
        else:
            cnt["c-law wrap (2^{v2+1} >= H)"] += 1
    ve2p1 = vdepth(e2 ^ 1, H)
    ve1 = vdepth(e1, H)
    cnt["states"] += 1
    # D(Z) profile
    AZ = [cols[i] for i in range(n)]
    eb = echelon_by_depth([digits(x, H) for x in AZ if x])
    D = sorted((b & -b).bit_length() - 1 for b in eb)
    for d in D:
        cnt[f"D depth mod2={d % 2}"] += 1
        cnt[f"D depth mod8={d % 8}"] += 1
    Dset = set(D)
    # rho for level-0
    rho = 0
    for (i, j, l) in it.combinations(range(n), 3):
        if (Z[i] + Z[j] + Z[l]) // H == 1:
            rho ^= (1 << i) | (1 << j) | (1 << l)
    kb = span_basis(kernel_basis(cols, n))
    if not kb:
        continue
    if len(kb) <= 11:
        pop = []
        for bits in range(1, 1 << len(kb)):
            v = 0
            for idx in range(len(kb)):
                if (bits >> idx) & 1:
                    v ^= kb[idx]
            pop.append(v)
    else:
        pop = list(kb)
        for _ in range(2048):
            v = 0
            for b in kb:
                if random.getrandbits(1):
                    v ^= b
            pop.append(v)
        pop = [v for v in pop if v]
    for k in pop:
        if not (bin(k).count("1") & 1):
            continue
        Rk = 0
        for i in range(n):
            if (k >> i) & 1:
                Rk ^= R[i]
        if Rk == 0:
            cnt["winding ZERO (odd k)"] += 1
            continue
        dR = digits(Rk, H)
        v = (dR & -dR).bit_length() - 1
        rho0 = bin(rho & k).count("1") % 2 == 0
        absorbed = v in Dset
        cnt[f"v mod8={v % 8} {'abs' if absorbed else 'gap'} rho{'0' if rho0 else '1'}"] += 1
        if absorbed and (v % 2 == 1):
            cnt["ODD-DEPTH-LAW VIOLATION"] += 1
        if rho0:
            cnt[f"rho-orth digit1={'1' if (dR >> 1) & 1 else '0'}"] += 1
            if absorbed:
                edge[(v, ve2p1, ve1)] += 1

print(dict(cnt))
print("band-edge (absorbed depth, v(e2+1), v(e1)) top:", edge.most_common(14))
