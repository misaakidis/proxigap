"""o026yd: Conjectures A and B in one framework: the valuation vector of the window element, and the pair-peeling descent
(notes/CONDITIONAL_THEOREM_20261022.md 9.43).

The window element alpha(T) in Z[zeta_N] (a window minor D_{j,j'}(T) = e_j e_j' - e_{j-1} e_{j'+1}, or a window sum) has a valuation at every
place: at the ramified prime (depth, the chip-firing digits of 9.41), at the split primes above r (the accidents of B), at infinity (heights).
A says alpha(T) != 0 off the structured family (the vector is finite); B says v_(p_k)(alpha) = 0 for k in W off the structured family.

Claims.
  1. [P] Pair peeling.  For T = T' u {x_1, -x_1, ..., x_m, -x_m} with Y = {y_i = x_i^2}: E_T(z) = E_T'(z) E_Y(-z^2), so e_k(T) = sum_i (-1)^i e_i(Y)
     e_(k-2i)(T') and D_{j,j'}(T) = sum_(i,i') (-1)^(i+i') e_i(Y) e_i'(Y) [e_(j-2i) e_(j'-2i') - e_(j-1-2i) e_(j'+1-2i')](T'): a polynomial in the
     elementary symmetric functions of the pair squares with coefficients the shifted window quadrics of the pair-free core.  Checked on 300
     random configurations at N = 32 (m = 1, 2, 3) and on the 82.3 class {0,1,2,5,7,8,10} at window (6,6), whose pair {0, 8} peels to the core
     {1,2,5,7,10} with y = 1: D = D_(6,6)(T') - Q(T') + D_(4,4)(T') = 0.
  2. [P] The carry at the pair.  An antipodal pair contributes 2 x^k to the even power sums and 0 to the odd ones, and 2 = pi^d u: the pair is the
     carry of the chip-firing (9.41); a pair-free set has no carry.  So "every isolated zero contains an antipodal pair" (9.37) reads: every
     sporadic zero is produced by a carry, and the induction on the level is the carry descent.
  3. [P] Why B has no carry.  At a split prime r the elements 2, pi = 1 - zeta and u are units of F_r (checked for the 81 primes = 1 mod 16 below 5000):
     the chip-firing has no threshold modulo r, the residue field has no filtration, and the only carry at r is the archimedean wrap of 9.18,
     controlled by heights up to the knife edge and by nothing beyond.

Runtime: about 1 s.
"""
import itertools, math, random
import numpy as np

rng = random.Random(21)
N = 32
zeta = np.exp(2j * np.pi / N)

def esf(xs):
    e = np.zeros(len(xs) + 1, dtype=complex); e[0] = 1
    for i, x in enumerate(xs):
        e[1:i + 2] = e[1:i + 2] + x * e[0:i + 1]
    return e
def ek(e, k):
    return e[k] if 0 <= k < len(e) else 0
def D(xs, j, jp):
    e = esf(xs)
    return ek(e, j) * ek(e, jp) - ek(e, j - 1) * ek(e, jp + 1)

# ---- claim 1
for _ in range(300):
    m = rng.randint(1, 3)
    core_size = rng.randint(2, 5)
    exps = rng.sample(range(N), core_size + m)
    core = [zeta ** e for e in exps[:core_size]]
    xs = [zeta ** e for e in exps[core_size:]]
    T = core + xs + [-x for x in xs]
    Y = [x * x for x in xs]
    eT, eC, eY = esf(T), esf(core), esf(Y)
    t = len(T)
    for k in range(t + 1):
        pred = sum((-1) ** i * ek(eY, i) * ek(eC, k - 2 * i) for i in range(m + 1))
        assert abs(eT[k] - pred) < 1e-9
    j = rng.randint(1, t - 1); jp = rng.randint(j, t - 1)
    pred = sum((-1) ** (i + ip) * ek(eY, i) * ek(eY, ip) * (ek(eC, j - 2 * i) * ek(eC, jp - 2 * ip) - ek(eC, j - 1 - 2 * i) * ek(eC, jp + 1 - 2 * ip))
               for i in range(m + 1) for ip in range(m + 1))
    assert abs(D(T, j, jp) - pred) < 1e-9
# the 82.3 class at N = 16
z16 = np.exp(2j * np.pi / 16)
T823 = [z16 ** e for e in (0, 1, 2, 5, 7, 8, 10)]
assert abs(D(T823, 6, 6)) < 1e-9
core = [z16 ** e for e in (1, 2, 5, 7, 10)]; y = (z16 ** 0) ** 2
eC = esf(core)
Q = ek(eC, 6) * ek(eC, 4) + ek(eC, 4) * ek(eC, 6) - ek(eC, 5) * ek(eC, 5) - ek(eC, 3) * ek(eC, 7)
pred = D(core, 6, 6) - y * Q + y * y * D(core, 4, 4)
assert abs(pred) < 1e-9 and abs(pred - D(T823, 6, 6)) < 1e-9
print("claim 1: pair peeling E_T(z) = E_T'(z) E_Y(-z^2), D_{j,j'}(T) = sum (-1)^(i+i') e_i(Y) e_i'(Y) [shifted quadrics](T'), 300 configurations; the 82.3 class peels to its core")

# ---- claim 2
for _ in range(50):
    x = zeta ** rng.randrange(N)
    for k in range(1, 9):
        assert abs((x ** k + (-x) ** k) - (2 * x ** k if k % 2 == 0 else 0)) < 1e-12
print("claim 2: an antipodal pair contributes 2 x^k to even power sums and 0 to odd ones: the pair is the carry 2 = pi^d u")

# ---- claim 3
def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x
Nn = 16
primes = [p for p in range(17, 5000, 16) if is_prime(p)]
for p in primes:
    a = rou(p, Nn)
    pi_r = (1 - a) % p
    u_r = 1
    for k in range(1, Nn, 2):
        u_r = u_r * sum(pow(a, j, p) for j in range(k)) % p
    assert pi_r % p and u_r % p and 2 % p and (pow(pi_r, Nn // 2, p) * u_r) % p == 2 % p
print("claim 3: at the %d split primes below 5000, 2, pi and u are units and pi^d u = 2 holds in F_r: no threshold, no filtration, no carry at r" % len(primes))
print("o026yd: all claims hold")
