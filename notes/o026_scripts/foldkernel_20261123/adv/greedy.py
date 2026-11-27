"""Rank-greedy split of a line's bad incidences: independent ones are paid by linear algebra over F_p, dependent ones by structure?

A bad incidence (lam, E) means (s_u, s_v) lies in ker A_{lam,E}, where A_{lam,E} is the a x 2D block [H_E | lam H_E] (H_E the a Hankel rows of
Lambda_E; lam = inf gives [0 | H_E]).  Order the incidences (by challenge, random tie order) and add each block to a running row space U
if it raises rank(U) ("independent"); otherwise its rows lie in U ("dependent": explained by the incidences already taken).
Independent incidences number at most 2D - 1 (exact linear algebra over F_p; every new one costs >= 1 dimension). The question is the
structure of the dependent ones: are they coherent (law families: one residual class R at the Planck scale), near-CA (supports inside one
(D-1)-set), or arbitrary?
usage: python3 greedy.py N D a p lines seed kinds   (kinds: random, forced, law, spread2)
"""
import sys, collections
argv = sys.argv[:]
sys.argv = argv[:5] + ['1', argv[6]]
exec(open(__file__.replace('greedy.py', 'adv.py')).read().split("print(f\"N={N}")[0])
LINES = int(argv[5]); KINDS = argv[7].split(',')
MP = 1
while MP < (a + 1) / 2: MP *= 2
step = N // MP


def split(E):
    S = set(E); full = sorted({i % step for i in S if all(((i % step) + step * u) in S for u in range(MP))})
    R = tuple(sorted(S - {c + step * u for c in full for u in range(MP)}))
    return full, R


def block(lam, E):
    c = locator(E); rows = []
    for r in range(a):
        row = [0] * (2 * D)
        for i in range(e + 1):
            if lam == 'inf':
                row[D + r + i] = c[i]
            else:
                row[r + i] = c[i]; row[D + r + i] = c[i] * lam % p
        rows.append(row)
    return rows


def rank(rows):
    M = [r[:] for r in rows]; rk = 0; n = 2 * D
    for c in range(n):
        s = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if s is None: continue
        M[rk], M[s] = M[s], M[rk]; iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def law_line():
    rho = e % MP; R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
    uniq = [j for j in range(a) if [x % MP for x in range(a)].count(j % MP) == 1]; j0 = uniq[-1]
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % MP == j0 % MP else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            s[m + rho] = (t[m] - sum(Rc[l] * s[m + l] for l in range(rho))) % p
        out.append(s)
    return out


print(f"N={N} D={D} a={a} e={e} p={p}: independent incidences <= 2D-1 = {2 * D - 1}; Planck M={MP}", flush=True)
for kind in KINDS:
    stats = collections.Counter(); dep_cls = collections.Counter(); ind_tot = []; dep_tot = []
    for _ in range(LINES):
        if kind == 'random':
            su, sv = [rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]
        elif kind == 'law':
            su, sv = law_line()
        else:
            tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
            f = force(tg, rand_lams(K))
            if f is None: continue
            su, sv = f[0], f[1]
        b = bad(su, sv)
        if b is None: stats['CA'] += 1; continue
        inc = [(lam, subs[k]) for lam, ks in b.items() for k in ks]
        rng.shuffle(inc)
        U = []; rk = 0; ind = []; dep = []
        for lam, E in inc:
            nr = rank(U + block(lam, E))
            if nr > rk: U += block(lam, E); rk = nr; ind.append((lam, E))
            else: dep.append((lam, E))
        lam_ind = {l for l, _ in ind}
        dep = [(l, E) for l, E in dep if l not in lam_ind]          # dependent incidences at NEW challenges only
        ind_tot.append(len(lam_ind)); dep_tot.append(len({l for l, _ in dep}))
        if dep:
            Rs = collections.Counter(split(E)[1] for _, E in dep)
            union = set().union(*[set(E) for _, E in dep])
            cls = ('one-residual' if len(Rs) == 1 and len(dep) > 1 else
                   'nearCA' if len(union) <= D - 1 else 'other')
            dep_cls[cls] += 1
            if cls == 'other' and dep_cls['other'] <= 2:
                print(f"    {kind} other: {len(inc)} incidences, {len(ind)} independent; dependent {[(l, E) for l, E in dep][:4]}", flush=True)
    print(f"  {kind:7s}: lines {len(ind_tot)} (CA {stats['CA']}); independent challenges max {max(ind_tot, default=0)}, "
          f"dependent new challenges max {max(dep_tot, default=0)}, mean {sum(dep_tot) / max(1, len(dep_tot)):.2f}; lines with dependent "
          f"incidences by class {dict(dep_cls)}", flush=True)
