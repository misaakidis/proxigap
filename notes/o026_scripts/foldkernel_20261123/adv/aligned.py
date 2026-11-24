"""Challenge-aligned forcing.

Step 1 (diagnose, a = 3): on a pinhole line (common residual R + antipodal pairs, forced at random challenges, which
captures the whole family), read lambda(P) for every pinhole configuration P (its set of pair images y = x^2) and test
for which symmetric function sigma of the images lambda is a Moebius function: lambda (g + h sigma) = a0 + b0 sigma
for all P (a nonzero solution (a0, b0, g, h) of a linear system).
Step 2 (force, any a): choose a random Moebius map m and set lambda_j = m(sigma(P_j)); solve the linear forcing system
for the pinhole targets P_j; count bad challenges and pinhole structure.
usage: python3 aligned.py N D a p trials seed mode rho [sigma]     mode = diagnose | force ; sigma = e1 | e2 | ... | prod
"""
import sys, collections, itertools
from math import comb
argv = sys.argv[:]
sys.argv = argv[:7]
exec(open(__file__.replace('aligned.py', 'adv.py')).read().split("print(f\"N={N}")[0])
MODE, RHO = argv[7], int(argv[8])
SIG = argv[9] if len(argv) > 9 else None
half = N // 2
q = (e - RHO) // 2


def pinhole_targets(R, reps, count):
    pool = [p for p in range(half) if p not in reps]
    confs = list(itertools.combinations(pool, q))
    rng.shuffle(confs)
    return [(c, tuple(sorted(set(R) | {x for p in c for x in (p, p + half)}))) for c in confs[:count]]


def esym(vals, k):
    out = 0
    for c in itertools.combinations(vals, k):
        t = 1
        for v in c:
            t = t * v % p
        out = (out + t) % p
    return out


def sigma(conf, name):
    ys = [pow(dom[pp], 2, p) for pp in conf]
    if name == 'prod':
        return esym(ys, len(ys))
    return esym(ys, int(name[1:]))


def vec(conf):
    ys = [pow(dom[pp], 2, p) for pp in conf]
    return [1] + [esym(ys, k) for k in range(1, q + 1)]


def ratio_fit(items):
    """lambda * (l_v . v) + (l_u . v) = 0 for all configurations: nullity of rows [lam*v, v]."""
    rows = [[l * x % p for x in v] + v for v, l in items if l != 'inf'] + [[x for x in v] + [0] * len(v) for v, l in items if l == 'inf']
    n = 2 * (q + 1); M = [r[:] for r in rows]; rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f_ = M[i][c]; M[i] = [(x - f_ * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return n - rk


def moebius_fit(pairs):
    """pairs: list of (sigma, lam); nullity of rows [1, s, -lam, -lam s] (finite lam)."""
    rows = [[1, s % p, (-l) % p, (-l * s) % p] for s, l in pairs if l != 'inf']
    M = [r[:] for r in rows]; rk = 0
    for c in range(4):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f_ = M[i][c]; M[i] = [(x - f_ * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return 4 - rk


if MODE == 'diagnose':
    for t in range(TR):
        reps = rng.sample(range(half), RHO); R = [r + half * rng.randrange(2) for r in reps]
        tg = pinhole_targets(R, reps, K)
        f = force([s for _, s in tg], rand_lams(K))
        b = bad(f[0], f[1]) if f else None
        if not b:
            print('line', t, 'CA or none'); continue
        conf_of = {}
        for lam, ks in b.items():
            for k in ks:
                S = set(subs[k])
                if set(R) <= S:
                    conf_of[tuple(sorted(x for x in S - set(R) if x < half))] = lam
        res = {name: moebius_fit([(sigma(c, name), l) for c, l in conf_of.items()])
               for name in ['e%d' % k for k in range(1, q + 1)] + ['prod']}
        rf = ratio_fit([(vec(c), l) for c, l in conf_of.items()])
        print(f"line {t}: {len(b)} bad, {len(conf_of)} configurations; Moebius nullity by sigma {res}; "
              f"ratio-of-linear-forms nullity {rf} (1 = unique law)", flush=True)
else:
    stats = collections.Counter()
    for t in range(TR):
        reps = rng.sample(range(half), RHO); R = [r + half * rng.randrange(2) for r in reps]
        tg = pinhole_targets(R, reps, K)
        lu = [rng.randrange(p) for _ in range(q + 1)]; lv = [rng.randrange(p) for _ in range(q + 1)]
        lams = []
        for c, _ in tg:
            v = vec(c); num = (-sum(x * y for x, y in zip(lu, v))) % p; den = sum(x * y for x, y in zip(lv, v)) % p
            lams.append('inf' if den == 0 else num * pow(den, p - 2, p) % p)
        if len(set(map(str, lams))) < len(lams):
            stats['challenge collision'] += 1; continue
        f = force([s for _, s in tg], lams)
        if f is None:
            stats['no line'] += 1; continue
        b = bad(f[0], f[1])
        if b is None:
            stats['CA'] += 1; continue
        sup = [subs[k] for ks in b.values() for k in ks]
        pin = all(set(R) <= set(S) and all(((x + half) % N in S) for x in set(S) - set(R)) for S in sup)
        stats[(len(b), 'pinhole' if pin else 'NOT pinhole')] += 1
    print(f"N={N} D={D} a={a} e={e} rho={RHO} sigma={SIG} forced k={K}, full family C({half - RHO},{q})="
          f"{comb(half - RHO, q)}: {dict(sorted(stats.items(), key=str))}", flush=True)
