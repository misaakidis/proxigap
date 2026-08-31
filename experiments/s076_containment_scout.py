#!/usr/bin/env python3
"""S076: scout for the containment mechanism on the e1 != 0 stratum.

The sharp form [derived]: containment at (Z -> Y) <=> every ring-absorbable
winding R_Zk admits an absorber x with (pi x)|_unocc(Y) = 0, i.e. an absorber
that is FIBER-BALANCED on doubly-unoccupied antipodal fibers ("occupied-shadow
absorber").  (pi x)_vbar = x_v + x_{v+H2}; unocc(Y) fibers have both positions
unoccupied at Z.

Measured here, per state:
 (A) the occupied-shadow absorber law: for every absorbable odd kernel k, the
     joint system  Psi_Z(x) = R_Zk  AND  (pi x)|_unocc(Y) = 0  is solvable;
 (B) contrast: same measurement on the doubled stratum (expect failures);
 (C) the k-free sufficient law "Q_Y = 0" (no phantom sector at the shadow):
     tally how often containment is trivial for this reason;
 (D) joint-certificate census: dim of {(lam, m): Psi_Z^T lam = pi^T m-tilde,
     m on unocc(Y)} with m != 0 forced content, and whether every such lam
     kills every achievable winding (the k-free equivalent of (A)).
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


def solvable(rows_rhs):
    """rows_rhs: list of (mask, rhsbit). Gaussian elimination; return consistency."""
    basis = []
    for m, r in rows_rhs:
        for bm, br in basis:
            if m ^ bm < m:
                m ^= bm
                r ^= br
        if m:
            basis.append((m, r))
            basis.sort(reverse=True)
        elif r:
            return False
    return True


def nullspace_pairs(colsA, colsB, nA, nB):
    """Kernel of [A | B]^T-style: pairs (lam over nA bits, m over nB bits) with
    sum lam_s colsA[s] ... -- implemented as kernel of the stacked matrix whose
    ROWS are indexed by unknown-space; here: find all (lam, m) with
    for every position v: <lam, colV_A(v)> + <m, colV_B(v)> = 0.
    colsA: per position v, the mask over lam-coords; colsB: mask over m-coords."""
    aug = [(colsA[v], colsB[v]) for v in range(len(colsA))]
    # kernel over (lam, m): treat (lam||m) as unknown vector; constraint rows are aug
    n = nA + nB
    rows = [a | (b << nA) for a, b in aug]
    # find kernel of the matrix with these ROWS (constraints), unknowns n bits
    aug2 = [(rows[i], None) for i in range(len(rows))]
    # standard kernel via column-tag elimination on transpose: unknowns e_j
    basis = []
    kern = []
    cols2 = []
    for j in range(n):
        v = 0
        for i, rw in enumerate(rows):
            if (rw >> j) & 1:
                v |= 1 << i
        cols2.append(v)
    tagged = [(cols2[j], 1 << j) for j in range(n)]
    for v, t in tagged:
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv
                t ^= bt
        if v:
            basis.append((v, t))
            basis.sort(reverse=True)
        else:
            kern.append(t)
    return kern  # each tag: low nA bits = lam, high nB bits = m


random.seed(76)
cnt = defaultdict(int)
badk = []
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
    mult = Counter(Z)
    good = any(v % 2 for v in mult.values())  # e1(Z) != 0
    tag = "e1!=0" if good else "doubled"
    Yb = [a % H2 for a in Z]
    occZ = set(Z)
    occY = set(Yb)
    unoccY = [vb for vb in range(H2) if vb not in occY]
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
    ringZcols = [PsiZ(1 << v) for v in range(H)]
    bR = span_basis(ringZcols)
    bRingY = span_basis([PsiY(1 << v) for v in range(H2)])
    bOccY = span_basis([PsiY(1 << u) for u in occY])
    # (C) phantom quotient of the shadow
    dimQY = len(bRingY) - len(bOccY)
    cnt[f"{tag} states"] += 1
    if dimQY == 0:
        cnt[f"{tag} states QY=0 (trivial containment)"] += 1
    # equation rows for the joint system: class rows + fiber rows
    class_rows = []
    for s in range(H):
        mrow = 0
        for j in range(H):
            if (ringZcols[j] >> s) & 1:
                mrow |= 1 << j
        class_rows.append(mrow)
    fiber_rows = [(1 << vb) | (1 << (vb + H2)) for vb in unoccY]

    def Rxor(kmask):
        out = 0
        for i in range(n):
            if (kmask >> i) & 1:
                out ^= R[i]
        return out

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
    state_ok = True
    for k in pop:
        if not (bin(k).count("1") & 1):
            continue
        Rk = Rxor(k)
        if not in_span(bR, Rk):
            continue
        cnt[f"{tag} absorbable odd k"] += 1
        rows = [(class_rows[s], (Rk >> s) & 1) for s in range(H)]
        rows += [(fr, 0) for fr in fiber_rows]
        if solvable(rows):
            cnt[f"{tag} occupied-shadow absorber EXISTS"] += 1
        else:
            cnt[f"{tag} occupied-shadow absorber FAILS"] += 1
            state_ok = False
            # is fold(Rk) nonetheless in im A'(Y)? (kernel-shadow correction case)
            if in_span(bOccY, foldv2(Rk, H)):
                cnt[f"{tag} FAILS but contained (kernel-corrected)"] += 1
            else:
                cnt[f"{tag} FAILS and NOT contained"] += 1
                if len(badk) < 4:
                    badk.append((H, tuple(Z), k))
    if not state_ok:
        cnt[f"{tag} states with strict-law failure"] += 1

print(dict(cnt))
print("examples (fails & not contained):", badk)
