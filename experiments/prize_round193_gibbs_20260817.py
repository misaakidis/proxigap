"""ROUND 193 -- the information-theoretic chain for FINAL-U: the GIBBS COMPARISON.

Gibbs variational principle (elementary information theory):
    log F(c) = H(mu_c) - pi t E_{mu_c}[Q_c]      (equality at its own Gibbs measure)
    log F(1) >= H(mu_c) - pi t E_{mu_c}[Q_1]     (the same measure, tested on the cube)
Subtract:  log F(c) - log F(1) <= pi t ( E_{mu_c}[Q_1] - E_{mu_c}[Q_c] ).  Hence

    SUFFICIENT for 189-B at (c, t):   S1(c,t) := E_{mu_c}[ Q_c - Q_1 ]
                                              =  sum_k (c_k - 1) E_{mu_c}[q_k]  >=  0.

Structure: S1 = Ebar * m * (AM(c) - 1)  +  sum_k (c_k - 1)(E[q_k] - Ebar)
             =  [stability's positive term]  +  [Gibbs anti-correlation, negative].
Local law (Lemma 193-A, linear response + R190's Cov):  S1 = mu2 (1 - 2 psi(t)) |delta|^2 + O(d^3),
so the sufficient condition holds locally IFF t >= 1 -- dovetailing exactly with the cold-side
WLOG (191-A).  This script tests it globally on deep stable dispersions.
"""
import math
import numpy as np
from itertools import product

rng = np.random.default_rng(3)


def qtensor(h, box):
    M = np.array(list(product(range(-box, box + 1), repeat=h)), dtype=np.float64)
    nz = ~np.all(M == 0, axis=1)
    Mnz = M[nz]
    Qk = []
    for k in range(h // 2):
        v = np.exp(1j * math.pi * (2 * k + 1) * np.arange(h) / h)
        Qk.append((2.0 / h) * np.abs(Mnz @ v) ** 2)
    return np.stack(Qk)


def run(h, box, nsamp, spread, t):
    half = h // 2
    Qk = qtensor(h, box)
    w2 = Qk.sum(0)
    thI = 1.0 + np.exp(-math.pi * t * w2).sum()
    tested = s1_fail = theta_fail = 0
    worstS1 = 1e9
    for _ in range(nsamp):
        lc = rng.normal(0, spread, half)
        lc -= lc.mean()
        c = np.exp(lc)
        cost = np.tensordot(c, Qk, 1)
        if cost.min() < 1 - 1e-9:
            continue
        tested += 1
        w = np.exp(-math.pi * t * cost)
        Z = 1.0 + w.sum()
        Eq = (Qk * w).sum(1) / Z
        S1 = float(((c - 1) * Eq).sum())
        worstS1 = min(worstS1, S1)
        if S1 < -1e-12:
            s1_fail += 1
        if 1.0 + w.sum() > thI + 1e-9:
            theta_fail += 1
    print(f"h={h} t={t:>4} spread={spread}: {tested:>5} stable;  "
          f"S1<0: {s1_fail:>4};  worst S1 = {worstS1:+.2e};  189-B violations: {theta_fail}")
    return s1_fail


if __name__ == "__main__":
    print("GIBBS COMPARISON  S1 = sum (c_k - 1) E_c[q_k] >= 0  (sufficient for 189-B at (c,t))")
    print("local law: sign(1 - 2 psi(t)) -- holds iff t >= 1\n")
    for t in (0.6, 1.0, 1.5, 3.0, 4.6):
        for spread in (0.4, 0.9, 1.4):
            run(4, 4, 3000, spread, t)
        run(8, 2, 400, 0.6, t)
        print()
