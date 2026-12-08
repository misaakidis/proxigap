"""Round note §390: fibre^2 <= energy = diagonal + sum_s (ordered s-swaps) * w_s; the prize budget sits one bit above
the square root of the diagonal (about twenty seconds).

Claims.
 (a) [P] Parseval at the fixed prime: (1/((r-1)n)) sum_{chi,psi} |[t^N] Z_beta|^2 = sum_{pi,kappa} |F|^2 = E_N(beta),
     so max |F| <= sqrt(E_N).  Splitting pairs (U, U') by their symmetric difference:
     E_N / C(n,N) - 1 = sum_s m_s(beta) w_s,  w_s = C(n-2s, N-s) / C(n,N),  m_s = ordered s-swaps through beta.
 (b) [T] The identity holds exactly at n = 16, p = 12289 (heavy and random poles, N = 6, 8).
 (c) [P] n = 256, N = 128: log2 C(256,128) = 251.68, half of it 125.84, budget log2 r - 128 = 126.86.  Hence any pole with
     W(beta) = sum_s m_s w_s <= 2^{2(126.86-125.9)} - 1 (about 3.12) has every fibre within budget; w_s ~ 2^{-2s}.
"""
import math
import numpy as np

LOG2R = math.log2(0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001)


def identity(p=12289, n=16):
    m = p - 1; g = next(g for g in range(2, p) if all(pow(g, m // q, p) != 1 for q in (2, 3)))
    lg = {pow(g, e, p): e for e in range(m)}; lab = [pow(g, i * m // n, p) for i in range(n)]; rows = []
    for beta in (12169, 1026, 6015):
        d = [lg[(beta - y) % p] for y in lab]; F = np.zeros((n + 1, n, m), np.int64); F[0, 0, 0] = 1
        for i in range(n):
            for N in range(n, 0, -1): F[N] += np.roll(F[N - 1], (i, d[i]), axis=(0, 1))
        ms = [0] * (n // 2 + 1)
        for s in range(1, n // 2 + 1):
            ms[s] = int((F[s] * (F[s] - 1)).sum()) - sum(ms[t] * math.comb(n - 2 * t, s - t) for t in range(1, s))
        for N in (6, 8):
            C = math.comb(n, N); E = int((F[N] ** 2).sum())
            rhs = sum(ms[s] * math.comb(n - 2 * s, N - s) for s in range(1, min(N, n - N) + 1))
            assert E - C == rhs; assert F[N].max() ** 2 <= E
            rows.append((beta, N, round(E / C - 1, 3), ms[2:6]))
    return rows


if __name__ == "__main__":
    for r in identity(): print("(b) beta, N, E/C-1, m_2..m_5:", r)
    half = math.log2(math.comb(256, 128)) / 2; budget = LOG2R - 128
    W = 2 ** (2 * (budget - half)) - 1
    print(f"(c) half-diagonal {half:.2f} bits, budget {budget:.2f} bits, allowed W = {W:.2f}")
    assert 125.8 < half < 126 and 3.0 < W < 3.2
    print("All asserts pass.  The prize is not proved.")
