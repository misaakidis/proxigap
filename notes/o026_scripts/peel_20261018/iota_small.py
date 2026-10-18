"""scaled check of the charge-type count: twists = pair-free 4-subsets of mu_N (N = 64), y = zeta_N (odd), coset key v^(N/2)."""
import itertools, sys
from collections import Counter
def run(N, p):
    g = 2
    while pow(g, (p - 1) // 2, p) == 1: g += 1
    z = pow(g, (p - 1) // N, p)
    X = [pow(z, i, p) for i in range(N)]
    y = X[1]
    lin = 0; nums = []; dens = []
    for c in itertools.combinations(range(N), 4):
        if any((b - a) == N // 2 for a, b in itertools.combinations(c, 2)): continue
        neg = tuple(sorted((i + N // 2) % N for i in c))
        if neg < c: continue
        a, b, cc, d = (X[i] for i in c)
        e1 = (a + b + cc + d) % p; ab, cd = a * b % p, cc * d % p
        e2 = (ab + cd + (a + b) * (cc + d)) % p; e3 = (ab * (cc + d) + cd * (a + b)) % p; e4 = ab * cd % p
        Ay = (y * y + e2 * y + e4) % p; By = (-(e1 * y + e3)) % p
        if By == 0: lin += 1; continue
        nums.append((By * e4 + Ay * e3) % p); dens.append(y * By % p)
    pref, acc = [], 1
    for v in dens: acc = acc * v % p; pref.append(acc)
    inv = pow(acc, -1, p); invs = [0] * len(dens)
    for i in range(len(dens) - 1, 0, -1): invs[i] = inv * pref[i - 1] % p; inv = inv * dens[i] % p
    invs[0] = inv
    keys = Counter(pow(n * iv % p, N // 2, p) for n, iv in zip(nums, invs))
    return lin, len(nums), dict(Counter(keys.values()))
if __name__ == "__main__":
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    for p in (2305843009213704193, r):
        print(hex(p)[:14], run(64, p))
