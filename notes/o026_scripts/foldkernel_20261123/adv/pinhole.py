"""Pinhole law test.  Targets: a common residual R (|R| = rho, no antipodal pair inside R) plus (e - rho)/2 antipodal
pairs avoiding R; the line is forced through K of them at random challenges.
Predicted: rho <= a - 1 (open): bad set = all C(N/2 - rho, (e - rho)/2) pinhole configurations, exactly;
           rho >= a (closed): no amplification;  rho = 0: correlated agreement (CA) or the census.
Reports: CA count, total bad challenges, whether every bad support is a pinhole configuration (R + pairs).
usage: python3 pinhole.py N D a p trials seed rho[,rho...]
"""
import sys, collections
from math import comb
argv = sys.argv[:]
sys.argv = argv[:7]
src = open(__file__.replace('pinhole.py', 'adv.py')).read().split("print(f\"N={N}")[0]
exec(src)
RHOS = [int(x) for x in argv[7].split(',')]
half = N // 2


def targets(rho):
    reps = rng.sample(range(half), rho)
    R = [r + half * rng.randrange(2) for r in reps]
    pool = [p for p in range(half) if p not in reps]
    need = (e - rho) // 2
    out = set(); tries = 0
    while len(out) < K and tries < 2000:
        tries += 1
        S = set(R)
        for p in rng.sample(pool, need):
            S |= {p, p + half}
        out.add(tuple(sorted(S)))
    return sorted(R), list(out)


for rho in RHOS:
    if (e - rho) % 2 or rho > e:
        print(f"rho={rho}: parity mismatch with e={e}"); continue
    pred = comb(half - rho, (e - rho) // 2)
    stats = collections.Counter(); totals = collections.Counter()
    for _ in range(TR):
        R, tg = targets(rho)
        if len(tg) < K:
            stats['too few configurations'] += 1; continue
        f = force(tg, rand_lams(K))
        if f is None:
            stats['no line'] += 1; continue
        b = bad(f[0], f[1])
        if b is None:
            stats['CA'] += 1; continue
        sup = [subs[k] for ks in b.values() for k in ks]
        pin = all(set(R) <= set(S) and all(((x + half) % N in S) for x in set(S) - set(R)) for S in sup)
        totals[(len(b), 'all pinhole' if pin else 'NOT all pinhole')] += 1
    print(f"N={N} D={D} a={a} e={e} rho={rho} ({'open' if rho <= a - 1 else 'closed'}) predicted open count "
          f"C({half - rho},{(e - rho)//2})={pred}: {dict(stats)} totals {dict(sorted(totals.items(), key=str))}", flush=True)
