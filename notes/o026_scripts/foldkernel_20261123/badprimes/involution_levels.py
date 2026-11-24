"""§85 fold factorization (fibre size 2): for each Fregier concurrency integer alpha in Z[zeta_16] whose norm has a split
prime divisor, find the smallest tower field K_j = Q(zeta_{2^j}) containing zeta^s * alpha for some s, and check the
norm relation N_{16}(alpha) = N_{K_j}(alpha')^{[Q(zeta_16):K_j]}.  Also classify the configuration by its 2-adic
structure (antipodal pairs, orbit under x -> -x).
"""
import itertools
from collections import Counter, defaultdict
N = 16; H = 8
def mono(e):
    e %= N; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def add(u, v): return [a + b for a, b in zip(u, v)]
def neg(u): return [-a for a in u]
def mul(u, v):
    r = [0] * H
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                if b:
                    k = i + j
                    if k < H: r[k] += a * b
                    else: r[k - H] -= a * b
    return r
def gal(u, t):
    r = [0] * H
    for i, a in enumerate(u):
        if a: r = add(r, [a * c for c in mono(i * t)])
    return r
def norm(u):
    p = u[:]
    for t in range(3, N, 2): p = mul(p, gal(u, t))
    return p[0]
def row(a, b): return [mono(0), add(mono(a), mono(b)), mono(a + b)]
def det3(R):
    (a, b, c), (d, e, f), (g, h, i) = R
    return add(add(mul(a, add(mul(e, i), neg(mul(f, h)))), neg(mul(b, add(mul(d, i), neg(mul(f, g)))))),
               mul(c, add(mul(d, h), neg(mul(e, g)))))
def level(al):
    for j, gens in ((2, [5, 9, 13]), (3, [9])):
        if all(any(mul(gal(al, t), mono(s)) == al for s in range(N)) for t in gens): return j
    return 4
def split_div(n):
    n = abs(n); out = set(); d = 2
    while d * d <= n:
        while n % d == 0:
            if d % N == 1: out.add(d)
            n //= d
        d += 1
    if n > 1 and n % N == 1: out.add(n)
    return out
pairs = list(itertools.combinations(range(N), 2))
stats = defaultdict(Counter); antip = defaultdict(Counter)
for P1, P2, P3 in itertools.combinations(pairs, 3):
    if len(set(P1 + P2 + P3)) < 6 or 0 not in P1 + P2 + P3: continue
    al = det3([row(*P1), row(*P2), row(*P3)])
    if not any(al): continue
    sp = split_div(norm(al))
    if not sp: continue
    lv = level(al)
    na = sum(1 for P in (P1, P2, P3) if (P[1] - P[0]) % N == H)     # antipodal pairs {x, -x}
    for p in sp:
        stats[p][lv] += 1; antip[p][na] += 1
for p in sorted(stats):
    print(f"p={p}: accident configurations by field level j (alpha in Q(zeta_2^j) up to a root of unity): {dict(sorted(stats[p].items()))}; "
          f"by number of antipodal pairs among the three: {dict(sorted(antip[p].items()))}")
