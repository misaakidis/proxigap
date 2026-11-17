"""Order-4 MDS census on mu_N against random points (scroll note, section 22).  k = 4, 400000 sampled quadruples of 3-subsets.

Four hyperplanes, each spanned by 3 columns of the Vandermonde matrix, meet non-trivially iff the 4 x 4 matrix of their
locator coefficients is singular.  "Generic" = singular on random points over two 31-bit primes (forced by the pattern).
Claims asserted:
  [T] characteristic 0: every generic singularity occurs on mu_N; mu_16 has 1306 more (0.33%), mu_32 has 83 more (0.02%).
  [T] accidents (singular mod p, not in characteristic 0), as a ratio to the count expected at density 1/p:
      N = 16: 0.575, 0.448, 0.351, 0.188, 0.052 at p = 97, 193, 257, 1009, 4001 (random points 0.71 to 0.86);
      N = 32: 0.971, 0.937, 0.932, 0.880, 0.844 at p = 97, 193, 257, 1153, 4001 (random points 0.89 to 1.04).
Runtime: about 5 minutes.
"""
import numpy as np
def census(N, primes, n=400_000):
    rng = np.random.default_rng(1); T = np.argsort(rng.random((n, 4, N)), axis=2)[:, :, :3]
    def root(p):
        g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); return pow(g, (p - 1) // N, p)
    def sing(X, p):
        x = np.array(X, dtype=object)[T]; a, b, c = x[..., 0], x[..., 1], x[..., 2]
        Mx = np.stack([np.ones_like(a), (a + b + c) % p, (a * b + a * c + b * c) % p, (a * b * c) % p], axis=-1)
        def det3(m): return (m[:, 0, 0] * (m[:, 1, 1] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 1]) - m[:, 0, 1] * (m[:, 1, 0] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 0]) + m[:, 0, 2] * (m[:, 1, 0] * m[:, 2, 1] - m[:, 1, 1] * m[:, 2, 0])) % p
        d = 0
        for j in range(4): d = d + (-1) ** j * Mx[:, 0, j] * det3(np.delete(Mx[:, 1:, :], j, axis=2))
        return (d % p) == 0
    bigs = [p for p in range(2**31 - 1, 2**31 - 400000, -2) if p % N == 1 and all(p % q for q in range(3, 47000, 2))][:2]
    sm0 = np.ones(n, bool); rd0 = np.ones(n, bool)
    for p in bigs:
        sm0 &= sing([pow(root(p), i, p) for i in range(N)], p)
        rd0 &= sing([int(v) for v in np.random.default_rng(9).choice(np.arange(1, p), N, replace=False)], p)
    extra = int((sm0 & ~rd0).sum()); assert not (rd0 & ~sm0).any(); out = []
    for p in primes:
        s = sing([pow(root(p), i, p) for i in range(N)], p)
        r = sing([int(v) for v in np.random.default_rng(9 + p).choice(np.arange(1, p), N, replace=False)], p)
        out.append((round((s & ~sm0).sum() / ((n - sm0.sum()) / p), 3), round((r & ~rd0).sum() / ((n - rd0.sum()) / p), 3)))
    print(f"N={N}: structural beyond generic {extra}; (smooth, random) accident ratios at {primes}: {out}", flush=True)
    return extra, out
if __name__ == "__main__":
    e16, r16 = census(16, (97, 193, 257, 1009, 4001)); e32, r32 = census(32, (97, 193, 257, 1153, 4001))
    assert (e16, e32) == (1306, 83)
    assert [a for a, _ in r16] == [0.575, 0.448, 0.351, 0.188, 0.052] and all(0.7 < b < 0.87 for _, b in r16)
    assert [a for a, _ in r32] == [0.971, 0.937, 0.932, 0.880, 0.844] and all(0.88 < b < 1.05 for _, b in r32)
    print("PASS")
