"""o026tt -- the interleaved base code at the answer rung: confinement, strata, and rung three at level 256 (framework section 392).
RS[F_p, mu_n, k], polyphase rows at scale m: f = sum_(r<m) X^r f_r(X^m), deg f_r < k/m; a line's rows at scale m are the residues mod m of
the exponents (frequencies) of u and v.

Claims.
  (1) [P] confinement.  If a codeword f agrees with w = u + gamma v on at least k/m full cosets of mu_m, its rows outside the line's rows
          vanish (each has degree < k/m and that many zeros), so on every other coset w - f is a polynomial supported on the line's rows:
          a one-class line agrees on a coset entirely or not at all, a two-class line with rows r, r + delta in 0 or gcd(delta, m) points.
          [T] n = 64, k = 32, p = 193: 300 random (J, gamma) for the one-class line x^37, x^53 at m = 4, 8, 16, and for two-class lines
          with delta = 1 at m = 4 and delta = 2 at m = 8.
  (2) [P] counting by full cosets (the comb bound of section 357).  For any line, the witnesses whose agreement set contains at least
          k/m + 1 full cosets of mu_m give at most C(n/m, k/m + 1) distinct ratios outside correlated agreement on those cosets, at every
          prime: C(128, 65) = 2^124.15 at m = 8192 and C(64, 33) = 2^60.62 at m = 16384, both under the budgets 2^125.60 (BN254) and
          2^126.86 (BLS12-381); what remains is 2^124.94 and 2^126.62.
  (3) [P] strata.  For a line whose rows lie in one class modulo M, the maximal agreement set A of a witness has a unique scale m(A) <= M
          at which it is a union of cosets of mu_m; its coset set J is a witness of RS[mu_(n/m), k/m] at rung ceil(a/m), i.e. ceil(a/m) - 1
          minors, and for m < M it contains fewer than n/(4m) antipodal pairs.  The monomial pencil of offset 2^14 at a = 8193: level 64 all
          33-subsets (2^60.62, section 346.1's C(64, 31)), level 128 at most 2^124.15 by (2), level 256 rung 3 (two minors on 125-subsets),
          level 512 rung 5, ..., level 2^20 rung 8193.
  (4) [P] rung three at level 256.  A codeword agreeing with a one-class word on 130 full cosets of mu_4096 and on one more point agrees on
          that point's coset, so the answer rung reads rung 3 at level 256, not rung 2 (section 340.5, 367.1).  [T] the toy image n = 64,
          k = 32, m = 4, line t^10 + gamma t^14 on mu_16 (x^41, x^57), rung 9 = 2m + 1: the coset witnesses with 10 cosets (rung 2) are exactly the
          witnesses of the window of two layers at offset 4 on the complementary 6-sets, those with 11 cosets (rung 3) the window of three
          on the 5-sets; at the top level no witness has 10 full cosets plus a partial point; every rung-3 witness gives its 11 rung-2
          witnesses (one coset dropped) with its ratio.
  (5) [P arithmetic, D model] the field-uniform count over all levels.  With |S_m| = C(n/m, n/(2m) + ceil(a/m)) configurations and
          ceil(a/m) - 1 minors at each level m <= 4096, the random-model number of distinct bad ratios at p is maximal, 2^127.96, at
          p = 2^127.96, where the top level's generic sets make every ratio bad (the Elias count); section 390.5's one-level maximum 2^125.75
          and its BN254 conclusion were an artifact.  For |F| >= 2^129 every level <= 4096 has random-model count below 2^-6, so a
          characteristic-free bound with the capacity hypothesis |F| > 2^(n/a) is consistent with both budgets.
Runtime: about 10 s.
"""
import math
import random
from itertools import combinations

random.seed(392)
P = 193                                   # 193 = 3 * 64 + 1


def primitive_root(p):
    qs = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % d for d in range(2, int(q ** 0.5) + 1))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in qs))


def solve_mod(A, b, p):
    """solve the square system A x = b mod p (A invertible)."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] % p)
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], -1, p)
        M[c] = [x * inv % p for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return [M[i][n] for i in range(n)]


def interpolate(points, values, k, p):
    A = [[pow(x, j, p) for j in range(k)] for x in points]
    return solve_mod(A, values, p)


def peval(f, x, p):
    acc = 0
    for c in reversed(f):
        acc = (acc * x + c) % p
    return acc


# ---------------------------------------------------------------- (1) confinement
def check_confinement():
    n, k, p = 64, 32, P
    z = pow(primitive_root(p), (p - 1) // n, p)
    pts = [pow(z, e, p) for e in range(n)]
    cases = [((37, 53), 4, 0), ((37, 53), 8, 0), ((37, 53), 16, 0), ((37, 38), 4, 1), ((37, 39), 8, 2)]
    for (e1, e2), m, delta in cases:
        N = n // m
        for _ in range(60):
            g = random.randrange(p)
            w = [(pow(x, e1, p) + g * pow(x, e2, p)) % p for x in pts]
            J = random.sample(range(N), k // m)
            S = [e for e in range(n) if e % N in J]          # coset of mu_m with image t <-> exponents = c mod N
            f = interpolate([pts[e] for e in S], [w[e] for e in S], k, p)
            agree = [peval(f, pts[e], p) == w[e] for e in range(n)]
            for c in range(N):
                cnt = sum(agree[e] for e in range(n) if e % N == c)
                if c in J:
                    assert cnt == m
                elif delta == 0:
                    assert cnt in (0, m), (m, cnt)
                else:
                    assert cnt in (0, math.gcd(delta, m), m), (m, delta, cnt)
    print("(1) confinement: one-class lines all-or-nothing on cosets (m = 4, 8, 16); two-class lines 0 or gcd(delta, m) points")


# ---------------------------------------------------------------- (2), (3) counts
def lg_binom(a, b):
    return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)


def check_counts():
    n, k, a = 2 ** 20, 2 ** 19, 8193
    c128, c64 = lg_binom(128, 65), lg_binom(64, 33)
    assert abs(c128 - 124.15) < 0.01 and abs(c64 - 60.62) < 0.01
    for name, lB, rem in [("BN254", 253.60 - 128, 124.94), ("BLS12-381", 254.86 - 128, 126.62)]:
        left = math.log2(2 ** lB - 2 ** c128 - 2 ** c64)
        assert c128 < lB and abs(left - rem) < 0.01, (name, left)
        print(f"(2) {name}: budget 2^{lB:.2f}; levels 64 and 128 take at most 2^{c128:.2f}; left for level 256 and below 2^{left:.2f}")
    rows = []
    for j in range(14, -1, -1):
        m = 2 ** j
        g = -(-a // m)
        rows.append((n // m, g, g - 1))
    assert rows[0] == (64, 1, 0) and rows[1] == (128, 2, 1) and rows[2] == (256, 3, 2) and rows[3] == (512, 5, 4)
    assert rows[-1] == (n, 8193, 8192)
    print("(3) monomial pencil, offset 2^14, a = 8193: (level, rung, minors) =", rows[:5], "...", rows[-1])


# ---------------------------------------------------------------- (4) rung three at level 256, toy image
def esym(E, p):
    e = [1]
    for x in E:
        e = [(a + x * b) % p for a, b in zip(e + [0], [0] + e)]
    return e


def check_rung_three():
    p, N, k0, a1, a2 = P, 16, 8, 10, 14         # u = x^41 = x * (x^4)^10, v = x^57 = x * (x^4)^14 at m = 4, n = 64
    n, k = 64, 32
    z = pow(primitive_root(p), (p - 1) // n, p)
    tz = pow(z, 4, p)                             # coset c of mu_4 <-> exponents = c mod 16 <-> t = z^(4c)
    T = [pow(tz, i, p) for i in range(N)]

    def coset_witness(J):
        """parity checks of RS[J, k0] on t^a1, t^a2: c_i = sum lambda_t t^(i + a1); return the ratio or None."""
        lam = {}
        for t in J:
            d = 1
            for s in J:
                if s != t:
                    d = d * (T[t] - T[s]) % p
            lam[t] = pow(d, -1, p)
        r = len(J) - k0
        c = [sum(lam[t] * pow(T[t], i + a1, p) for t in J) % p for i in range(r)]
        d = [sum(lam[t] * pow(T[t], i + a2, p) for t in J) % p for i in range(r)]
        if all(x == 0 for x in d):
            return None if any(c) else "all"
        i0 = next(i for i in range(r) if d[i])
        g = (-c[i0] * pow(d[i0], -1, p)) % p
        return g if all((c[i] + g * d[i]) % p == 0 for i in range(r)) else None

    def window_witness(E, r):
        """window of r layers at offset 4 on the complementary set's records, read through h_j(J) = (-1)^j e_j(E)."""
        e = esym([T[x] for x in E], p)
        s = a1 - (N - len(E)) + 1                     # c_i = h_(a1 + i - |J| + 1)(J)
        h = lambda j: ((-1) ** j * e[j]) % p if 0 <= j < len(e) else 0
        cols = [[h(s + i) for i in range(r)], [h(s + i + 4) for i in range(r)]]
        return all((cols[0][i] * cols[1][j] - cols[0][j] * cols[1][i]) % p == 0 for i in range(r) for j in range(r))

    w10, w11 = {}, {}
    for J in combinations(range(N), 10):
        g = coset_witness(J)
        E = [x for x in range(N) if x not in J]
        assert (g is not None) == window_witness(E, 2)
        if g is not None:
            w10[J] = g
    for J in combinations(range(N), 11):
        g = coset_witness(J)
        E = [x for x in range(N) if x not in J]
        assert (g is not None) == window_witness(E, 3)
        if g is not None:
            w11[J] = g
            for t in J:                                       # one-coset drops are rung-2 witnesses with the same ratio
                Jm = tuple(x for x in J if x != t)
                assert w10.get(Jm) == g
    # top level: the codeword through 8 of the cosets agrees on all 10 and, on every other coset, entirely or not at all
    checked = 0
    for J, g in w10.items():
        if g == "all" or checked == 40:
            continue
        checked += 1
        S = [e for e in range(n) if e % N in J[:8]]
        w = [(pow(z, 41 * e, p) + g * pow(z, 57 * e, p)) % p for e in range(n)]
        f = interpolate([pow(z, e, p) for e in S], [w[e] for e in S], k, p)
        agree = [peval(f, pow(z, e, p), p) == w[e] for e in range(n)]
        for c in range(N):
            cnt = sum(agree[e] for e in range(n) if e % N == c)
            assert cnt == 4 if c in J else cnt in (0, 4)
    assert checked == 40
    print(f"(4) toy image (N = 16, k0 = 8, offset 4): {len(w10)} rung-2 coset witnesses = window of two layers, "
          f"{len(w11)} rung-3 = window of three; every rung-3 witness's 11 drops are rung-2 with its ratio; "
          f"no partial point at the top")
    return len(w10), len(w11)


# ---------------------------------------------------------------- (5) field-uniform count over all levels
def check_uniform():
    n, k, a = 2 ** 20, 2 ** 19, 8193
    levels = []
    for j in range(0, 13):                                     # m = 1 .. 4096: rung ceil(a/m) >= 3
        m = 2 ** j
        g = -(-a // m)
        levels.append((lg_binom(n // m, n // (2 * m) + g), g - 1))
    fixed = math.log2(2 ** lg_binom(128, 65) + 2 ** lg_binom(64, 33))

    def lg_count(lp):
        """fixed counted ratios plus the union of all levels' accidental ratios, uniform in F_p: p(1 - exp(-sum_m A_m/p))."""
        lx = None                                              # log2 of sum_m A_m / p
        for lS, r in levels:
            L = lS - (r + 1) * lp
            lx = L if lx is None else max(lx, L) + math.log2(1 + 2 ** (-abs(lx - L)))
        if fixed >= lp:
            return lp                                          # at most p ratios in all
        q = -math.expm1(-2 ** lx) if lx < 60 else 1.0          # fraction of the uncounted ratios hit by accidents
        return math.log2(2 ** (fixed - 100) + (2 ** (lp - 100) - 2 ** (fixed - 100)) * q) + 100

    grid = [120 + i / 1000 for i in range(16000)]
    vals = [lg_count(t) for t in grid]
    i = max(range(len(grid)), key=lambda i: vals[i])
    assert abs(vals[i] - 127.96) < 0.02 and abs(grid[i] - 127.96) < 0.03, (vals[i], grid[i])
    worst_above = max(lS - r * 129 for lS, r in levels)
    assert worst_above < -6, worst_above
    print(f"(5) all levels: random-model maximum 2^{vals[i]:.2f} distinct bad ratios at p = 2^{grid[i]:.2f} (top-level generic sets); "
          f"at |F| >= 2^129 every level <= 4096 has expected accidents <= 2^{worst_above:.1f}, so only the counted 2^{fixed:.2f} remains")


if __name__ == "__main__":
    check_confinement()
    check_counts()
    check_rung_three()
    check_uniform()
    print("all claims hold")
