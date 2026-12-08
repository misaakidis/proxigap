"""Round note §391: 1 + W(beta) = E_{chi,psi,theta} prod_y (1 + cos phi_y) exactly; the fold bound discards the wing
difference and loses everything; a multi-scale rank lemma for bad poles (about ten seconds).

Claims.
 (a) [P] With phi_y = arg chi(beta-y) psi(y) and a balance character theta in Z/(2n+1),
     sum over balanced, charge-0 relations v in {-1,0,1}^n of 2^{-|v|_1} = E prod_y (1 + cos(phi_y + theta)).
     W measures the dependence of the phases: independent uniform phases give W = 0.
 (b) [T] Exact at n = 16, p = 12289: heavy pole 1.5251 = 1.5251, random pole 1.0195 = 1.0195.
 (c) [T]+[X] The fold inequality (1+cos a)(1+cos b) <= (1+|cos((a+b)/2)|)^2 gives 3498.6 at every pole (heavy or
     random): discarding the wing difference a-b loses all information.  The fold-recursion route is retracted.
 (d) [P] Multi-scale rank lemma.  With k_s the rank of the relations of length <= s at beta, the weighted Odlyzko
     bound gives W <= sum_s 3^{k_s} 4^{-s}; so W > 3.12 forces k_s >= 1.26 s - O(log L) for some s <= L
     (a bad pole needs linearly many independent relations at one scale), and k_L <= 2 gives W <= 3.
"""
import math
import numpy as np


def check(beta, p=12289, n=16):
    m = p - 1; T = 2 * n + 1
    g = next(g for g in range(2, p) if all(pow(g, m // q, p) != 1 for q in (2, 3)))
    lg = {pow(g, e, p): e for e in range(m)}; lab = [pow(g, i * m // n, p) for i in range(n)]
    d = np.array([lg[(beta - y) % p] for y in lab])
    F = np.zeros((n + 1, n, m), np.int64); F[0, 0, 0] = 1
    for i in range(n):
        for N in range(n, 0, -1): F[N] += np.roll(F[N - 1], (i, d[i]), axis=(0, 1))
    ms = [0] * (n // 2 + 1)
    for s in range(1, n // 2 + 1):
        ms[s] = int((F[s] * (F[s] - 1)).sum()) - sum(ms[t] * math.comb(n - 2 * t, s - t) for t in range(1, s))
    W = sum(ms[s] * 4.0 ** -s for s in range(1, n // 2 + 1))
    acc = accf = 0.0
    for th in range(T):
        ph = (2 * np.pi * (np.outer(np.arange(m), d) / m)[:, None, :]
              + 2 * np.pi * (np.outer(np.arange(n), np.arange(n)) / n)[None, :, :] + 2 * np.pi * th / T)
        acc += np.prod(1 + np.cos(ph), axis=2).sum()
        accf += np.prod((1 + np.abs(np.cos((ph[:, :, :n // 2] + ph[:, :, n // 2:]) / 2))) ** 2, axis=2).sum()
    return 1 + W, acc / (m * n * T), accf / (m * n * T)


if __name__ == "__main__":
    for beta in (12169, 1026):
        ex, ch, fo = check(beta); print(f"beta={beta}: exact {ex:.4f}, character average {ch:.4f}, fold bound {fo:.1f}")
        assert abs(ex - ch) < 1e-6 and fo > 3000
    assert 2 ** 2 - 1 <= 3.12 < 2 ** 3 - 1
    print("All asserts pass.  The prize is not proved.")
