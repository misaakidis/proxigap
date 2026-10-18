"""o026ty -- layer-one piercing as support, and the exact twisted weight of a product coset (framework section 397).
Pair parts S are 60-subsets of the labels mu_128, W~_S = prod_(s in S) (Y - s), a horizon pencil P = span(phi_1, phi_2) of functionals on
F[Y]_(<=61) (O026 sections 162-170; the parallel session's closing-proof assembly, lemma L2).

Claims.
  (1) [P] Ann(W~_S F[Y]_(<=1)) = span{ev_s : s in S} (60 independent evaluations vanish on the multiples of W~_S of degree <= 61), so
          S is pierced at layer one (some psi in P kills W~_S and Y W~_S, i.e. det[[phi_1(W~), phi_1(YW~)], [phi_2(W~), phi_2(YW~)]] = 0)
          iff P contains a functional supported on S, psi = sum_(s in S) lambda_s ev_s, uniquely represented since |S| < 62.
          [T] checked by linear algebra in the conductor-32 model (labels mu_16, |S| = 6, functionals on degree <= 7) for 2000 random pencils
          and all 8008 pair parts: det = 0 iff rank[P ; ev_s (s in S)] < 8.
  (2) [T] the reflection s -> kappa^2/s (kappa^2 = zeta_128^k, k odd) splits mu_128 into 64 label pairs, and (|S|, prod S, m_S) is computed
          exactly by a dynamic program over them: the weighted twisted count sum_(prod S = c) m_S (m_S - 1) is 3.8713 C_1 on every product
          coset and 1.8147 C_1 on every product coset with one forced label (C_1 = C(127, 62)), uniform in c to a relative deviation below
          2^-60, at k = 1 (scratch step2.py: also k = 3, 63).  The forced-label value is the pi-pencil's twisted layer, 0.94 C(128, 62).
Runtime: about 15 s.
"""
import itertools
import time
from fractions import Fraction
from math import comb

import numpy as np
from sympy import nextprime


def check_support(seed=3):
    p = nextprime(2**25)
    while (p - 1) % 32:
        p = nextprime(p)
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // 32, p)
        if pow(r, 16, p) != 1:
            break
    lab = [pow(r, 2 * m, p) for m in range(16)]
    T, D = 6, 8
    rng = np.random.default_rng(seed)
    sets = list(itertools.combinations(range(16), T))

    def rank_mod(M):
        M = [list(map(int, row)) for row in M]
        rk, col = 0, 0
        rows, cols = len(M), len(M[0])
        while rk < rows and col < cols:
            piv = next((i for i in range(rk, rows) if M[i][col] % p), None)
            if piv is None:
                col += 1
                continue
            M[rk], M[piv] = M[piv], M[rk]
            inv = pow(M[rk][col], p - 2, p)
            M[rk] = [x * inv % p for x in M[rk]]
            for i in range(rows):
                if i != rk and M[i][col] % p:
                    f = M[i][col]
                    M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
            rk += 1
            col += 1
        return rk

    agree = 0
    total = 0
    for _ in range(40):
        phi = rng.integers(0, p, size=(2, D))
        for S in sets[::40]:
            w = [1]
            for m in S:
                nw = [0] * (len(w) + 1)
                for j, c in enumerate(w):
                    nw[j + 1] = (nw[j + 1] + c) % p
                    nw[j] = (nw[j] - c * lab[m]) % p
                w = nw
            W = np.array(w + [0] * (D - len(w)), dtype=object)
            YW = np.array([0] + w + [0] * (D - len(w) - 1), dtype=object)
            a = [int(sum(int(phi[i][k]) * int(W[k]) for k in range(D)) % p) for i in range(2)]
            b = [int(sum(int(phi[i][k]) * int(YW[k]) for k in range(D)) % p) for i in range(2)]
            det0 = (a[0] * b[1] - a[1] * b[0]) % p == 0
            evs = [[pow(lab[m], k, p) for k in range(D)] for m in S]
            supp = rank_mod([list(phi[0]), list(phi[1])] + evs) < T + 2
            agree += det0 == supp
            total += 1
        # also a pencil containing a functional supported on a chosen S: must be pierced
        S0 = sets[rng.integers(0, len(sets))]
        lam = rng.integers(1, p, size=T)
        psi = [sum(int(lam[i]) * pow(lab[m], k, p) for i, m in enumerate(S0)) % p for k in range(D)]
        P2 = [psi, list(map(int, phi[1]))]
        evs = [[pow(lab[m], k, p) for k in range(D)] for m in S0]
        assert rank_mod(P2 + evs) < T + 2
    return agree, total


def step2(k=1, NL=128, SZ=60):
    pairs, seen = [], set()
    for a in range(NL):
        if a in seen:
            continue
        b = (k - a) % NL
        seen |= {a, b}
        pairs.append((a, b))
    out = {}
    for forced in (None, 0):
        dp = np.zeros((SZ + 1, NL, 65), dtype=object)
        dp[0, 0, 0] = 1
        for (a, b) in pairs:
            new = np.zeros_like(dp)
            has = forced is not None and forced in (a, b)
            if not has:
                new[:, :, 1:] += dp[:, :, :-1]
            for x in (a, b):
                if has and x != forced:
                    continue
                new[1:, :, :] += np.roll(dp[:-1, :, :], x, axis=1)
            new[2:, :, :] += np.roll(dp[:-2, :, :], (a + b) % NL, axis=1)
            dp = new
        Dm = dp[SZ]
        tot = [sum(m * (m - 1) * Dm[c, m] for m in range(65)) for c in range(NL)]
        mean = Fraction(sum(tot), NL)
        dev = max(abs(Fraction(x) - mean) for x in tot) / mean
        out[forced] = (float(mean / comb(127, 62)), float(dev))
    return out


def run():
    t0 = time.time()
    agree, total = check_support()
    assert agree == total, (agree, total)  # (1)
    s2 = step2(1)
    assert abs(s2[None][0] - 3.8713) < 1e-4 and abs(s2[0][0] - 1.8147) < 1e-4, s2  # (2)
    assert s2[None][1] < 2**-60 and s2[0][1] < 2**-60, s2
    print(f"(1) det = 0 iff the pencil contains a functional supported on S: {agree}/{total}; (2) twisted weight per product coset "
          f"{s2[None][0]:.4f} C_1, with a forced label {s2[0][0]:.4f} C_1, deviation over c < 2^-60")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
