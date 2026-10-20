"""o026uh — heights of the level-256 window minor at prize scale, and the near-zero core (repulsion test).

Setting: E a 126-subset of mu_256 (k antipodal pairs, u = 126 - 2k singles), records e_j(E) in Z[zeta_256] (phi = 128) with
coefficient vector the antipodal imbalance Delta_j(m) = a_j(m) - a_j(m + 128) (framework §376.4), and the window minor
D(E) = e_64 e_61 - e_60 e_65 (positions 2n, 2n - 4 with 2n = 64, STATE / framework §389).

Claims.
 [T] Heights, sampled exactly (big integers) on every stratum u = 0, 2, ..., 126 (12 sets each, seed 7):
     - u = 0 (63 pairs, the exact attack family): D = 0 identically (odd records vanish).
     - every other sampled D is nonzero with log2 coefficient norm between 19 and 80; medians rise from about 25 (u = 2)
       to about 63 (u >= 112); the bulk strata (u = 48 ... 80, sizes 2^243 ... 2^249) have medians 42-55.
     - records of a uniformly random 126-set have coefficient norm 2^19 ... 2^28, against the central-limit estimate
       sqrt(C(126, 64)/256) = 2^57.1 of framework §376.4. Cross-check: the coefficient norm equals
       sqrt(sum_sigma |sigma(D)|^2 / phi) computed independently from the 128 complex embeddings.
 [X] framework §376.4's "2^57 for one record, about 2^117 for the minor" and §367's "height-2^122 coefficient vector":
     the subset sums of a large subset of a 2-power polygon equidistribute far better than independent sums; at an
     embedding, |L_E(y)| is a product of chord lengths whose logarithm has mean 0 (Jensen) and fluctuations O(sqrt(t)),
     so records are of size 2^{O(sqrt t)}, not sqrt(C(t, j)/N).  [D] for the mechanism.
 [P]+[T] Repulsion is void at prize scale. Two accidents at one prime ideal P differ by a nonzero element of P, so their
     coefficient distance is at least p^{1/phi} (about 4 at 255 bits; about 11 for a Gaussian-heuristic lambda_1).
     The expected number of family points within distance d = 11 of a value of stratum u is at most about
     |stratum| * (d / 2^{h_u})^{128} with h_u the smallest sampled log2 height of the stratum, which is below 2^{-1000} for
     every u >= 2; only the exact-zero stratum u = 0 is crowded, and the exact half covers it. So separation in the
     ideal lattice bounds the accidents by the family size and gives no saving.
The prize is not proved.

Runtime: about 1 minute (stdlib + numpy object arrays).
"""
import cmath
import math
import random

import numpy as np

N, PHI, T = 256, 128, 126
J = (60, 61, 64, 65)
JMAX = 65


def records(E):
    dp = [np.zeros(N, dtype=object) for _ in range(JMAX + 1)]
    dp[0][0] = 1
    for x in E:
        for j in range(JMAX, 0, -1):
            dp[j] = dp[j] + np.roll(dp[j - 1], x)
    return {j: dp[j][:PHI] - dp[j][PHI:] for j in J}


def negmul(a, b):
    out = np.zeros(PHI, dtype=object)
    for i in range(PHI):
        if a[i]:
            sh = np.roll(b, i)
            sh[:i] = -sh[:i]
            out = out + a[i] * sh
    return out


def minor(E):
    r = records(E)
    return r, negmul(r[64], r[61]) - negmul(r[60], r[65])


def log2norm(v):
    s = sum(int(x) * int(x) for x in v)
    return 0.5 * math.log2(s) if s else float("-inf")


def config(u, rng):
    k = (T - u) // 2
    classes = rng.sample(range(128), k + u)
    E = []
    for c in classes[:k]:
        E += [c, c + 128]
    for c in classes[k:]:
        E.append(c + 128 * rng.randrange(2))
    return E


def embedding_norm(E):
    tot = 0.0
    for k in range(1, N, 2):
        c = np.zeros(JMAX + 1, complex)
        c[0] = 1
        for x in E:
            w = cmath.exp(2j * math.pi * k * x / N)
            c[1:] = c[1:] + w * c[:-1]
        tot += abs(c[64] * c[61] - c[60] * c[65]) ** 2
    return 0.5 * math.log2(tot / PHI)


if __name__ == "__main__":
    rng = random.Random(7)
    strata = [0, 2, 4, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96, 112, 126]
    d = 11.0
    for u in strata:
        k = (T - u) // 2
        logsize = math.log2(math.comb(128, k)) + math.log2(math.comb(128 - k, u)) + u
        hs = sorted(log2norm(minor(config(u, rng))[1]) for _ in range(12))
        if u == 0:
            assert all(h == float("-inf") for h in hs)
            print(f"u=  0: D = 0 on all samples (exact family, 2^{logsize:.1f} sets)")
            continue
        assert 19 <= hs[0] and hs[-1] <= 80, (u, hs)
        occ = logsize + PHI * (math.log2(d) - hs[0])
        assert occ < -1000, (u, occ)
        print(f"u={u:3d}: 2^{logsize:5.1f} sets, log2 height min {hs[0]:5.1f} median {hs[6]:5.1f} max {hs[-1]:5.1f};"
              f" log2 expected neighbours within {d:.0f} <= {occ:.0f}")
    rng = random.Random(3)
    clt = 0.5 * math.log2(math.comb(126, 64) / 256)
    for _ in range(3):
        E = rng.sample(range(N), T)
        r, D = minor(E)
        h64 = log2norm(r[64])
        assert h64 < 30 < clt
        hD, hE = log2norm(D), embedding_norm(E)
        assert abs(hD - hE) < 1e-6
        print(f"random 126-set: record 2^{h64:.1f} (CLT estimate 2^{clt:.1f}), minor 2^{hD:.2f} = embeddings 2^{hE:.2f}")
    print("all claims hold; the prize is not proved")
