"""o026xl: the lemma through the Dirac delta: the count is the sifting of the ternary cube by the finite delta, the alphabet factor is the
Dirichlet kernel (a nascent delta), the pair statistics are the Fejer kernel, the structured family is a Dirac comb, and the window conditions
are derivatives of the delta at the origin of the series (notes/CONDITIONAL_THEOREM_20261022.md 9.30).

Setting: N = 16, d = 8, p = 97 (also 113), a of order N, b = a^2, W = {1, 3}; V the h x d Vandermonde; the alphabet {-m, ..., m}.

Claims.
  1. [P] Sifting with the finite delta.  delta_0(x) = p^-h sum_xi e(<xi, x>/p) on F_p^h, so NN_m := #{t in {-m..m}^d : V t = 0} = sum_t delta_0(V t)
     = p^-h sum_xi prod_e D_m(u_e(xi)), with D_m(u) = sum_(|s|<=m) e(su/p) = sin((2m+1) pi u/p)/sin(pi u/p) the Dirichlet kernel of order m: a
     nascent delta on F_p, equal to p delta_(u,0) at m = (p-1)/2.  Checked: NN_1 by enumeration = the kernel sum; NN_((p-1)/2) = p^(d-h) exactly
     (the delta is exact, the count is linear algebra); the full table NN_m against (2m+1)^d/p^h for m = 1..(p-1)/2 is printed, with the ratio
     at m = 1 the Poisson-model ratio of 9.16 and tending to 1.
  2. [P] Fejer.  The pair count #{(t, t') : V t = V t'} = p^-h sum_xi prod_e D_1(u_e)^2, and D_1^2 = 3 + 4 cos + 2 cos 2(.) is the (positive) Fejer-type
     kernel with weights (1, 2, 3, 2, 1): the second moment is a Riesz product of a positive kernel and is bounded by absolute values, the first
     moment (B) is a Riesz product of the signed Dirichlet kernel.  Checked by enumeration at N = 16.
  3. [P] Sign law from the kernel's negative lobe.  D_1(2 pi x) < 0 iff x in (1/3, 2/3) mod 1, so sign F(xi) = (-1)^#{e : u_e/p in (1/3, 2/3)}:
     the first ternary digit of 9.25, read off the Dirichlet kernel.
  4. [P] Dirac comb.  A mu_(2^v)-closed set has 2^v-periodic indicator on Z/N, so its power sums vanish off the multiples of N/2^v (a comb in
     frequency); the structured family is exactly the frequency combs, and a comb of spacing > h vanishes on the window automatically.  Checked:
     for all antipodal sets A = -A at N = 16 the odd power sums vanish identically.
  5. [P] Derivatives.  z^h | Q_t(z) iff <Q_t, delta^(j)> = (-1)^j Q_t^(j)(0) = 0 for j < h, with Q_t^(j)(0) = j! [z^j] Q_t and j! invertible mod p: the
     window conditions are the first h distributional derivatives of the delta at the origin of the geometric-series transform, and the moments
     sum_e c_e w_e^j of the signed delta-comb sum_e c_e delta_(w_e) (c_e = t_e a^e, w_e = b^e) whose Cauchy transform is Q_t/(1 - z^d).

Runtime: about 5 s.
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

for p in (97, 113):
    a = rou(p, N); b = a * a % p
    W = (1, 3); h = 2
    V = np.array([[pow(a, k * e, p) for e in range(d)] for k in W], dtype=np.int64)
    XI = np.array(list(itertools.product(range(p), repeat=h)), dtype=np.int64)
    U = (XI @ V) % p                                                                  # p^h x d
    def dirichlet(m):
        x = 2 * np.pi * U / p
        with np.errstate(divide="ignore", invalid="ignore"):
            D = np.where(U == 0, 2 * m + 1, np.sin((2 * m + 1) * x / 2) / np.sin(x / 2))
        return D
    # ---- claim 1
    T3 = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
    NN1 = int(np.sum(np.all((T3 @ V.T) % p == 0, axis=1)))
    kernel_sum_1 = np.prod(dirichlet(1), axis=1).sum() / p ** h
    assert abs(kernel_sum_1 - NN1) < 1e-6
    mfull = (p - 1) // 2
    full = np.prod(dirichlet(mfull), axis=1).sum() / p ** h
    assert abs(full - p ** (d - h)) < 1e-6 * p ** (d - h)
    rows = []
    for m in range(1, mfull + 1):
        NNm = np.prod(dirichlet(m), axis=1).sum() / p ** h
        rows.append((m, NNm, (2 * m + 1) ** d / p ** h))
    print("claim 1: p = %d: NN_1 = %d = Dirichlet-kernel sum; NN_%d = p^(d-h) = %d exactly (the delta is exact there)" % (p, NN1, mfull, p ** (d - h)))
    print("         m, NN_m, (2m+1)^d/p^h, ratio:", ["%d: %.1f/%.1f = %.3f" % (m, n, r, n / r) for m, n, r in rows if m in (1, 2, 3, 5, 10, 20, mfull)])
    assert all(abs(n / r - 1) < 0.02 for m, n, r in rows if m >= 20)
    # ---- claim 2
    pts = (T3 @ V.T) % p
    cells = {}
    for row in map(tuple, pts.tolist()):
        cells[row] = cells.get(row, 0) + 1
    pairs = sum(c * c for c in cells.values())
    fejer = np.prod(dirichlet(1) ** 2, axis=1).sum() / p ** h
    assert abs(fejer - pairs) < 1e-6 * pairs
    x = np.linspace(0.01, 0.99, 200)
    assert np.allclose((1 + 2 * np.cos(2 * np.pi * x)) ** 2, 3 + 4 * np.cos(2 * np.pi * x) + 2 * np.cos(4 * np.pi * x))
    print("claim 2: pair count %d = Fejer-kernel Riesz product (weights 1,2,3,2,1), positive; random pair value %.0f" % (pairs, 3 ** d + (3 ** (2 * d) - 3 ** d) / p ** h))
    # ---- claim 3
    F = np.prod(dirichlet(1), axis=1)
    frac = U / p
    neg_lobe = (frac > 1 / 3) & (frac < 2 / 3)
    pred = np.where(neg_lobe.sum(axis=1) % 2 == 1, -1.0, 1.0)
    nz = np.abs(F) > 1e-12
    assert np.array_equal(np.sign(F[nz]), pred[nz])
    xs = np.linspace(0, 1, 3001)[1:-1]
    D1 = 1 + 2 * np.cos(2 * np.pi * xs)
    away = np.abs(D1) > 1e-9                                                           # exclude the zeros of the kernel at 1/3, 2/3
    assert np.all((D1[away] < 0) == ((xs[away] > 1 / 3) & (xs[away] < 2 / 3)))
    print("claim 3: sign F = parity of the number of window sums in the negative lobe (1/3, 2/3) of the order-1 Dirichlet kernel")
    # ---- claim 4
    roots = np.array([pow(a, e, p) for e in range(N)], dtype=np.int64)
    masks = np.arange(1 << N)
    bits = ((masks[:, None] >> np.arange(N)) & 1).astype(np.int64)
    antipodal = np.all(bits[:, :d] == bits[:, d:], axis=1)
    for k in (1, 3, 5, 7):
        assert not ((bits[antipodal] @ (np.power(roots, k) % p)) % p).any()
    print("claim 4: every antipodal set (2-periodic indicator, a comb in frequency) has vanishing odd power sums: the structured family is the combs")
    # ---- claim 5
    rng = np.random.default_rng(1)
    for _ in range(200):
        t = rng.integers(-1, 2, size=d)
        Q = [sum(int(t[e]) * pow(a, e * (2 * j + 1), p) for e in range(d)) % p for j in range(d)]
        # moments of the signed comb sum_e c_e delta_(w_e), c_e = t_e a^e, w_e = b^e
        moments = [sum(int(t[e]) * pow(a, e, p) * pow(b, e * j, p) for e in range(d)) % p for j in range(d)]
        assert Q == moments
        derivs = [(math.factorial(j) * Q[j]) % p for j in range(h)]                    # Q^(j)(0) = j! [z^j] Q
        window = [sum(int(t[e]) * pow(a, k * e, p) for e in range(d)) % p for k in W]
        assert (all(v == 0 for v in derivs)) == (all(v == 0 for v in window))
    print("claim 5: window conditions = vanishing of Q_t^(j)(0), j < h = moments of the signed delta-comb (200 random t)")
print("o026xl: all claims hold")
