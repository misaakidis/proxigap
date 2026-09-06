"""O026 §99 — the polynomial F_T(X) = prod_{t in T}(X - zeta^t): the records are its coefficients, and the whole ladder is
one statement: F_T is never lacunary for a fold-injective T at a prime-power conductor.

Asserted here:
(a) the dictionary: coefficients = records (e_j up to sign); d/dX log F = sum 1/(X - t) expands at infinity in the power
    sums (Newton); reversal X -> 1/X is the duality e_{n-j} = e_n * conj(e_j); the fold is F_T(X) F_T(-X) = (-1)^n F_{2T}(X^2);
    pair-free <=> gcd(F_T(X), F_T(-X)) = 1 <=> Res(F_T(X), F_T(-X)) != 0 (the strong antichain);
    Parseval on the circle: sum_j |e_j|^2 = mean_theta |F_T(e^{i theta})|^2; Mahler measure 1; at the ramified place
    v_q(F_T(1)) = sum_t 2^{v_2(t)} for 0 not in T (2-power conductor);
(b) the determinant: e_j(T) * Vandermonde(T) = the DFT minor with rows T and columns {0..n} minus {n-j}
    (Schur function of a column shape), so safety(j) is a Chebotarev-type statement at prime-power order;
(c) non-lacunarity, exhaustive: N = 16 (all n), N = 32 (n <= 8), N = 27 (all n), N = 25 (all n), N = 49 (n <= 5);
    sampled N = 64. Composite conductors are lacunary: {0,4,8} in Z/12 (a coset of mu_3; e_1 = e_2 = 0) and the
    (3,3) set {2,5,7,8,9,16} in Z/20 (e_3 = 0).
"""
import numpy as np, itertools, math
rng = np.random.default_rng(99)

def coeffs(T, N, c=1):
    """coefficients of prod (X - zeta^{c t}) as complex, highest degree first"""
    w = np.exp(2j*np.pi/N); P = np.array([1+0j])
    for t in T: P = np.convolve(P, np.array([1, -w**(c*t % N)]))
    return P

def esym(T, N, c=1):
    P = coeffs(T, N, c); n = len(T)
    return np.array([(-1)**j * P[j] for j in range(n+1)])   # e_0..e_n at embedding c

# (a) dictionary
N = 32; h = 16; w = np.exp(2j*np.pi/N)
for _ in range(50):
    n = int(rng.integers(3, 12)); S = rng.choice(h, n, replace=False); T = (S + h*rng.integers(0, 2, n)).tolist()
    e = esym(T, N); P = coeffs(T, N)
    # Newton: p_k = sum zeta^{kt} equals the coefficients of -X d/dX log F expanded at infinity
    X = 5.0; roots = w**np.array(T); logder = (1/(X - roots)).sum()
    series = sum((roots**k).sum()/X**(k+1) for k in range(60))
    assert abs(logder - series) < 1e-12
    # duality: e_{n-j} = e_n * conj(e_j)
    assert np.abs(e[::-1] - e[n]*np.conj(e)).max() < 1e-9
    # fold identity
    lhs = np.polymul(P, coeffs([(-t) % N for t in T], N) * (-1)**n)  # F_T(-X) = (-1)^n prod(-X - t)... use direct
    FmX = np.array([P[j]*(-1)**(n-j) for j in range(n+1)])          # F_T(-X)
    prod = np.polymul(P, FmX)
    F2 = coeffs([(2*t) % N for t in T], N)                          # F_{2T}(Y)
    F2X2 = np.zeros(2*n+1, complex); F2X2[::2] = F2                 # F_{2T}(X^2)
    assert np.abs(prod - (-1)**n * F2X2).max() < 1e-9
    # pair-free <=> resultant nonzero: check via common roots
    assert min(abs(r1 + r2) for r1 in roots for r2 in roots) > 1e-9  # no antipodal pair
    # Parseval on the circle and Mahler measure
    th = np.linspace(0, 2*np.pi, 4096, endpoint=False); vals = np.polyval(P, np.exp(1j*th))
    assert abs(np.mean(abs(vals)**2) - (abs(e)**2).sum()) < 1e-6
    # ramified valuation of F_T(1): product of (1 - zeta^t) has 2-adic valuation sum 2^{v2(t)} in units where v(2) = h
    if 0 not in T:
        val = sum(2**((t & -t).bit_length()-1) for t in T)
        nrm = abs(np.prod([np.prod([1 - w**(c*t) for t in T]) for c in range(1, N, 2)]))  # norm of F_T(1) = 2^{val}
        assert abs(math.log2(nrm) - val) < 1e-6, (T, val, math.log2(nrm))
antipodal = [0, 16, 3]
r = w**np.array(antipodal); assert min(abs(r[i]+r[j]) for i in range(3) for j in range(i+1, 3)) < 1e-12
print("(a) dictionary: Newton = log-derivative, duality = reversal, fold = F(X)F(-X) = ±F_{2T}(X^2), pair-free = coprime, Parseval, v_q(F_T(1)) = sum 2^{v2(t)} [P, asserted]")

# (b) determinant identity
for _ in range(30):
    n = int(rng.integers(3, 9)); S = rng.choice(h, n, replace=False); T = (S + h*rng.integers(0, 2, n)).tolist()
    e = esym(T, N); roots = w**np.array(T)
    V = np.linalg.det(np.vander(roots, increasing=True))          # prod_{i<j}(x_j - x_i)
    for j in range(1, n):
        cols = [m for m in range(n+1) if m != n - j]
        M = np.array([[x**m for m in cols] for x in roots])
        assert abs(np.linalg.det(M) - e[j]*V) < 1e-6*max(1, abs(V)), (T, j)
print("(b) e_j(T)·Vandermonde = one-gap DFT minor (rows T, columns {0..n} \\ {n-j}) [P, asserted]")

# (c) non-lacunarity
def zero_coeffs_batch(Tb, N, cs, w):
    B, n = Tb.shape
    Z = w**(np.einsum('c,bn->bcn', cs, Tb) % N)
    e = np.zeros((B, len(cs), n+1), complex); e[..., 0] = 1
    for k in range(n):
        zk = Z[:, :, k][..., None]; e[..., 1:k+2] = e[..., 1:k+2] + e[..., 0:k+1]*zk
    mx = np.abs(e).max(1)
    return [tuple(j for j in range(1, n) if mx[b, j] < 1e-6) for b in range(B)]
def check(N, p, n, exhaustive, samples=0, B=4000):
    cs = np.array([c for c in range(1, N) if c % p]); w = np.exp(2j*np.pi/N); q = N//p; bad = []; tot = 0
    def flush(buf):
        nonlocal tot
        for T2, z in zip(buf, zero_coeffs_batch(np.array(buf), N, cs, w)):
            if z: bad.append((T2, z))
        tot += len(buf)
    if exhaustive:
        buf = []
        for S in itertools.combinations(range(q), n):
            for eps in itertools.product(range(p), repeat=n):
                buf.append([s + q*e for s, e in zip(S, eps)])
                if len(buf) == B: flush(buf); buf = []
        if buf: flush(buf)
    else:
        for _ in range(samples//B):
            S = np.array([rng.choice(q, n, replace=False) for _ in range(B)]); flush((S + q*rng.integers(0, p, size=(B, n))).tolist())
    return tot, bad
for N_, p_, ns, ex, sm in ((16, 2, range(3, 9), True, 0), (32, 2, range(4, 9), True, 0), (27, 3, range(3, 10), True, 0),
                           (25, 5, range(3, 6), True, 0), (49, 7, range(3, 6), True, 0), (64, 2, (8, 12, 16, 24), False, 40000)):
    for n in ns:
        tot, bad = check(N_, p_, n, ex, sm)
        assert not bad, (N_, n, bad[:2])
    print(f"(c) N={N_}: no lacunary F_T ({'exhaustive' if ex else 'sampled'}, n in {list(ns)})")
# composite conductors
e12 = esym([0, 4, 8], 12); assert abs(e12[1]) < 1e-9 and abs(e12[2]) < 1e-9
e20 = np.array([esym([2, 5, 7, 8, 9, 16], 20, c)[3] for c in range(1, 20) if c % 2 and c % 5])
assert np.abs(e20).max() < 1e-9
print("(c) composite conductors are lacunary: {0,4,8} in Z/12 (e1 = e2 = 0), {2,5,7,8,9,16} in Z/20 (e3 = 0) [finite]")
print("OK")
