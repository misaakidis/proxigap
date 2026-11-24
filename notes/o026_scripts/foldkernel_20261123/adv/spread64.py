"""Aliasing-form spread adversary at N = 64 (or any N).
a = 5: the cutoff is M >= (a+1)/2 = 3, so antipodal-pair structure (M = 2) is sub-Planck (predicted incoherent: no family,
no amplification) and mu_4-coset structure is super-Planck (predicted to resonate).
Kinds: random (spread), pairs (antipodal pairs + common residual), coset4 (mu_4 cosets + common residual), and a
hill climb on random targets.  Reports amplification (bad challenges beyond the forced ones) and, for amplified lines, the
size of the union of all bad supports (small union = near-CA line inside one slightly larger plane).
usage: python3 spread64.py N D a p trials seed
"""
import sys, collections
exec(open(__file__.replace('spread64.py', 'adv.py')).read().split("print(f\"N={N}")[0])


def orbit_targets(k, M):
    step = N // M
    cos = [tuple((i + step * t) % N for t in range(M)) for i in range(step)]
    rho = e % M
    R = rng.sample(range(N), rho)
    pool = [c for c in cos if not set(c) & set(R)]
    out = set(); tries = 0
    while len(out) < k and tries < 2000:
        tries += 1
        S = set(R)
        for c in rng.sample(pool, (e - rho) // M):
            S |= set(c)
        out.add(tuple(sorted(S)))
    return list(out)


print(f"N={N} D={D} a={a} e={e} p={p} forced k={K}; cutoff scale (a+1)/2={(a + 1) / 2}", flush=True)
for kind in ('random', 'pairs', 'coset4'):
    amps = collections.Counter(); unions = []
    for _ in range(TR):
        tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)] if kind == 'random' else \
            orbit_targets(K, 2 if kind == 'pairs' else 4)
        if len(set(tg)) < K:
            continue
        ls = rand_lams(K); f = force(tg, ls)
        if f is None:
            amps['no line'] += 1; continue
        b = bad(f[0], f[1])
        if b is None:
            amps['CA'] += 1; continue
        amp = len(b) - K
        amps[amp] += 1
        if amp > 0:
            unions.append(len(set().union(*[set(subs[k]) for ks in b.values() for k in ks])))
    print(f"  {kind:7s} amplification {dict(sorted(amps.items(), key=str))}; union sizes of amplified lines "
          f"{sorted(unions)[:20]}", flush=True)
best = []
for _ in range(max(1, TR // 10)):
    tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]; ls = rand_lams(K); top = -1
    for _ in range(40):
        f = force(tg, ls); b = bad(f[0], f[1]) if f else None
        tot = len(b) if b else -1
        if tot >= top:
            top = tot; cur = (list(tg), list(ls), b)
        tg, ls, b = list(cur[0]), list(cur[1]), cur[2]
        j = rng.randrange(K)
        extra = [(lam, ks) for lam, ks in (b or {}).items() if lam not in ls]
        if extra and rng.random() < 0.5:
            lam, ks = rng.choice(extra); tg[j] = subs[rng.choice(ks)]; ls[j] = lam
        else:
            tg[j] = tuple(sorted(rng.sample(range(N), e)))
            if ls[j] not in ('inf', 0):
                ls[j] = rng.randrange(1, p)
        if len(set(tg)) < K or len(set(map(str, ls))) < K:
            tg, ls = list(cur[0]), list(cur[1])
    best.append(top)
print(f"  climb best totals {sorted(best)} (forced {K})", flush=True)
