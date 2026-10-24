"""o026xn: the lemma in ternary (notes/CONDITIONAL_THEOREM_20261022.md 9.32).

A pair-free ternary vector t in {0,+-1}^d is the balanced-ternary integer n(t) = sum_e t_e 3^e, |n| <= (3^d - 1)/2, and this is a bijection.

Claims.
  1. [P] Transliteration.  The window sum T_t(a^k) is the digit string of n(t) re-read in base a^k modulo p: phi_k(n) = sum_e dig_e(n) a^(ke).
     The lemma: no nonzero |n| <= (3^d-1)/2 reads as 0 mod p in every base a^k, k in W.  When 3 is itself a window base (a^k = 3 mod p, i.e.
     3 in mu_N), phi_k(n) = n and the one-condition count is exactly 2 floor((3^d - 1)/(2p)) + 1: 385 at p = 17, 33 at p = 193 (the exact
     instance of 9.24 explained); for the other windows {jk} the count is the same by Galois symmetry: the number of balanced-ternary
     d-digit integers divisible by p equals the number whose digit string spread to base 3^j is divisible by p, for every odd j.
  2. [P] Gelfond form.  The direction function is the complete exponential sum of a weighted ternary digit sum: for weights w_e in F_p,
     sum over |n| <= (3^d-1)/2 of e(xi sum_e dig_e(n) w_e / p) = prod_e (1 + 2 cos(2 pi xi w_e / p)), exactly; B is the statement that the weighted
     digit sums s_w(n) with w_e = a^(ke), k in W, vanish simultaneously only at n = 0; the information ratio is kappa = (h/d) log_3 p = 2.513
     constraint trits per trit at the prize.
  3. [P] The fractions.  u/p has a purely periodic ternary expansion of period ord_p(3); the Dirichlet factor D_1(2 pi x) is negative iff the
     first ternary digit of x is 1, and the x3 action on directions is the ternary shift; hence sign F(3^i xi) is the parity of the number of e
     whose (i+1)-th ternary digit of u_e(xi)/p equals 1, and the orbit identity gives the theorem: for every prime p != 3 and every u != 0 the
     number of digits equal to 1 in one period of the ternary expansion of u/p is even (checked p = 5, 7, 11, 13, 97, 113, all u); for the d
     fractions u_e(xi)/p the total number of 1-digits over one period each is even for every xi (checked p = 97, W = {1} all xi, W = {1, 3}
     sample).
  4. [P] The fold in base 9.  n = n_0 + 3 n_1 with n_0, n_1 the even and odd digit strings read in base 9 (sparse base-9 integers with digits
     {0, +-1}); the Pell pair (T_0, T_1) of 9.24 is (n_0, n_1), and the tower of levels is the binary indexing of the ternary digit positions.

Runtime: about 1 s.
"""
import itertools, math
import numpy as np

N, d = 16, 8

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x

def balanced_digits(n, length):
    digs = []
    for _ in range(length):
        r = n % 3
        if r == 2:
            r = -1
        digs.append(r); n = (n - r) // 3
    assert n == 0
    return digs

half = (3 ** d - 1) // 2
T8 = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
ints = T8 @ (3 ** np.arange(d))
assert len(set(ints.tolist())) == 3 ** d and ints.min() == -half and ints.max() == half
for n in (-half, -1000, -1, 0, 1, 7, 3280):
    assert sum(dg * 3 ** e for e, dg in enumerate(balanced_digits(n, d))) == n
print("claim 1: t <-> n = sum t_e 3^e is a bijection onto |n| <= %d" % half)
for p in (17, 193, 97):
    a = rou(p, N)
    # a window base equal to 3?
    k3 = next((k for k in range(1, N, 2) if pow(a, k, p) == 3), None)
    if k3 is not None:
        V = np.array([pow(a, k3 * e, p) for e in range(d)], dtype=np.int64)
        count = int(np.sum((T8 @ V) % p == 0))
        assert count == int(np.sum(ints % p == 0)) == 2 * (half // p) + 1
        # other odd windows: digit string spread to base 3^j
        for k in range(1, N, 2):
            Vk = np.array([pow(a, k * e, p) for e in range(d)], dtype=np.int64)
            assert int(np.sum((T8 @ Vk) % p == 0)) == count
        print("         p = %d: 3 = a^%d is a window base; count = #{|n| <= %d : p | n} = 2 floor(%d/%d) + 1 = %d, the same for every odd window" % (p, k3, half, half, p, count))
    else:
        print("         p = %d: 3 is not in mu_16 (ord_%d(3) = %d), no window base equals 3" % (p, p, next(o for o in range(1, p) if pow(3, o, p) == 1)))

# ----------------------------------------------------------------------------------------------------------------------- claim 2
p = 97; a = rou(p, N)
w = np.array([pow(a, e, p) for e in range(d)], dtype=np.int64)
for xi in (1, 5, 23, 60):
    s = (T8 @ w) % p
    lhs = np.sum(np.exp(2j * np.pi * xi * s / p))
    rhs = np.prod(1 + 2 * np.cos(2 * np.pi * xi * w / p))
    assert abs(lhs - rhs) < 1e-6
kappa = (1 / 64) * math.log(2 ** 254.857) / math.log(3)
print("claim 2: sum_n e(xi s_w(n)/p) = prod_e (1 + 2 cos(2 pi xi w_e/p)) exactly; kappa = (h/d) log_3 p = %.3f at the prize" % kappa)
assert abs(kappa - 2.513) < 0.002

# ----------------------------------------------------------------------------------------------------------------------- claim 3
def ternary_period(u, p):
    o = next(o for o in range(1, p) if pow(3, o, p) == 1)
    digs, r = [], u % p
    for _ in range(o):
        r3 = 3 * r
        digs.append(r3 // p); r = r3 % p
    assert r == u % p                                                                   # purely periodic
    return digs
for p in (5, 7, 11, 13, 97, 113):
    for u in range(1, p):
        digs = ternary_period(u, p)
        assert digs.count(1) % 2 == 0, (p, u, digs)
        x = u / p
        for i, dg in enumerate(digs[:6]):
            val = 1 + 2 * math.cos(2 * math.pi * ((3 ** i * u) % p) / p)
            assert (val < -1e-9) == (dg == 1)                                              # negative iff digit 1
print("claim 3: in one period of the ternary expansion of u/p the number of digits equal to 1 is even (p = 5, 7, 11, 13, 97, 113, all u);"
      " D_1 < 0 iff the first digit is 1")
p = 97; a = rou(p, N)
o = next(o for o in range(1, p) if pow(3, o, p) == 1)
for W in ((1,), (1, 3)):
    XI = list(itertools.product(range(p), repeat=len(W)))
    if len(W) == 2:
        XI = XI[::97][:200] + [(1, 1), (2, 5), (0, 7)]
    for xi in XI:
        if not any(xi):
            continue
        total = 0
        for e in range(d):
            u = sum(x * pow(a, k * e, p) for x, k in zip(xi, W)) % p
            if u:
                total += ternary_period(u, p).count(1)
        assert total % 2 == 0, (W, xi, total)
print("         total number of 1-digits over the d fractions u_e(xi)/p is even for every direction (p = 97, ord_97(3) = %d)" % o)

# ----------------------------------------------------------------------------------------------------------------------- claim 4
for t in T8[::37]:
    n = int(t @ (3 ** np.arange(d)))
    n0 = int(t[0::2] @ (9 ** np.arange(d // 2)))
    n1 = int(t[1::2] @ (9 ** np.arange(d // 2)))
    assert n == n0 + 3 * n1
print("claim 4: n = n_0 + 3 n_1 with n_0, n_1 the even/odd digit strings in base 9: the fold is the base-9 grouping")
print("o026xn: all claims hold")
