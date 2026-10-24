"""o026xe: the dual face of B at the horizon (Poisson summation: accidents = direction sum over the dual lattice, dominated by its short vectors,
which are the small-valued recurrences with roots in mu_N), and the two descents of the odd sector: the Pell pair (exact, ternary-preserving
only for antipodally closed windows) and the overflow (which does not descend) (notes/CONDITIONAL_THEOREM_20261022.md 9.24).

Setting: N = 16, d = 8, pair-free ternary t, T(x) = sum t_e x^e; p = 1 mod 16, a of order 16, b = a^2 of order 8; window W = {1} (h = 1, the
horizon of the one-condition statement).  Direction function F(xi) = prod_e (1 + 2 cos(2 pi xi a^e / p)).

Claims.
  1. [P] Poisson.  #{t in {0,+-1}^8 : T(a) = 0 mod p} = (1/p) sum_{xi in F_p} F(xi), checked to 1e-6 for all 81 primes p = 1 mod 16 below 5000.
     The xi = 0 term is 3^8/p (the random count); the rest is the sum over the nonzero dual vectors phi_xi = (xi a^e / p mod 1)_e.
  2. [T] The cancellation the technique must produce.  Write S(p) = sum over xi != 0 of F(xi) = p count - 3^8 (the signed nontrivial sum)
     and L1(p) = sum over xi != 0 of |F(xi)|.  For every prime L1 exceeds |S| by the factor stated, and L1/p (the absolute-value bound on the
     excess count) exceeds the true count by the factor stated for p >= 1000: no bound through absolute values of directions can see the
     count; the directions with the largest |F| (the tilted directions of 7) come with both signs and cancel.  Tabulated for all 81 primes.

  3. [P] Pell descent.  T(zeta^k) = T_0(omega^k) + zeta^k T_1(omega^k) with T = T_0(x^2) + x T_1(x^2), both ternary at level 8; at the prime an
     accident at k is T_0(b^k) = -a^k T_1(b^k); for the antipodally closed window {k, k + 8} it splits into T_0(b^k) = T_1(b^k) = 0 (ternary
     descent); for the interval it is the twisted ratio, the Pell condition T_0^2 - y T_1^2 = 0 at y = b^k.  Norm transitivity: the integer
     norm of T_0(omega)^2 - omega T_1(omega)^2 from Q(omega) equals the norm of T(zeta) from Q(zeta), for all 6560 vectors: the full descent is
     heights.
  4. [P]/[T] The overflow does not descend.  S_k(T) = S_k^(0) + A_k S_k^(1) - p sum_{e'} t_{2e'+1} q_{k,e'}, with S^(0), S^(1) the level-8 window
     sums of T_0, T_1 on the lifts B_{ke'} of b^{ke'} and q_{k,e'} = (A_k B_{ke'} - lift(A_k B_{ke'}))/p the multiplier's own wraps; identity
     checked for all t at p = 4993; the two cancelling terms have size of order p^2 sqrt(d) while the overflow has size sqrt(d): the wrap is
     not a recursive quantity.

  5. [P] The direction function is 3^|Z(xi)| times a cyclotomic unit of Q(zeta_p): 1 + 2 cos(2 pi u/p) = zeta^-u Phi_3(zeta^u) is a unit for
     u != 0 (p != 3), so prod over every punctured line {c xi} of F(c xi) = 3^((p-1)|Z(xi)|) with Z(xi) = {e : u_e(xi) = 0}, the line being the
     Galois orbit, and the count is (3^d + sum over projective directions of Tr F(xi)) / p^h.  Refinement: over every <3>-orbit the product
     is 3^(o|Z|), o = ord_p(3), with an even number of negative terms.  Checked for h = 1 at all 81 primes and for h = 2 (W = {1, 3}) on all
     p + 1 lines at p = 97, 113, where exactly d = 8 lines have |Z| = 1.  Consequence at h = 1: when 3 lies in mu_N the direction function is
     identically -1 (3 of order N) and the count is exactly (3^d + 1)/p - 1: p = 17 gives 385, p = 193 gives 33; 3 plays for the ternary
     alphabet the role 2 plays for the domain at a Fermat prime.

Runtime: about 60 s.
"""
import itertools, math
import numpy as np

N, d = 16, 8
vectors = np.array([v for v in itertools.product((-1, 0, 1), repeat=d) if any(v)], dtype=np.int64)
allvec = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)        # including 0

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def root_of_unity(p, n):
    for g in range(2, p):
        x = pow(g, (p - 1) // n, p)
        if pow(x, n // 2, p) != 1:
            return x

primes = [p for p in range(17, 5000, 16) if is_prime(p)]
assert len(primes) == 81

# ----------------------------------------------------------------------------------------------------------------------- claims 1-2
rows = []
for p in primes:
    a = root_of_unity(p, N)
    orbit = np.array([pow(a, e, p) for e in range(d)], dtype=np.int64)                  # e < d: one of each +- pair
    count = int(np.sum((allvec @ orbit) % p == 0))
    xi = np.arange(p)
    phases = (np.outer(xi, orbit) % p) / p                                              # xi a^e / p mod 1
    F = np.prod(1 + 2 * np.cos(2 * np.pi * phases), axis=1)
    poisson = F.sum() / p
    assert abs(poisson - count) < 1e-6, (p, poisson, count)
    S = F[1:].sum()
    L1 = np.abs(F[1:]).sum()
    neg = float(np.mean(F[1:] < 0))
    rows.append((p, count, S, L1, float(np.abs(F[1:]).max()), neg))
print("claim 1: Poisson identity exact for all 81 primes (count = sum of the direction function / p)")
print("claim 2: cancellation in the direction sum (p, count, S/p = count - 3^8/p, L1/p, max|F|, share of negative directions):")
for p, count, S, L1, mx, neg in rows[:6] + rows[-3:]:
    print("         p = %4d  count = %4d  S/p = %+8.2f  L1/p = %8.1f  max|F| = %7.1f  neg = %.2f" % (p, count, S / p, L1 / p, mx, neg))
three_in = [p for p in primes if pow(3, 16, p) == 1]
print("         primes below 5000 with 3 in mu_16:", three_in)
for p, count, S, L1, mx, neg in rows:
    if p in three_in:
        assert abs(mx - 1.0) < 1e-9 and neg == 1.0 and count == (3 ** d + 1) // p - 1, (p, count)   # F = -1 identically
over_count = min(L1 / p / count for p, count, S, L1, mx, neg in rows if p >= 1000)
ratio_L1_S = min(L1 / abs(S) for p, count, S, L1, mx, neg in rows if p not in three_in and p < 2401)
print("         min over p >= 1000 of (L1/p)/count = %.1f; min over p < 2401 (3 not in mu_16) of L1/|S| = %.2f" % (over_count, ratio_L1_S))
assert over_count > 10 and ratio_L1_S > 1.05
assert all(0.3 < neg < 0.7 for p, count, S, L1, mx, neg in rows if p not in three_in)

# ----------------------------------------------------------------------------------------------------------------------- claim 5
def direction_function(p, a, W, xi):
    u = np.array([sum(x * pow(a, k * e, p) for x, k in zip(xi, W)) % p for e in range(d)], dtype=np.int64)
    Z = int(np.sum(u == 0))
    F = float(np.prod(1 + 2 * np.cos(2 * np.pi * u / p)))
    return F, Z

for p in primes:
    a = root_of_unity(p, N)
    orbit = np.array([pow(a, e, p) for e in range(d)], dtype=np.int64)
    phases = (np.outer(np.arange(1, p), orbit) % p) / p
    F = np.prod(1 + 2 * np.cos(2 * np.pi * phases), axis=1)
    assert abs(np.sum(np.log(np.abs(F)))) < 1e-6 and int(np.sum(F < 0)) % 2 == 0, p          # product over the line = 1
checked_lines = 0
for p in (97, 113):
    a = root_of_unity(p, N)
    W = (1, 3)
    o = 1
    while pow(3, o, p) != 1:
        o += 1
    lines = [(1, c) for c in range(p)] + [(0, 1)]
    zero_lines = 0
    for xi in lines:
        logsum, negs, Zs = 0.0, 0, set()
        for c in range(1, p):
            F, Z = direction_function(p, a, W, (c * xi[0] % p, c * xi[1] % p))
            logsum += math.log(abs(F)); negs += F < 0; Zs.add(Z)
        assert len(Zs) == 1
        Z = Zs.pop()
        assert abs(logsum - (p - 1) * Z * math.log(3)) < 1e-6 and negs % 2 == 0, (p, xi, Z)
        zero_lines += Z > 0
        logsum3, negs3 = 0.0, 0
        for i in range(o):
            c = pow(3, i, p)
            F, _ = direction_function(p, a, W, (c * xi[0] % p, c * xi[1] % p))
            logsum3 += math.log(abs(F)); negs3 += F < 0
        assert abs(logsum3 - o * Z * math.log(3)) < 1e-6 and negs3 % 2 == 0
        checked_lines += 1
    assert zero_lines == d, (p, zero_lines)
    print("claim 5: p = %d, W = {1, 3}: product of F over each of %d lines = 3^((p-1)|Z|), |Z| = 1 on exactly %d lines; <3>-orbits (length %d) likewise" % (p, len(lines), zero_lines, o))
print("         h = 1: product of F over F_p^x = 1 with an even number of negative directions, all 81 primes; %d lines checked at h = 2" % checked_lines)

# ----------------------------------------------------------------------------------------------------------------------- claim 3
def mult_matrix(t, n):
    """multiplication by sum t_e zeta_{2n}^e on the basis 1..zeta^(n-1), zeta^n = -1."""
    A = np.zeros((n, n))
    for e, te in enumerate(t):
        if te:
            for j in range(n):
                k = e + j
                if k < n:
                    A[k, j] += te
                else:
                    A[k - n, j] -= te
    return A

def norm(t, n):
    return abs(round(np.linalg.det(mult_matrix(t, n))))

def pell_norm_poly(t):
    """coefficients of T_0(y)^2 - y T_1(y)^2 in Z[omega], omega^4 = -1 (level 8, basis y^0..y^3)."""
    t0, t1 = t[0::2], t[1::2]
    out = [0] * 4
    for i in range(4):
        for j in range(4):
            k = i + j
            s0 = t0[i] * t0[j]
            if k < 4:
                out[k] += s0
            else:
                out[k - 4] -= s0
            k1 = i + j + 1
            s1 = -t1[i] * t1[j]
            if k1 < 4:
                out[k1] += s1
            else:
                out[k1 - 4] -= s1
    return out

p3 = 4993
a3 = root_of_unity(p3, N); b3 = a3 * a3 % p3
checked = 0
for t in vectors:
    t = [int(x) for x in t]
    t0, t1 = t[0::2], t[1::2]
    for k in (1, 3, 5, 7):
        lhs = sum(te * pow(a3, k * e, p3) for e, te in enumerate(t)) % p3
        T0 = sum(te * pow(b3, k * e, p3) for e, te in enumerate(t0)) % p3
        T1 = sum(te * pow(b3, k * e, p3) for e, te in enumerate(t1)) % p3
        assert lhs == (T0 + pow(a3, k, p3) * T1) % p3
        checked += 1
    assert norm(pell_norm_poly(t), 4) == norm(t, 8), t                                   # norm transitivity
print("claim 3: T(zeta^k) = T_0(omega^k) + zeta^k T_1(omega^k) checked %d times at p = %d; N(T_0^2 - y T_1^2) = N(T) for all 6560 vectors" % (checked, p3))

# ----------------------------------------------------------------------------------------------------------------------- claim 4
def lift(x, p):
    x %= p
    return x - p if x > p // 2 else x

A = {k: lift(pow(a3, k, p3), p3) for k in (1, 3, 5, 7)}
B = {(k, e): lift(pow(b3, k * e, p3), p3) for k in (1, 3, 5, 7) for e in range(4)}
maxq, maxterm, maxS = 0, 0, 0
for t in vectors:
    t = [int(x) for x in t]
    t0, t1 = t[0::2], t[1::2]
    for k in (1, 3, 5, 7):
        S = sum(te * lift(pow(a3, k * e, p3), p3) for e, te in enumerate(t))
        S0 = sum(te * B[(k, e)] for e, te in enumerate(t0))
        S1 = sum(te * B[(k, e)] for e, te in enumerate(t1))
        q = [(A[k] * B[(k, e)] - lift(A[k] * B[(k, e)], p3)) // p3 for e in range(4)]
        assert all((A[k] * B[(k, e)] - lift(A[k] * B[(k, e)], p3)) % p3 == 0 for e in range(4))
        assert S == S0 + A[k] * S1 - p3 * sum(te * qe for te, qe in zip(t1, q))
        maxq = max(maxq, max(abs(x) for x in q)); maxterm = max(maxterm, abs(A[k] * S1)); maxS = max(maxS, abs(S))
print("claim 4: S_k = S^(0) + A_k S^(1) - p sum t q checked for all t, k at p = %d; max |q| = %d (p/4 = %d), max |A_k S^(1)| = %.2e (p^2 = %.2e), max |S| = %d"
      % (p3, maxq, p3 // 4, maxterm, p3 ** 2, maxS))
assert maxq > p3 // 8 and maxterm > p3 ** 2 / 4 and maxS < 4 * p3
print("o026xe: all claims hold")
