"""In-fibre cancellation test.

Scale M; a support's quotient pattern is (occupied fibres y, occupancies m_y); its intra-fibre choice is which m_y of the M points
of each fibre (at M = 2: the sign of each singleton, the Z/2 gauge).  If badness is independent of the intra-fibre choice given
the pattern, bad supports fall into patterns like independent trials: count ~ Binomial(#choices, rate).  We report, per line class,
the dispersion chi2/dof over patterns with at least one bad support, the largest observed/expected ratio, and the number of
patterns holding >= 2 bad supports against the Poisson prediction.
usage: python3 infibre.py N D a p lines seed M kinds        kinds: random, forced, law
"""
import sys, collections, math
from math import comb
argv = sys.argv[:]
sys.argv = argv[:5] + ['1', argv[6]]
exec(open(__file__.replace('infibre.py', 'adv.py')).read().split("print(f\"N={N}")[0])
LINES = int(argv[5]); Mg = int(argv[7]); KINDS = argv[8].split(',')
step = N // Mg


def pattern(E):
    occ = collections.Counter(i % step for i in E)
    return tuple(sorted(occ.items()))


def nchoices(pat):
    out = 1
    for y, m in pat:
        out *= comb(Mg, m)
    return out


def law_line():
    uniq = [j for j in range(a) if [x % Mg for x in range(a)].count(j % Mg) == 1]
    j0 = uniq[-1]; rho = e % Mg
    R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % Mg == j0 % Mg else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


patterns_all = collections.Counter(pattern(E) for E in subs)
print(f"N={N} D={D} a={a} e={e} p={p} M={Mg}: {len(subs)} supports in {len(patterns_all)} quotient patterns", flush=True)
for kind in KINDS:
    agg_chi = 0.0; agg_dof = 0; maxratio = 0.0; multi_obs = 0; multi_exp = 0.0; nbad = 0; nl = 0
    for t in range(LINES):
        if kind == 'random':
            su, sv = [rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]
        elif kind == 'law':
            su, sv = law_line()
        else:
            tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
            f = force(tg, rand_lams(K))
            if f is None:
                continue
            su, sv = f[0], f[1]
        b = bad(su, sv)
        if not b:
            continue
        badsup = {subs[k] for ks in b.values() for k in ks}
        nl += 1; nbad += len(badsup)
        rate = len(badsup) / len(subs)
        obs = collections.Counter(pattern(E) for E in badsup)
        for pat, tot in patterns_all.items():
            expv = tot * rate; o = obs.get(pat, 0)
            if expv > 0:
                agg_chi += (o - expv) ** 2 / expv; agg_dof += 1
            if o:
                maxratio = max(maxratio, o / expv)
            multi_obs += (o >= 2)
            lam = expv
            multi_exp += 1 - math.exp(-lam) - lam * math.exp(-lam)
    if nl:
        print(f"  {kind:7s} lines {nl}, bad supports {nbad}: chi2/dof over patterns {agg_chi / max(1, agg_dof):.2f} "
              f"(independence: ~1); max obs/exp {maxratio:.1f}; patterns with >= 2 bad: observed {multi_obs}, "
              f"Poisson {multi_exp:.1f}", flush=True)
