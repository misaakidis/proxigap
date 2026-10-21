#!/usr/bin/env python3
"""Within-set gcd tail against the number of singles s. N = 32, rate 1/2 (R = 16), margin a = 4 (t = 12). Sets: (12 - s)/2 antipodal pairs
plus s antipodal-free singles, 2000 sampled per s. Lines: pull-back at level 2 (p1 = p2 mod 2) and one generic line. For each set outside
Z_0: the largest degree-one prime q (q = 1 mod 32) containing all six 2x2 minors (exact gcd of norms in Z[zeta_32], then evaluation).
Tail W(P) against the random heuristic X P^{-(a-2)} / ((a-2) ln P)."""
import sys, json, math, random, time
sys.path.insert(0, '.')
from within_gcd import analyse

N, t, a = 32, 12, 4; rnd = random.Random(5)
def sample(s, n):
    q = (t - s) // 2; out = set()
    while len(out) < n:
        pr = rnd.sample(range(16), q + s); P, S = pr[:q], pr[q:]
        T = sorted([x for x in P] + [x + 16 for x in P] + [x + 16 * rnd.randrange(2) for x in S]); out.add(tuple(T))
    return sorted(out)
for (p1, p2) in [(5, 7), (6, 8), (6, 9)]:
    for s in (2, 4, 6, 8, 12):
        sets = sample(s, 2000); t0 = time.time()
        z0, qm = analyse(N, t, a, p1, p2, sets); n = len(qm)
        tail = {e: (sum(1 for q in qm if q >= 2 ** e), round(n * 2 ** (-e * (a - 2)) / ((a - 2) * math.log(2 ** e)), 3)) for e in (6, 8, 10, 12, 16)}
        print(json.dumps(dict(line=(p1, p2), s=s, sets=len(sets), z0=z0, nonzero=n, top=sorted(qm)[-4:], tail=tail, secs=round(time.time() - t0))))
        sys.stdout.flush()
