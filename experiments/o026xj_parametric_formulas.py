"""o026xj: generalisation and parametrisation of the session's identities; the closed forms that appear
(notes/CONDITIONAL_THEOREM_20261022.md 9.28).

Parameters: digit set D with polynomial D(x) = sum_(s in D) x^s; conductor N (any), fold by the divisors of N; window W subset of Z/N with window
polynomial W_xi(x) = sum_(k in W) xi_k x^k; prime p = 1 mod N; odd-window fraction gamma = h_o/N.

Claims.
  1. [P] Designer's law.  The knife-edge theorem (9.2) in parameters: the prize-type gap with odd-window fraction gamma is unconditional iff
     b >= log2(N/2)/(4 gamma), i.e. N <= 2^(4 gamma b + 1); at gamma = 1/128 this is 32 log2(N/2) (480, 608, 736, 864, 992 bits for N = 2^16..2^32)
     and at b = 255 the largest 2-power domain is 256.
  2. [P] Line identity for every alphabet.  prod over c in F_p^x of F_D(c xi) = D(1)^((p-1)|Z|) Res(D, Phi_p)^(d - |Z|), with Res(D, Phi_p) the norm of
     D(zeta_p); it is +-1 iff D is Kronecker (a cyclotomic product), and |Res|^(1/(p-1)) tends to the Mahler measure M(D) otherwise.  Checked at
     p = 97, N = 16, h = 1: D = {0, +-1} (Phi_3, unit), D = {-2..2} ([5], unit, multiplier 5), D = {0, 1} ([2], unit, multiplier 2), and the non-Kronecker
     D = {0, 1, 3}, whose line product is Res(1 + x + x^3, Phi_97)^8 with the exact resultant printed (log2 about 52, against
     (p-1) log2 M(D) = 52.9 for the Mahler measure M(1 + x + x^3) = 1.4656): the alphabet's Mahler measure is the growth rate along lines.
     The symmetric alphabet of 2m+1 digits has digit series 2m+1 + (m(m+1)(2m+1)/6) u^2 pi^2 + ...: checked m = 1, 2, 3 for u < 12.
  3. [P] The r-adic digits are octave coefficients of powers of the window polynomial: over the half orbit (pair-free sector) and even j,
     P_j(xi) = sum_(i<d) u_i(xi)^j = d sum_(t >= 1) [x^(tN)] W_xi(x)^j (mod p); over the full orbit (set sector) and every j, with N in place of d;
     checked at N = 16, W = {1, 3}, p = 97 for j <= 10 and 20 random xi; hence j_min(W) = min{j : [x^(tN)] W(x)^j != 0 for some t}, the
     additive order of the window in Z/N: 2 ceil(N/(2(2h-1))) for the odd interval, ceil(N/h) for the full interval [1, h], 2^s for the coset
     {k = 1 mod 2^s} (checked N = 64: interval of 8 odd frequencies 6, coset of 8 frequencies 8; full interval [1, 8]: 8).
  4. [P] Shells for every conductor.  C(N, j) = sum over m | gcd(N, j) of f_m(j), f_m(j) = sum_(m | m' | gcd) mu(m'/m) C(N/m', j/m') (exact stabiliser
     mu_m), f_m(j) = 0 mod N/m, and the orbit count is the necklace number (1/N) sum_(m | gcd) phi(m) C(N/m, j/m); checked N = 12, 18, 24, 30.
     General shell law: a mu_m-closed set is bad for [1, h] iff its quotient in mu_(N/m) is bad for [1, floor(h/m)]; checked by enumeration of all
     subsets of mu_12 at p = 97 for h = 1..6 and m = 2, 3, 4, 6.
  5. [D] The unproved window in constraint bits per spin for the symmetric alphabet of 2m+1 digits is log2(2m+1) < beta < (1/2) log2(m^2 d), of width
     (1/2) log2(m^2 d/(2m+1)^2) -> (1/2) log2(d/4): the alphabet cannot close it (printed, not asserted beyond the arithmetic).
  6. [T] The 3-adic domain (conductor 3^n): the coset-sum sector of mu_3 has the Eisenstein alphabet {0} u mu_6 and its direction factor
     1 + eta_6(v), with eta_6 the Gauss period of mu_6 in F_p, is not a unit (line product far from 1 at p = 97): the two-multiplier telescoping
     is special to the 2-adic domain, whose sector alphabet {0, +-1} is rational.
  7. [T] No prime below 24 lies in mu_(2^32) at the BLS12-381 prime: the problem's triangle has no Lucas theorem modulo any small prime at r.

Runtime: about 10 s.
"""
import itertools, math, random
import numpy as np

rng = random.Random(7)

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        ok = all(pow(x, m // q, p) != 1 for q in set(factorint(m)))
        if ok:
            return x

def factorint(n):
    out, q = {}, 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1; n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out

# ----------------------------------------------------------------------------------------------------------------------- claim 1
gamma = 1 / 128
for n, bits in ((16, 480), (20, 608), (24, 736), (28, 864), (32, 992)):
    N = 1 << n
    assert math.log2(N / 2) / (4 * gamma) == bits
assert max(1 << k for k in range(40) if (1 << k) <= 2 ** (4 * gamma * 255 + 1)) == 256
print("claim 1: b >= log2(N/2)/(4 gamma) reproduces 480..992 bits at gamma = 1/128; at 255 bits the largest unconditional 2-power domain is 256")

# ----------------------------------------------------------------------------------------------------------------------- claim 2
p, N, d = 97, 16, 8
a = rou(p, N)
orbit = [pow(a, e, p) for e in range(d)]

def F_D(D, xi):
    """modulus of prod_u D(e(xi u / p)); for symmetric D this is |F_D(xi)|."""
    return float(np.prod([abs(sum(np.exp(2j * np.pi * s * xi * u / p) for s in D)) for u in orbit]))

def int_det(M):
    """exact integer determinant (Bareiss)."""
    M = [row[:] for row in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def resultant_with_Phi_p(D, p):
    """|Res(D, Phi_p)| = |N_{Q(alpha)/Q}(alpha^p - 1)| / |D(1)| for the monic digit polynomial D(x) = sum_(s in D) x^s (exact integers)."""
    deg = max(D)
    Dc = [0] * (deg + 1)
    for s in D:
        Dc[s] += 1
    assert Dc[deg] == 1
    if deg == 1:                                                                      # D = x + c: alpha = -c, Res = |Phi_p(alpha)|
        alpha = -Dc[0]
        return abs((alpha ** p - 1) // (alpha - 1))
    # x^p mod D(x) by square-and-multiply in Z[x]/(D)
    def mulmod(f, g):
        h = [0] * (2 * deg - 1)
        for i, fi in enumerate(f):
            for j, gj in enumerate(g):
                h[i + j] += fi * gj
        for i in range(len(h) - 1, deg - 1, -1):
            c = h[i]
            if c:
                for j in range(deg + 1):
                    h[i - deg + j] -= c * Dc[j]
        return h[:deg]
    result, base, e = [1] + [0] * (deg - 1), [0, 1] + [0] * (deg - 2), p
    while e:
        if e & 1:
            result = mulmod(result, base)
        base = mulmod(base, base); e >>= 1
    beta = result[:]; beta[0] -= 1                                                    # alpha^p - 1
    M = [[0] * deg for _ in range(deg)]                                               # multiplication by beta on 1, alpha, ..., alpha^(deg-1)
    for j in range(deg):
        col = [0] * deg; col[j] = 1
        prod = mulmod(beta, col)
        for i in range(deg):
            M[i][j] = prod[i]
    return abs(int_det(M)) // abs(sum(Dc))

for name, D, kron in (("ternary", (-1, 0, 1), True), ("five digits", (-2, -1, 0, 1, 2), True), ("binary", (0, 1), True), ("{0,1,3}", (0, 1, 3), False)):
    R = resultant_with_Phi_p(tuple(x - min(D) for x in D), p)                          # shift to a monic polynomial in x (unit factor)
    for xi in (1, 5, 23):
        logsum = sum(math.log(abs(F_D(D, (c * xi) % p))) for c in range(1, p))
        pred = d * math.log(R)                                                       # |Z| = 0 for xi != 0
        assert abs(logsum - pred) < 1e-7 * max(1.0, pred), (name, logsum, pred)
    assert (R == 1) == kron, (name, R)
    print("claim 2: D = %-11s Res(D, Phi_97) = %d; line product of F_D = Res^d (checked three lines)" % (name, R))
R013 = resultant_with_Phi_p((0, 1, 3), p)
print("         Res(1 + x + x^3, Phi_97) = %d, log2 = %.2f against (p - 1) log2 M(D) = %.2f (M = 1.4656)" % (R013, math.log2(R013), 96 * math.log2(1.46557)))
assert abs(math.log2(R013) - 96 * math.log2(1.46557)) < 2
# digit series of the symmetric alphabet
for m in (1, 2, 3):
    for u in range(12):
        c2 = sum(math.comb(s * u, 2) if s * u >= 0 else math.comb(-s * u + 1, 2) for s in range(-m, m + 1))
        # C(su, 2) for negative su means C(-su+1, 2) = (su)(su-1)/2 with su negative: use the polynomial form
        c2 = sum((s * u) * (s * u - 1) // 2 for s in range(-m, m + 1))
        assert c2 == u * u * m * (m + 1) * (2 * m + 1) // 6 - u * sum(range(-m, m + 1)) // 2
    print("         symmetric alphabet m = %d: second digit coefficient u^2 m(m+1)(2m+1)/6 = %d u^2" % (m, m * (m + 1) * (2 * m + 1) // 6))

# ----------------------------------------------------------------------------------------------------------------------- claim 3
W = (1, 3)
def power_sum(xi, j, length):
    return sum(pow(sum(x * pow(a, k * i, p) for x, k in zip(xi, W)), j, p) for i in range(length)) % p
def octave_coefficients(xi, j, factor):
    poly = {0: 1}
    base = {k: x for k, x in zip(W, xi)}
    for _ in range(j):
        new = {}
        for e1, c1 in poly.items():
            for e2, c2 in base.items():
                new[e1 + e2] = (new.get(e1 + e2, 0) + c1 * c2) % p
        poly = new
    return factor * sum(c for e, c in poly.items() if e % N == 0 and e > 0) % p
for _ in range(20):
    xi = (rng.randrange(p), rng.randrange(p))
    for j in range(2, 11, 2):                                                          # half orbit (pair-free sector): even j
        assert power_sum(xi, j, d) == octave_coefficients(xi, j, d), (xi, j)
    for j in range(1, 11):                                                             # full orbit (set sector): every j
        assert power_sum(xi, j, N) == octave_coefficients(xi, j, N), (xi, j)
print("claim 3: P_j(xi) = d sum_t [x^(tN)] W_xi(x)^j (half orbit, even j) and N sum_t [...] (full orbit, all j), j <= 10, 20 directions (N = 16, W = {1, 3}, p = 97)")

def j_min(Wset, Nn):
    reach, frontier = {0}, {0}
    for j in range(1, 4 * Nn + 1):
        new = set()
        for s in frontier:
            for k in Wset:
                t = s + k
                if t not in reach:
                    reach.add(t); new.add(t)
        frontier = new
        if any(t % Nn == 0 for t in new):
            return j
assert j_min(tuple(range(1, 16, 2)), 64) == 6 and j_min(tuple(1 + 8 * t for t in range(8)), 64) == 8 and j_min(tuple(range(1, 9)), 64) == 8
for Nn in (32, 64, 128):
    for h in (1, 2, 3, 4):
        assert j_min(tuple(range(1, 2 * h, 2)), Nn) == 2 * math.ceil(Nn / (2 * (2 * h - 1)))
        assert j_min(tuple(range(1, h + 1)), Nn) == math.ceil(Nn / h)
print("         j_min: odd interval 2 ceil(N/(2(2h-1))), full interval ceil(N/h), coset {1 mod 2^s} = 2^s (N = 64: 6, 8, 8 for size-8 windows)")

# ----------------------------------------------------------------------------------------------------------------------- claim 4
def mobius(n):
    f = factorint(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
def divisors(n):
    return [m for m in range(1, n + 1) if n % m == 0]
def phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)
for Nn in (12, 18, 24, 30):
    for j in range(Nn + 1):
        g = math.gcd(Nn, j) if j else Nn
        total = 0
        for m in divisors(g):
            f_m = sum(mobius(m2 // m) * math.comb(Nn // m2, j // m2) for m2 in divisors(g) if m2 % m == 0)
            assert f_m % (Nn // m) == 0, (Nn, j, m, f_m)
            total += f_m
        assert total == math.comb(Nn, j)
        necklaces = sum(phi(m) * math.comb(Nn // m, j // m) for m in divisors(g)) // Nn
        assert necklaces * Nn == sum(phi(m) * math.comb(Nn // m, j // m) for m in divisors(g))
print("claim 4: C(N, j) = sum of exact-stabiliser shells (Moebius over the divisors), each divisible by its orbit size; necklace count integral: N = 12, 18, 24, 30")
Nn, pp = 12, 97
assert (pp - 1) % Nn == 0
a12 = rou(pp, Nn)
roots12 = np.array([pow(a12, e, pp) for e in range(Nn)], dtype=np.int64)
masks = np.arange(1 << Nn)
bits = ((masks[:, None] >> np.arange(Nn)) & 1).astype(np.int64)
def rot(mask, s):
    return ((mask << s) | (mask >> (Nn - s))) & ((1 << Nn) - 1)
def bad(level_bits, roots, h):
    ok = np.ones(len(level_bits), dtype=bool)
    for m in range(1, h + 1):
        ok &= (level_bits @ (np.power(roots, m) % pp)) % pp == 0
    return ok
for m in (2, 3, 4, 6):
    closed = rot(masks, Nn // m) == masks                                               # invariant under mu_m
    q = Nn // m
    aq = pow(a12, m, pp)                                                                 # mu_q generated by a^m
    roots_q = np.array([pow(aq, e, pp) for e in range(q)], dtype=np.int64)
    bits_q = ((np.arange(1 << q)[:, None] >> np.arange(q)) & 1).astype(np.int64)
    sub = (bits[:, :q] * (1 << np.arange(q))).sum(axis=1)                                # quotient set: first q exponents (coset representatives)
    for h in range(1, 7):
        b_full = bad(bits, roots12, h)
        b_q = bad(bits_q, roots_q, h // m)
        assert np.array_equal(b_full[closed], b_q[sub][closed]), (m, h)
print("         general shell law at N = 12, p = 97: mu_m-closed sets bad for [1, h] iff the quotient is bad for [1, floor(h/m)], m = 2, 3, 4, 6, h = 1..6")

# ----------------------------------------------------------------------------------------------------------------------- claim 5
for m in (1, 2, 4, 8):
    for dd in (512, 2 ** 20, 2 ** 31):
        lo, hi = math.log2(2 * m + 1), 0.5 * math.log2(m * m * dd)
        print("claim 5: alphabet 2m+1 = %d, d = 2^%d: unproved window %.2f < beta < %.2f, width %.2f (limit (1/2) log2(d/4) = %.2f)"
              % (2 * m + 1, round(math.log2(dd)), lo, hi, hi - lo, 0.5 * math.log2(dd / 4)))
# ----------------------------------------------------------------------------------------------------------------------- claims 6-7
# 6. the 3-adic domain: the coset-sum sector of mu_3 has alphabet {0} u mu_6 (Eisenstein digits); its direction factor 1 + eta_6(v), eta_6 the Gauss
#    period of mu_6 in F_p, is not a unit: the line product differs from 1 (p = 97).
g6 = rou(p, 6)
mu6 = sorted({pow(g6, i, p) for i in range(6)})
assert len(mu6) == 6
def eta6(v):
    return sum(np.exp(2j * np.pi * s * v / p) for s in mu6)
line6 = sum(math.log(abs(1 + eta6(c))) for c in range(1, p))
print("claim 6: 3-adic domain, alphabet {0} u mu_6 in F_97: log of the line product of 1 + eta_6 = %.3f (a unit would give 0)" % line6)
assert abs(line6) > 1
# 7. no small prime lies in mu_(2^32) at the prize prime: no Lucas theorem modulo any small prime for the problem's triangle at r.
R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
small = [l for l in (2, 3, 5, 7, 11, 13, 17, 19, 23) if pow(l, 1 << 32, R_BLS) == 1]
assert small == []
print("claim 7: no prime below 24 lies in mu_(2^32) at the BLS12-381 prime (no Lucas theorem modulo any of them)")
print("o026xj: all claims hold")
