#!/usr/bin/env python3
"""S044: the absorption step, part 1 — the gamma discharge.

(1) fold(gamma) = gamma'(pi S)  [the shadow's own gamma]: three-line derivation
    (folded counts add two even numbers, so digit1 adds with zero meet), then
    machine-asserted on all 700 members + random all-even multisets.
(2) gamma-absorption structure: gamma' in im A'(pi S) is banked [M]; here we
    measure WHO absorbs — is gamma' absorbable using only columns of DOUBLED
    cells of the shadow (the twin law guarantees at least one)? Minimal
    absorber weight; whether the doubled-cell restriction suffices.
(3) The decomposition: E(h) <=> fold(Q) not-in im A' GIVEN gamma' in im A' —
    re-verify the equivalence member-by-member (belt and braces on top of the
    banked Tate-form checks).
"""
import itertools, random
from collections import defaultdict

rng = random.Random(44)

def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def span_basis(vs):
    basis = []
    for v in vs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    return basis

def in_span(basis, t):
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def slot_system(pos, h):
    N = len(pos)
    cols = [0] * N
    Q = 0
    c = [0] * h
    for i, j, k in itertools.combinations(range(N), 3):
        sig = pos[i] + pos[j] + pos[k]
        s = sig % h
        c[s] += 1
        if (sig // h) & 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    gamma = sum(1 << s for s in range(h) if (c[s] // 2) & 1)
    return cols, Q, gamma, c

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        c = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            c[(i + j + k) % h] += 1
        if all(x % 2 == 0 for x in c):
            out.append(tuple(S))
    return out

def solve_affine(cols, target):
    """One solution x (as index set) of sum_i x_i cols[i] = target, or None."""
    basis = []
    for i, v in enumerate(cols):
        tag = 1 << i
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv; tag ^= bt
        if v:
            basis.append((v, tag)); basis.sort(reverse=True)
    t, tag = target, 0
    for bv, bt in basis:
        if t ^ bv < t:
            t ^= bv; tag ^= bt
    return tag if t == 0 else None

mem = {8: censusN(8), 16: censusN(16), 32: load32()}
fails = defaultdict(int)

print("== (1) fold(gamma) = gamma'(shadow), members + random all-even multisets ==")
for h in (8, 16, 32):
    H = h // 2
    for S in mem[h]:
        S = list(S)
        _, _, gamma, c = slot_system(S, h)
        shadow = [a % H for a in S]
        _, _, gammaP, cP = slot_system(shadow, H)
        chk = all(cP[t] == c[t] + c[t + H] for t in range(H))
        if not chk:
            fails["(1) count-fold"] += 1
        if foldv(gamma, h) != gammaP:
            fails["(1) fold(gamma)=gamma'"] += 1
# random all-even multisets at small h (search)
found = 0
for _ in range(30000):
    h = 8
    H = 4
    Z = sorted(rng.randrange(h) for _ in range(rng.choice([4, 6, 8])))
    _, _, g, c = slot_system(Z, h)
    if any(x % 2 for x in c):
        continue
    found += 1
    shadow = [a % H for a in Z]
    _, _, gP, cP = slot_system(shadow, H)
    if foldv(g, h) != gP:
        fails["(1) random multiset"] += 1
print(f"   failures: {dict(fails) or 'none'} (random all-even multisets found: {found})")

print("== (2) who absorbs gamma'? ==")
for h in (8, 16, 32):
    H = h // 2
    stats = defaultdict(int)
    for S in mem[h]:
        S = list(S)
        shadow = [a % H for a in S]
        colsP, QP, gammaP, cP = slot_system(shadow, H)
        multi = defaultdict(int)
        for t in shadow:
            multi[t] += 1
        dbl_idx = [i for i, t in enumerate(shadow) if multi[t] >= 2]
        # absorbable at all?
        x = solve_affine(colsP, gammaP)
        stats["absorbable"] += x is not None
        if gammaP == 0:
            stats["gamma'=0"] += 1
            continue
        # absorbable by doubled-cell columns only?
        xd = solve_affine([colsP[i] for i in dbl_idx], gammaP)
        stats["by doubled cells only"] += xd is not None
        # absorbable by a single column?
        stats["single column"] += any(colsP[i] == gammaP for i in range(len(colsP)))
    print(f" h={h}: {dict(stats)} / {len(mem[h])}")

print("== (3) the decomposition: E <=> fold(Q) escape, given gamma-absorption ==")
for h in (8, 16, 32):
    H = h // 2
    bad = 0
    for S in mem[h]:
        S = list(S)
        cols, Q, gamma, c = slot_system(S, h)
        F = gamma ^ Q
        fb = span_basis([foldv(v, h) for v in cols])
        eF = not in_span(fb, foldv(F, h))
        eQ = not in_span(fb, foldv(Q, h))
        gabs = in_span(fb, foldv(gamma, h))
        if not gabs:
            bad += 1
        if gabs and (eF != eQ):
            bad += 1
    print(f" h={h}: decomposition violations: {bad}")
