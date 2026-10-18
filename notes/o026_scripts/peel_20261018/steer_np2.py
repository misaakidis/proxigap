"""refined steering-proof cap (parallel session's correction): B(C) = max(9, P(C)) * W_all(C), W_all = max over ALL L reflections
a -> k - a (both parities) of m(m-1), m = #orbits {a, k - a} (a != k - a) disjoint from C; P = max over the L reflections and the
antipode of free orbits. Union-bound upper estimate of E[B] from exact joint laws (DP of steer_np.joint)."""
import sys
import numpy as np
from math import comb
from steer_np import joint
def refined_bound(L, K, cap=9):
    M = L // 2; N = float(comb(L, K))
    combos = []
    for k1 in (0, 1):
        for k2 in range(L):
            combos.append(((lambda k: lambda a: (k - a) % L)(k1), (lambda k: lambda a: (k - a) % L)(k2), L // 2))
    for k2 in (0, 1):
        combos.append(((lambda a: (a + L // 2) % L), (lambda k: lambda a: (k - a) % L)(k2), L // 2))
    tails = []
    for i1, i2, mul in combos:
        Jd = joint(i1, i2, L, K, M, M) / N
        assert abs(Jd.sum() - 1) < 1e-9
        tails.append((Jd[::-1, ::-1].cumsum(0).cumsum(1)[::-1, ::-1], mul))
    joint_sum = sum(mul * T for T, mul in tails)
    # marginals: p over L reflections + antipode (from k2 = 0 rows), m over L reflections (both parities of k2)
    T00 = tails[0][0]; T10 = tails[L][0]; TA0 = tails[2 * L][0]; T01 = tails[1][0]
    margP = (L // 2) * T00[:, 0] + (L // 2) * T10[:, 0] + TA0[:, 0]
    margM = (L // 2) * T00[0, :] + (L // 2) * T01[0, :]
    EB = 0.0
    for x in range(1, max(M, cap) + 1):
        for mp in range(2, M + 1):
            u = min(1.0, margM[mp]) if x <= cap else min(1.0, joint_sum[x, mp] if x <= M else 0.0, margP[x] if x <= M else 0.0, margM[mp])
            EB += 2 * (mp - 1) * u
    return EB
if __name__ == "__main__":
    L, K = int(sys.argv[1]), int(sys.argv[2])
    EB = refined_bound(L, K)
    if L == 128:
        C1 = comb(127, 62); TW = EB * comb(128, 58) / comb(60, 2) / C1
        print(f"L = 128, refined cap: E[B] <= {EB:.1f}; twisted layer (polygon records) <= {TW:.4f} C1; plus non-polygon 0.467 -> {TW + 0.467:.3f} against the allowance 11.244 C1")
    else:
        print(f"L = {L}, K = {K}: refined E[B] <= {EB:.2f}")
