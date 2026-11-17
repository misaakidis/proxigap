"""Group-ring lift of the higher-order MDS determinant (scroll note, section 45).  Exact integer arithmetic.

k = 4, four pairwise disjoint 3-subsets of Z/N, 400000 samples; rows (1, e1, e2, e3) with e_j the elementary symmetric
polynomials of X^a; Dt = det in Z[X]/(X^N - 1).  For N a power of 2, D(zeta) = 0 iff d_a = d_{a + N/2} for all a.
nu = (X - 1)-adic valuation of Dt mod 2 in F_2[X]/(X^N - 1) = F_2[Y]/Y^N.
Claims asserted:
  [P]/[T] the balance criterion finds 217 singular configurations at N = 16 and 16 at N = 32 (the rates of section 44);
  [P]/[T] every singular configuration has nu >= N/2 (least values 15 and 24); every configuration has nu >= 6.
Runtime: about a minute.
"""
import numpy as np
from collections import Counter
out = {}
def main(N):
    n = 400_000; rng = np.random.default_rng(1)
    T = np.argsort(rng.random((n, N)), axis=1)[:, :12].reshape(n, 4, 3)
    fr = np.arange(N); om = np.exp(-2j * np.pi * fr / N)                                # FFT of X^a at frequency f is om[f]^a
    x = om[None, None, None, :] ** T[..., None]                                          # n x 4 x 3 x N
    a, b, c = x[:, :, 0], x[:, :, 1], x[:, :, 2]
    R = np.stack([np.ones_like(a), a + b + c, a * b + a * c + b * c, a * b * c], axis=-1)   # n x 4(rows) x N x 4(cols)
    Dhat = np.linalg.det(np.transpose(R, (0, 2, 1, 3)))                                   # n x N
    d = np.rint(np.fft.ifft(Dhat, axis=1).real).astype(np.int64)                          # coefficients of Dt
    assert np.abs(np.fft.ifft(Dhat, axis=1).real - d).max() < 1e-6
    bal = (d[:, :N // 2] == d[:, N // 2:]).all(axis=1)
    L = np.array([[1 if (aa & j) == j else 0 for j in range(N)] for aa in range(N)], dtype=np.int64)
    cY = (d % 2) @ L % 2; nu = np.where(cY.any(axis=1), cY.argmax(axis=1), N)
    out[N] = (int(bal.sum()), int((bal & ~hi).sum()) if False else None, int(nu[~bal].min()), int(nu[bal].min()))
    print(f"N={N}: {n} configurations; characteristic-0 singular (balanced): {bal.sum()}")
    print(f"  nu histogram, singular:     {dict(sorted(Counter(nu[bal].tolist()).items()))}")
    print(f"  nu histogram, non-singular: {dict(sorted(Counter(nu[~bal].tolist()).items()))}")
    hi = nu >= N // 2
    print(f"  nu >= N/2: {hi.sum()} configurations, of which singular {int((hi & bal).sum())};  singular with nu < N/2: {int((bal & ~hi).sum())}")
    print(f"  number of non-zero coefficients of Dt: singular mean {np.count_nonzero(d[bal], axis=1).mean() if bal.any() else 0:.1f}, non-singular mean {np.count_nonzero(d[~bal], axis=1).mean():.1f}")
main(16); main(32)
assert (out[16][0], out[32][0]) == (217, 16) and out[16][3] == 15 and out[32][3] == 24 and out[16][2] == 6 and out[32][2] == 6, out
print("PASS")
