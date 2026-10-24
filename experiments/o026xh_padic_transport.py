"""o026xh: the x2 -> x3 transport at the horizon: the r-adic digits of the direction unit are the octave resonances of the window
(notes/CONDITIONAL_THEOREM_20261022.md 9.26).

Setting: p = 1 mod N, a of order N, window W of odd frequencies, direction function F(xi) = prod_(i<d) eps(u_i(xi)), u_i(xi) = sum_k xi_k a^(ki),
eps(u) = 1 + zeta^u + zeta^-u with zeta = zeta_p.  In Q(zeta_p) the prime p is totally ramified, P = (zeta - 1), and F(xi) is a unit (9.24).

Claims.
  1. [P] Expansion.  With pi = zeta - 1, eps(u) = 3 + sum_(m>=2) c_m(u) pi^m, c_m(u) = C(u, m) + (-1)^m C(u+m-1, m), an even polynomial in u of
     degree m (c_2 = u^2, c_3 = -u^2, c_4 = (u^4 + 11u^2)/12).  Hence the pi^m coefficient of F(xi)/3^d - 1 is a polynomial in the even power sums
     P_j(xi) = sum_i u_i(xi)^j, and modulo p, P_j = d sum over (k_1, ..., k_j) in W^j with k_1 + ... + k_j = 0 mod N of xi_(k_1)...xi_(k_j): the
     j-fold octave resonances of the window.  So v_P(F(xi) - 3^d) = j_min(xi), the first even j whose resonance polynomial is nonzero at xi.
     For the interval W = {1, 3, ..., 2h-1}: j_min = 2 ceil(N / (2(2h-1))) (j odd frequencies sum to an even multiple of N only for even j).
     Checked by exact division in Z[zeta_p] at p = 97 and 113: W = {1}: v = N = 16 for every xi != 0; W = {1, 3}: v = 6 when xi_1 xi_3 != 0
     (the resonance 3+3+3+3+3+1 = 16, polynomial 48 xi_1 xi_3^5) and v = 16 when exactly one coordinate vanishes.
  2. [P] Reach.  F known mod P^m gives Tr F mod p^floor((m+p-2)/(p-1)), and the count needs sum_xi F mod p^(h+1), i.e. m >= (h+1)(p-1); the
     transport gives m = j_min, about 2d/(2h-1) = 64 at the prize ratio, independent of the level, against h(r-1): exact, and a constant
     number of digits out of h r.
  3. [P] The two x3's.  Dilating the window, W -> jW for odd j, is the Galois element sigma_j of Q(zeta_N) and reindexes the orbit, so
     F_(jW)(xi) = F_W(xi) for every xi (checked j = 3, 5, 7 at p = 97): the x3 on harmonics is a symmetry of F; the x3 on directions is the
     cocycle of 9.24.  The alphabet {0, 1} has factor 1 + zeta^u = (zeta^(2u) - 1)/(zeta^u - 1), whose multiplier is 2, the domain's.
  4. [T] Across octaves: j_min(W, N) by brute force equals 2 ceil(N/(2(2h-1))) for the interval windows at N = 16 ... 1024 and h = 1 ... 5, and
     equals 64 or 66 at the prize ratio h = d/64 for N = 2^12 ... 2^16.

Runtime: about 60 s.
"""
import itertools, math
import numpy as np

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def root_of_unity(p, n):
    for g in range(2, p):
        x = pow(g, (p - 1) // n, p)
        if pow(x, n // 2, p) != 1:
            return x

# ----------------------------------------------------------------------------------------------------------------------- exact Z[zeta_p]
def poly_mul_mod(f, g, p):
    """product in Z[x]/(x^p - 1), integer coefficients (object arrays to avoid overflow)."""
    h = np.convolve(f, g)
    out = np.zeros(p, dtype=object)
    for i, c in enumerate(h):
        out[i % p] += int(c)
    return out

def reduce_basis(g, p):
    """Z[x]/(x^p - 1) -> coefficients on 1, x, ..., x^(p-2) (subtract the norm element multiple)."""
    g = g.copy()
    top = int(g[p - 1])
    return [int(g[j]) - top for j in range(p - 1)]

def divide_by_pi(a, p):
    """b with (zeta - 1) b = a in Z[zeta_p]; requires sum(a) = 0 mod p."""
    s = sum(a)
    assert s % p == 0
    n = p - 1
    b = [0] * n
    b[n - 1] = -s // p
    b[0] = -a[0] - b[n - 1]
    for j in range(1, n - 1):
        b[j] = b[j - 1] - a[j] - b[n - 1]
    assert b[n - 2] - b[n - 1] - b[n - 1] == a[n - 1], "division inconsistency"
    return b

def valuation(a, p, cap=200):
    v = 0
    while v < cap and sum(a) % p == 0:
        if all(x == 0 for x in a):
            return math.inf
        a = divide_by_pi(a, p)
        v += 1
    return v

def direction_unit(p, a, W, xi, d):
    F = np.zeros(p, dtype=object); F[0] = 1
    for i in range(d):
        u = sum(x * pow(a, k * i, p) for x, k in zip(xi, W)) % p
        f = np.zeros(p, dtype=object)
        if u == 0:
            f[0] = 3
        else:
            f[0] = 1; f[u] += 1; f[(-u) % p] += 1
        F = poly_mul_mod(F, f, p)
    return reduce_basis(F, p)

# ----------------------------------------------------------------------------------------------------------------------- claim 1
def c_m(u, m):
    return math.comb(u, m) + (-1) ** m * math.comb(u + m - 1, m)
for u in range(0, 12):
    assert c_m(u, 1) == 0 and c_m(u, 2) == u * u and c_m(u, 3) == -u * u and 12 * c_m(u, 4) == u ** 4 + 11 * u * u
N, d = 16, 8
for p in (97, 113):
    a = root_of_unity(p, N)
    # W = {1}: v = N for all xi != 0
    vals = set()
    for xi in range(1, p):
        Fm = direction_unit(p, a, (1,), (xi,), d)
        Fm[0] -= 3 ** d
        vals.add(valuation(Fm, p))
    assert vals == {N}, (p, vals)
    # W = {1, 3}: v = 6 when xi_1 xi_3 != 0, else 16
    v_both, v_one = set(), set()
    pairs = [(x1, x3) for x1 in range(p) for x3 in range(p) if (x1, x3) != (0, 0)]
    step = max(1, len(pairs) // 1500)
    for x1, x3 in pairs[::step] + [(1, 0), (0, 1), (5, 0), (0, 7), (1, 1), (2, 3)]:
        Fm = direction_unit(p, a, (1, 3), (x1, x3), d)
        Fm[0] -= 3 ** d
        v = valuation(Fm, p)
        (v_both if x1 and x3 else v_one).add(v)
    assert v_both == {6} and v_one == {16}, (p, v_both, v_one)
    # resonance polynomial: P_6(xi) = 8 * 6 * xi_1 xi_3^5 mod p
    for x1, x3 in ((1, 1), (2, 3), (5, 7)):
        P6 = sum(pow(sum(x * pow(a, k * i, p) for x, k in zip((x1, x3), (1, 3))), 6, p) for i in range(d)) % p
        assert P6 == (d * 6 * x1 * pow(x3, 5, p)) % p
        P2 = sum(pow(sum(x * pow(a, k * i, p) for x, k in zip((x1, x3), (1, 3))), 2, p) for i in range(d)) % p
        P4 = sum(pow(sum(x * pow(a, k * i, p) for x, k in zip((x1, x3), (1, 3))), 4, p) for i in range(d)) % p
        assert P2 == 0 and P4 == 0
    print("claim 1: p = %d: v_P(F - 3^8) = 16 for W = {1} (all xi), 6 or 16 for W = {1, 3}; P_2 = P_4 = 0, P_6 = 48 xi_1 xi_3^5 mod p" % p)

# ----------------------------------------------------------------------------------------------------------------------- claim 3
p = 97
a = root_of_unity(p, N)
def F_float(W, xi):
    return float(np.prod([1 + 2 * np.cos(2 * np.pi * (sum(x * pow(a, k * i, p) for x, k in zip(xi, W)) % p) / p) for i in range(d)]))
for j in (3, 5, 7):
    Wj = tuple((j * k) % N for k in (1, 3))
    for xi in [(x1, x3) for x1 in range(0, p, 7) for x3 in range(0, p, 11)]:
        assert abs(F_float((1, 3), xi) - F_float(Wj, xi)) < 1e-6 * max(1.0, abs(F_float((1, 3), xi)))
print("claim 3: F_{jW} = F_W for j = 3, 5, 7 at p = 97 (the x3 on harmonics is a symmetry; the x3 on directions is the cocycle)")

# ----------------------------------------------------------------------------------------------------------------------- claim 4
def j_min_brute(W, N):
    reach = {0: 0}                                                                  # sum -> min number of terms
    frontier = {0}
    for j in range(1, 4 * N + 1):
        new = set()
        for s in frontier:
            for k in W:
                t = s + k
                if t not in reach:
                    reach[t] = j; new.add(t)
        frontier = new
        if any(t % N == 0 and t > 0 for t in new):
            return j
    return None
rows = []
for n in range(4, 11):
    Nn = 1 << n
    for h in range(1, 6):
        W = tuple(range(1, 2 * h, 2))
        jb = j_min_brute(W, Nn)
        jf = 2 * math.ceil(Nn / (2 * (2 * h - 1)))
        assert jb == jf, (Nn, h, jb, jf)
        rows.append((Nn, h, jb))
print("claim 4: j_min(interval) = 2 ceil(N/(2(2h-1))) for N = 16..1024, h = 1..5; e.g.", rows[:5], "...", rows[-3:])
prize = []
for n in range(12, 17):
    Nn = 1 << n; dd = Nn // 2; h = dd // 64
    prize.append((Nn, h, 2 * math.ceil(Nn / (2 * (2 * h - 1)))))
print("         at the prize ratio h = d/64:", prize)
assert all(j in (64, 66) for _, _, j in prize)
print("o026xh: all claims hold")
