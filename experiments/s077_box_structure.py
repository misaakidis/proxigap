#!/usr/bin/env python3
"""S077: the box structure of the containment problem.

Walls = occ(Y); Dirichlet defect of a joint certificate (mu,nu):
delta(vbar) = <mu, Psi_Y(y^vbar)> + <nu, C(y^vbar)>, supported on unocc(Y).
Boundary identity [derived, verified here]: <lam_H, R_Zk> = <delta, p> for any
absorber shadow p.

Structural questions measured per state (good stratum focus, doubled contrast):
 (Q1) joint certificates =? pair-certificates + wall certificates (occ-certs
      embedded as (mu0, 0)) — if YES, (L-row) <=> containment <=> the
      absorber-shadow lemma verbatim, and D = the S064 source signatures.
 (Q2) kernel-tower wall-completeness (K-surj):
      (pi ker Psi_Z)|_unocc(Y) =? (ker Psi_Y)|_unocc(Y)
      — if YES on the good stratum, the strict occupied-shadow law and plain
      containment coincide there (explains S076's 'no correction ever needed');
      expect FAIL on doubled states (the kernel-rescued cases needed more).
 (Q3) boundary identity spot-verification on solved absorbers.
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


def kernel_of_map(colimgs, n):
    """kernel tags of x -> sum x_j colimgs[j]."""
    basis = []
    kern = []
    for j in range(n):
        v = colimgs[j]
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


def kernel_of_rows(rows, n):
    cols2 = []
    for j in range(n):
        v = 0
        for i, rw in enumerate(rows):
            if (rw >> j) & 1:
                v |= 1 << i
        cols2.append(v)
    return kernel_of_map(cols2, n)


def solve_system(rows_rhs, n):
    """Solve; return one solution mask over n unknowns or None."""
    basis = []
    for m, r in rows_rhs:
        for bm, br, _ in basis:
            if m ^ bm < m:
                m ^= bm
                r ^= br
        if m:
            basis.append((m, r, m.bit_length() - 1))
            basis.sort(reverse=True)
        elif r:
            return None
    x = 0
    for bm, br, pv in sorted(basis, key=lambda t: t[2]):
        cur = par(bm, x)
        if cur != br:
            x ^= 1 << pv
    # verify
    for bm, br, _ in basis:
        if par(bm, x) != br:
            return "BUG"
    return x


random.seed(77)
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
    unoccY = [vb for vb in range(H2) if vb not in set(Yb)]
    umask = 0
    for vb in unoccY:
        umask |= 1 << vb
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
    PsiYcols = [PsiY(1 << v) for v in range(H2)]
    CB = [Cmap(1 << v) for v in range(H2)]
    nuB = kernel_of_rows([sum(((ThetaY(1 << j) >> s) & 1) << j for j in range(H2)) for s in range(H2)], H2)
    # NOTE: rows for perp: ThetaY columns as constraints on nu: <nu, ThetaY(y^j)> = 0
    nuB = kernel_of_rows([ThetaY(1 << j) for j in range(H2)], H2)
    nnu = len(nuB)
    # joint certs (as in s076b)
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
    # canonical (mu, nu-mask) pairs
    def to_pair(t):
        mu = t & MASK(H2)
        nu = 0
        for j in range(nnu):
            if (t >> (H2 + j)) & 1:
                nu ^= nuB[j]
        return mu, nu
    jointP = [to_pair(t) for t in joint]
    # pair certs from ring certs of Z
    ringcertsZ = kernel_of_rows(ringZcols, H)
    pairP = []
    for lam in ringcertsZ:
        mu = lam & MASK(H2)
        nu = mu ^ (lam >> H2)
        pairP.append((mu, nu))
    # occ certs of Y embedded
    occcerts = kernel_of_rows([PsiYcols[u] for u in occY], H2)
    occP = [(m0, 0) for m0 in occcerts]
    span_po = span_basis([mu | (nu << H2) for mu, nu in pairP + occP])
    q1_ok = all(in_span(span_po, mu | (nu << H2)) for mu, nu in jointP)
    cnt[f"{tag} states"] += 1
    cnt[f"{tag} Q1 joint=pair+occ " + ("YES" if q1_ok else "NO")] += 1
    # (Q2) kernel-tower wall-completeness
    kerZ = kernel_of_map(ringZcols, H)
    kerYb = kernel_of_map(PsiYcols, H2)
    imgZ = span_basis([foldv2(kz, H) & umask for kz in kerZ])
    imgY = span_basis([ky & umask for ky in kerYb])
    ksurj = all(in_span(imgZ, v) for v in imgY)
    assert all(in_span(imgY, v) for v in imgZ), ("pi kerZ not in kerY?!", H, Z)
    cnt[f"{tag} Q2 K-surj " + ("YES" if ksurj else "NO")] += 1
    # (Q3) boundary identity spot check on a few absorbable k
    kb = span_basis(kernel_basis(cols, n))
    if kb:
        bR = span_basis(ringZcols)
        checked = 0
        tries = 0
        while checked < 6 and tries < 200:
            tries += 1
            k = 0
            for b in kb:
                if random.getrandbits(1):
                    k ^= b
            if not k or not (bin(k).count("1") & 1):
                continue
            Rk = 0
            for i in range(n):
                if (k >> i) & 1:
                    Rk ^= R[i]
            if not in_span(bR, Rk):
                continue
            rows = []
            for s in range(H):
                m = 0
                for jj in range(H):
                    if (ringZcols[jj] >> s) & 1:
                        m |= 1 << jj
                rows.append((m, (Rk >> s) & 1))
            x = solve_system(rows, H)
            assert x not in (None, "BUG"), ("absorber solve", H, Z)
            p = foldv2(x, H)
            F = foldv2(Rk, H)
            G = Rk >> H2
            for mu, nu in jointP:
                lamH = mu | ((mu ^ nu) << H2)
                lhs = par(lamH, Rk)
                delta_p = 0
                for vb in unoccY:
                    dv = par(mu, PsiYcols[vb]) ^ par(nu, CB[vb])
                    if dv and ((p >> vb) & 1):
                        delta_p ^= 1
                assert lhs == (par(mu, F) ^ par(nu, G)), ("block pairing", H, Z)
                assert lhs == delta_p, ("boundary identity", H, Z, k)
            checked += 1
        cnt[f"{tag} Q3 boundary-identity k checked"] += checked

print(dict(cnt))
