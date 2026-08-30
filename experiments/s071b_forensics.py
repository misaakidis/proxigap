#!/usr/bin/env python3
"""S075 forensics: pin the S069/S070 discrepancy.

Findings to establish:
 (1) containment violations (ring-absorbable at Z, fold NOT absorbed at Y):
     do they occur on kernel BASIS vectors, or only on span combinations?
 (2) violators are rho-orthogonal (sanity: ring-absorbable forces digit0 = 0);
 (3) violation states vs coverage-failing states (overlap?);
 (4) basis-only layer census (compare S069/S070's 12,032 / 8,960 / 12,288);
 (5) one explicit minimal counterexample, printed in full.
"""
import random
from collections import defaultdict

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


def par(a, b):
    return bin(a & b).count("1") & 1


def foldv2(v, h):
    H2 = h // 2
    return (v & MASK(H2)) ^ (v >> H2)


random.seed(75)
cnt = defaultdict(int)
example = None
viol_states = set()
for H, Z in state_iter():
    if H < 8:
        continue
    cols, R, Q1, c = bands(Z, H)
    if any(x % 2 for x in c):
        continue
    bP = span_basis(cols)
    if not in_span(bP, Q1):
        continue
    H2 = H // 2
    n = len(Z)
    Yb = [a % H2 for a in Z]
    e1Z = 0
    for a in Z:
        e1Z ^= 1 << a
    e2Z = 0
    for i in range(n):
        for j in range(i + 1, n):
            e2Z ^= 1 << ((Z[i] + Z[j]) % H)
    e1Y = 0
    for a in Yb:
        e1Y ^= 1 << a
    e2Y = 0
    for i in range(n):
        for j in range(i + 1, n):
            e2Y ^= 1 << ((Yb[i] + Yb[j]) % H2)
    PsiZ = lambda x: f2mul(e2Z, x, H) ^ f2mul(e1Z, subk(x, 2, H), H) ^ subk(x, 3, H)
    PsiY = lambda x: f2mul(e2Y, x, H2) ^ f2mul(e1Y, subk(x, 2, H2), H2) ^ subk(x, 3, H2)
    ringZ = span_basis([PsiZ(1 << v) for v in range(H)])
    occCols = span_basis([PsiY(1 << u) for u in sorted(set(Yb))])
    # rho: middle-band incidence parity per index
    rho = 0
    mcnt = [0] * n
    for (i, j, l) in it.combinations(range(n), 3):
        if (Z[i] + Z[j] + Z[l]) // H == 1:
            mcnt[i] += 1
            mcnt[j] += 1
            mcnt[l] += 1
    for i in range(n):
        if mcnt[i] & 1:
            rho |= 1 << i

    def Rxor(kmask):
        out = 0
        for i in range(n):
            if (kmask >> i) & 1:
                out ^= R[i]
        return out

    kb = span_basis(kernel_basis(cols, n))
    if not kb:
        continue
    if len(kb) <= 12:
        pop = []
        for bits in range(1, 1 << len(kb)):
            v = 0
            for idx in range(len(kb)):
                if (bits >> idx) & 1:
                    v ^= kb[idx]
            pop.append(v)
    else:
        pop = list(kb)
        for _ in range(4096):
            v = 0
            for b in kb:
                if random.getrandbits(1):
                    v ^= b
            pop.append(v)
        pop = [v for v in pop if v]
    basis_set = set(kb)
    for k in pop:
        if not (bin(k).count("1") & 1):
            continue
        Rk = Rxor(k)
        F = foldv2(Rk, H)
        ringabs = in_span(ringZ, Rk)
        Fabs = in_span(occCols, F)
        isb = k in basis_set
        if isb:
            layer = 1 if not Fabs else (3 if ringabs else 2)
            cnt[f"basis layer{layer}"] += 1
        if ringabs and not Fabs:
            cnt["violations (span)"] += 1
            viol_states.add((H, tuple(Z)))
            if isb:
                cnt["violations on BASIS vectors"] += 1
            if par(rho, k):
                cnt["violator with <rho,k>=1 ?!"] += 1
            if example is None or (H, bin(k).count("1")) < (example[0], bin(example[2]).count("1")):
                example = (H, tuple(Z), k)

print(dict(cnt))
print("violation states:", len(viol_states))
if example:
    H, Zt, k = example
    print(f"minimal example: H={H} Z={Zt} k={bin(k)} |k|={bin(k).count('1')}")
