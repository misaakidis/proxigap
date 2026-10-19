"""o026uf -- the strong linear theorem: the odd moments of every subset of a 2-power polygon have no accidental zeros
at all but an explicit fraction of the admissible primes.  Runtime about 10 s.  Source: notes/FOLD_CLOCK_FRAMING_20261018.md
sections 48 and 49.3.

THEOREM (parametric).  Let N = 2^n, m = N/2, and for a prime p = 1 mod M (M >= N a 2-power) let P = (p, zeta_N - omega) be a degree-one
prime of Z[zeta_N].  Call a vector c = sum_{i<m} c_i zeta^i with entries in [-c0, c0] "small".  Every subset T of mu_N whose k-th moment
p_k(T) = sum_{y in T} y^k (k odd) vanishes modulo P that is not an exact zero yields a nonzero small vector with c0 = 1 in P:
T = (antipodal pairs taken whole) u (one point of each pair in a set S, with signs eps), and p_k(T) = sum_{i in S} eps_i rho_i^k with
rho_i^k running over a half-system again (k odd permutes mu_N and preserves antipodal pairs), while the zeta^i, i < m, are a Z-basis, so
no nonempty signed sum vanishes in Z[zeta_N] (the exact zeros are exactly the antipodal unions).  A nonzero small vector of support s has
|sigma(c)| <= c0 s at every embedding, hence N(c) <= (c0 m)^m and at most m log2(c0 m)/log2(P0) prime-ideal divisors of norm >= P0.
Counting pairs (vector, ideal) against the Pi admissible primes in a window [P0, P1):

   fraction of admissible primes p at which some nonzero small vector lies in P_p  <=  (2 c0 + 1)^m * m log2(c0 m) / (log2(P0) * Pi).

At those primes every odd moment of every subset of mu_N (any size, hence every slice) vanishes modulo P_p only at the antipodal unions:
zero accidents.  At the prize parameters (N = 256, m = 128, c0 = 1, M = 2^20, window [2^252, 2^256)) the fraction is below 2^-24.7; the
theorem is nontrivial exactly when m log2(2 c0 + 1) < log2 Pi, i.e. for the first moment up to the horizon conductor N = 256, and it does
not extend to the second moment (c0 = 2, 5^128 candidates) nor to the quadric.

CHECKS.  (1) the prize-parameter bound (exponent <= -24); (2) the reduction accident <=> ternary vector, verified at N = 16 by two
independent exact counts at several primes (the subset-sum zero count by cyclic convolution against 2^m + sum over ternary vectors of
2^{m - support}); (3) the norm bound N(c) <= s^m on random ternary vectors at N = 32 (exact Bareiss norms); (4) the theorem's regime at
N = 16: for all primes p = 1 mod 16 in [10^7, 1.1e7] the number of nonzero ternary vectors in P_p by meet-in-the-middle, the bad fraction
below the theorem's bound for that window, and at a good prime the first-moment zero count equal to 2^8 exactly, at a bad prime larger.
The prize is not proved.
"""
import math, random, itertools, time
import numpy as np
t0 = time.time()
# (1) prize-parameter bound
m, c0, logP0, logP1, M = 128, 1, 252, 256, 2**20
Pi = ((2**logP1)/(logP1*math.log(2)) - (2**logP0)/(logP0*math.log(2)))/(M//2)
expo = m*math.log2(2*c0+1) + math.log2(m*math.log2(c0*m)/logP0) - math.log2(Pi)
assert expo < -24, expo
print("(1) prize parameters: exceptional fraction <= 2^%.1f (candidates 2^%.1f, <= %.2f large divisors each, 2^%.1f admissible primes)" % (expo, m*math.log2(3), m*math.log2(m)/logP0, math.log2(Pi)))
def nontrivial(mm, cc): return mm*math.log2(2*cc+1) < math.log2(Pi) - math.log2(mm*math.log2(max(cc*mm, 2))/logP0)
assert nontrivial(128, 1) and not nontrivial(256, 1) and not nontrivial(128, 2)
print("    nontrivial for (m, c0) = (128, 1): %s ; (256, 1): %s ; (128, 2): %s" % (nontrivial(128, 1), nontrivial(256, 1), nontrivial(128, 2)))
# helpers
def primes_in(lo, hi, mod):
    sieve = np.ones(hi - lo, dtype=bool)
    for q in range(2, int(hi**0.5) + 1):
        s = (-lo) % q
        if lo + s == q: s += q
        sieve[s::q] = False
    return [x for x in range(lo, hi) if sieve[x - lo] and x % mod == 1]
def prim_root_mod(p, N):
    for g in range(2, p):
        w = pow(g, (p-1)//N, p)
        if pow(w, N//2, p) == p - 1: return w
def ternary_count(p, w, mm):             # number of nonzero ternary vectors sum c_i w^i = 0 mod p, c_i in {-1,0,1}, i < mm (meet in the middle)
    a = mm // 2; b = mm - a
    def sums(idx):
        d = {}
        for cs in itertools.product((-1, 0, 1), repeat=len(idx)):
            v = sum(c*pow(w, i, p) for c, i in zip(cs, idx)) % p; d[v] = d.get(v, 0) + 1
        return d
    A = sums(range(a)); B = sums(range(a, mm))
    return sum(A[v]*B.get((-v) % p, 0) for v in A) - 1
def subset_zero_count(p, w, N):          # #{T subset of mu_N : sum_T y = 0 mod p}, exact cyclic convolution
    R = np.zeros(p); R[0] = 1
    for j in range(N): R = R + np.roll(R, pow(w, j, p))
    return int(round(R[0]))
# (2) reduction check at N = 16, m = 8
N = 16; mm = 8
for p in primes_in(97, 700, 16):
    w = prim_root_mod(p, N)
    lhs = subset_zero_count(p, w, N)
    rhs = 2**mm
    for cs in itertools.product((-1, 0, 1), repeat=mm):
        if any(cs) and sum(c*pow(w, i, p) for i, c in enumerate(cs)) % p == 0: rhs += 2**(mm - sum(1 for c in cs if c))
    assert lhs == rhs, (p, lhs, rhs)
    print("(2) N = 16, p = %d: subset-sum zeros %d = 2^8 + sum over ternary vectors of 2^(8 - support) = %d" % (p, lhs, rhs))
# (3) norm bound at N = 32
def ring_mul(a, b, phi):
    r = [0]*(2*phi)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i+j] += x*y
    return [r[i] - r[i+phi] for i in range(phi)]
def bareiss(Mx):
    n = len(Mx); Mx = [row[:] for row in Mx]; sign = 1; prev = 1
    for k in range(n-1):
        if Mx[k][k] == 0:
            sw = next((i for i in range(k+1, n) if Mx[i][k] != 0), None)
            if sw is None: return 0
            Mx[k], Mx[sw] = Mx[sw], Mx[k]; sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n): Mx[i][j] = (Mx[i][j]*Mx[k][k] - Mx[i][k]*Mx[k][j]) // prev
        prev = Mx[k][k]
    return sign * Mx[n-1][n-1]
def norm(a, phi):
    rows = []
    for j in range(phi):
        e = [0]*phi; e[j] = 1; rows.append(ring_mul(a, e, phi))
    return abs(bareiss(rows))
random.seed(1); phi = 16
for _ in range(60):
    s = random.randint(1, 16); idx = random.sample(range(16), s); c = [0]*16
    for i in idx: c[i] = random.choice((-1, 1))
    assert 0 < norm(c, phi) <= s**16
print("(3) N = 32: 60 random ternary vectors, 0 < N(c) <= support^16 : ok")
# (4) the regime at N = 16: primes = 1 mod 16 in [1e7, 1.02e7]
lo, hi = 10**7, 11*10**6
ps = primes_in(lo, hi, 16); bad = []
for p in ps:
    w = prim_root_mod(p, N); z = ternary_count(p, w, mm)
    if z: bad.append((p, z))
Piw = len(ps); bound = 3**mm * (mm*math.log2(mm)/math.log2(lo)) / Piw
frac = len(bad)/Piw; heur = 3**mm/lo
print("(4) N = 16, %d primes = 1 mod 16 in [%d, %d): bad primes %d (fraction %.5f), theorem's bound %.3f, heuristic 3^8/p = %.5f ; bad: %s" % (Piw, lo, hi, len(bad), frac, bound, heur, bad[:5]))
assert frac <= bound
good = next(p for p in ps if all(p != b for b, _ in bad)); wg = prim_root_mod(good, N)
assert subset_zero_count(good, wg, N) == 2**mm
print("    good prime %d: first-moment zeros over all 2^16 subsets = 2^8 exactly (antipodal unions only)" % good)
if bad:
    pb = bad[0][0]; wb = prim_root_mod(pb, N); zb = subset_zero_count(pb, wb, N)
    assert zb > 2**mm; print("    bad prime %d: %d zeros > 2^8 (the accidental ternary relations)" % (pb, zb))
print("elapsed %.1f s. The prize is not proved." % (time.time() - t0))
