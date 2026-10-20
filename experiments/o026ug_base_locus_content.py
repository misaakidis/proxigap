"""o026ug — the base-locus statement of peel note §12.3 is a characteristic-zero content statement (toy census).

Setting (peel note §12.3, one-class levels): syndrome space with coordinates z_0..z_h (h + 1 = N/2), the column of
x in mu_N is c_x = (x^j)_j, and for every t-subset T of mu_N (t = h + 1 - c) the flat span{c_x : x in T} has codimension c.
I_D is the space of degree-D forms vanishing on every flat. A coordinate line L(j1, j2) (the syndrome line of a
monomial pencil: a monomial's syndrome is a coordinate vector) meets the flats in at most D points over a field F
as soon as some F-form of I_D does not vanish on L ("L is not in the base locus Bs_F").

Claims.
 [P] (integrality) I_D is defined over Q (the set of flats is Galois-stable) and each weight space for the torus
     z_j -> w^j z_j is a coordinate subspace, so I_D has a basis of weight-homogeneous integer forms. An integer form
     vanishing on all flats in characteristic zero vanishes on all flats over F_p for every p with mu_N in F_p
     (reduce the identity F(sum lam_x c_x) = 0 in Z[zeta][lam] modulo a prime above p). Hence
         p does not divide c_L(D)  ==>  L is not in Bs_{F_p},
     where c_L(D) is the gcd of the coefficients of F|_L over integer forms F in I_D. And c_L(D') | c_L(D) for D' >= D
     (multiply by z_{j1}^{D'-D}). So the statement "the monomial line is not in Bs_r" follows from r not dividing one
     characteristic-zero integer, the content, not from a minor being a unit at r.
 [T] (toy census, exact) the contents at the smallest sizes:
       N = 8,  c = 2, D = 7 : dim I_7 = 2 (weights 6 and 7); all 6 coordinate lines have content 1.
       N = 16, c = 6, D = 3 : dim I_3 = 20; 25 lines have a +-1 restriction coefficient, 3 lines lie in Bs.
       N = 16, c = 6, D = 4 : dim I_4 = 130; 27 lines have a +-1 coefficient, line (6,7) has content dividing 2.
       N = 16, c = 5, D = 5 : 18 lines with content 1, 10 in Bs;  D = 6 : 25 lines outside Bs, contents in {1, 3}.
     The forms of the first three rows are verified to vanish on every flat EXACTLY modulo the BLS12-381 scalar r
     (grid evaluation, exact by the combinatorial Nullstellensatz). Only the primes 2 and 3 (<= D) ever occur.
 [C] the content c_L(D) is supported on primes <= D and on 2. Under it, peel §12.3's base-locus statement holds at
     every prime above 2^{122.2} (BLS12-381 and BN254 included), from characteristic zero alone.
Caveats (peel note 13.5): in every row above a weight-homogeneous restriction has at most two terms (m = N/gcd(j2-j1,N) > D/2),
so the small contents are forced by the torus and are not evidence for [C]; and r not dividing c_L is a field-half statement like
(A2), only weaker. Further caveats: the toys with c = 5, 6 are far from the prize regime (c = 3 with h + 1 = 128); the regime analogue N = 16, c = 2
has I_D = 0 up to D = 8 (scratch run) and is out of reach of this method; the contents are gcds over a Q-basis (RREF,
CRT over 12 primes, rational reconstruction), so the true lattice content divides the reported one.
The prize is not proved.

Runtime: about 1 minute (numpy + stdlib).
"""
import itertools
import random
from fractions import Fraction
from math import factorial, gcd

import numpy as np

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def root_of_unity(N, p):
    g = 2
    while True:
        w = pow(g, (p - 1) // N, p)
        if pow(w, N // 2, p) != 1:
            return w
        g += 1


def monos(nv, D):
    if nv == 1:
        yield (D,)
        return
    for a in range(D, -1, -1):
        for rest in monos(nv - 1, D - a):
            yield (a,) + rest


def weight_blocks(N, D):
    by = {}
    for m in monos(N // 2, D):
        by.setdefault(sum(j * a for j, a in enumerate(m)) % N, []).append(m)
    return by


def power_rows(N, c, D, p, mons, k, rng):
    """k random D-th powers l^D, l in U_T, projected to the monomials `mons` (multinomial coefficients included)."""
    h1, t = N // 2, N // 2 - c
    w = root_of_unity(N, p)
    pts = [pow(w, e, p) for e in range(N)]
    fact = [1] * (D + 1)
    for i in range(1, D + 1):
        fact[i] = fact[i - 1] * i % p
    invf = np.array([pow(f, p - 2, p) for f in fact], dtype=np.int64)
    E = np.array(mons, dtype=np.int64)
    coef = np.full(len(mons), fact[D], dtype=np.int64)
    for j in range(h1):
        coef = coef * invf[E[:, j]] % p
    out = np.zeros((k, len(mons)), dtype=np.int64)
    for i in range(k):
        T = rng.sample(pts, t)
        lam = [rng.randrange(p) for _ in T]
        lin = [sum(l * pow(x, j, p) for l, x in zip(lam, T)) % p for j in range(h1)]
        v = coef.copy()
        for j in range(h1):
            pw = np.array([pow(lin[j], a, p) for a in range(D + 1)], dtype=np.int64)
            v = v * pw[E[:, j]] % p
        out[i] = v
    return out


def kernel_mod_p(A, p):
    """RREF kernel basis (canonical: free columns get unit vectors)."""
    A = [list(map(int, row)) for row in A]
    n = len(A[0])
    piv, r = [], 0
    for col in range(n):
        k = next((i for i in range(r, len(A)) if A[i][col]), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        inv = pow(A[r][col], p - 2, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col]:
                f = A[i][col]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        piv.append(col)
        r += 1
    free = [j for j in range(n) if j not in piv]
    basis = []
    for fj in free:
        v = [0] * n
        v[fj] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-A[i][fj]) % p
        basis.append(v)
    return free, basis


def ratrec(a, m):
    r0, r1, s0, s1 = m, a % m, 0, 1
    while 2 * r1 * r1 > m:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return Fraction(r1, s1)


def integer_forms(N, c, D, nprimes=12):
    """Weight-homogeneous primitive integer forms spanning I_D (over Q), per weight."""
    by = weight_blocks(N, D)
    primes, q = [], 2 ** 30
    while len(primes) < nprimes:
        q += 1
        if (q - 1) % N == 0 and is_prime(q):
            primes.append(q)
    M = 1
    for p in primes:
        M *= p
    forms = {}
    for wt, mons in by.items():
        afac = [1] * len(mons)
        for i, m in enumerate(mons):
            for a in m:
                afac[i] *= factorial(a)
        ker = []
        for p in primes:
            rng = random.Random(1000 + wt)
            Rw = power_rows(N, c, D, p, mons, len(mons) + 20, rng)
            A = (Rw.astype(object) * np.array([f % p for f in afac], dtype=object)) % p
            ker.append(kernel_mod_p(A.tolist(), p))
        frees = {tuple(f) for f, _ in ker}
        assert len(frees) == 1, "rank changed between the large primes"
        vecs = []
        for k in range(len(ker[0][1])):
            v = []
            for i in range(len(mons)):
                a, mod = 0, 1
                for p, (_, b) in zip(primes, ker):  # CRT
                    x = b[k][i]
                    t = ((x - a) * pow(mod, -1, p)) % p
                    a, mod = a + mod * t, mod * p
                v.append(ratrec(a, M))
            den = 1
            for x in v:
                den = den * x.denominator // gcd(den, x.denominator)
            iv = [int(x * den) for x in v]
            g = 0
            for x in iv:
                g = gcd(g, x)
            vecs.append([x // g for x in iv])
        if vecs:
            forms[wt] = (mons, vecs)
    return forms


def contents(N, forms):
    h1 = N // 2
    out = {}
    for j1 in range(h1):
        for j2 in range(j1 + 1, h1):
            g = 0
            for mons, vecs in forms.values():
                for v in vecs:
                    for m, co in zip(mons, v):
                        if co and all(a == 0 for j, a in enumerate(m) if j not in (j1, j2)):
                            g = gcd(g, co)
            out[(j1, j2)] = g
    return out


def verify_at(N, c, D, forms, p):
    """Exact: every form vanishes on every flat over F_p (grid of side D+1 in both affine charts)."""
    h1, t = N // 2, N // 2 - c
    w = root_of_unity(N, p)
    pts = [pow(w, e, p) for e in range(N)]
    allf = [(mons, v) for mons, vecs in forms.values() for v in vecs]
    for T in itertools.combinations(range(N), t):
        cols = [[pow(pts[k], j, p) for j in range(h1)] for k in T]
        for lead in (1, 0):
            for lam in itertools.product(range(D + 1), repeat=t - 1):
                coef = (lead,) + lam
                z = [sum(cf * col[j] for cf, col in zip(coef, cols)) % p for j in range(h1)]
                pw = [[pow(z[j], a, p) for a in range(D + 1)] for j in range(h1)]
                for mons, v in allf:
                    s = 0
                    for m, co in zip(mons, v):
                        if co:
                            term = co
                            for j, a in enumerate(m):
                                if a:
                                    term = term * pw[j][a] % p
                            s += term
                    if s % p:
                        return False
    return True


def prime_support(vals):
    ps = set()
    for x in vals:
        x = abs(x)
        q = 2
        while x > 1 and q <= x:
            while x % q == 0:
                ps.add(q)
                x //= q
            q += 1
    return ps


if __name__ == "__main__":
    # N = 8, c = 2, D = 7
    f = integer_forms(8, 2, 7)
    assert {w: len(v[1]) for w, v in f.items()} == {6: 1, 7: 1}
    ct = contents(8, f)
    assert all(g == 1 for g in ct.values()), ct
    assert verify_at(8, 2, 7, f, R_BLS)
    print("N=8  c=2 D=7: dim I_D = 2, all 6 lines content 1, forms vanish on all flats mod r")

    # N = 16, c = 6, D = 3 and 4
    f = integer_forms(16, 6, 3)
    assert sum(len(v[1]) for v in f.values()) == 20
    ct = contents(16, f)
    assert sorted(L for L, g in ct.items() if g == 0) == [(0, 1), (0, 7), (6, 7)]
    assert all(g == 1 for g in ct.values() if g)
    assert verify_at(16, 6, 3, f, R_BLS)
    print("N=16 c=6 D=3: dim I_D = 20, 25 lines content 1, 3 lines in Bs, verified mod r")
    f = integer_forms(16, 6, 4)
    assert sum(len(v[1]) for v in f.values()) == 130
    ct = contents(16, f)
    assert all(g for g in ct.values()) and ct[(6, 7)] == 2 and sum(g == 1 for g in ct.values()) == 27
    assert verify_at(16, 6, 4, f, R_BLS)
    print("N=16 c=6 D=4: dim I_D = 130, 27 lines content 1, (6,7) content | 2, verified mod r")

    # N = 16, c = 5, D = 5 and 6 (contents only)
    sup = set()
    for D, nout in ((5, 18), (6, 25)):
        ct = contents(16, integer_forms(16, 5, D))
        assert sum(1 for g in ct.values() if g) == nout
        sup |= prime_support([g for g in ct.values() if g])
    assert sup <= {2, 3}, sup
    print("N=16 c=5 D=5,6: 18 / 25 lines outside Bs, contents supported on", sorted(sup))
    print("all claims hold; the prize is not proved")
