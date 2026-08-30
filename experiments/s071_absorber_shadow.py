#!/usr/bin/env python3
"""S071: the absorber-shadow derivation -- block calculus, the certificate
recursion, and the mechanism measurements.

Tower: state Z at conductor H (multiset in [0,H)), shadow Y = Z mod H2, H2 = H/2.
Ring: F2[y]/(y^H - 1) = F2[w]/(w^H), w = 1+y; fold = reduction mod w^{H2}
(= truncation of the top w-digit block). Blocks of u: p-block = fold(u),
xi-block = upper y-half of u (u = lift(fold u) + w^{H2} * upper(u)).

Identities derived symbolically and asserted here (zero-failure required):
 (A) column identity: col_Z(i) = Psi_Z(y^{a_i}), Psi = e2*id + e1*Frob + sigma3;
 (S) state-data split: e1(Z) = e1(Y) + w^{H2} b1 ; e2(Z) = e2(Y) + w^{H2}(e2wrap + b0*b1);
 (B) tower equivariance: fold(Psi_Z(x)) = Psi_Y(fold x)  [=> projection identity,
     absorber-independence pi(ker Psi_Z) <= ker Psi_Y];
 (C) comb intertwine: Psi_Z(eps*x) = eps*Theta_Z(x), eps = 1 + y^{H2} = w^{H2};
 (D) block equations: upper(Psi_Z(x)) = Theta_Y(xi) + C(p) with the six-term
     carry form C(p) = e2Y (*) p + (e2wrap + b0 b1) p + e1Y (*) p^2 + b1 p^2
                     + e1Y f2(p) + s3(p)     [(*) = multiplication-carry form];
 (E) certificate recursion: lam in ker(Psi_Z^ring)^T  <=>  with mu = low(lam),
     nu = low(lam)^high(lam): nu in ker Theta_Y^T and Psi_Y^T mu = C^T nu
     (+ the dimension count dim = dim ker Psi_Y^{ring,T} + dim of good nu);
 (F) k-weighted cascade: fold(R_Z k) = R2^Y(k) + P^Y(k,beta') + M^Y(k,beta').

Measurements:
 (M1) coverage: is every occupied-certificate row Psi_Y^T mu0 equal to C^T nu
      for some nu in ker Theta_Y^T?  (k-free state linear algebra)
 (M2) the G-pairing <nu, upper(R_Z k)> for nu in ker Theta_Y^T, by layer;
      plus the containment-law recheck and the S070 layer census.
"""
import random
from collections import defaultdict

exec(open("experiments/s052_gap_coordinates.py").read().split("tally = ")[0])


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


def foldv(v, h):
    H2 = h // 2
    return (v & MASK(H2)) ^ (v >> H2)


def rref(rows):
    basis = []
    for v0 in rows:
        v = v0
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    for i in range(len(basis) - 1, -1, -1):
        p = 1 << (basis[i].bit_length() - 1)
        for j in range(i):
            if basis[j] & p:
                basis[j] ^= basis[i]
    return basis


def perp_rows(vecs, m):
    """Basis of {lam in F2^m : <lam, v> = 0 for all v} (dot = parity of AND)."""
    basis = rref([v for v in vecs if v])
    pivs = [b.bit_length() - 1 for b in basis]
    pivset = set(pivs)
    out = []
    for j in range(m):
        if j in pivset:
            continue
        lam = 1 << j
        for b, pj in zip(basis, pivs):
            if (b >> j) & 1:
                lam ^= 1 << pj
        out.append(lam)
    return out


def solve_in_span(gen_pairs, target):
    """gen_pairs: [(vec, tag)]; return XOR-tag with sum of vecs == target, else None."""
    basis = []
    for v, t in gen_pairs:
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv
                t ^= bt
        if v:
            basis.append((v, t))
            basis.sort(reverse=True)
    v, t = target, 0
    for bv, bt in basis:
        if v ^ bv < v:
            v ^= bv
            t ^= bt
    return t if v == 0 else None


random.seed(71)
import itertools as it

cnt = defaultdict(int)
gk = defaultdict(int)          # (<nu,G> value) x (ring-absorbable?) on odd kernel k
wit_gp = defaultdict(int)      # witness-nu pairing values on ring-absorbable k
cover_fail_states = []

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
    bet = [a // H2 for a in Z]

    # -- state polynomials --------------------------------------------------
    e1Z = 0
    for a in Z:
        e1Z ^= 1 << a
    e2Z = 0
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
            ehat2 ^= 1 << (Yb[i] + Yb[j])  # < H: no reduction
    e2wrap = ehat2 >> H2
    b0b1Y = f2mul(b0, b1, H2)
    wH2 = 1 | (1 << H2)  # w^{H2} = 1 + y^{H2}

    # (S) state-data split
    assert foldv(ehat2, H) == e2Y, ("S-ehat2", H, Z)
    assert e1Z == e1Y ^ f2mul(wH2, b1, H), ("S-e1", H, Z)
    assert e2Z == e2Y ^ f2mul(wH2, e2wrap ^ b0b1Y, H), ("S-e2", H, Z)

    PsiZ = lambda x: f2mul(e2Z, x, H) ^ f2mul(e1Z, subk(x, 2, H), H) ^ subk(x, 3, H)
    PsiY = lambda x: f2mul(e2Y, x, H2) ^ f2mul(e1Y, subk(x, 2, H2), H2) ^ subk(x, 3, H2)
    ThetaZ = lambda x: f2mul(e2Z, x, H) ^ subk(x, 3, H)
    ThetaY = lambda x: f2mul(e2Y, x, H2) ^ subk(x, 3, H2)

    def Cmap(p):
        p2 = subk(p, 2, H2)
        return ((f2mul(e2Y, p, H) >> H2)
                ^ f2mul(e2wrap ^ b0b1Y, p, H2)
                ^ (f2mul(e1Y, p2, H) >> H2)
                ^ f2mul(b1, p2, H2)
                ^ f2mul(e1Y, subk(p, 2, H) >> H2, H2)
                ^ (subk(p, 3, H) >> H2))

    # (A) column identity
    for i in range(n):
        assert cols[i] == PsiZ(1 << Z[i]), ("A-col", H, Z, i)

    # (B),(C),(D) on the full basis + randoms
    for x in [1 << v for v in range(H)] + [random.getrandbits(H) for _ in range(16)]:
        Px = PsiZ(x)
        assert foldv(Px, H) == PsiY(foldv(x, H)), ("B-equivariance", H, Z)
        assert PsiZ(f2mul(wH2, x, H)) == f2mul(wH2, ThetaZ(x), H), ("C-intertwine", H, Z)
        assert (Px >> H2) == ThetaY(x >> H2) ^ Cmap(foldv(x, H)), ("D-block", H, Z)

    # (F) k-weighted cascade
    trips = []
    for (i, j, l) in it.combinations(range(n), 3):
        sY = Yb[i] + Yb[j] + Yb[l]
        qp, sbar = divmod(sY, H2)
        B = bet[i] + bet[j] + bet[l]
        e2b = (bet[i] * bet[j] + bet[i] * bet[l] + bet[j] * bet[l]) & 1
        trips.append((i, j, l, qp, sbar, B & 1, e2b))

    def Rxor(kmask):
        out = 0
        for i in range(n):
            if (kmask >> i) & 1:
                out ^= R[i]
        return out

    def cascade(kmask):
        out = 0
        for (i, j, l, qp, sbar, B0, e2b) in trips:
            w = ((kmask >> i) ^ (kmask >> j) ^ (kmask >> l)) & 1
            if not w:
                continue
            bit = ((qp == 2) ^ e2b ^ ((qp == 1) & B0)) & 1
            if bit:
                out ^= 1 << sbar
        return out

    for kmask in [random.getrandbits(n) for _ in range(12)]:
        assert foldv(Rxor(kmask), H) == cascade(kmask), ("F-cascade", H, Z)

    # (E) certificate recursion
    ringZ = [PsiZ(1 << v) for v in range(H)]
    lamB = perp_rows(ringZ, H)
    for lam in lamB:  # perp self-test
        assert all(par(lam, rc) == 0 for rc in ringZ), ("perp-self", H, Z)
    CB = [Cmap(1 << v) for v in range(H2)]
    ThetaYcols = [ThetaY(1 << j) for j in range(H2)]
    PsiYcols = [PsiY(1 << v) for v in range(H2)]
    for lam in lamB:
        mu = lam & MASK(H2)
        nu = mu ^ (lam >> H2)
        assert all(par(nu, tc) == 0 for tc in ThetaYcols), ("E-nu", H, Z)
        assert all(par(mu, PsiYcols[v]) == par(nu, CB[v]) for v in range(H2)), ("E-mu", H, Z)
    # converse dimension count
    nuB = perp_rows(ThetaYcols, H2)
    Crow = lambda nu: sum(par(nu, CB[v]) << v for v in range(H2))
    PsiT_rows = [sum(((PsiYcols[v] >> s) & 1) << v for v in range(H2)) for s in range(H2)]
    ringYcertB = perp_rows(PsiYcols, H2)
    basisP = span_basis(PsiT_rows)
    new_rank = 0
    for nu in nuB:
        r = Crow(nu)
        for b in basisP:
            r = min(r, r ^ b)
        if r:
            basisP.append(r)
            basisP.sort(reverse=True)
            new_rank += 1
    good_nu_dim = len(nuB) - new_rank
    assert len(lamB) == len(ringYcertB) + good_nu_dim, ("E-dim", H, Z)

    cnt["states"] += 1
    cnt[f"H={H} states"] += 1

    # (M1) coverage of occupied-certificates by C^T(ker Theta_Y^T)
    occY = sorted(set(Yb))
    occCols = [PsiYcols[u] for u in occY]
    muOccB = perp_rows(occCols, H2)
    gens = [(Crow(nu), nu) for nu in nuB]
    witnesses = []
    state_covered = True
    for mu0 in muOccB:
        target = sum(par(mu0, PsiYcols[v]) << v for v in range(H2))
        nu = solve_in_span(gens, target)
        if nu is None:
            state_covered = False
            cnt["mu0 uncovered"] += 1
        else:
            cnt["mu0 covered"] += 1
            witnesses.append((mu0, nu))
    if state_covered:
        cnt["states fully covered"] += 1
    else:
        cover_fail_states.append((H, tuple(Z)))

    # (M2) layers, containment recheck, G-pairing
    kern = kernel_basis(cols, n)
    kb = span_basis(kern)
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
        pop = [0] * 4096
        for idx in range(4096):
            v = 0
            for b in kb:
                if random.getrandbits(1):
                    v ^= b
            pop[idx] = v
        pop = [v for v in pop if v]
    bR = span_basis(ringZ)
    bOccY = span_basis(occCols)
    for k in pop:
        if not (bin(k).count("1") & 1):
            continue
        Rk = Rxor(k)
        F = foldv(Rk, H)
        G = Rk >> H2
        ringabs = in_span(bR, Rk)
        Fabs = in_span(bOccY, F)
        layer = 1 if not Fabs else (3 if ringabs else 2)
        cnt[f"layer{layer}"] += 1
        if ringabs and not Fabs:
            cnt["CONTAINMENT VIOLATION"] += 1
        for nu in nuB:
            gk[(par(nu, G), "ringabs" if ringabs else "not-ringabs")] += 1
        if ringabs:
            for (mu0, nu) in witnesses:
                assert par(mu0, F) == par(nu, G), ("cert-identity", H, Z)
                wit_gp[par(nu, G)] += 1

print("counts:", dict(cnt))
print("G-pairing <nu,G_k> histogram (value, ringabs?):", dict(gk))
print("witness-nu pairing on ring-absorbable k:", dict(wit_gp))
print("coverage-failing states:", len(cover_fail_states), cover_fail_states[:6])
