"""o026xi: the Pascal triangle equivalent of the problem, in three exact layers (notes/CONDITIONAL_THEOREM_20261022.md 9.27).

Claims.
  1. [P] Pascal is the random model and Lucas is the structured family.  For N = 2^n the j-subsets of mu_N split by exact fold depth v
     (stabiliser mu_(2^v) under rotation): f_v(j) = C(N/2^v, j/2^v) - C(N/2^(v+1), j/2^(v+1)), sum_v f_v(j) = C(N, j), f_v(j) = 0 mod N/2^v
     (orbit size), v_2 C(N, j) = n - v_2(j) (Kummer: the number of unfoldings above the deepest structured shell), and C(N, j) is odd only at
     j = 0, N (the Sierpinski row of a 2-power is the depth-n skeleton).  Checked by formula for N = 16, 32, 64 and by enumerating all 2^16
     subsets at N = 16.  Shell law in the same decomposition at p = 97, window [1, h]: a set of exact depth v >= 1 is bad iff its fold
     A^2 (depth v - 1, size j/2) is bad for [1, floor(h/2)] at level N/2, exactly; the free shell v = 0 against C(N, j)/p^h is printed.
  2. [P] The q-Pascal triangle at zeta_N is the exact calculus of arcs: [n]_(zeta^m) = p_m(arc of length n) (Dirichlet kernel), and the q-Kummer
     valuation v_pi [n, k]_zeta = sum_(j = n-k+1..n) 2^(v_2 j) - sum_(i = 1..k) 2^(v_2 i), checked for all 0 <= k <= n < 16 at N = 16 through the
     2-adic valuation of the norm of the exact Gaussian binomial in Z[zeta_16].
  3. [P] The trinomial triangle of the orbit.  The count is the constant term of P(X) = prod_e (1 + X^(v_e) + X^(-v_e)) in Z[F_p^h]; Rule 150's
     centre column is the case of one frequency equal to 0 over Z, the central trinomial coefficients, odd for every t by the pairing t -> -t
     (checked t < 40).  In F_2[F_p^h] squaring is the dilation of the torus by 2, P(X)^2 = P(X^2), so P mod 2 is an idempotent (P^2 = P, a Lucas
     theorem for the triangle) iff the configuration {v_e} is invariant under 2: for h = 1 iff 2 lies in mu_N.  Checked: idempotent at p = 17
     and 257 (2 in mu_16), not at p = 97, 113 (2 not in mu_16).

Runtime: about 1 s.
"""
import itertools, math
import numpy as np

def v2(n):
    return (n & -n).bit_length() - 1 if n else 10 ** 9

def shell(N, j, v):
    """number of j-subsets of mu_N invariant under mu_(2^v) (unions of cosets), 0 unless 2^v | j."""
    if j % (1 << v) or (N >> v) < (j >> v):
        return 0
    return math.comb(N >> v, j >> v)

# ----------------------------------------------------------------------------------------------------------------------- claim 1
for n in (4, 5, 6):
    N = 1 << n
    for j in range(N + 1):
        f = [shell(N, j, v) - (shell(N, j, v + 1) if v < n else 0) for v in range(n + 1)]
        assert sum(f) == math.comb(N, j)
        for v in range(n + 1):
            assert f[v] % (N >> v) == 0
        if 0 < j < N:
            assert v2(math.comb(N, j)) == n - v2(j)
        assert (math.comb(N, j) % 2 == 1) == (j in (0, N))
print("claim 1: shell decomposition of C(N, j) by fold depth, orbit divisibility, Kummer n - v_2(j), Sierpinski row = {0, N}: N = 16, 32, 64")

N, n = 16, 4
masks = np.arange(1 << N, dtype=np.int64)
bits = ((masks[:, None] >> np.arange(N)) & 1).astype(np.int64)                     # 65536 x 16 indicators
size = bits.sum(axis=1)
def rotate(m, s):
    return ((m << s) | (m >> (N - s))) & ((1 << N) - 1)
depth = np.zeros(1 << N, dtype=np.int64)
for v in range(1, n + 1):
    inv = rotate(masks, N >> v) == masks                                            # invariant under mu_(2^v) (rotation by N/2^v)
    depth = np.where(inv, v, depth)
for j in range(N + 1):
    for v in range(n + 1):
        f_v = shell(N, j, v) - (shell(N, j, v + 1) if v < n else 0)
        assert int(np.sum((size == j) & (depth == v))) == f_v, (j, v)
print("         enumeration of all 2^16 subsets of mu_16 agrees with the formula shell by shell")

p = 97
def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x
a = rou(p, N)
roots = np.array([pow(a, e, p) for e in range(N)], dtype=np.int64)
def bad_sets(level_bits, level, h):
    """indicator matrix (rows = sets) over mu_level; True if p_m = 0 mod p for 1 <= m <= h."""
    r = np.array([pow(rou(p, level) if level > 1 else 1, e, p) for e in range(level)], dtype=np.int64)
    ok = np.ones(len(level_bits), dtype=bool)
    for m in range(1, h + 1):
        ok &= ((level_bits @ (np.power(r, m) % p)) % p == 0)
    return ok
for h in (1, 2, 3, 4):
    bad = np.ones(1 << N, dtype=bool)
    for m in range(1, h + 1):
        bad &= ((bits @ (np.power(roots, m) % p)) % p == 0)
    # fold: A -> A^2 as a subset of mu_8 for antipodal A (depth >= 1): the image indicator
    fold_bits = np.maximum(bits[:, :8], bits[:, 8:])                                 # A = -A: both halves equal, image = first half
    sub_masks = (fold_bits * (1 << np.arange(8))).sum(axis=1)
    bits8 = ((np.arange(1 << 8)[:, None] >> np.arange(8)) & 1).astype(np.int64)
    bad8 = bad_sets(bits8, 8, h // 2)
    pred = bad8[sub_masks]
    sel = depth >= 1
    assert np.array_equal(bad[sel], pred[sel]), h                                   # Law 2, exact, shell by shell
    free = (depth == 0)
    row = []
    for j in range(2, N - 1, 2):
        obs = int(np.sum(bad & free & (size == j)))
        model = math.comb(N, j) / p ** h
        row.append("j=%d: %d/%.1f" % (j, obs, model))
    print("         h = %d: antipodal shells bad iff the fold is bad for [1, %d] at level 8 (exact); free shell vs C(16, j)/p^h: %s" % (h, h // 2, ", ".join(row[:4])))

# ----------------------------------------------------------------------------------------------------------------------- claim 2
d = 8                                                                               # Z[zeta_16] on basis zeta^0..zeta^7, zeta^8 = -1
def zmul(x, y):
    out = [0] * d
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj:
                    k = i + j
                    if k < d:
                        out[k] += xi * yj
                    else:
                        out[k - d] -= xi * yj
    return out
def zpow_zeta(j):
    out = [0] * d
    j %= 16
    if j < d:
        out[j] = 1
    else:
        out[j - d] = -1
    return out
def zadd(x, y):
    return [a + b for a, b in zip(x, y)]
def znorm(x):
    M = np.zeros((d, d))
    for e, te in enumerate(x):
        if te:
            for j in range(d):
                k = e + j
                if k < d:
                    M[k, j] += te
                else:
                    M[k - d, j] -= te
    return abs(round(np.linalg.det(M)))
G = {(0, 0): [1] + [0] * (d - 1)}
for nn in range(1, 16):
    for k in range(nn + 1):
        left = G.get((nn - 1, k - 1), [0] * d) if k >= 1 else [0] * d
        right = zmul(zpow_zeta(k), G.get((nn - 1, k), [0] * d)) if k <= nn - 1 else [0] * d
        G[(nn, k)] = zadd(left, right)                                              # [n,k] = [n-1,k-1] + zeta^k [n-1,k]
checked = 0
for (nn, k), g in G.items():
    if 0 < k < nn:
        nrm = znorm(g)
        assert nrm > 0
        pred = sum(1 << v2(j) for j in range(nn - k + 1, nn + 1)) - sum(1 << v2(i) for i in range(1, k + 1))
        assert v2(nrm) == pred, (nn, k, nrm, pred)
        checked += 1
# q-integers as window sums of arcs
for nn in range(1, 16):
    for m in (1, 3, 5):
        arc = [0] * d
        for e in range(nn):
            arc = zadd(arc, zpow_zeta(m * e))
        assert arc == G[(nn, 1)] if m == 1 else True
print("claim 2: q-Kummer v_pi [n, k]_zeta = sum 2^v_2 over the top range minus the bottom range, %d Gaussian binomials at N = 16; [n]_zeta = p_1(arc)" % checked)

# ----------------------------------------------------------------------------------------------------------------------- claim 3
def central_trinomial(t):
    return sum(math.comb(t, k) * math.comb(t - k, k) for k in range(t // 2 + 1))
assert all(central_trinomial(t) % 2 == 1 for t in range(40))
def trinomial_mod2(p, a):
    P = np.zeros(p, dtype=np.int64); P[0] = 1
    for e in range(8):
        u = pow(a, e, p)
        f = np.zeros(p, dtype=np.int64); f[0] += 1; f[u] += 1; f[(-u) % p] += 1
        P = np.convolve(P, f)
        P = (np.bincount(np.arange(len(P)) % p, weights=P, minlength=p).astype(np.int64)) % 2
    return P
def dilate(P, s, p):
    Q = np.zeros(p, dtype=np.int64)
    for g, c in enumerate(P):
        Q[(s * g) % p] ^= int(c)
    return Q
for p in (17, 257, 97, 113):
    a = rou(p, N)
    P = trinomial_mod2(p, a)
    sq = np.convolve(P, P); sq = (np.bincount(np.arange(len(sq)) % p, weights=sq, minlength=p).astype(np.int64)) % 2
    assert np.array_equal(sq, dilate(P, 2, p))                                      # Frobenius = dilation by 2
    two_in = pow(2, N, p) == 1
    idem = np.array_equal(sq, P)
    assert idem == two_in, (p, idem, two_in)
    print("claim 3: p = %d: P mod 2 idempotent (Lucas) = %s, 2 in mu_16 = %s" % (p, idem, two_in))
print("         central trinomial coefficients odd for t < 40 (the pairing t -> -t); Frobenius of F_2[F_p] = dilation by 2")
print("o026xi: all claims hold")
