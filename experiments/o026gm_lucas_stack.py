r"""o026gm -- the fold inside the merge: the Lucas rule for r stacked twins (discussion note, section 46).

Claims (rho_m(c) = Hasse row D^(m) r(c); re-centring rho_m(c_a) = sum_k C(m+k, k) h_a^k rho_{m+k}(c), h_a = c_a - c, section 45.4):
  (1) [P] wedge_{a=1..r} rho_m(c_a) = sum_{k_1<...<k_r} [prod_j C(m+k_j, m)] det[h_a^{k_j}] rho_{m+k_1} ^ ... ^ rho_{m+k_r}
      (multilinearity; the binomials factor out of the columns).  Checked for r = 2, 3, 4, m = 0..7, all exponent sets up to 7.
  (2) [P] C(m+k, m) is odd iff k & m = 0 (Lucas), so the odd terms use exponents in K_m = {k : k & m = 0}: the numbers whose binary digits
      avoid those of m.  Checked for m, k < 256.
  (3) [P] for m = 2^t - 1, K_m = 2^t N, so the first r odd exponents give det[h_a^{2^t (j-1)}] = prod_{a<b}(h_b^{2^t} - h_a^{2^t}):
      a Vandermonde in the t-fold folded offsets, a product with no cancellation.  Checked numerically for t = 0..3, r = 2..4.
  (4) [P] mixed orders: the coefficient of rho_{p_1} ^ ... ^ rho_{p_r} in wedge_a rho_{m_a}(c_a) is det[C(p_j, m_a) h_a^{p_j - m_a}];
      mod 2 each binomial is the Lucas indicator [m_a subset p_j].  Checked numerically for random mixed orders.

Runtime: about 1 second.
"""
import itertools
from math import comb
import numpy as np

rng = np.random.default_rng(46)

def wedge_coeff(h, ms, ps):
    """coefficient of rho_{p_1}^...^rho_{p_r} in wedge_a (sum_p C(p, m_a) h_a^(p - m_a) rho_p), by explicit antisymmetrisation"""
    r = len(h); tot = 0.0
    for perm in itertools.permutations(range(r)):
        sign = round(np.linalg.det(np.eye(r)[list(perm)]))
        term = 1.0
        for a, j in enumerate(perm):
            p, m = ps[j], ms[a]
            if p < m: term = 0.0; break
            term *= comb(p, m) * h[a] ** (p - m)
        tot += sign * term
    return tot

# (1) equal orders
for r in (2, 3, 4):
    for m in range(8):
        h = rng.normal(size=r)
        for ks in itertools.combinations(range(8), r):
            lhs = wedge_coeff(h, [m] * r, [m + k for k in ks])
            rhs = np.prod([comb(m + k, m) for k in ks]) * np.linalg.det(np.array([[h[a] ** k for k in ks] for a in range(r)]))
            scale = np.prod([comb(m + k, m) for k in ks]) * max(1.0, np.abs(h).max()) ** sum(ks) * 24
            assert abs(lhs - rhs) <= 1e-10 * scale, (r, m, ks)
print('(1) r-twin wedge = prod C(m+k, m) * det[h^k]  (r = 2..4, m = 0..7)')

# (2) Lucas
for m in range(256):
    for k in range(256):
        assert (comb(m + k, m) % 2 == 1) == ((k & m) == 0), (m, k)
print('(2) C(m+k, m) odd  <=>  k & m = 0   (m, k < 256)')

# (3) folded Vandermonde for m = 2^t - 1
for t in range(4):
    m = 2 ** t - 1
    K = [k for k in range(64) if k & m == 0]
    assert K[:5] == [2 ** t * j for j in range(5)]
    for r in (2, 3, 4):
        h = rng.normal(size=r) * 0.7
        det = np.linalg.det(np.array([[h[a] ** k for k in K[:r]] for a in range(r)]))
        prod = np.prod([h[b] ** (2 ** t) - h[a] ** (2 ** t) for a, b in itertools.combinations(range(r), 2)])
        assert abs(det - prod) <= 1e-9 * max(1.0, abs(prod)), (t, r)
print('(3) m = 2^t - 1: first odd exponents are multiples of 2^t, giving the Vandermonde of the folded offsets h^(2^t)')

# (4) mixed orders
for _ in range(200):
    r = rng.integers(2, 5)
    ms = list(rng.integers(0, 5, size=r)); h = rng.normal(size=r)
    ps = sorted(rng.choice(range(10), size=r, replace=False))
    lhs = wedge_coeff(h, ms, ps)
    rhs = np.linalg.det(np.array([[comb(p, m) * h[a] ** (p - m) if p >= m else 0.0 for p in ps] for a, m in enumerate(ms)]))
    assert abs(lhs - rhs) <= 1e-8 * max(1.0, abs(rhs))
    for a, m in enumerate(ms):
        for p in ps:
            if p >= m: assert (comb(p, m) % 2 == 1) == ((m & p) == m)
print('(4) mixed orders: det[C(p_j, m_a) h_a^(p_j - m_a)], binomials mod 2 = Lucas indicators [m_a subset p_j]')
print('all claims pass')
