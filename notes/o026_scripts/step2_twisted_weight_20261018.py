"""Exact Step 2: labels Z/128 (mu_128 exponents), reflection s -> k - s (kappa^2 = zeta_128^k, k odd: 64 label pairs {a, k - a}).
Over 60-subsets S: DP over the 64 pairs with state (|S|, sum of exponents mod 128, m_S = #pairs disjoint from S).
Weighted counts W(c) = sum_{|S|=60, sum S = c} m_S (m_S - 1); also with a forced label y3 in S (the pi-pencil's family).
Units: C_1 = C(127, 62)."""
import sys
from math import comb, log2
K = int(sys.argv[1]) if len(sys.argv) > 1 else 1
NL, SZ = 128, 60
pairs = []
seen = set()
for a in range(NL):
    if a in seen: continue
    b = (K - a) % NL
    seen |= {a, b}; pairs.append((a, b))
assert len(pairs) == 64
def run(forced=None):
    # dp[size][sum] = polynomial in m as dict m -> count  (use arrays: dp[size][sum][m])
    import numpy as np
    dp = np.zeros((SZ + 1, NL, 65), dtype=object); dp[0, 0, 0] = 1
    for (a, b) in pairs:
        new = np.zeros_like(dp)
        has = forced is not None and forced in (a, b)
        # state none: only if not forced
        if not has:
            new[:, :, 1:] += dp[:, :, :-1]                      # m += 1
        # one in S: a or b (if forced, must include forced)
        for x in (a, b):
            if has and x != forced:
                continue
            new[1:, :, :] += np.roll(dp[:-1, :, :], x, axis=1)
        # both in S
        new[2:, :, :] += np.roll(dp[:-2, :, :], (a + b) % NL, axis=1)
        dp = new
    return dp[SZ]
C1 = comb(127, 62)
for forced in (None, 0):
    D = run(forced)
    tot = [sum(m * (m - 1) * D[c, m] for m in range(65)) for c in range(NL)]
    cnt = [sum(D[c, m] for m in range(65)) for c in range(NL)]
    allw = sum(tot); allc = sum(cnt)
    mx = max(tot); mn = min(tot); cmax = tot.index(mx)
    lab = "all S" if forced is None else "S containing label 0"
    print(f"kappa^2 = zeta^{K}, {lab}: |family| = 2^{log2(allc):.3f}, mean m(m-1) = {allw/allc:.2f}; per product coset c: "
          f"count 2^{log2(min(cnt)):.3f}..2^{log2(max(cnt)):.3f}, weighted sum max = {mx/C1:.4f} C_1 (c = {cmax}), min = {mn/C1:.4f} C_1, "
          f"mean = {allw/128/C1:.4f} C_1; max/mean = {mx/(allw/128):.4f}")
