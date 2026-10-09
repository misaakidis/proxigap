"""o026gp -- the radix-2 DFT framework (note RADIX2_DFT_FRAMEWORK_20261009.md).

One level-free Laurent polynomial per shape, g_K(z) = Phi_N(z^k_1, ..., z^k_N) over Z[i].  Level n reads it at zeta_2n.
Writing i = z^(n/2) and folding exponents mod 2n gives the DFT input (integer vector of length 2n); the certificate is one
output bin of the length-2n DFT, computed by the radix-2 butterfly with twiddles -1, i, zeta_8, zeta_16, ... (one per turn).

Claims.
  (1) [P] The butterfly equals the direct certificate in Z[zeta_2n]            (n = 64; N = 5, 7; generic, one couple, two couples).
  (2) [P] Truncation: the least bin valuation at stage j is v(G) rounded down to a multiple of n/2^j.  Turns measure, they do
          not decide: G = 0 iff the stage-0 fold (antipodal balance of the exponent counts) is the zero vector.
  (3) [P] Digit rule: the carry digit at stage j is 1 iff the set of minimal bins of stage j-1 is invariant under the half shift
          e -> e + n/2^j; after a carry the minimal set halves to the pairs, after a non-carry it shrinks to the unpaired bins.
  (4) [P] v(G) = n*c + ord, c = 2-adic content of the stage-0 integer vector, M = positions where its odd part is odd, and
          ord = min{k : #{e in M : digits(k) subset digits(e)} is odd}  (Lucas; the order of vanishing of sum_{e in M} y^e at y = 1).
  (5) [T] The universal certificate Phi_5: 8602 monomials, exponents in [-4, 4], content exactly 2 (every coefficient in 2 Z[i],
          not all in (1+i)^3), every exponent sum = 2 mod 4, symmetric under transpositions of the points.
  (6) [P] Swap factor: two monomials exchanged by transposing points s, t with exponent difference d combine as 1 + zeta^(d Delta),
          Delta = k_s - k_t, of valuation 2^v2(d Delta + n) (infinite when d Delta = n mod 2n).  Checked for every m: v(1 + zeta^m).
  (7) [P] Inverse and lower levels: the even bins of the length-2n DFT are the certificates of the same shape at level n/2
          (bin 2 at level n equals the level-n/2 certificate), and the folded counts are recovered from all 2n bins divided by 2n.
  (8) [T]/[P] The unit alphabet.  The 16 orbits of Phi_5 with unit content are exactly the hole shifts rho - 4*1_T of the Weyl
          vector rho = (4, 3, 2, 1, 0) with t_1 = t_5 (the entries 4 and 0 move together), coefficients 2i times +-1, +-5, +-25; so
          G = 2i * sum_T m_T(X) mod 4, with m_T the monomial symmetric functions (the shadow S of the theorems note, Theta33).
          Each m_T(S) is a Vandermonde mod 2: v(m_T(S)) = E(S) for every T when E(S) < n, and then v(G) = n + E(S) + 20: the hole
          energy 20 is the forced cancellation among the 16 unit orbits (n = 128, 20 random admissible 5-sets with E < n).
  (9) [M] Classical form (note section 10).  With K the agreement set of H + 1 Chebyshev nodes of T_N (N = 32, H = 16), sigma =
          sign T_H = sqrt2 T_H on the nodes, J_K the interpolant of sigma T_4 on K, W_E the error locator with Chebyshev
          coefficients w_j and P+- = W_E(+-cos pi/4):  J_K(c0) - J_K(-c0) = q(-c0)/P- - q(c0)/P+ with
          q = (sqrt2/4)[w_{H-4} + 2 w_{H-3} T_1 + 2 w_{H-2} T_2 + 2 w_{H-1} T_3]  (100 random error sets, relative error < 1e-4).
Runtime: about 10 s.
"""
import itertools
import math
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


# ---------- Laurent polynomials in z over Z[i]: dict exp -> (a, b) = a + b i ----------
def ladd(P, Q):
    R = dict(P)
    for e, (a, b) in Q.items():
        x, y = R.get(e, (0, 0))
        x, y = x + a, y + b
        if x or y:
            R[e] = (x, y)
        elif e in R:
            del R[e]
    return R


def lscal(c, P):
    a, b = c
    return {e: (a * x - b * y, a * y + b * x) for e, (x, y) in P.items() if (a * x - b * y, a * y + b * x) != (0, 0)}


def lmul(P, Q):
    R = {}
    for e1, (a, b) in P.items():
        for e2, (c, d) in Q.items():
            x, y = R.get(e1 + e2, (0, 0))
            R[e1 + e2] = (x + a * c - b * d, y + a * d + b * c)
    return {e: v for e, v in R.items() if v != (0, 0)}


ONE = {0: (1, 0)}


def universal_g(ks):
    """Phi_N at sigma_i = z^k_i over Z[i]: G = Q2 tauQ1 + tauQ2 Q1 + 2(N-1) Q1 tauQ1 (theorems note Theta0)."""
    N = len(ks)
    y = [{k: (1, 0), -k: (1, 0)} for k in ks]
    yp = [lscal((0, 1), {k: (1, 0), -k: (-1, 0)}) for k in ks]

    def esym(vs, m):
        e = [ONE] + [{} for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = ladd(e[r], lmul(v, e[r - 1]))
        return e

    def qs(vs):
        a, b = {}, ONE
        for eta in vs:
            a, b = ladd(b, lscal((-1, 0), lmul(eta, a))), ladd(lscal((2, 0), a), lscal((-1, 0), lmul(eta, b)))
        e = esym(vs, 3)
        return ladd(lmul(e[1], a), b), ladd(lmul(e[3], a), lmul(e[2], b))

    q1, q2 = qs(y)
    p1, p2 = qs(yp)
    return ladd(ladd(lmul(q2, p1), lmul(p2, q1)), lscal((2 * (N - 1), 0), lmul(q1, p1)))


# ---------- the butterfly ----------
def dft_input(g, n):
    A = [0] * (2 * n)
    for e, (a, b) in g.items():
        A[e % (2 * n)] += a
        A[(e + n // 2) % (2 * n)] += b
    return A


def butterfly(g, n, C):
    A = dft_input(g, n)
    cur = [C.scal(A[e] - A[e + n], C.mono(0)) for e in range(n)]
    stages = [cur]
    h = n
    while h > 1:
        h //= 2
        w = C.mono(h)
        cur = [C.add(cur[e], C.mul(w, cur[e + h])) for e in range(h)]
        stages.append(cur)
    return stages


def admissible(ks, n):
    return all(k % 4 == 1 for k in ks) and len({k % n for k in ks}) == len(ks)


def claims_1_to_4(n=64):
    C = Cyc(n)
    rng = random.Random(5)
    ks_all = [k for k in range(1, 2 * n, 4)]

    def samp(N, forced=()):
        while True:
            kk = list(forced) + rng.sample([k for k in ks_all if k not in forced], N - len(forced))
            if admissible(kk, n):
                return kk

    cases = [samp(5) for _ in range(4)] + [samp(7) for _ in range(4)]
    cases += [samp(7, (1, 1 + n // 2)) for _ in range(2)] + [samp(7, (1, 1 + n // 2, 1 + n // 4, 1 + 3 * n // 4)) for _ in range(2)]
    contents = Counter()
    for ks in cases:
        g = universal_g(ks)
        st = butterfly(g, n, C)
        G = st[-1][0]
        assert G == C.G(ks), "(1) butterfly != direct certificate"
        vG = C.val(G)
        assert vG is not None
        # (4)
        A = dft_input(g, n)
        c_e = [A[e] - A[e + n] for e in range(n)]
        gcd = 0
        for x in c_e:
            gcd = math.gcd(gcd, x)
        c = v2(gcd)
        M = [e for e in range(n) if (c_e[e] >> c) & 1]
        ordk = min(k for k in range(n) if sum(1 for e in M if (k & ~e) == 0) % 2 == 1)
        assert vG == n * c + ordk, ("(4)", ks, vG, c, ordk)
        contents[c] += 1
        # (2), (3)
        h = n
        for j in range(1, len(st)):
            h //= 2
            vals = [C.val(a) for a in st[j - 1]]
            m = min(v for v in vals if v is not None)
            assert m == (vG // (2 * h)) * (2 * h), ("(2)", ks, j, m, vG)
            minset = {e for e, v in enumerate(vals) if v == m}
            invariant = all(((e + h) % (2 * h)) in minset for e in minset)
            vals2 = [C.val(a) for a in st[j]]
            m2 = min(v for v in vals2 if v is not None)
            assert m2 - m == (h if invariant else 0), ("(3)", ks, j)
            minset2 = {e for e, v in enumerate(vals2) if v == m2}
            if invariant:
                assert minset2 == {e for e in minset if e < h}, ("(3) carry: pairs", ks, j)
            else:
                assert minset2 == {e % h for e in minset if ((e + h) % (2 * h)) not in minset}, ("(3) no carry: unpaired", ks, j)
        assert m2 == vG
    return len(cases), dict(contents)


def claim_5():
    N, B = 5, 20
    ks = [B**i for i in range(N)]
    g = universal_g(ks)

    def decode(m):
        a = []
        for _ in range(N):
            d = m % B
            if d > B // 2:
                d -= B
            a.append(d)
            m = (m - d) // B
        assert m == 0
        return tuple(a)

    veps = lambda ab: v2(ab[0] ** 2 + ab[1] ** 2)
    coeffs = {decode(m): ab for m, ab in g.items()}
    assert len(coeffs) == 8602, len(coeffs)
    assert max(abs(x) for a in coeffs for x in a) == 4
    assert min(veps(ab) for ab in coeffs.values()) == 2
    assert all(sum(a) % 4 == 2 for a in coeffs)
    for a, ab in coeffs.items():
        for i in range(1, N):
            b = list(a)
            b[0], b[i] = b[i], b[0]
            assert coeffs.get(tuple(b)) == ab, "(5) not symmetric"
    return coeffs


def claim_8(coeffs, n=128):
    veps = lambda ab: v2(ab[0] ** 2 + ab[1] ** 2)
    orbits = {}
    for a, ab in coeffs.items():
        orbits[tuple(sorted(a, reverse=True))] = ab
    assert len(orbits) == 178, len(orbits)
    units = {k: ab for k, ab in orbits.items() if veps(ab) == 2}
    rho = (4, 3, 2, 1, 0)
    expected = {}
    for T in itertools.product((0, 1), repeat=5):
        if T[0] == T[4]:
            expected[tuple(sorted((r - 4 * t for r, t in zip(rho, T)), reverse=True))] = T
    assert set(units) == set(expected), "(8) unit orbits are not the t1 = t5 hole shifts of rho"
    assert all(a == 0 and abs(b) in (2, 10, 50) for (a, b) in units.values()), "(8) coefficients"
    C = Cyc(n)
    I_vec = C.mono(n // 2)
    rng = random.Random(21)
    ks_all = [k for k in range(1, 2 * n, 4)]

    def m_orbit(key, ks):
        hist = Counter()
        for perm in set(itertools.permutations(key)):
            hist[sum(p * k for p, k in zip(perm, ks)) % (2 * n)] += 1
        v = [0] * n
        for e, c in hist.items():
            if e < n:
                v[e] += c
            else:
                v[e - n] -= c
        return v

    done = 0
    while done < 20:
        S = rng.sample(ks_all, 5)
        if not admissible(S, n):
            continue
        E = sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))
        if E >= n:
            continue
        G = C.G(S)
        tot = [0] * n
        for k in units:
            mv = m_orbit(k, S)
            assert C.val(mv) == E, ("(8) v(m_T) != E", S, k)
            tot = C.add(tot, mv)
        diff = C.sub(G, C.scal(2, C.mul(I_vec, tot)))
        assert all(x % 4 == 0 for x in diff), "(8) G != 2i S mod 4"
        assert C.val(G) == n + E + 20, ("(8) v(G)", S, C.val(G), n + E + 20)
        done += 1
    return len(units), done


def claim_6(n=64):
    C = Cyc(n)
    for m in range(2 * n):
        val = C.val(C.add(C.mono(0), C.mono(m)))
        if m == n:
            assert val is None
        else:
            assert val == 2 ** v2(m + n), (m, val)
    return True


def claim_7(n=32):
    C, C2 = Cyc(n), Cyc(n // 2)
    rng = random.Random(9)
    ks_all = [k for k in range(1, 2 * n, 4)]
    done = 0
    while done < 3:
        ks = rng.sample(ks_all, 5)
        if not admissible(ks, n):
            continue
        # X^2 at level n/2 need not be admissible for the identity "even bin = lower level"; it is a polynomial identity.
        g = universal_g(ks)
        A = dft_input(g, n)
        # bin 2: evaluate at zeta_2n^2 = zeta_n; compare with the level-n/2 certificate embedded by doubling exponents
        bin2 = [0] * n
        for e in range(2 * n):
            if A[e]:
                bin2 = C.add(bin2, C.scal(A[e], C.mono(2 * e)))
        low = C2.G([k % n for k in ks])
        emb = [0] * n
        for e in range(n // 2):
            if low[e]:
                emb = C.add(emb, C.scal(low[e], C.mono(2 * e)))
        assert bin2 == emb, "(7) even bin != lower level"
        # inverse: sum_c G(zeta^c) zeta^(-ce) = 2n * A_e  (all 2n bins, exact in Z[zeta_2n])
        bins = []
        for cc in range(2 * n):
            v = [0] * n
            for e in range(2 * n):
                if A[e]:
                    v = C.add(v, C.scal(A[e], C.mono(cc * e)))
            bins.append(v)
        for e in (0, 1, 7, n + 3):
            tot = [0] * n
            for cc in range(2 * n):
                tot = C.add(tot, C.mul(bins[cc], C.mono(-cc * e)))
            assert tot == C.scal(2 * n * A[e], C.mono(0)), "(7) inverse DFT"
        done += 1
    return done


def claim_9(N=32, trials=100):
    import numpy as np
    from numpy.polynomial import chebyshev as Ch, polynomial as Pl
    H = N // 2
    th = (2 * np.arange(N) + 1) * np.pi / (2 * N)
    x = np.cos(th)
    sigma = np.sign(np.cos(H * th))
    assert np.allclose(sigma, np.sqrt(2) * np.cos(H * th))
    c0 = np.cos(np.pi / 4)
    rng = random.Random(2)
    worst = 0.0
    for _ in range(trials):
        E = sorted(rng.sample(range(N), H - 1))
        K = [i for i in range(N) if i not in E]
        coef = np.linalg.solve(Ch.chebvander(x[K], H), sigma[K] * np.cos(4 * th[K]))
        lhs = Ch.chebval(c0, coef) - Ch.chebval(-c0, coef)
        WE = Pl.polyfromroots(x[E])
        w = Ch.poly2cheb(WE)
        Pp, Pm = Pl.polyval(c0, WE), Pl.polyval(-c0, WE)
        q = lambda t: (np.sqrt(2) / 4) * (w[H - 4] + 2 * w[H - 3] * t + 2 * w[H - 2] * (2 * t * t - 1) + 2 * w[H - 1] * (4 * t**3 - 3 * t))
        rhs = q(-c0) / Pm - q(c0) / Pp
        worst = max(worst, abs(lhs - rhs) / (abs(lhs) + 1e-300))
    assert worst < 1e-4, worst
    return worst


if __name__ == "__main__":
    import time
    t0 = time.time()
    ncases, contents = claims_1_to_4()
    print(f"(1)-(4) butterfly = certificate, truncation, digit rule, v(G) = n c + ord: {ncases} sets at n = 64; contents {contents}")
    coeffs = claim_5()
    print(f"(5) Phi_5: {len(coeffs)} monomials, content 2, exponent sums = 2 mod 4, symmetric")
    nu, nsets = claim_8(coeffs)
    print(f"(8) unit alphabet: {nu} hole-shifted Weyl orbits with t1 = t5; G = 2i sum m_T mod 4; v(m_T) = E and v(G) = n + E + 20 on {nsets} sets at n = 128")
    print(f"(6) v(1 + zeta^m) = 2^v2(m + n) for all m != n at n = 64: {claim_6()}")
    print(f"(7) even bins are the lower level, inverse DFT exact: {claim_7()} sets at n = 32")
    print(f"(9) classical form: Chebyshev aliasing of four coefficients, relative error {claim_9():.1e} on 100 sets at N = 32")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
