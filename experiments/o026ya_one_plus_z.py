"""o026ya: the algebra of 1 + z and (1 + z)^2, and what it says about the problem (notes/CONDITIONAL_THEOREM_20261022.md 9.40).

Claims (N = 16, d = 8 where a conductor is needed).
  1. [P] Involution.  The Rule 60 matrix S = ([j subset e])_(e,j) over F_2 (Pascal mod 2, the zeta matrix of the Boolean lattice) satisfies S^2 = I:
     Moebius inversion mod 2 is the zeta transform itself; the support indicator s of a ternary vector and its binomial-moment vector mu = sS are
     exchanged by the same matrix, and depth(t) = min{j : mu_j = 1} (the ANF filtration).
  2. [P] Local ring.  F_2[z]/(1+z)^d = Z[zeta_(2d)]/(2) is local with maximal ideal (1+z), nilpotent of index d (Loewy length d): the depth of every
     nonzero pair-free ternary vector is below d (all 6560 at d = 8), and (1+z)^(2^k) = 1 + z^(2^k) (Frobenius) carries the ideal (1+z)^(2^k) to the
     subgroup mu_(2d/2^k): Jennings' filtration of the 2-group is the fold tower.
  3. [P] Weierstrass preparation.  With z = 1 + T, the series T_t(1 + T) = sum_j (sum_e t_e C(e, j)) T^j in Z_2[[T]] has mu-invariant 0 (some
     coefficient is odd) and lambda-invariant equal to the depth, for all 6560 vectors: depth = lambda, content = mu = 0, the Iwasawa invariants of
     the vector; (1+T)^(2^k) - 1 = omega_k(T) is the layer polynomial of the cyclotomic Z_2-tower.
  4. [P] Euler products of digit systems.  prod_(i<k) (1 + z^(2^i)) = sum_(n<2^k) z^n (unique binary expansion) and
     prod_(i<k) (z^(-3^i) + 1 + z^(3^i)) = sum_(|n| <= (3^k-1)/2) z^n (unique balanced ternary), checked k = 8; for signed binary (digits {0,+-1}, base 2)
     the multiplicities a_k(n) = #{t : sum t_i 2^i = n} obey Stern's recursion a_k(2n) = a_(k-1)(n), a_k(2n+1) = a_(k-1)(n) + a_(k-1)(n+1) with
     a_k(0) = 1: at a Fermat prime the pair statistics of the window sums are Stern's diatomic sequence and the accident at 0 is unique.
  5. [P] The chain of rules.  (1+z) -> (1+z)^2 = 1 + z^2 -> (1+z)^2 + z = Phi_3(z) -> Phi_3 plus the carry: Rule 60 -> 90 -> 150 -> 30, checked as
     maps on rows.
  6. [P] Chebyshev variable.  With x_e = 2 cos(2 pi u_e(xi)/p) the direction function is prod_e (1 + x_e) = sum_k e_k(x), and
     sum_xi e_k(x(xi)) = p^h NN_k with NN_k the accidents of weight exactly k: the weight-graded form of B; exact at p = 97 (W = {1, 3}: NN_k = 0 for
     all k >= 1) and p = 17 (W = {1}: the weight profile printed); NN_k = 0 for k <= h always (any h columns of the Vandermonde are independent).

Runtime: about 2 s.
"""
import itertools, math
import numpy as np

d = 8
# ---- claim 1
S = np.array([[int((j & e) == j) for j in range(d)] for e in range(d)], dtype=np.int64)
assert np.array_equal((S @ S) % 2, np.eye(d, dtype=np.int64))
T8 = np.array([t for t in itertools.product((-1, 0, 1), repeat=d) if any(t)], dtype=np.int64)
supp = (T8 != 0).astype(np.int64)
mu = (supp @ S) % 2
assert np.array_equal((mu @ S) % 2, supp)
def mult_matrix(t):
    M = np.zeros((d, d))
    for e, te in enumerate(t):
        if te:
            for j in range(d):
                k = e + j
                if k < d:
                    M[k, j] += te
                else:
                    M[k - d, j] -= te
    return M
def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2; c += 1
    return c
depth = np.array([next(j for j in range(d) if row[j]) for row in mu])
norms = np.array([abs(round(np.linalg.det(mult_matrix(t)))) for t in T8])
assert np.array_equal(depth, np.array([v2(int(n)) for n in norms]))
print("claim 1: S^2 = I over F_2; s <-> mu = sS exchanged by the same matrix; depth = first odd moment = v_2(norm) (6560 vectors)")
# ---- claim 2
assert depth.max() == d - 1
def polymul2(a, b):
    out = np.zeros(len(a) + len(b) - 1, dtype=np.int64)
    for i, ai in enumerate(a):
        if ai:
            out[i:i + len(b)] ^= b
    return out
p1 = np.array([1, 1], dtype=np.int64)
pw = np.array([1], dtype=np.int64)
for k in range(1, 5):
    pw = polymul2(pw, pw) if k > 1 else polymul2(p1, p1)
    expect = np.zeros((1 << k) + 1, dtype=np.int64); expect[0] = expect[-1] = 1
    assert np.array_equal(pw, expect)
print("claim 2: depth < d for every nonzero vector (Loewy length d = %d); (1+z)^(2^k) = 1 + z^(2^k) for k <= 4" % d)
# ---- claim 3: Weierstrass invariants of T_t(1+T)
for t, dep in zip(T8, depth):
    coeffs = [sum(int(t[e]) * math.comb(e, j) for e in range(d)) for j in range(d)]
    assert any(c % 2 for c in coeffs)                                              # mu = 0
    assert next(j for j, c in enumerate(coeffs) if c % 2) == dep                   # lambda = depth
print("claim 3: T_t(1+T) has mu = 0 and lambda = depth for all 6560 vectors")
# ---- claim 4: Euler products and Stern
def polymul(a, b):
    return np.convolve(a, b)
k = 8
prod = np.array([1]); 
for i in range(k):
    f = np.zeros((1 << i) + 1, dtype=np.int64); f[0] = f[-1] = 1
    prod = polymul(prod, f)
assert np.array_equal(prod, np.ones(1 << k, dtype=np.int64))
half = (3 ** k - 1) // 2
prod3 = np.array([1])
for i in range(k):
    f = np.zeros(2 * 3 ** i + 1, dtype=np.int64); f[0] = f[3 ** i] = f[-1] = 1                      # z^-3^i + 1 + z^3^i, shifted
    prod3 = polymul(prod3, f)
assert len(prod3) == 2 * half + 1 and np.array_equal(prod3, np.ones(2 * half + 1, dtype=np.int64))
def signed_binary_counts(k):
    counts = {}
    for t in itertools.product((-1, 0, 1), repeat=k):
        n = sum(ti << i for i, ti in enumerate(t))
        counts[n] = counts.get(n, 0) + 1
    return counts
A = {k_: signed_binary_counts(k_) for k_ in range(1, 9)}
for k_ in range(2, 9):
    for n in range(-(1 << (k_ - 1)) + 1, (1 << (k_ - 1))):
        a = A[k_].get(n, 0)
        if n % 2 == 0:
            assert a == A[k_ - 1].get(n // 2, 0), (k_, n)
        else:
            m = (n - 1) // 2
            assert a == A[k_ - 1].get(m, 0) + A[k_ - 1].get(m + 1, 0), (k_, n)
    assert A[k_][0] == 1
print("claim 4: Euler products for binary and balanced ternary (k = 8); signed-binary multiplicities obey Stern's recursion, a_k(0) = 1")
# ---- claim 5: the chain of rules
rng = np.random.default_rng(2)
def step(rule, row):
    L = np.concatenate([[0], row[:-1]]); R = np.concatenate([row[1:], [0]])
    return rule(L, row, R)
for _ in range(100):
    r = np.concatenate([np.zeros(3, np.uint8), rng.integers(0, 2, size=40).astype(np.uint8), np.zeros(3, np.uint8)])
    r60a = step(lambda L, C, R: L ^ C, step(lambda L, C, R: L ^ C, r)); r90 = step(lambda L, C, R: L ^ R, r)
    assert np.array_equal(r90[:-1], r60a[1:])                                     # (1+z)^2 = Rule 90 shifted
    r150 = step(lambda L, C, R: L ^ C ^ R, r)
    assert np.array_equal(r150, r90 ^ r)                                            # Phi_3 = (1+z)^2 + z : Rule 150 = Rule 90 xor identity
    r30 = step(lambda L, C, R: L ^ (C | R), r)
    assert np.array_equal(r30, r150 ^ step(lambda L, C, R: C & R, r))               # Rule 30 = Rule 150 xor carry
print("claim 5: Rule 60 -> 90 (Frobenius) -> 150 (+ identity: Phi_3 = (1+z)^2 + z) -> 30 (+ carry), on 100 random rows")
# ---- claim 6: Chebyshev variable and the weight grading
N = 16
def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x
Tall = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
for p, W in ((97, (1, 3)), (17, (1,))):
    a = rou(p, N); h = len(W)
    V = np.array([[pow(a, k * e, p) for e in range(d)] for k in W], dtype=np.int64)
    XI = np.array(list(itertools.product(range(p), repeat=h)), dtype=np.int64)
    X = 2 * np.cos(2 * np.pi * ((XI @ V) % p) / p)                                 # p^h x d Chebyshev variables
    E = np.zeros((X.shape[0], d + 1)); E[:, 0] = 1
    for i in range(d):
        E[:, 1:i + 2] = E[:, 1:i + 2] + X[:, i:i + 1] * E[:, 0:i + 1]
    F = np.prod(1 + X, axis=1)
    assert np.allclose(F, E.sum(axis=1))
    weights = np.count_nonzero(Tall, axis=1)
    zero = np.all((Tall @ V.T) % p == 0, axis=1)
    NNk = np.array([int(np.sum(zero & (weights == k_))) for k_ in range(d + 1)])
    means = E.sum(axis=0) / p ** h
    assert np.allclose(means, NNk, atol=1e-6)
    assert all(NNk[k_] == 0 for k_ in range(1, h + 1))
    print("claim 6: p = %d, W = %s: sum_xi e_k(x) / p^h = accidents of weight k = %s" % (p, W, NNk.tolist()))
print("o026ya: all claims hold")
