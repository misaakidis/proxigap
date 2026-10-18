"""o026ub -- the census-bearing layer through 58-bases: pointed bases, the per-base cap, steering allowed (framework section 400,
joint note notes/PEEL_TO_PENCIL_FREE_20261018.md sections 2, 3, 10).

Setting (framework section 397).  Labels mu_L inside F, pair parts S of size m, a pencil Pi = span(phi_1, phi_2) of functionals on
F[Y]_(<= m+2).  S is pierced iff det[phi_i(V_S), phi_i(Y V_S)] = 0; it is census-relevant (genuine) iff the 2x3 matrix
[phi_i(V_S), phi_i(Y V_S), phi_i(Y^2 V_S)] has rank 2; its record point is x_S = phi(Y V_S)/phi(V_S) (any row with phi(V_S) != 0),
the root of the kernel element (Y - x_S) V_S.  For a base C of m - 2 labels, V_C = {g in F[Y]_(<= 3) : phi_i(V_C g) = 0}.

Claims.
  (1) [P, checked T] Pointed-base structure.  Every rank-2 pierced S has capture-free sub-bases, so dim V_C = 2.  If V_C has a base
      point b (V_C = (Y - b) Q_C), every genuine S through C has record point b, and S = C + {s, s'} with {s, s'} an orbit of the
      involution of the degree-2 map Q_C; otherwise (fibration) S is a fibre {s, s', x_S} of the degree-3 map V_C.  Checked against
      the direct determinant on every pair of free labels, at L = 32 labels, m = 14, a 61-bit prime, for the bare-evaluation
      pencil (ev_0 + a ev_inf, ev_y), its label version (ev_y with y a label), pi-type and random pencils.
  (2) [M] The per-base cap.  For a free set F (70 of the 128 label exponents) let m_k(X) = # sigma_k pairs {i, k - i} inside X
      (k in Z/128; odd k: 64 pairs, even k: 63 pairs and two fixed labels), and P_iota the free orbits of a torus involution
      (128 reflections, the antipode).  For every pencil the twist-weighted census through C is at most
          cap(C) = max( max_(iota, k) sum_(free iota-orbits {a,c}) m_k(F-a-c)(m_k(F-a-c)-1),  9 max_k m_k(F)(m_k(F)-1) ) + 35*20
      (pointed torus / non-torus <= 3 orbits / fibration <= 9 polygon-record sets / non-polygon records <= 35 sets of weight <= 20),
      so TW <= C(128,58) E[cap] / C(60,2) uniformly in the pencil, with record point and involution steered on every base.
      Monte Carlo here (240 bases, seed 400): E[cap - 700] = 12206 +- 3 sigma of the 3000-base scratch run (emax3.py, 12206 +- 25);
      TW <= 8.60 C_1, census <= C_0 + TW = 10.64 C_1 = 2^126.54 < 2^126.857 at BLS12-381.
  (3) [T] Counterexample search at L = 16 labels (m = 6, rank-2 filter): over 800 structured pencils (two- and three-point supports
      on {0, inf} and mu_32, polygon or random coefficients) none exceeds the bare-evaluation pencil's twist-weighted census.
  (4) [P arithmetic] C(128,58)/C_1 = 1.1799, the non-polygon term 0.467 C_1, the allowance B - C_0 = 11.244 C_1.
Inputs from the parallel session, not re-run here: the pair-plane rich lines at r (non-torus involutions keep <= 3 label pairs),
R_3 = 3 at L = 128, the extended fibration check (<= 2 census fibres) at L = 64; L = 256 at r and the rigorous DP are separate.
Runtime: about 2 minutes.
"""
import itertools
import math
import random

import numpy as np

random.seed(400)


def is_prime(q):
    if q < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q % d == 0:
            return q == d
    d, s = q - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, q)
        if x in (1, q - 1):
            continue
        for _ in range(s - 1):
            x = x * x % q
            if x == q - 1:
                break
        else:
            return False
    return True


def setup(L, m, bits):
    p = next(q for q in range(2 ** bits + 1, 2 ** (bits + 1), 4 * L) if is_prime(q))
    g = next(a for a in range(2, 1000) if pow(a, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // (2 * L), p)
    return p, [pow(w, i, p) for i in range(2 * L)]          # mu_2L; labels = even exponents


def mul_lin(V, r, p):
    out = [0] * (len(V) + 1)
    for i, c in enumerate(V):
        out[i + 1] = (out[i + 1] + c) % p
        out[i] = (out[i] - r * c) % p
    return out


def loc(pts, p):
    V = [1]
    for s in pts:
        V = mul_lin(V, s, p)
    return V


def ap(f, V, p):
    return sum(a * b for a, b in zip(f, V)) % p


def evf(z, D, m, p):
    if z == 'inf':
        f = [0] * D
        f[m + 1] = 1
        return f
    return [pow(z, j, p) for j in range(D)]


def comb_f(terms, D, m, p):
    f = [0] * D
    for c, z in terms:
        e = evf(z, D, m, p)
        f = [(x + c * y) % p for x, y in zip(f, e)]
    return f


def status(f1, f2, S, p):
    V = loc(S, p)
    rows = [[ap(f, V, p), ap(f, [0] + V, p), ap(f, [0, 0] + V, p)] for f in (f1, f2)]
    if (rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]) % p:
        return None
    if not any((rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i]) % p for i, j in ((0, 1), (0, 2), (1, 2))):
        return 'rank1'
    a, b = (rows[0][0], rows[0][1]) if rows[0][0] else (rows[1][0], rows[1][1])
    return ('gen', b * pow(a, -1, p) % p) if a else ('gen', 'inf')


def nullspace_mod(M, p):
    """basis of the right kernel of M (rows) over F_p"""
    M = [r[:] for r in M]
    n = len(M[0])
    piv, r = [], 0
    for c in range(n):
        k = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                t = M[i][c]
                M[i] = [(x - t * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i][fc]) % p
        basis.append(v)
    return basis


def poly_eval(g, x, p):
    return sum(c * pow(x, j, p) for j, c in enumerate(g)) % p


def claim1():
    L, m = 32, 14
    D = m + 3
    p, MU = setup(L, m, 61)
    LAB, ODD = MU[0::2], MU[1::2]
    pencils = {
        'bare': (comb_f([(1, 0), (MU[3], 'inf')], D, m, p), evf(MU[5], D, m, p)),
        'label': (comb_f([(1, 0), (MU[2], 'inf')], D, m, p), evf(LAB[3], D, m, p)),
        'pi': (comb_f([(1, 0), (MU[3], 'inf')], D, m, p), comb_f([(1, LAB[1]), (random.randrange(1, p), MU[3] * pow(LAB[5], -1, p) % p)], D, m, p)),
        'rand': ([random.randrange(p) for _ in range(D)], [random.randrange(p) for _ in range(D)]),
    }
    checked, pointed, fib = 0, 0, 0
    for name, (f1, f2) in pencils.items():
        for _ in range(25):
            Cidx = random.sample(range(L), m - 2)
            C = [LAB[i] for i in Cidx]
            VC = loc(C, p)
            M = [[ap(f, ([0] * j + VC), p) for j in range(4)] for f in (f1, f2)]
            ker = nullspace_mod(M, p)
            if len(ker) != 2:
                continue                                            # captured base: carries no census (claim A)
            # base point: common root in mu_2L or the census-relevant point set
            common = [x for x in MU if all(poly_eval(g, x, p) == 0 for g in ker)]
            free = [i for i in range(L) if i not in Cidx]
            for i, j in itertools.combinations(free, 2):
                st = status(f1, f2, C + [LAB[i], LAB[j]], p)
                pair_q = mul_lin(mul_lin([1], LAB[i], p), LAB[j], p)        # (Y - s)(Y - s')
                # predicted: (Y - s)(Y - s')(Y - x) in V_C for x = record point
                if st is None or st == 'rank1':
                    continue
                x = st[1]
                assert x != 'inf'
                cub = mul_lin(pair_q, x, p)
                # cub in span(ker) iff rank[ker; cub] = 2
                assert len(nullspace_mod([ker[0], ker[1], cub], p)) == 2      # (Y-s)(Y-s')(Y-x) lies in V_C
                if common:
                    assert x in common                              # record point = base point
                    pointed += 1
                else:
                    fib += 1
                checked += 1
    assert checked > 200 and pointed > 100
    print(f"(1) pointed-base structure: {checked} genuine pierced sets through 100 bases checked; {pointed} through pointed bases"
          f" (record point = base point every time), {fib} through fibration bases (fibres of the cubic pencil)")


def cap_sample(n, seed):
    rng = np.random.default_rng(seed)
    N, Fsz = 128, 70
    idx = np.arange(N)
    invs = []
    for k in range(N):
        j = (k - idx) % N
        sel = idx < j
        invs.append((idx[sel], j[sel]))
    invs.append((idx[:64], idx[:64] + 64))
    K = np.arange(N)[:, None]
    out = []
    for _ in range(n):
        F = rng.choice(N, Fsz, replace=False)
        X = np.zeros(N, dtype=np.int64)
        X[F] = 1
        mk = np.array([int((X[a] & X[b]).sum()) for a, b in invs[:N]])
        best = 0
        for a, b in invs:
            sel = (X[a] & X[b]).astype(bool)
            A, B = a[sel], b[sel]
            if len(A) == 0:
                continue
            pa, pb = (K - A[None, :]) % N, (K - B[None, :]) % N
            hitA = (X[pa] == 1) & (pa != A[None, :])
            hitB = (X[pb] == 1) & (pb != B[None, :])
            lost = np.where(pa == B[None, :], 1, hitA.astype(int) + hitB.astype(int))
            mp = mk[:, None] - lost
            best = max(best, int((mp * (mp - 1)).sum(1).max()))
        out.append(max(best, 9 * int((mk * (mk - 1)).max())))
    return np.array(out, dtype=float)


def claim2_4():
    C1 = math.comb(127, 62)
    r58 = math.comb(128, 58) / C1
    assert abs(r58 - 1.1799) < 1e-4
    v = cap_sample(240, 400)
    mean, se = v.mean(), v.std() / math.sqrt(len(v))
    assert abs(mean - 12206) < 3 * se + 3 * 25, (mean, se)
    tw_scratch = r58 * 12206 / 1770
    nonpoly = r58 * 35 * 20 / 1770
    assert abs(tw_scratch - 8.137) < 0.005 and abs(nonpoly - 0.467) < 0.001
    C0 = math.comb(128, 63) / C1
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    Bc = r / 2 ** 128 / C1
    total = C0 + tw_scratch + nonpoly
    assert abs(Bc - 13.276) < 0.001 and abs(Bc - C0 - 11.244) < 0.001 and total < Bc
    print(f"(2) per-base cap: E[cap - 700] here {mean:.0f} +- {se:.0f} (240 bases); scratch 12206 +- 25 (3000 bases)")
    print(f"(4) TW <= {tw_scratch:.3f} + {nonpoly:.3f} C_1; census <= C_0 + TW = {total:.2f} C_1 = 2^{math.log2(total * C1):.2f}"
          f" < B = 2^{math.log2(r / 2 ** 128):.3f} (BLS12-381), margin {math.log2(Bc / total):.2f} bits")


def claim3():
    L, m = 16, 6
    D = m + 3
    p, MU = setup(L, m, 27)
    LAB = MU[0::2]
    idx = {v: i for i, v in enumerate(MU)}
    subs = list(itertools.combinations(range(L), m))
    Vm = np.zeros((len(subs), D), dtype=np.int64)
    YV, Y2V = np.zeros_like(Vm), np.zeros_like(Vm)
    for t, S in enumerate(subs):
        V = loc([LAB[i] for i in S], p)
        Vm[t, :m + 1], YV[t, 1:m + 2], Y2V[t, 2:m + 3] = V, V, V
    mask = [set(S) for S in subs]

    def weighted(f1, f2):
        f1, f2 = np.array(f1, dtype=np.int64), np.array(f2, dtype=np.int64)
        A, B, Cc, Dd = (Vm @ f1) % p, (YV @ f1) % p, (Vm @ f2) % p, (YV @ f2) % p
        E1, E2 = (Y2V @ f1) % p, (Y2V @ f2) % p
        W = 0
        for t in np.nonzero((A * Dd - B * Cc) % p == 0)[0]:
            a, b, c, d, e1, e2 = (int(A[t]), int(B[t]), int(Cc[t]), int(Dd[t]), int(E1[t]), int(E2[t]))
            if not any((u * z - v * s) % p for (u, v), (s, z) in (((a, c), (b, d)), ((a, c), (e1, e2)), ((b, d), (e1, e2)))):
                continue
            if a == 0 and c == 0:
                continue
            y = b * pow(a, -1, p) % p if a else d * pow(c, -1, p) % p
            if y not in idx:
                continue
            k2 = y * y % p
            fs = set(LAB[i] for i in range(L) if i not in mask[t])
            mm = sum(1 for s in fs if (k2 * pow(s, -1, p)) % p in fs and (k2 * pow(s, -1, p)) % p != s) // 2
            W += mm * (mm - 1)
        return W
    bare = max(weighted(comb_f([(1, 0), (a, 'inf')], D, m, p), evf(y, D, m, p)) for a in MU[::5] for y in MU[1::6])
    pts = MU + [0, 'inf']
    best = 0
    for _ in range(800):
        rc = lambda: random.choice(MU) if random.random() < 0.8 else random.randrange(1, p)
        t1 = [(rc(), z) for z in random.sample(pts, random.choice([2, 3]))]
        t2 = [(rc(), z) for z in random.sample(pts, random.choice([1, 2, 3]))]
        best = max(best, weighted(comb_f(t1, D, m, p), comb_f(t2, D, m, p)))
    assert bare > 0 and best <= bare
    print(f"(3) L = 16: bare-evaluation pencil weighted census {bare}; best of 800 structured pencils {best}")


if __name__ == "__main__":
    claim1()
    claim2_4()
    claim3()
    print("all claims hold")
