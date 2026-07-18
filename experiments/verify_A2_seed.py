"""Verify Theorem B12 / A2 seed bound (e2=0):
  N_t ≤ C(M, k+1) / C(t, k+1)  for t ≥ k+1.
Uses exact identity: sum_{P,γ} C(spor(P,γ), k+1) = C(M, k+1).
"""
import itertools
import random
import math
from collections import Counter

random.seed(3)
p, n, k = 17, 8, 2
X = [pow(2, i, p) for i in range(n)]
CW = [
    tuple((a + b * x) % p for x in X)
    for a, b in itertools.product(range(p), repeat=k)
]

def m2_of(f2):
    return max(sum(c[i] == f2[i] for i in range(n)) for c in CW)

def spor_profile(f1, f2):
    """Return list of spor_γ(c) max-per-c aggregates and identity check."""
    Z = {i for i in range(n) if f2[i] == 0}
    M = n - len(Z)
    # sum over c,γ of C(spor, k+1)
    total = 0
    Nt = {t: 0 for t in range(k + 1, M + 1)}
    pairs_ge = {t: 0 for t in range(k + 1, M + 1)}
    for c in CW:
        ctr = Counter()
        for i in range(n):
            if i in Z:
                continue
            gam = ((c[i] - f1[i]) * pow(f2[i], -1, p)) % p
            ctr[gam] += 1
        hit = False
        for gam, s in ctr.items():
            if s >= k + 1:
                total += math.comb(s, k + 1)
            for t in range(k + 1, M + 1):
                if s >= t:
                    pairs_ge[t] += 1
                    hit = True
        for t in range(k + 1, M + 1):
            if any(s >= t for s in ctr.values()):
                Nt[t] += 1
    return M, total, Nt, pairs_ge

def rw():
    return [random.randrange(p) for _ in range(n)]

id_fail = 0
bound_fail = 0
samples = 0
for _ in range(4000):
    f2 = rw()
    if m2_of(f2) != k:
        continue
    f1 = rw()
    samples += 1
    M, total, Nt, pairs_ge = spor_profile(f1, f2)
    expect = math.comb(M, k + 1)
    if total != expect:
        id_fail += 1
        if id_fail <= 3:
            print("identity fail", total, expect, "Z", n - M)
    for t in range(k + 1, M + 1):
        bound = math.comb(M, k + 1) / math.comb(t, k + 1)
        if Nt[t] > bound + 1e-9 or pairs_ge[t] > bound + 1e-9:
            bound_fail += 1
            print("bound fail", Nt[t], pairs_ge[t], bound, t)
            break

print(f"e2=0 samples={samples} identity_fails={id_fail} bound_fails={bound_fail}")
print("ALL OK" if id_fail == 0 and bound_fail == 0 else "FAILED")
raise SystemExit(0 if id_fail == 0 and bound_fail == 0 else 1)
