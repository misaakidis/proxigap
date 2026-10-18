"""o026tw -- (SR) measured in the conductor-32 model of level 256, and the limit of quantised silence (framework section 396).
Pair-poor slice: 13-subsets of mu_32 with at most 4 antipodal pairs (341447680 sets, sqrt 18478), the first window minor
D_s = e_s e_(s+5) - e_(s+1) e_(s+4) of the rung-three window (framework sections 392, 394, 395).

Claims.
  (1) [T] on a uniform sample of 2 000 000 configurations at a 24-bit and a 31-bit prime p = 1 mod 32, s = 0, 2, 4: every nonzero fibre,
          scaled to the slice, is below 0.1 sqrt|Z| (the scratch run srsample.py with 20 000 000 samples at 20, 24, 28, 31 bits: below 0.06);
          the zero fibre at s = 2 is above 30 sqrt|Z| and identical at both primes, so it is exact; every exact zero at s = 2 has exactly
          4 pairs and proportional (not vanishing) window rows: an exact family of density about 2^-8.8 that the second minor kills
          (section 395).  So (SR) holds off the exact zero set with room and must be read there.
  (2) [T] the additive form of quantised silence, v(D) = v(T_1(G_0)) + sum_l 2^(l+1) v(T_1(G_(l+1))) + c(sizes) over the 2-adic squarefree
          decomposition, holds on the two-singles stratum (it is the two-level law of section 391) and fails beyond: at h = 8, size 6, the
          true minor at n = 2 has residual 0 on all 344 two-singles multisets and residuals {1, 2, 4} on the four-singles stratum (scratch
          additive.py at h = 16: up to 21 residual values per stratum).
Runtime: about 20 s.
"""
import collections
import itertools
import math
import time
from math import comb

import numpy as np
from sympy import nextprime

N, h, t = 32, 16, 13
TOTAL = 341447680


def prime_near(bits, n=N):
    q = 2**bits
    while True:
        q = nextprime(q)
        if (q - 1) % n == 0:
            return q


def power_table(p, n):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // n, p)
        if pow(r, n // 2, p) != 1:
            break
    return np.array([pow(r, m, p) for m in range(n)], dtype=np.int64)


def sample(M, seed):
    rng = np.random.default_rng(seed)
    weights = np.array([comb(16, w) * comb(16 - w, t - 2 * w) * 2 ** (t - 2 * w) for w in range(5)], dtype=float)
    assert int(weights.sum()) == TOTAL
    ws = rng.choice(5, size=M, p=weights / weights.sum())
    EXP = np.zeros((M, t), dtype=np.int64)
    for w in range(5):
        idx = np.nonzero(ws == w)[0]
        u = t - 2 * w
        keys = rng.random((idx.size, h)).argsort(axis=1)[:, :w + u]
        EXP[idx] = np.concatenate([keys[:, :w], keys[:, :w] + h, keys[:, w:] + h * rng.integers(0, 2, size=(idx.size, u))], axis=1)
    return EXP


def records(EXP, p, pw, deg):
    R = np.zeros((EXP.shape[0], deg + 1), dtype=np.int64)
    R[:, 0] = 1
    X = pw[EXP]
    for k in range(EXP.shape[1]):
        for j in range(min(k + 1, deg), 0, -1):
            R[:, j] = (R[:, j] + X[:, k] * R[:, j - 1]) % p
    return R


def run():
    t0 = time.time()
    M = 2_000_000
    EXP = sample(M, 7)
    scale = TOTAL / M / math.sqrt(TOTAL)
    zero2 = []
    exact2 = np.ones(M, dtype=bool)
    rowsR = None
    for bits in (24, 31):
        p = prime_near(bits)
        R = records(EXP, p, power_table(p, N), 10)
        for s in (0, 2, 4):
            D = (R[:, s] * R[:, s + 5] - R[:, s + 1] * R[:, s + 4]) % p
            v, c = np.unique(D, return_counts=True)
            nz = c[1:] if v[0] == 0 else c
            assert nz.max() * scale < 0.1, (bits, s, nz.max() * scale)  # (1)
            if s == 2:
                zero2.append(int(c[0]) if v[0] == 0 else 0)
                exact2 &= D == 0
        if bits == 31:
            rowsR = R
    assert zero2[0] == zero2[1] and zero2[0] * scale > 30, zero2  # (1): exact, large
    kinds = collections.Counter()
    for i in np.nonzero(exact2)[0]:
        S = set(EXP[i].tolist())
        npairs = sum(1 for x in S if x < h and x + h in S)
        e2, e3, e6, e7 = (int(rowsR[i, j]) for j in (2, 3, 6, 7))
        kinds[(npairs, "vanishing" if (e3 == 0 and e7 == 0) or (e2 == 0 and e6 == 0) else "proportional")] += 1
    assert set(kinds) == {(4, "proportional")}, kinds  # (1)
    # (2) additive law at h = 8, size 6, true minor n = 2
    h8, t8, n = 8, 6, 2
    mask = (1 << h8) - 1

    def clmul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a = (a << 1) & mask
            b >>= 1
        return r

    def ypow(m):
        v = 1
        for b in range(h8.bit_length()):
            if (m >> b) & 1:
                v = clmul(v, 1 | (1 << (1 << b)))
        return v

    Y = [ypow(m) for m in range(h8)]
    val = lambda x: h8 if x == 0 else (x & -x).bit_length() - 1
    residuals = collections.defaultdict(set)
    for w in range(0, t8 // 2 + 1):
        u = t8 - 2 * w
        for D2 in itertools.combinations(range(h8), w):
            rest = [m for m in range(h8) if m not in D2]
            # level-1 singles among the doubles (pairing m ~ m + h/2), level-2 from the paired ones (m ~ m + h/4)
            U1 = [m for m in D2 if (m + h8 // 2) % h8 not in D2]
            P1 = [m for m in D2 if (m + h8 // 2) % h8 in D2 and m < h8 // 2]
            U2 = [m for m in P1 if (m + h8 // 4) % (h8 // 2) not in P1]
            T1 = 0
            for m in U1:
                T1 ^= Y[m]
            T2 = 0
            for m in U2:
                T2 ^= Y[m]
            for U0 in itertools.combinations(rest, u):
                e = [1] + [0] * t8
                for m in list(D2) + list(D2) + list(U0):
                    for j in range(t8, 0, -1):
                        e[j] ^= clmul(e[j - 1], Y[m])
                T0 = 0
                for m in U0:
                    T0 ^= Y[m]
                Dv = clmul(e[2 * n], e[2 * n - 3]) ^ clmul(e[2 * n - 4], e[2 * n + 1])
                if Dv == 0 or T0 == 0:
                    continue
                pred = val(T0) + (2 * val(T1) if T1 else 0) + (4 * val(T2) if T2 else 0)
                residuals[u].add(val(Dv) - pred)
    assert residuals[2] == {0} and residuals[4] == {1, 2, 4}, dict(residuals)  # (2)
    print(f"(1) nonzero fibres < 0.1 sqrt|Z|; zero fibre at s = 2: {zero2[0]} in the sample (= {zero2[0] * scale:.1f} sqrt|Z|) at both primes, "
          f"all with 4 pairs and proportional rows; (2) additive law residuals by number of singles: {dict(residuals)}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
