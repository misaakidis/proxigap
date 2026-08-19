"""The decisive data point: n = 32 (the only 2-power order beyond 16 within reach), plus
n = 26, 28 for the trend.  Computes #{T : |T| = m, e_j(T) = 0} for every j, m = n/2."""
import itertools, sys
import numpy as np
from math import log2, comb
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])
print(f"{'n':>4} {'m':>4} {'C(n,m)':>14} | {'j=1':>10} {'max_j':>12} {'argmax':>7} {'ratio':>8} "
      f"{'rate':>8} {'crystal rate':>13}", flush=True)
for n in [26, 28, 32]:
    m = n // 2
    p = find_p(n, 10**6); L = np.array(domain(n, p), dtype=np.int64)
    counts = np.zeros(m, dtype=np.int64)
    B = 300000
    it = itertools.combinations(range(n), m)
    while True:
        batch = list(itertools.islice(it, B))
        if not batch: break
        V = L[np.array(batch, dtype=np.int64)]
        e = np.zeros((len(batch), m+1), dtype=np.int64); e[:, 0] = 1
        for t in range(m):
            x = V[:, t][:, None]
            e[:, 1:] = (e[:, 1:] + x * e[:, :-1]) % p
        counts += (e[:, 1:] == 0).sum(axis=0)
        del V, e
    j1 = int(counts[0]); jm = int(counts.argmax()); mx = int(counts[jm])
    cr = log2(j1)/n if j1 else 0
    print(f"{n:>4} {m:>4} {comb(n,m):>14} | {j1:>10} {mx:>12} {jm+1:>7} "
          f"{mx/j1 if j1 else float('inf'):>8.2f} {log2(mx)/n if mx else 0:>8.4f} {cr:>13.4f}",
          flush=True)
