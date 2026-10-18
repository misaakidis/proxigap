"""o026uc -- peeling to the pencil-free level (framework section 401; notes/PEEL_TO_PENCIL_FREE_20261018.md).
Labels mu_L in F_p, pair parts S of size m, a pencil P = span(phi_1, phi_2) on F[Y]_(<=m+1), V = P^perp.  For a base C of size m - 2,
V_C = {g in F[Y]_(<=3) : L_C g in V} is a pencil of cubics (capture-free by framework section 400), i.e. a map f_C : P^1 -> P^1 of
degree 3.  E(T) = (e_1, e_2, e_3)(T) for a 3-subset T; pair points (e_1, e_2)(T) for a 2-subset.

Claims.
  (1) [P] C + {s, s'} is pierced iff s, s' lie in one fibre of f_C, the third point of the fibre being the record point; [T] at L = 32,
          m = 14, a 61-bit prime, on random, bare-evaluation and pi-type pencils: the fibre test equals the determinant test on every triple.
  (2) [P] three polygon fibres T_1, T_2, T_3 of one f_C make E(T_1), E(T_2), E(T_3) collinear in A^3, a statement free of the pencil, so
          the number of polygon fibres per base is at most R_3 = the largest number of pairwise disjoint 3-subsets of the polygon with
          collinear E; [T] R_3 = 3: exhaustive through every 3-set containing index 0 (which meets every rotation orbit) at L = 16, 32 over
          two 61-bit primes (36, 540 collinear configurations, identical sets, every line with exactly 3 points), and from the archived
          C search (notes/o026_scripts/peel_20261018/colmod.c, 256-bit Montgomery arithmetic) at L = 64 (3 276) and L = 128 (15 660) modulo
          the BLS12-381 scalar r and a 255-bit control prime, identical sets, every line with exactly 3 points; here the L = 128 output is
          re-derived in Python for four sets T_1.
  (3) [P] on a pointed base (V_C = (Y - y) Q_C) the quadratic pencil Q_C is the quotient by a Moebius involution and the census pairs
          through C are its free orbits, all with record point y (section 400); [T] the bare-evaluation pencil span(ev_0 + a ev_inf, ev_y)
          points every base at y with involution s -> c/s, c * Pi_C constant (the conserved charge), and random pencils point none
          (L = 32, 20 bases each).
  (4) [T] the pair plane at L = 128 modulo r: through each pair containing index 0, every line holding at least 3 disjoint label pairs is a
          reflection line e_2 = c (63 lines with 63 pairs, 64 with 64), the antipodal line e_1 = 0 (64 pairs), or one of 26 412 other lines
          with exactly 3 pairs: the only involutions preserving four or more label pairs are the torus ones.
  (5) [P]+[T] steering allowed: for every pencil the twisted layer is at most C(128, 58) E_C[cap(C)] / C(60, 2) with
          cap(C) <= max(9, P(C)) W_all(C) (section 400), P = max free orbits of a torus involution (128 reflections, the antipode),
          W_all = max over the 128 reflection classes of m(m - 1); E[cap] is bounded by exact joint laws of (p_iota, m_k) for each relative
          position (a DP walking the paths and cycles of the graph of iota-orbits and sigma_k-orbits) and union bounds on the maxima.  [T]
          the DP equals brute force at L = 16, the union bound 168.92 is above the exact 154.15 there, and at L = 128 (scratch
          steer_np2.py, about 10 min) E[cap] <= 13 833.7, so the polygon-record twisted layer is <= 9.222 C_1, C_1 = C(127, 62).
  (6) [P] arithmetic: with the non-polygon records (<= 0.467 C_1, section 400) and the clique layer C(128, 63)/C_1 = 2.0317, the census of
          the linear-type layer is <= 11.72 C_1 = 2^126.68 < 2^126.857 = eps* |F| at BLS12-381, for every pencil over F_r, modulo the
          extended fibration run at L = 256 and the non-polygon fibre check at r.
Runtime: about 3 min (under load).
"""
import itertools
import random
import time
from math import comb, log2

import numpy as np
from sympy import isprime

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
ARCHIVE = __file__.rsplit("/", 2)[0] + "/notes/o026_scripts/peel_20261018/col_r_128.out"


def prime_1modL(L, bits, skip=0):
    q = (1 << bits) // L * L + 1
    k = 0
    while True:
        if isprime(q):
            if k == skip:
                return q
            k += 1
        q += L


def root(L, p):
    g = 2
    while True:
        z = pow(g, (p - 1) // L, p)
        if pow(z, L // 2, p) != 1:
            return z
        g += 1


# ---------- (1)-(3): fibres and pointed bases in the model ----------
def model_checks():
    L, m = 32, 14
    p = prime_1modL(4 * L, 61)
    z4 = root(4 * L, p)
    zeta = pow(z4, 4, p)
    labels = [pow(zeta, a, p) for a in range(L)]
    odd = [pow(z4, 2 * k, p) for k in range(1, 2 * L, 2)]
    K = m + 1

    def polmul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        return r

    def loc(S):
        r = [1]
        for s in S:
            r = polmul(r, [(-s) % p, 1])
        return r

    def app(phi, f):
        return sum(phi[j] * c for j, c in enumerate(f)) % p

    def ev(x):
        return [pow(x, j, p) for j in range(K + 1)]

    ev_inf = [0] * K + [1]

    def comb2(a, b, ca, cb):
        return [(ca * x + cb * y) % p for x, y in zip(a, b)]

    def peval(f, x):
        r = 0
        for c in reversed(f):
            r = (r * x + c) % p
        return r

    def kernel(A):
        rows = [list(r) for r in A]
        piv, r = [], 0
        for c in range(4):
            pr = next((i for i in range(r, 2) if rows[i][c] % p), None)
            if pr is None:
                continue
            rows[r], rows[pr] = rows[pr], rows[r]
            inv = pow(rows[r][c], -1, p)
            rows[r] = [x * inv % p for x in rows[r]]
            for i in range(2):
                if i != r and rows[i][c]:
                    f = rows[i][c]
                    rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
            piv.append(c)
            r += 1
            if r == 2:
                break
        basis = []
        for fc in [c for c in range(4) if c not in piv]:
            v = [0] * 4
            v[fc] = 1
            for i, pc in enumerate(piv):
                v[pc] = (-rows[i][fc]) % p
            basis.append(v)
        return basis

    rng = random.Random(7)
    alpha, y = pow(z4, 3, p), pow(z4, 10, p)
    pencils = {"random": [[rng.randrange(p) for _ in range(K + 1)] for _ in range(2)],
               "bare": [comb2(ev(0), ev_inf, 1, alpha), ev(y)],
               "pi": [comb2(ev(0), ev_inf, 1, alpha), comb2(ev(labels[3]), ev(labels[11]), 1, 5)]}
    for name, Pi in pencils.items():
        agree = tot = 0
        for _ in range(15):
            C = rng.sample(labels, m - 2)
            LC = loc(C)
            B = kernel([[app(phi, [0] * j + LC) for j in range(4)] for phi in Pi])
            if len(B) != 2:
                continue
            g1, g2 = B
            for s, t in itertools.combinations([x for x in labels if x not in C], 2):
                same = (peval(g1, s) * peval(g2, t) - peval(g2, s) * peval(g1, t)) % p == 0
                LS = loc(C + [s, t])
                det = (app(Pi[0], LS) * app(Pi[1], [0] + LS) - app(Pi[0], [0] + LS) * app(Pi[1], LS)) % p
                agree += same == (det == 0)
                tot += 1
        assert tot > 0 and agree == tot, (name, agree, tot)  # (1)
    # (3) pointed bases
    consts = set()
    for _ in range(20):
        C = rng.sample(labels, m - 2)
        LC = loc(C)
        g1, g2 = kernel([[app(phi, [0] * j + LC) for j in range(4)] for phi in pencils["bare"]])
        assert [x for x in odd + labels if peval(g1, x) == 0 and peval(g2, x) == 0] == [y]  # (3) pointed at y

        def divl(f):
            q, r = [0] * (len(f) - 1), f[-1]
            for i in range(len(f) - 2, -1, -1):
                q[i] = r
                r = (f[i] + r * y) % p
            return q, r
        (q1, r1), (q2, r2) = divl(g1), divl(g2)
        assert r1 == r2 == 0
        mc = [(q2[1] * u - q1[1] * v) % p for u, v in zip(q1, q2)]  # member with zero Y-coefficient: c0 + c2 Y^2
        mY = [(q2[0] * u - q1[0] * v) % p for u, v in zip(q1, q2)]  # member with zero constant term
        assert mY[2] == 0 or mY[1] != 0
        piC = 1
        for s in C:
            piC = piC * s % p
        consts.add(mc[0] * pow(mc[2], -1, p) * piC % p)
    assert len(consts) == 1  # (3) involution s -> c/s with c * Pi_C constant
    pointed = 0
    for _ in range(20):
        C = rng.sample(labels, m - 2)
        LC = loc(C)
        Pi = [[rng.randrange(p) for _ in range(K + 1)] for _ in range(2)]
        g1, g2 = kernel([[app(phi, [0] * j + LC) for j in range(4)] for phi in Pi])
        pointed += any(peval(g1, x) == 0 and peval(g2, x) == 0 for x in odd + labels)
    assert pointed == 0  # (3)
    return len(pencils)


# ---------- (2): collinear triples ----------
def E_points(L, p):
    z = root(L, p)
    X = [pow(z, a, p) for a in range(L)]
    trip = list(itertools.combinations(range(L), 3))
    E = []
    for a, b, c in trip:
        x, y, w = X[a], X[b], X[c]
        E.append(((x + y + w) % p, (x * y + x * w + y * w) % p, x * y * w % p))
    return trip, E


def batch_inverse(vals, p):
    """Montgomery's trick: the inverses of nonzero vals with one modular inversion."""
    pref, acc = [], 1
    for v in vals:
        acc = acc * v % p
        pref.append(acc)
    inv = pow(acc, -1, p)
    out = [0] * len(vals)
    for i in range(len(vals) - 1, 0, -1):
        out[i] = inv * pref[i - 1] % p
        inv = inv * vals[i] % p
    out[0] = inv
    return out


def groups_through(T1i, trip, E, p, masks=None):
    if masks is None:
        masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in trip]
    m1 = masks[T1i]
    e0, e1, e2 = E[T1i]
    idx, D, piv = [], [], []
    for j in range(len(trip)):
        if m1 & masks[j]:
            continue
        d = ((E[j][0] - e0) % p, (E[j][1] - e1) % p, (E[j][2] - e2) % p)
        k = 0 if d[0] else (1 if d[1] else 2)
        idx.append(j)
        D.append(d)
        piv.append(k)
    invs = batch_inverse([d[k] for d, k in zip(D, piv)], p)
    buckets = {}
    for j, d, k, iv in zip(idx, D, piv, invs):
        buckets.setdefault((k, d[0] * iv % p, d[1] * iv % p, d[2] * iv % p), []).append(j)
    return [sorted(v) for v in buckets.values() if len(v) >= 2]


def collinear_all(L, p):
    trip, E = E_points(L, p)
    masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in trip]
    found, maxline = set(), 0
    for i, T1 in enumerate(trip):
        if T1[0] != 0:
            continue
        for g in groups_through(i, trip, E, p, masks):
            pts = [trip[j] for j in g]
            assert all(not (set(a) & set(b)) for a, b in itertools.combinations(pts, 2))
            maxline = max(maxline, 1 + len(pts))
            for a, b in itertools.combinations(pts, 2):
                found.add(tuple(sorted((T1, a, b))))
    return found, maxline


def archived_check():
    L = 128
    trip, E = E_points(L, R_BLS)
    arch = {}
    for line in open(ARCHIVE):
        v = list(map(int, line.split()[1:]))
        arch.setdefault(v[0], []).append(sorted(v[2:]))
    t1s = sorted(arch)[:2] + [i for i, T in enumerate(trip) if T == (0, 1, 2)] + [i for i, T in enumerate(trip) if T == (0, 32, 64)]
    masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in trip]
    for t1 in t1s:
        mine = sorted(groups_through(t1, trip, E, R_BLS, masks))
        assert mine == sorted(arch.get(t1, [])), (t1, mine, arch.get(t1))
        assert all(len(g) == 2 for g in mine)  # every line exactly 3 points
    return len(t1s)


# ---------- (4): pair plane at L = 128 mod r ----------
def pair_plane(L, p):
    z = root(L, p)
    X = [pow(z, a, p) for a in range(L)]
    pairs = list(itertools.combinations(range(L), 2))
    P = [((X[a] + X[b]) % p, X[a] * X[b] % p) for a, b in pairs]
    masks = [(1 << a) | (1 << b) for a, b in pairs]
    lines = {}
    for i, pr in enumerate(pairs):
        if pr[0] != 0:
            continue
        x0, y0 = P[i]
        js = [j for j in range(len(pairs)) if not masks[i] & masks[j]]
        dxs = [(P[j][0] - x0) % p for j in js]
        nz = [t for t, dx in enumerate(dxs) if dx]
        invs = batch_inverse([dxs[t] for t in nz], p)
        slope = {}
        for t, iv in zip(nz, invs):
            slope[t] = (P[js[t]][1] - y0) * iv % p
        for t, j in enumerate(js):
            if t in slope:
                sl = slope[t]
                key = ("s", sl, (y0 - sl * x0) % p)
            else:
                key = ("v", x0)
            lines.setdefault(key, set()).update((i, j))
    hist = {}
    for key, pts in lines.items():
        if len(pts) < 3:
            continue
        typ = "e2=c" if key[0] == "s" and key[1] == 0 else ("e1=c" if key[0] == "v" else "other")
        hist[(typ, len(pts))] = hist.get((typ, len(pts)), 0) + 1
    return hist


# ---------- (5): dihedral DP and union bound ----------
def walk_components(inv1, inv2, L):
    adj = {v: [] for v in range(L)}
    eid = 0
    for lab, inv in ((1, inv1), (2, inv2)):
        for a in range(L):
            b = inv(a)
            if a < b:
                adj[a].append((b, lab, eid))
                adj[b].append((a, lab, eid))
                eid += 1
    seen, comps = set(), []
    for v0 in sorted(adj, key=lambda v: len(adj[v])):
        if v0 in seen:
            continue
        comp, st = {v0}, [v0]
        while st:
            u = st.pop()
            for w, _, _ in adj[u]:
                if w not in comp:
                    comp.add(w)
                    st.append(w)
        seen |= comp
        start = next((u for u in comp if len(adj[u]) <= 1), v0)
        order, labs, used, cur, closing = [start], [], set(), start, None
        while True:
            nxt = [(w, lab, e) for w, lab, e in adj[cur] if e not in used]
            if not nxt:
                break
            w, lab, e = nxt[0]
            used.add(e)
            if w == start:
                closing = lab
                break
            labs.append(lab)
            order.append(w)
            cur = w
        comps.append((order, labs, closing))
    return comps


def joint(inv1, inv2, L, K):
    M = L // 2
    A = np.zeros((K + 1, M + 1, M + 1))
    A[0, 0, 0] = 1.0
    for order, labs, closing in walk_components(inv1, inv2, L):
        n = len(order)
        out = np.zeros_like(A)
        for first in (0, 1):
            st = {first: np.zeros_like(A)}
            if first:
                st[1][1:] = A[:-1]
            else:
                st[0][:] = A
            for i in range(1, n):
                lab = labs[i - 1]
                new = {0: np.zeros_like(A), 1: np.zeros_like(A)}
                for last, X in st.items():
                    new[1][1:] += X[:-1]
                    if last == 0:
                        if lab == 1:
                            new[0][:, 1:, :] += X[:, :-1, :]
                        else:
                            new[0][:, :, 1:] += X[:, :, :-1]
                    else:
                        new[0] += X
                st = new
            for last, X in st.items():
                if closing is not None and last == 0 and first == 0:
                    if closing == 1:
                        out[:, 1:, :] += X[:, :-1, :]
                    else:
                        out[:, :, 1:] += X[:, :, :-1]
                else:
                    out += X
        A = out
    return A[K]


def union_bound(L, K, cap=9):
    M = L // 2
    N = float(comb(L, K))
    refl = lambda k: (lambda a: (k - a) % L)  # noqa: E731
    anti = lambda a: (a + L // 2) % L  # noqa: E731
    combos = [(refl(k1), refl(k2)) for k1 in (0, 1) for k2 in range(L)] + [(anti, refl(k2)) for k2 in (0, 1)]
    tails = []
    for i1, i2 in combos:
        Jd = joint(i1, i2, L, K) / N
        assert abs(Jd.sum() - 1) < 1e-9
        tails.append(Jd[::-1, ::-1].cumsum(0).cumsum(1)[::-1, ::-1])
    joint_sum = (L // 2) * sum(tails)
    margP = (L // 2) * tails[0][:, 0] + (L // 2) * tails[L][:, 0] + tails[2 * L][:, 0]
    margM = (L // 2) * tails[0][0, :] + (L // 2) * tails[1][0, :]
    EB = 0.0
    for x in range(1, max(M, cap) + 1):
        for mp in range(2, M + 1):
            if x <= cap:
                u = min(1.0, margM[mp])
            else:
                u = min(1.0, joint_sum[x, mp] if x <= M else 0.0, margP[x] if x <= M else 0.0, margM[mp])
            EB += 2 * (mp - 1) * u
    return EB


def dp_checks():
    L, K = 16, 5
    for i1 in (lambda a: (0 - a) % L, lambda a: (3 - a) % L, lambda a: (a + L // 2) % L):
        for i2 in (lambda a: (1 - a) % L, lambda a: (2 - a) % L):
            Jd = joint(i1, i2, L, K)
            bf = np.zeros_like(Jd)
            for C in itertools.combinations(range(L), K):
                Cs = set(C)
                f1 = sum(1 for a in range(L) if a < i1(a) and a not in Cs and i1(a) not in Cs)
                f2 = sum(1 for a in range(L) if a < i2(a) and a not in Cs and i2(a) not in Cs)
                bf[f1, f2] += 1
            assert np.allclose(Jd, bf)  # (5) DP = brute force
    ex = 0
    for C in itertools.combinations(range(L), K):
        Cs = set(C)

        def orb(inv):
            return sum(1 for a in range(L) if a < inv(a) and a not in Cs and inv(a) not in Cs)
        P = max([orb(lambda a, k=k: (k - a) % L) for k in range(L)] + [orb(lambda a: (a + L // 2) % L)])
        W = max(m * (m - 1) for m in [orb(lambda a, k=k: (k - a) % L) for k in range(L)])
        ex += max(9, P) * W
    exact = ex / comb(L, K)
    ub = union_bound(L, K)
    assert abs(exact - 154.1538) < 1e-3 and abs(ub - 168.9231) < 1e-3 and ub >= exact  # (5)
    return exact, ub


def run():
    t0 = time.time()
    model_checks()
    res = {}
    for L, n_expect in ((16, 36), (32, 540)):
        sets = [collinear_all(L, prime_1modL(L, 61, skip)) for skip in (0, 1)]
        assert sets[0][0] == sets[1][0] and len(sets[0][0]) == n_expect and sets[0][1] == sets[1][1] == 3, (L, len(sets[0][0]))  # (2)
        res[L] = len(sets[0][0])
    n_arch = archived_check()  # (2) the archived L = 128 output re-derived for four sets T_1
    hist = pair_plane(128, R_BLS)
    assert hist == {("e2=c", 63): 63, ("e2=c", 64): 64, ("e1=c", 64): 1, ("other", 3): 26412}, hist  # (4)
    exact, ub = dp_checks()
    C1 = comb(127, 62)
    EB128 = 13833.7  # scratch steer_np2.py at L = 128, K = 58 (notes/o026_scripts/peel_20261018/steer128.log)
    TW = EB128 * comb(128, 58) / comb(60, 2) / C1
    clique = comb(128, 63) / C1
    census = clique + TW + 0.467
    assert abs(TW - 9.222) < 1e-3 and abs(clique - 2.0317) < 1e-4 and census < 2 ** 126.857 / C1 and abs(log2(census * C1) - 126.677) < 0.01  # (5), (6)
    print(f"(1) fibres = piercing on random, bare, pi pencils (L = 32); (3) bare pencil pointed at y on every base with c*Pi_C constant, random pencils point none")
    print(f"(2) collinear disjoint triples through T_1 containing 0: L = 16: {res[16]}, L = 32: {res[32]} (two primes, identical, every line 3 points);"
          f" archived L = 128 output at r re-derived for {n_arch} sets T_1")
    print(f"(4) pair plane at L = 128 mod r: {hist}")
    print(f"(5) DP = brute force at L = 16, union bound {ub:.2f} >= exact {exact:.2f}; L = 128: E[cap] <= {EB128}, twisted layer <= {TW:.3f} C_1")
    print(f"(6) census <= {clique:.4f} + {TW:.3f} + 0.467 = {census:.2f} C_1 = 2^{log2(census * C1):.2f} < 2^126.857 (BLS12-381)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
