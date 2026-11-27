"""Polynomial method with multiplicities at N = 8, D = 4, a = 2 (e = 2): base locus of the two degree-48 forms in I^(7).

Forms (data/o026zzzd_symbolic_forms_N8_m7_d48.npz, p = 2 097 097) vanish to order 7 on every secant line of h_x = (x, ..., x^4),
x in mu_8.  A line not contained in their base locus meets the secant arrangement in at most floor(48/7) = 6 points (counted
with multiplicity 7 each against degree 48).  Test which lines lie in the base locus (both forms vanish identically on the line)
and their bad counts: random, forced (through K = 3 secant lines), law (M = 2, pairs {x, -x}), near-CA (inside a secant plane
of 3 points).
usage: python3 baselocus.py lines seed
"""
import sys, itertools, random
import numpy as np
L, SEED = map(int, sys.argv[1:3])
rng = random.Random(SEED)
z = np.load('/home/marios/source/proxigap/data/o026zzzd_symbolic_forms_N8_m7_d48.npz')
F, MONS, p = z['forms'] % int(z['p']), z['mons'], int(z['p'])
N, D = 8, 4
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p); dom = [pow(w, i, p) for i in range(N)]
h = {i: [pow(dom[i], j, p) for j in range(1, D + 1)] for i in range(N)}
pairs = list(itertools.combinations(range(N), 2))


def evalF(s):
    vals = []
    for row in F:
        acc = 0
        for c, mon in zip(row, MONS):
            if c:
                t = c
                for i in range(D):
                    if mon[i]:
                        t = t * pow(s[i], int(mon[i]), p) % p
                acc = (acc + t) % p
        vals.append(acc)
    return vals


def in_base_locus(su, sv):
    for lam in range(1, 52):
        s = [(x + lam * y) % p for x, y in zip(su, sv)]
        if any(evalF(s)):
            return False
    return True


def det(M):
    M = [r[:] for r in M]; n = len(M); d = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] % p), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d = d * M[c][c] % p; iv = pow(M[c][c], p - 2, p)
        for i in range(c + 1, n):
            f = M[i][c] * iv % p
            M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return d % p


def bad_count(su, sv):
    # line meets secant line span(h_x, h_y) iff det[su, sv, h_x, h_y] = 0 (4x4), excluding lines meeting at ... (projective)
    lam_set = set()
    for x, y in pairs:
        if det([su, sv, h[x], h[y]]) == 0:
            # find lam: su + lam sv in span(h_x, h_y)
            for lam in [None] + list(range(p))[:0]:
                pass
            lam_set.add((x, y))
    return len(lam_set)


def solve_line(rows):
    n = 2 * D; M_ = [r[:] for r in rows]; piv = []; rk = 0
    for c in range(n):
        s_ = next((i for i in range(rk, len(M_)) if M_[i][c] % p), None)
        if s_ is None: continue
        M_[rk], M_[s_] = M_[s_], M_[rk]; iv = pow(M_[rk][c], p - 2, p); M_[rk] = [x * iv % p for x in M_[rk]]
        for i in range(len(M_)):
            if i != rk and M_[i][c] % p:
                f = M_[i][c]; M_[i] = [(x - f * y) % p for x, y in zip(M_[i], M_[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]
    v = [0] * n
    for fc in free:
        t = rng.randrange(1, p); v[fc] = (v[fc] + t) % p
        for i, pc in enumerate(piv):
            v[pc] = (v[pc] - M_[i][fc] * t) % p
    return v[:D], v[D:]


def forced_line(k):
    rows = []
    for _ in range(k):
        x, y = rng.choice(pairs); lam = rng.randrange(1, p)
        # su + lam sv = alpha h_x + beta h_y: unknowns su, sv, alpha, beta -> eliminate: use Hankel condition with locator (X-x)(X-y)
        c = [dom[x] * dom[y] % p, (-dom[x] - dom[y]) % p, 1]
        for r in range(D - 2):
            row = [0] * (2 * D)
            for i in range(3):
                row[r + i] = c[i]; row[D + r + i] = c[i] * lam % p
            rows.append(row)
    return solve_line(rows)


def law_line():
    # a = 2, M = 2: t = s (no residual), channel j0 = 1 (odd indices m = 1, 3 of s_1..s_4 zero-based) nonzero, even zero
    out = []
    for _ in range(2):
        s = [0] * D
        for m in range(D):
            if m % 2 == 1: s[m] = rng.randrange(1, p)
        out.append(s)
    return out


def nearca_line():
    S = rng.sample(range(N), 3)
    out = []
    for _ in range(2):
        c = [rng.randrange(1, p) for _ in S]
        out.append([sum(ci * h[x][j] for ci, x in zip(c, S)) % p for j in range(D)])
    return out


print(f"N=8 D=4 a=2: forms of degree 48 in I^(7) (p={p}); off-base-locus bound floor(48/7) = 6", flush=True)
for kind in ('random', 'forced2', 'forced3', 'law', 'nearCA'):
    res = []
    for _ in range(L):
        if kind == 'random': su, sv = [rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]
        elif kind.startswith('forced'): su, sv = forced_line(int(kind[-1]))
        elif kind == 'law': su, sv = law_line()
        else: su, sv = nearca_line()
        res.append((in_base_locus(su, sv), bad_count(su, sv)))
    print(f"  {kind:8s}: (in base locus, secant lines met) {sorted(res)}", flush=True)
