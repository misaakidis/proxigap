#!/usr/bin/env python3
"""S078: the one-ruler theorems (2-adic framing).

In w-coordinates (w = 1+y) the class space is F2[w]/(w^H), fold = truncation
mod w^{H2}, and graded pieces are 1-dimensional. Asserted here (zero-failure):

 (D-lemma)  digit truncation: digits(fold v, H2) = digits(v, H) restricted to
            d < H2  (the w-expansion truncates cleanly);
 (T-herit)  depth-profile heredity: for V = im A'(Z) and V = im Psi_Z^ring,
            D(fold V) = D(V) cap [0, H2)   [fold(im A'(Z)) = im A'(Y),
            fold(im Psi_Z) = im Psi_Y by occupied equivariance];
            hence G(Y) = G(Z) cap [0, H2): THE GAP SEQUENCE IS HEREDITARY;
 (T-crit)   the truncation criterion: for every kernel move k,
            fold(R_Zk) in im A'(Y)  <=>  the gap coordinates of R_Zk at
            depths G(Z) cap [0,H2) all vanish (low-gap vanishing).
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


def foldv2(v, h):
    H2 = h // 2
    return (v & MASK(H2)) ^ (v >> H2)


def depth_profile(vecs, h):
    eb = echelon_by_depth([digits(v, h) for v in vecs if v])
    return set((b & -b).bit_length() - 1 for b in eb), eb


random.seed(78)
cnt = defaultdict(int)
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
    e1Z = e2Z = 0
    for a in Z:
        e1Z ^= 1 << a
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
    AZ = [PsiZ(1 << a) for a in sorted(set(Z))]
    AY = [PsiY(1 << ab) for ab in sorted(set(Yb))]
    ringZ = [PsiZ(1 << v) for v in range(H)]
    ringY = [PsiY(1 << v) for v in range(H2)]
    # (D-lemma)
    for _ in range(20):
        v = random.getrandbits(H)
        assert digits(foldv2(v, H), H2) == (digits(v, H) & MASK(H2)), ("D-lemma", H, Z)
    # (T-herit) for A' and for the ring image
    DZ, ebZ = depth_profile(AZ, H)
    DY, _ = depth_profile(AY, H2)
    assert DY == set(d for d in DZ if d < H2), ("herit-A", H, Z, DZ, DY)
    DrZ, _ = depth_profile(ringZ, H)
    DrY, _ = depth_profile(ringY, H2)
    assert DrY == set(d for d in DrZ if d < H2), ("herit-ring", H, Z)
    cnt["states"] += 1
    # (T-crit) on sampled kernel moves (all parities)
    GZlow = [d for d in range(H2) if d not in DZ]
    lowmask = 0
    for d in GZlow:
        lowmask |= 1 << d
    bAY = span_basis(AY)
    kb = span_basis(kernel_basis(cols, n))
    if not kb:
        continue
    checked = 0
    for _ in range(60):
        k = 0
        for b in kb:
            if random.getrandbits(1):
                k ^= b
        if not k:
            continue
        Rk = 0
        for i in range(n):
            if (k >> i) & 1:
                Rk ^= R[i]
        res = gap_reduce(digits(Rk, H), ebZ)
        crit = (res & lowmask) == 0
        direct = in_span(bAY, foldv2(Rk, H))
        assert crit == direct, ("T-crit", H, Z, k)
        checked += 1
        cnt["crit low-gaps vanish" if crit else "crit low-gap detected"] += 1
    cnt["moves checked"] += checked

print(dict(cnt))
print("ALL ASSERTS PASSED")
