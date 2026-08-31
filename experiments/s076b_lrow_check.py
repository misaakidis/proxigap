#!/usr/bin/env python3
"""S076b: verify (L-row), the k-free Fredholm equivalent of the occupied-shadow
absorber law, and census the joint-certificate spaces.

Joint certificates of the augmented system [Psi_Z(x) = R ; (pi x)|unocc(Y) = 0]:
pairs (mu, nu) with nu in ker Theta_Y^T and (Psi_Y^T mu + C^T nu)|_occ(Y) = 0
(derived via the [T] block equations; the fiber symmetry forces nu stationary).

(L-row): for every joint certificate lam = (mu,nu), the index vector
r_i = <lam, R[i]> lies in  rowspace(A') + span{ring-certificate r-vectors}.
This is equivalent to the occupied-shadow absorber law for ALL k in ker A'
(odd and even). Expected: PASS on the e1 != 0 stratum, failures on doubled.
Also censused: dim(joint) vs dim(pair-certs) + dim(occ-certs of Y).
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


def par(a, b):
    return bin(a & b).count("1") & 1


def foldv2(v, h):
    H2 = h // 2
    return (v & MASK(H2)) ^ (v >> H2)


def kernel_of_rows(rows, n):
    """kernel (as n-bit tags) of the map x -> (par(row, x))_rows."""
    basis = []
    kern = []
    for j in range(n):
        v = 0
        for i, rw in enumerate(rows):
            if (rw >> j) & 1:
                v |= 1 << i
        t = 1 << j
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv
                t ^= bt
        if v:
            basis.append((v, t))
            basis.sort(reverse=True)
        else:
            kern.append(t)
    return kern


def perp_rows(vecs, m):
    return kernel_of_rows([v for v in vecs if v], m)


random.seed(761)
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
    good = any(v % 2 for v in Counter(Z).values())
    tag = "e1!=0" if good else "doubled"
    Yb = [a % H2 for a in Z]
    bet = [a // H2 for a in Z]
    occY = sorted(set(Yb))
    e1Z = e2Z = 0
    for a in Z:
        e1Z ^= 1 << a
    for i in range(n):
        for j in range(i + 1, n):
            e2Z ^= 1 << ((Z[i] + Z[j]) % H)
    e1Y = b0 = b1 = 0
    for i in range(n):
        e1Y ^= 1 << Yb[i]
        if bet[i]:
            b1 ^= 1 << Yb[i]
        else:
            b0 ^= 1 << Yb[i]
    e2Y = ehat2 = 0
    for i in range(n):
        for j in range(i + 1, n):
            e2Y ^= 1 << ((Yb[i] + Yb[j]) % H2)
            ehat2 ^= 1 << (Yb[i] + Yb[j])
    e2wrap = ehat2 >> H2
    b0b1Y = f2mul(b0, b1, H2)
    PsiZ = lambda x: f2mul(e2Z, x, H) ^ f2mul(e1Z, subk(x, 2, H), H) ^ subk(x, 3, H)
    PsiY = lambda x: f2mul(e2Y, x, H2) ^ f2mul(e1Y, subk(x, 2, H2), H2) ^ subk(x, 3, H2)
    ThetaY = lambda x: f2mul(e2Y, x, H2) ^ subk(x, 3, H2)

    def Cmap(p):
        p2 = subk(p, 2, H2)
        return ((f2mul(e2Y, p, H) >> H2)
                ^ f2mul(e2wrap ^ b0b1Y, p, H2)
                ^ (f2mul(e1Y, p2, H) >> H2)
                ^ f2mul(b1, p2, H2)
                ^ f2mul(e1Y, subk(p, 2, H) >> H2, H2)
                ^ (subk(p, 3, H) >> H2))

    ringZcols = [PsiZ(1 << v) for v in range(H)]
    ringcerts = perp_rows(ringZcols, H)
    PsiYcols = [PsiY(1 << v) for v in range(H2)]
    CB = [Cmap(1 << v) for v in range(H2)]
    nuB = perp_rows([ThetaY(1 << j) for j in range(H2)], H2)
    # joint certs: unknowns (mu in F2^{H2}, coeffs c over nuB); equations at occ(Y)
    nnu = len(nuB)
    eqs = []
    for u in occY:
        row = 0
        for s in range(H2):
            if (PsiYcols[u] >> s) & 1:
                row |= 1 << s
        for j in range(nnu):
            if par(nuB[j], CB[u]):
                row |= 1 << (H2 + j)
        eqs.append(row)
    joint = kernel_of_rows(eqs, H2 + nnu)
    # census dims
    occcerts = perp_rows([PsiYcols[u] for u in occY], H2)
    paircerts = ringcerts  # ring certs of Z = pair certs (recursion [T])
    cnt[f"{tag} states"] += 1
    cnt[f"{tag} sum dim joint"] += len(joint)
    cnt[f"{tag} sum dim paircert"] += len(paircerts)
    cnt[f"{tag} sum dim occcertY"] += len(occcerts)
    # (L-row): r-vector membership
    rowsA = []
    for s in range(H):
        rw = 0
        for i in range(n):
            if (cols[i] >> s) & 1:
                rw |= 1 << i
        rowsA.append(rw)
    ringrows = []
    for lam in ringcerts:
        rw = 0
        for i in range(n):
            if par(lam, R[i]):
                rw |= 1 << i
        ringrows.append(rw)
    bTarget = span_basis(rowsA + ringrows)
    ok = True
    for t in joint:
        mu = t & MASK(H2)
        nu = 0
        for j in range(nnu):
            if (t >> (H2 + j)) & 1:
                nu ^= nuB[j]
        lamH = mu | ((mu ^ nu) << H2)
        rw = 0
        for i in range(n):
            if par(lamH, R[i]):
                rw |= 1 << i
        if not in_span(bTarget, rw):
            ok = False
            cnt[f"{tag} (L-row) FAILING joint-certs"] += 1
    cnt[f"{tag} (L-row) " + ("PASS" if ok else "FAIL")] += 1

print(dict(cnt))
