"""FOLLOW-UP: T4's real obligation.  At rung 2 the pencil (x^{d}, x^{k}) has family
{S : h_{d-s0+1}(S) = 0} = {T = S^c : e_j(T) = 0}  (R320's complement identity), so ALL the
families {T : |T| = m, e_j(T) = 0}, j = 1..m, are in play -- not just the crystal (j = 1).
Question: how does  max_j #{T : e_j(T) = 0}  grow with n, and which j achieves it?"""
import itertools, sys
import numpy as np
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])
from math import comb, log2

print(f"{'n':>4} {'m':>4} {'p':>9} | {'j=1 (crystal)':>14} {'max_j':>9} {'argmax j':>9} "
      f"{'ratio':>7} {'rate log2/n':>12}")
print("-"*84)
for n in [12, 14, 16, 18, 20, 22, 24]:
    m = n // 2
    p = find_p(n, 10**6); L = np.array(domain(n, p), dtype=np.int64)
    counts = np.zeros(m, dtype=np.int64)
    B = 200000
    it = itertools.combinations(range(n), m)
    while True:
        batch = list(itertools.islice(it, B))
        if not batch: break
        IDX = np.array(batch, dtype=np.int64)
        V = L[IDX]                                    # b x m
        e = np.zeros((len(batch), m+1), dtype=np.int64); e[:, 0] = 1
        for t in range(m):
            x = V[:, t][:, None]
            e[:, 1:] = (e[:, 1:] + x * e[:, :-1]) % p
        counts += (e[:, 1:] == 0).sum(axis=0)
        del IDX, V, e
    j1 = int(counts[0])
    jm = int(counts.argmax()); mx = int(counts[jm])
    print(f"{n:>4} {m:>4} {p:>9} | {j1:>14} {mx:>9} {jm+1:>9} "
          f"{mx/j1 if j1 else float('inf'):>7.2f} {log2(mx)/n if mx else 0:>12.4f}")
    sys.stdout.flush()
print()
print("(crystal rate for 2-power -> 0.5, for 3-smooth -> 0.5537; compare max_j rate above)")
