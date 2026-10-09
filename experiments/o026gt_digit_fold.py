"""o026gt -- the digit-fold theorem: the certificate's depth from the u-digits of the Pell product (framework note, section 30).

Setting (o026gs): z = q_2 sigma(q_1) in Z[zeta_n] (the Pell product one rung down), sigma the half turn zeta_n -> -zeta_n, and the
certificate G = zeta_n^{1+n/4} ( Tr z + 2(N-1) N(q_1) ).  Let u = zeta_n - 1 (v(u) = 2 in level-2n units), write the normalised product
z' = z / (2^t (1+i)^h) with v(z') < n/2, and expand z' = sum_j g_j u^j (j < n/4, g_j in Z[i]) and A' = Tr(z')/2 = sum_j a_j u^j.

Claims (levels 32 and 64, N = 5, 7, sampled; two configurations at level 128).
  (1) [P]/[T] sigma acts on the u-expansion as u -> -2 - u (exactly, on the degree < n/4 representation with Z[i] coefficients).
  (2) [P]/[T] digit-fold identity: modulo (1+i), a_j = g_j + g_{j+1} for j even and a_j = 0 for j odd.
  (3) [P]/[T] if j* is the first even j < n/4 - 1 with g_j, g_{j+1} of different unit status, then v(A') = 2 j* exactly; and
      v(G) = (v(z) - v(z')) + n + v(A')  (content of the Pell product, one turn, the trace channel), the constant term being deeper.
  (4) [T] the unit digits of z' come in adjacent pairs at even positions (the Pell product is fold-odd to first order); when no pair is
      broken below n/4, A' has half-turn content (v(A') >= n/2) and the depth is decided one half-turn layer deeper.
  (5) [T] the mirror relation behind the pairing (section 33): write the normalised Pell coordinates modulo (1+i) in fold channels,
      q_j' = A_j(w) + (1+u) B_j(w) with w = u^2 (A_j, B_j in F_2[w], truncated at degree n/8).  Then A_1 A_2 = (1 + w) B_1 B_2 in every
      sample, i.e. q_j' = B_j (zeta_n + r_j) with r_1 r_2 = zeta_n^2: the two effective points are mirror images about zeta_n, so the
      product is zeta_n times a unit times a square and its digits pair.
Runtime: under a minute.
"""
import random
import sys
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def pell_product(C, ks):
    n = C.n
    H = n // 2
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]
    I = C.mono(H)

    def esym(vs, m):
        e = [C.mono(0)] + [[0] * n for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = C.add(e[r], C.mul(v, e[r - 1]))
        return e

    def qs(vs):
        a, b = [0] * n, C.mono(0)
        for eta in vs:
            a, b = C.sub(b, C.mul(eta, a)), C.sub(C.scal(2, a), C.mul(eta, b))
        e = esym(vs, 3)
        return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))

    q1, q2 = qs([C.add(p, q) for p, q in zip(X, Xi)])
    p1, p2 = qs([C.mul(I, C.sub(p, q)) for p, q in zip(X, Xi)])
    u_inv = C.mono((-(2 + H)) % (2 * n))
    z, sz = C.mul(C.mul(q2, p1), u_inv), C.mul(C.mul(p2, q1), u_inv)
    rest = C.mul(C.scal(2 * (len(ks) - 1), C.mul(q1, p1)), u_inv)
    return z, sz, rest


def div2(v):
    assert all(c % 2 == 0 for c in v)
    return [c // 2 for c in v]


def div1pi(C, v):
    return div2(C.mul(v, C.sub(C.mono(0), C.mono(C.n // 2))))


def v1pi(a, b):
    if a == 0 and b == 0:
        return 10**9
    k = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2
        k += 1
    return k


def u_coeffs(C, v):
    n = C.n
    Q = n // 4
    assert all(v[e] == 0 for e in range(1, n, 2))
    return [(sum(comb(e, j) * v[2 * e] for e in range(Q)), sum(comb(e, j) * v[2 * e + n // 2] for e in range(Q))) for j in range(Q)]


def check(C, ks):
    n = C.n
    Q = n // 4
    z, sz, rest = pell_product(C, ks)
    vz = C.val(z)
    t, r = divmod(vz, n)
    h = r // (n // 2)
    zn, szn = z, sz
    for _ in range(t):
        zn, szn = div2(zn), div2(szn)
    for _ in range(h):
        zn, szn = div1pi(C, zn), div1pi(C, szn)
    g, sg = u_coeffs(C, zn), u_coeffs(C, szn)
    pred_sigma = [(sum((-1) ** j * comb(j, m) * 2 ** (j - m) * g[j][0] for j in range(m, Q)),
                   sum((-1) ** j * comb(j, m) * 2 ** (j - m) * g[j][1] for j in range(m, Q))) for m in range(Q)]
    assert pred_sigma == sg, ("claim 1", ks)
    A = div2(C.add(zn, szn))
    a = u_coeffs(C, A)
    dg = [v1pi(*x) == 0 for x in g]
    da = [v1pi(*x) == 0 for x in a]
    for j in range(Q - 1):
        assert da[j] == ((dg[j] ^ dg[j + 1]) if j % 2 == 0 else False), ("claim 2", ks, j)
    jstar = next((j for j in range(0, Q - 1, 2) if dg[j] != dg[j + 1]), None)
    vA = C.val(A)
    vG = C.val(C.G(ks))
    if jstar is not None:
        assert vA == 2 * jstar, ("claim 3a", ks, jstar, vA)
    else:
        assert vA >= n // 2, ("claim 4", ks, vA)
    assert C.val(rest) > vz - C.val(zn) + n + vA, ("constant term not deeper", ks)
    assert vG == (vz - C.val(zn)) + n + vA, ("claim 3b", ks, vG, vz, C.val(zn), vA)
    paired = all(dg[j] == dg[j + 1] for j in range(0, Q - 1, 2))
    return jstar, paired, "".join("1" if d else "0" for d in dg)


def pell_coords(C, ks):
    n = C.n
    H = n // 2
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]

    def esym(vs, m):
        e = [C.mono(0)] + [[0] * n for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = C.add(e[r], C.mul(v, e[r - 1]))
        return e

    def qs(vs):
        a, b = [0] * n, C.mono(0)
        for eta in vs:
            a, b = C.sub(b, C.mul(eta, a)), C.sub(C.scal(2, a), C.mul(eta, b))
        e = esym(vs, 3)
        return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))

    Q1, Q2 = qs([C.add(p, q) for p, q in zip(X, Xi)])
    zinv = C.mono(2 * n - 1)
    return C.mul(Q1, zinv), C.mul(Q2, zinv)


def normalise(C, v):
    n = C.n
    val = C.val(v)
    t, r = divmod(val, n)
    h = r // (n // 2)
    for _ in range(t):
        v = div2(v)
    for _ in range(h):
        v = div1pi(C, v)
    return v


def polymul(p, q, L):
    r = [0] * L
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b and i + j < L:
                    r[i + j] ^= 1
    return r


def check_mirror(C, ks):
    n = C.n
    L = n // 8
    q1, q2 = pell_coords(C, ks)
    d = [[1 if v1pi(*x) == 0 else 0 for x in u_coeffs(C, normalise(C, q))] for q in (q1, q2)]
    A = [[dd[2 * i] ^ dd[2 * i + 1] for i in range(L)] for dd in d]
    B = [[dd[2 * i + 1] for i in range(L)] for dd in d]
    assert polymul(A[0], A[1], L) == polymul(polymul(B[0], B[1], L), [1, 1], L), ("claim 5", ks)


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(41)
    broken = unbroken = 0
    for n, N_list, reps in ((32, (5, 7), 4), (64, (5, 7), 4), (128, (5, 7), 1)):
        C = Cyc(n)
        ks_all = list(range(1, 2 * n, 4))
        for N in N_list:
            for _ in range(reps):
                while True:
                    ks = sorted(rng.sample(ks_all, N))
                    if len({k % n for k in ks}) == N:
                        break
                jstar, paired, pattern = check(C, ks)
                check_mirror(C, ks)
                if jstar is None:
                    unbroken += 1
                else:
                    broken += 1
                print(f"n={n} N={N} ks={ks}: digits {pattern} first broken pair {jstar}")
    print(f"claims 1-3 and 5 hold on all {broken + unbroken} configurations; {broken} with a broken pair (depth predicted exactly), {unbroken} fully paired (depth decided one layer deeper)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
