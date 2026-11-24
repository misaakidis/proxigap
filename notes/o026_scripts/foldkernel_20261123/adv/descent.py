"""Descent to the Planck quotient: experiments E1-E4.

Fix a scale M (default the Planck scale: smallest power of 2 >= (a+1)/2).  A support E splits uniquely into full fibres Q
(cosets of mu_M contained in E; quotient points y = x^M) and the partial part R (the rest).  Locator: Lambda_E = R(X) Q(X^M).
With t = R * s (t_m = sum_l R_l s_{m+l}), the Hankel conditions are rows j < a of t_{j+Mk} against v(Q); E is bad iff
rank [M_u v(Q), M_v v(Q)] <= 1  (quotient test).
E1: the quotient test agrees with the direct test on every support (exhaustive).
E2: bad supports by (rho = |R|, number of partial fibres).
E3: per residual R with bad Q: number of bad Q against the family size C(n_R, q) and Schubert values.
E4: forced lines through targets whose residual is spread over s partial fibres; amplification and the class of extras.
usage: python3 descent.py N D a p lines seed kinds [M]      kinds: random, forced, law, spread2, spread3
"""
import sys, collections
from math import comb
argv = sys.argv[:]
sys.argv = argv[:5] + ['1', argv[6]]
exec(open(__file__.replace('descent.py', 'adv.py')).read().split("print(f\"N={N}")[0])
LINES = int(argv[5]); KINDS = argv[7].split(',')
MP = 1
while MP < (a + 1) / 2:
    MP *= 2
Mg = int(argv[8]) if len(argv) > 8 else MP
step = N // Mg


def split(E):
    S = set(E); full = sorted({i % step for i in S if all(((i % step) + step * u) in S for u in range(Mg))})
    fullpts = {c + step * u for c in full for u in range(Mg)}
    R = tuple(sorted(S - fullpts))
    nfib = len({i % step for i in R})
    return full, R, nfib


def quotient_bad(full, R, su, sv):
    Rc = locator(R); rho = len(R); q = len(full)
    v = [1]
    for c in full:
        y = pow(dom[c], Mg, p)
        v = [((v[i - 1] if i > 0 else 0) - y * (v[i] if i < len(v) else 0)) % p for i in range(len(v) + 1)]
    tu = [sum(Rc[l] * su[m + l] for l in range(rho + 1)) % p for m in range(D - rho)]
    tv = [sum(Rc[l] * sv[m + l] for l in range(rho + 1)) % p for m in range(D - rho)]
    au = [sum(tu[j + Mg * k] * v[k] for k in range(q + 1)) % p for j in range(a)]
    av = [sum(tv[j + Mg * k] * v[k] for k in range(q + 1)) % p for j in range(a)]
    if all(x == 0 for x in au) and all(x == 0 for x in av):
        return 'CA'
    return all((au[i] * av[j] - au[j] * av[i]) % p == 0 for i in range(a) for j in range(i + 1, a))


def law_line():
    rho = e % 2 if Mg == 2 else e % Mg
    R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
    uniq = [j for j in range(a) if [x % Mg for x in range(a)].count(j % Mg) == 1]
    j0 = uniq[-1]
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % Mg == j0 % Mg else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        out.append(s)
    return out


def spread_targets(s_fib):
    """supports with q full fibres and a residual spread over exactly s_fib partial fibres"""
    out = set(); tries = 0
    while len(out) < K and tries < 5000:
        tries += 1
        # residual size rho with rho >= s_fib, rho = e - Mg*q
        qmax = (e - s_fib) // Mg
        q = rng.randint(0, qmax); rho = e - Mg * q
        cos = rng.sample(range(step), q + s_fib)
        full, part = cos[:q], cos[q:]
        S = {c + step * u for c in full for u in range(Mg)}
        # distribute rho points over the s_fib partial fibres, each 1..Mg-1 points
        sizes = [1] * s_fib; rem = rho - s_fib
        if rem < 0 or rem > s_fib * (Mg - 2):
            continue
        for _ in range(rem):
            cand = [i for i in range(s_fib) if sizes[i] < Mg - 1]
            sizes[rng.choice(cand)] += 1
        for c, sz in zip(part, sizes):
            S |= {c + step * u for u in rng.sample(range(Mg), sz)}
        if len(S) == e:
            out.add(tuple(sorted(S)))
    return list(out)


print(f"N={N} D={D} a={a} e={e} p={p} scale M={Mg} (Planck {MP}), n={step} quotient points, forced K={K}", flush=True)
for kind in KINDS:
    agg2 = collections.Counter(); e1_bad = 0; e1_lines = 0; e3 = collections.Counter(); amp = collections.Counter()
    for t in range(LINES):
        forced_set = None
        if kind == 'random':
            su, sv = [rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]
        elif kind == 'law':
            su, sv = law_line()
        else:
            if kind == 'forced':
                tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
            else:
                tg = spread_targets(int(kind[-1]))
                if len(tg) < K:
                    continue
            ls = rand_lams(K); f = force(tg, ls)
            if f is None:
                continue
            su, sv = f[0], f[1]; forced_set = set(tg)
        b = bad(su, sv)
        if b is None:
            amp['CA'] += 1; continue
        badsup = {subs[k] for ks in b.values() for k in ks}
        # E1: exhaustive identity check
        e1_lines += 1
        for E in subs:
            full, R, nf = split(E)
            qb = quotient_bad(full, R, su, sv)
            if (qb is True) != (E in badsup):
                e1_bad += 1
        # E2/E3
        perR = collections.defaultdict(int)
        for E in badsup:
            full, R, nf = split(E)
            agg2[(len(R), nf)] += 1; perR[R] += 1
        for R, c in perR.items():
            nR = step - len({i % step for i in R}); qR = (e - len(R)) // Mg
            e3[(c, comb(nR, qR))] += 1
        if forced_set is not None:
            extras = badsup - forced_set
            import os
            if os.environ.get('DBG') and len(b) > K:
                sup = sorted(badsup)
                inter = sorted({len(set(x) & set(y)) for x in sup for y in sup if x != y})
                print(f"    DBG line {t}: {len(b)} challenges; supports {sup}; union {len(set().union(*map(set, sup)))}; "
                      f"pairwise intersections {inter}; splits {[split(E)[:2] for E in sup]}", flush=True)
            amp[(len(b) - K, tuple(sorted(collections.Counter(split(E)[2] for E in extras).items())))] += 1
    print(f"  {kind:8s} lines {e1_lines}: E1 mismatches {e1_bad} | E2 bad supports by (rho, partial fibres) "
          f"{dict(sorted(agg2.items()))} | E3 (bad Q per residual, family size) {dict(sorted(e3.items()))}"
          + (f" | E4 amplification (extra, partial-fibre counts of extras) {dict(sorted(amp.items(), key=str))}" if amp else ""),
          flush=True)
