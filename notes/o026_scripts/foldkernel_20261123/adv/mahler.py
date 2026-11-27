"""Mahler measure of the five-chord transversal determinant and the Galois-averaging bound (working note section 96(xx)).

Delta(x_1, .., x_10) = Klein(m, m), m = signed 5x5 minors of the dual Pluecker rows of the chords (x_{2i-1}, x_{2i}) of the twisted
cubic (D = 4, a = 2; same normalisation as transversal.py: p_ij = (xy)^i h_{j-i-1}(x, y)).  Integer polynomial in 10 variables.
(1) m(Delta) by Monte Carlo on the torus (generic angles).
(2) Torsion average: for random 5-sets of disjoint chords of mu_N, the per-conjugate height h(c) = (1/phi) log|N Delta(c)| over the
    phi = N/2 embeddings zeta -> zeta^t (t odd); char-0 zeros (|Delta| ~ 0 in every embedding) counted separately.
(3) Galois averaging at small split primes p = 1 (mod N): exact accident rate per configuration per prime ideal
    (1/phi) #{t : Delta(c)(omega^t) = 0 mod p, Delta(c) != 0}, against the bound h(c)/log p and the glass value 1/p.
usage: python3 mahler.py N samples torus_samples primes seed
"""
import sys, math, itertools, random
import numpy as np
N, S, TS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
PR = [int(t) for t in sys.argv[4].split(',')]; rng = np.random.default_rng(int(sys.argv[5]))
IDX = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def rows_of(x, y, mod=None):
    """dual Pluecker rows for chords with endpoint arrays x, y (complex or int mod p); shape (..., 6)"""
    def mul(a, b): return a * b % mod if mod else a * b
    def add(a, b): return (a + b) % mod if mod else a + b
    xy = mul(x, y)
    h = {0: np.ones_like(x), 1: add(x, y), 2: add(add(mul(x, x), xy), mul(y, y))}
    def P(u, v):
        t = h[v - u - 1]
        for _ in range(u): t = mul(t, xy)
        return t
    neg = (lambda a: (-a) % mod) if mod else (lambda a: -a)
    return np.stack([P(2, 3), neg(P(1, 3)), P(1, 2), P(0, 3), neg(P(0, 2)), P(0, 1)], axis=-1)


def delta_c(R):
    """R: (B, 5, 6) complex -> Delta (B,)"""
    m = [np.linalg.det(np.delete(R, k, axis=2)) * (1 if k % 2 == 0 else -1) for k in range(6)]
    return m[0] * m[5] - m[1] * m[4] + m[2] * m[3]


def det_mod(A, p):
    A = A.copy() % p; B, n, _ = A.shape; d = np.ones(B, dtype=np.int64); ar = np.arange(B)
    for c in range(n):
        nz = A[:, c:, c] != 0; has = nz.any(1); piv = c + np.argmax(nz, 1); d[~has] = 0
        sw = has & (piv != c)
        if sw.any():
            t = A[ar[sw], c].copy(); A[ar[sw], c] = A[ar[sw], piv[sw]]; A[ar[sw], piv[sw]] = t; d[sw] = (-d[sw]) % p
        pv = A[:, c, c].copy(); pv[~has] = 1; d = d * pv % p
        inv = np.array([pow(int(v), p - 2, p) for v in pv], dtype=np.int64)
        for r in range(c + 1, n):
            f = A[:, r, c] * inv % p; A[:, r, c:] = (A[:, r, c:] - f[:, None] * A[:, c, c:] % p) % p
    return d


def delta_mod(R, p):
    m = [det_mod(np.delete(R, k, axis=2), p) * (1 if k % 2 == 0 else p - 1) % p for k in range(6)]
    return (m[0] * m[5] % p - m[1] * m[4] % p + m[2] * m[3] % p) % p


# (1) Mahler measure on the torus
th = rng.uniform(0, 2 * np.pi, size=(TS, 5, 2)); z = np.exp(1j * th)
L = np.log(np.abs(delta_c(rows_of(z[..., 0], z[..., 1]))))
mM, sM = L.mean(), L.std() / math.sqrt(TS)
print(f"m(Delta) on the torus (Monte Carlo, {TS} points): {mM:.4f} +- {sM:.4f}  (M = {math.exp(mM):.3f}); "
      f"max log|Delta| seen {L.max():.2f}", flush=True)

# (2) torsion configurations
conf = []
while len(conf) < S:
    pts = rng.choice(N, 10, replace=False); conf.append(pts.reshape(5, 2))
conf = np.array(conf)                                          # (S, 5, 2) exponents
ts = [t for t in range(1, N, 2)]; phi = len(ts)
H = np.zeros(S); zero0 = np.ones(S, dtype=bool)
logs = np.zeros((S, phi))
for k, t in enumerate(ts):
    zz = np.exp(2j * np.pi * (conf * t % N) / N)
    v = np.abs(delta_c(rows_of(zz[..., 0], zz[..., 1])))
    zero0 &= v < 1e-8
    logs[:, k] = np.log(np.maximum(v, 1e-300))
nz = ~zero0
H[nz] = logs[nz].mean(axis=1)
print(f"N={N}: {S} random 5-sets of disjoint chords; characteristic-0 zeros {int(zero0.sum())}; per-conjugate height "
      f"h(c) = (1/phi) log|N Delta|: mean {H[nz].mean():.4f}, median {np.median(H[nz]):.4f}, min {H[nz].min():.3f}, "
      f"max {H[nz].max():.3f}; log2|N Delta| mean {H[nz].mean() * phi / math.log(2):.1f} bits", flush=True)
print(f"  Mahler comparison: torsion average {H[nz].mean():.4f} vs m(Delta) {mM:.4f}", flush=True)

# (3) Galois averaging at small primes
cn = conf[nz]
for p in PR:
    assert (p - 1) % N == 0
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
    w = pow(g, (p - 1) // N, p); pw = np.array([pow(w, i, p) for i in range(N)], dtype=np.int64)
    hits = 0; hits_any = 0
    perc = np.zeros(len(cn))
    for t in ts:
        e = cn * t % N; R = rows_of(pw[e[..., 0]], pw[e[..., 1]], p)
        zz = delta_mod(R, p) == 0
        perc += zz
    rate = perc.sum() / (phi * len(cn))
    bound = H[nz].mean() / math.log(p)
    print(f"  p = {p}: accident rate per configuration per prime ideal {rate:.5f} (= {perc.sum():.0f}/{phi * len(cn)}); "
          f"Galois-averaging bound h/log p = {bound:.4f}; glass 1/p = {1 / p:.5f}; configurations with an accident at some "
          f"prime above p: {(perc > 0).mean():.4f}", flush=True)
