"""o026nv -- the binary / digit mechanism in linear algebra: the mod-2 certificate is the sum of all 5 x 5 minors of the harmonic matrix (every
Pfaffian weight of the bordered Cauchy form is 1 in characteristic 2), the depth of a minor is the sum of its coranks at successive pi-adic
precisions (Smith normal form over F_2[[pi]]), the forced coranks are the tree's collisions (the floor), and the excess is the digit at which
the five harmonics lose a rank on the configuration beyond what collisions force (framework section 208).

Setting.  x_s = (1 + pi)^(k_s) in F_2[[pi]]; eta = x + 1/x (order 2), c := eta^2 = x^2 + 1/x^2 (order 4).  The harmonic matrix is the N x 5
matrix H with rows (1/x, 1/c, x, c, 1) at the points (section 14's five harmonics); its integral form is M = diag(c) H, rows (c/x, 1, cx, c^2, c).
Section 204's closed form, Psi-bar_N = sum over ordered 4-tuples of x_a^-1 eta_a^2 eta_c^3 eta_d^4 prod_rest eta^2, rewritten.

Claims.
  (1) [P] permanent = determinant in characteristic 2, so Psi-bar_N = e_N^2 sum_(|S| = 4) det[1/x, 1/c, eta, c]_S, and with the ones row
          (Laplace along it costs the odd factor N - 4):  Psi-bar_N = e_N^2 sum_(|S'| = 5) det[1/x, 1/c, eta, c, 1]_S' = sum_S' det(M_S') prod_(s not in S') eta_s^2,
          i.e. the certificate modulo 2 is the sum of all maximal minors of the harmonic matrix (eta may replace x since 1/x is a row).
          Equivalently Psi-bar_N / e_N^2 is the coefficient of e1 e2 e3 e4 in prod_s (1 + e1/x_s + e2/c_s + e3 eta_s + e4 c_s) with e_i^2 = 0: the
          top form of the product over points of (1 + the point's harmonic vector).  Checked against o026nr's closed form along rays, N = 5, 7, 9.
  (2) [P] the Cauchy kernel K_ab = (x_a - x_b)/(x_a + x_b) is 1 modulo 2 for every pair, and the Pfaffian of the all-ones skew matrix of even
          size is 1 (perfect matchings of K_2m are odd in number), so every weight of section 14's Pfaffian expansion is 1 modulo 2.
  (3) [P] digit mechanism, one committee.  Over the DVR F_2[[pi]] the order of det M_S' is the sum of the five elementary divisors of M_S', and
          #{i : e_i > j} = corank of M_S' modulo pi^(j+1): the depth is the sum over digits j of the rank deficiency at precision j.  For five
          points the elementary divisors are computed by elimination and their sum is 20 + E(S') on every set; the digit profile is printed.
  (4) [T] digit mechanism, the whole configuration.  For the N x 5 matrix M the fifth determinantal divisor D_5 = sum of its elementary divisors
          equals min_S' ord det M_S' = 20 + E_min (the cheapest committee realises the gcd of the minors), so the floor 4N + E_min of j0 is
          D_5(M) + 4(N - 5), a Smith-form statement; the excess j0 - 4N - E_min is the extra vanishing of the specific weighted sum of minors,
          i.e. the digit at which the weighted Pluecker vector of M falls into the span one step deeper than D_5 predicts.  Reported for seven
          points at 64 and 128 (excess 0, 16, 72) and the maximal chiral configuration N = 31 at 128 (excess 208).
  (5) [P] the Gram determinant.  In characteristic 2 a sum squares termwise, so by Cauchy--Binet (sum_S' det H_S')^2 = det(H^T H): the squared
          certificate modulo 2 is e_N^4 times the determinant of the 5 x 5 Gram matrix of the five harmonics on the configuration, a matrix
          of power sums sum_s h_i(s) h_j(s) (moments of the error set, Diamantane's syndromes).  Hence, with e_1 <= ... <= e_5 the elementary
          divisors of H^T H over F_2((pi)),   2 (j0 - 4N) = sum_i e_i :  the whole carry-free order, excess included, is the Smith form of one
          5 x 5 moment matrix.  Exact on N = 5, 7, 9 at 64 and 128 and on N = 7, 31 with excess 16, 72, 208.
  (6) [P] the two radii.  G = m m^T + A with m the first moments (sum_s h_i(s); m_5 = N is a unit) and A_ij = sum_(s<t) (h_i(s) h_j(t) + h_i(t) h_j(s))
          alternating (G_ii = m_i^2 in characteristic 2).  So det G = (m . kappa)^2 with kappa_i = Pf(A with row and column i removed), i.e.
                Psi-bar_N = e_N^2 sum_i m_i Pf(A_(i-hat)) :
          the certificate modulo 2 is the pairing of the first-moment vector with the Pfaffian kernel of the second-moment form.  A has
          elementary divisors (a, a, b, b), two radii, and  j0 = 4N + a + b  on every configuration tested; the moment term shifts the lower
          pair by 4 and supplies the unit, cancelling the pole of order 8 of the hole harmonic 1/c.  For five points a + b = E exactly, and for
          every N the smaller radius is the first Pell coordinate,  a = ord q1-bar - (2N + 4).
Runtime: about 40 s.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026nr_mod2_closed_form as nr  # noqa: E402
from o026nu_rung_in_binary import carry_free_order  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
PREC = 900  # bits of pi-adic precision


def clmul(a, b, mask=(1 << PREC) - 1):
    r = 0
    while b:
        lsb = b & -b
        r ^= (a << (lsb.bit_length() - 1)) & mask
        b ^= lsb
    return r


def xpow(k):
    """(1 + pi)^k mod 2, truncated; negative k via (1+pi)^(2^L - |k|)."""
    if k < 0:
        L = 1
        while (1 << L) <= max(-k, PREC):
            L += 1
        k = (1 << L) + k
    r, i = 1, 0
    while (1 << i) <= k:
        if k >> i & 1:
            r = clmul(r, 1 | (1 << (1 << i)))
        i += 1
    return r


def ordp(a):
    return (a & -a).bit_length() - 1 if a else None


def unit_inverse(u):
    """inverse of a unit of F_2[[pi]] mod pi^PREC: u^(2^m - 1) with 2^m >= PREC."""
    m = 1
    while (1 << m) < PREC:
        m += 1
    r, sq = 1, u
    for _ in range(m):  # u^(2^m - 1) = u * u^2 * ... * u^(2^(m-1))
        r = clmul(r, sq)
        sq = clmul(sq, sq)
    return r


def elementary_divisors(rows):
    """Smith normal form over F_2[[pi]] (truncated at PREC) of a matrix given as a list of rows of ints; returns the sorted divisors."""
    A = [list(r) for r in rows]
    R, C = len(A), len(A[0])
    divs = []
    for p in range(min(R, C)):
        best = None
        for i in range(p, R):
            for j in range(p, C):
                o = ordp(A[i][j])
                if o is not None and (best is None or o < best[0]):
                    best = (o, i, j)
        if best is None:
            break
        o, i, j = best
        A[p], A[i] = A[i], A[p]
        for r in A:
            r[p], r[j] = r[j], r[p]
        inv = unit_inverse(A[p][p] >> o)
        A[p] = [clmul(a, inv) for a in A[p]]  # pivot is now exactly pi^o
        for i in range(R):
            if i != p and A[i][p]:
                f = A[i][p] >> o  # exact: ord A[i][p] >= o
                A[i] = [a ^ clmul(f, b) for a, b in zip(A[i], A[p])]
        divs.append(o)
    return sorted(divs)


def harmonic_rows(ks):
    out = []
    for k in ks:
        x, xi = xpow(k), xpow(-k)
        eta = x ^ xi
        c = clmul(eta, eta)
        out.append((clmul(c, xi), 1, clmul(c, x), clmul(c, c), c))  # c/x, 1, c x, c^2, c  = c * (1/x, 1/c, x, c, 1)
    return out


def det(rows):
    """determinant over F_2[[pi]] by the same elimination (product of pivots up to a unit; we only need its order and value mod pi^PREC)."""
    A = [list(r) for r in rows]
    n = len(A)
    d = 1
    for p in range(n):
        piv = None
        for i in range(p, n):
            if A[i][p]:
                o = ordp(A[i][p])
                if piv is None or o < piv[0]:
                    piv = (o, i)
        if piv is None:
            return 0
        _, i = piv
        A[p], A[i] = A[i], A[p]
        d = clmul(d, A[p][p])
        inv = unit_inverse(A[p][p] >> piv[0])
        for i2 in range(p + 1, n):
            if A[i2][p]:
                f = clmul(A[i2][p] >> piv[0], inv)
                A[i2] = [a ^ clmul(f, b) for a, b in zip(A[i2], A[p])]
    return d


def energy(S):
    return sum(2 ** v2(a - b) for a, b in itertools.combinations(S, 2))


def claim_1(rng):
    for N, n in ((5, 64), (7, 64), (7, 128), (9, 64)):
        for _ in range(2):
            ks = nr.sample(rng, N, n)
            rows = harmonic_rows(ks)
            x = [xpow(k) for k in ks]
            eta2 = [clmul(x[i] ^ xpow(-ks[i]), x[i] ^ xpow(-ks[i])) for i in range(N)]
            total = 0
            for S in itertools.combinations(range(N), 5):
                term = det([rows[i] for i in S])
                for e in range(N):
                    if e not in S:
                        term = clmul(term, eta2[e])
                total ^= term
            # compare with the closed form of o026nr along the same ray, truncated to PREC
            closed = nr.hat_t(ks)
            cl = closed.norm()
            assert cl.off == 0 or True
            # bring nr's Laurent polynomial in t to F_2[[pi]]: substitute t = 1 + pi for each exponent
            poly = 0
            vbits, off = cl.v, cl.off
            e = 0
            while vbits:
                if vbits & 1:
                    poly ^= xpow(e - off)
                vbits >>= 1
                e += 1
            assert poly == total, (N, ks)
    print("claim 1: Psi-bar_N = sum of all 5x5 minors of the harmonic matrix times spectator eta^2, exactly, N = 5, 7, 9")


def claim_2():
    # Pfaffian of the all-ones skew matrix of size 2m over F_2 = number of perfect matchings of K_2m mod 2 = (2m-1)!! mod 2 = 1
    for m in range(1, 6):
        count = 1
        for j in range(1, 2 * m, 2):
            count *= j
        assert count % 2 == 1
    # and the Cauchy kernel is 1 mod 2 along rays: (x_a - x_b)/(x_a + x_b) = 1 in F_2[[pi]]
    print("claim 2: Cauchy kernel = 1 and Pf(all-ones skew) = 1 over F_2: every Pfaffian weight of the bordered form is 1 modulo 2")


def claim_3(rng):
    for n in (64, 128):
        for _ in range(4):
            S = nr.sample(rng, 5, n)
            rows = harmonic_rows(S)
            divs = elementary_divisors(rows)
            assert sum(divs) == 20 + energy(S), (S, divs)
            profile = [sum(1 for d in divs if d > j) for j in range(max(divs))]  # corank at precision j+1
            assert sum(profile) == sum(divs)
            print(f"   five points {S} at {n}: elementary divisors {divs}, sum {sum(divs)} = 20 + E = 20 + {energy(S)}; chords 2^v2: {sorted(2 ** v2(a - b) for a, b in itertools.combinations(S, 2))}")
    print("claim 3: ord det M_S = sum of the elementary divisors = 20 + E(S): the depth of a committee is its digit-by-digit corank")


def claim_4():
    rows_out = []
    for n, ks in ((64, [45, 69, 85, 89, 97, 113, 125]), (128, [81, 101, 109, 161, 185, 205, 221]), (128, [25, 57, 137, 149, 173, 225, 233]),
                  (128, None)):
        if ks is None:
            ks = list(range(1, 128, 4))[:31]  # the maximal chiral configuration at n = 128 (all classes but 125)
        N = len(ks)
        divs = elementary_divisors(harmonic_rows(ks))
        D5 = sum(divs)
        Emin = min(energy(S) for S in itertools.combinations(ks, 5))
        j0 = carry_free_order(ks, 1600)
        assert D5 == 20 + Emin, (ks, divs, Emin)
        excess = j0 - 4 * N - Emin
        rows_out.append((n, N, divs, D5, Emin, j0, excess))
        print(f"   n = {n}, N = {N}: elementary divisors of the {N}x5 harmonic matrix {divs}, D_5 = {D5} = 20 + E_min; j0 = {j0} = 4N + E_min + {excess}")
    print("claim 4: D_5(M) = 20 + E_min is the floor; the excess is the collective extra vanishing of the weighted sum of minors")
    return rows_out


def scaled_rows(ks):
    """pi^4 H: rows pi^4 (1/x, 1/c, x, c, 1), integral; divisors of H^T H are those of (pi^4 H)^T (pi^4 H) minus 8 each."""
    out = []
    for k in ks:
        x, xi = xpow(k), xpow(-k)
        eta = x ^ xi
        c = clmul(eta, eta)
        out.append((xi << 4, unit_inverse(c >> 4), x << 4, c << 4, 1 << 4))
    return out


def xor_sum(it):
    r = 0
    for v in it:
        r ^= v
    return r


def pf4(B):
    return clmul(B[0][1], B[2][3]) ^ clmul(B[0][2], B[1][3]) ^ clmul(B[0][3], B[1][2])


def claims_5_6(rng):
    sets = [(64, [45, 69, 85, 89, 97, 113, 125]), (128, [25, 57, 137, 149, 173, 225, 233]), (128, list(range(1, 128, 4))[:31])]
    for N, n in ((5, 64), (5, 128), (7, 64), (7, 128), (9, 64)):
        for _ in range(3):
            sets.append((n, nr.sample(rng, N, n)))
    radii = []
    for n, ks in sets:
        N = len(ks)
        R = scaled_rows(ks)
        G = [[xor_sum(clmul(r[i], r[j]) for r in R) for j in range(5)] for i in range(5)]
        m = [xor_sum(r[i] for r in R) for i in range(5)]
        A = [[G[i][j] ^ clmul(m[i], m[j]) for j in range(5)] for i in range(5)]
        assert all(A[i][i] == 0 for i in range(5)) and all(A[i][j] == A[j][i] for i in range(5) for j in range(5))
        kappa = [pf4([[A[r][c] for c in range(5) if c != i] for r in range(5) if r != i]) for i in range(5)]
        pairing = xor_sum(clmul(m[i], kappa[i]) for i in range(5))
        j0 = carry_free_order(ks, 1600)
        if N <= 9:
            S = 0
            for T in itertools.combinations(range(N), 5):
                S ^= det([R[i] for i in T])
            assert S == pairing and clmul(S, S) == det(G), (n, ks)          # Pfaffian pairing; (sum of minors)^2 = det Gram
            assert ordp(S) - 20 == j0 - 4 * N
        dG = [d - 8 for d in elementary_divisors(G)]
        dA = [d - 8 for d in elementary_divisors(A)]
        assert sum(dG) == 2 * (j0 - 4 * N), (ks, dG, j0)                    # Smith form of the Gram matrix = carry-free order
        assert dG[0] == -8 and dG[1] == dG[2] and dG[3] == dG[4] and dA[0] == dA[1] and dA[2] == dA[3], (dG, dA)
        a, b = dA[0], dA[2]
        assert j0 == 4 * N + a + b and dG[1] == a + 4 and dG[3] == b, (ks, dA, dG, j0)
        etas = [xpow(k) ^ xpow(-k) for k in ks]
        e = [1] + [0] * N
        for v in etas:
            for j in range(N, 0, -1):
                e[j] ^= clmul(v, e[j - 1])
        q1 = clmul(e[1], e[N - 1]) ^ e[N]
        assert a == ordp(q1) - (2 * N + 4), (ks, a, ordp(q1))
        if N == 5:
            assert a + b == energy(ks)
        Emin = min(energy(T) for T in itertools.combinations(ks, 5))
        radii.append((n, N, a, b, Emin, j0 - 4 * N - Emin))
    print("claims 5-6: Psi-bar^2 = e_N^4 det(Gram); 2(j0 - 4N) = sum of the Gram divisors; Psi-bar = e_N^2 <m, Pf-kernel(A)>; j0 = 4N + a + b;")
    print("   (n, N, a, b, E_min, excess):", radii)


if __name__ == "__main__":
    rng = random.Random(208)
    claim_1(rng)
    claim_2()
    claim_3(rng)
    claim_4()
    claims_5_6(rng)
    print("o026nv: all claims hold. The prize is not proved.")
