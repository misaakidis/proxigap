"""§85 (fibre size 3): three disjoint 3-subsets E1, E2, E3 of mu_16 lie in one pencil iff the 3x4 matrix of locator
coefficients has rank <= 2, i.e. its four 3x3 minors alpha_1..alpha_4 in Z[zeta_16] vanish. An accident at a split prime
p needs all alpha_i in one prime P | p, hence p | gcd_i N(alpha_i). Candidates = split divisors of these gcds; each is then
confirmed by an exact check mod p over the 8 embeddings. Also reports, for confirmed accidents, the smallest tower
field Q(zeta_4) < Q(zeta_8) < Q(zeta_16) containing the minor vector up to a root of unity.
"""
import itertools, math, sys
import numpy as np
from collections import defaultdict

N = 16; H = 8
def negacyc_mul(A, B):            # A, B: (n, H) int64 -> (n, H)
    R = np.zeros_like(A)
    for i in range(H):
        for j in range(H):
            k = i + j
            if k < H: R[:, k] += A[:, i] * B[:, j]
            else: R[:, k - H] -= A[:, i] * B[:, j]
    return R
def mono_vec(e):
    e %= N; v = np.zeros(H, dtype=np.int64)
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
# locator coefficients of a 3-subset {a,b,c}: (-e3, e2, -e1, 1)
def loc(S):
    a, b, c = S
    e1 = mono_vec(a) + mono_vec(b) + mono_vec(c)
    e2 = mono_vec(a + b) + mono_vec(a + c) + mono_vec(b + c)
    e3 = mono_vec(a + b + c)
    return np.stack([-e3, e2, -e1, mono_vec(0)])
subs = list(itertools.combinations(range(N), 3))
LOC = {S: loc(S) for S in subs}
configs = []
for E1 in subs:
    if E1[0] != 0: continue
    rest = [S for S in subs if not set(S) & set(E1)]
    for E2, E3 in itertools.combinations(rest, 2):
        if set(E2) & set(E3): continue
        configs.append((E1, E2, E3))
print("configurations (rotation reps):", len(configs), flush=True)

def det3(r1, r2, r3, cols):
    a, b, c = [r1[:, k] for k in cols]; d, e, f = [r2[:, k] for k in cols]; g, h, i = [r3[:, k] for k in cols]
    return (negacyc_mul(a, negacyc_mul(e, i) - negacyc_mul(f, h)) - negacyc_mul(b, negacyc_mul(d, i) - negacyc_mul(f, g))
            + negacyc_mul(c, negacyc_mul(d, h) - negacyc_mul(e, g)))

def mul_py(u, v):
    r = [0] * H
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v):
                if y:
                    k = i + j
                    if k < H: r[k] += x * y
                    else: r[k - H] -= x * y
    return r
def gal_py(u, t):
    r = [0] * H
    for i, x in enumerate(u):
        if x:
            e = (i * t) % N
            if e < H: r[e] += x
            else: r[e - H] -= x
    return r
NORM = {}
def norm(u):
    u = tuple(u)
    if u not in NORM:
        p = list(u)
        for t in range(3, N, 2): p = mul_py(p, gal_py(list(u), t))
        NORM[u] = abs(p[0])
    return NORM[u]

colsets = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
cand = defaultdict(list); n_struct = 0
CH = 50000
for s in range(0, len(configs), CH):
    chunk = configs[s:s + CH]
    R1 = np.stack([LOC[c[0]] for c in chunk]); R2 = np.stack([LOC[c[1]] for c in chunk]); R3 = np.stack([LOC[c[2]] for c in chunk])
    mins = [det3(R1, R2, R3, cs) for cs in colsets]              # each (n, H)
    for idx in range(len(chunk)):
        vecs = [m[idx] for m in mins]
        nz = [v for v in vecs if np.any(v)]
        if not nz: n_struct += 1; continue
        g = 0
        for v in nz:
            g = math.gcd(g, norm(v.tolist()))
            if g == 1: break
        if g > 1:
            d = 2; gg = g
            while d * d <= gg:
                if gg % d == 0:
                    if d % N == 1: cand[d].append(s + idx)
                    while gg % d == 0: gg //= d
                d += 1
            if gg > 1 and gg % N == 1: cand[gg].append(s + idx)
print("characteristic-0 rank<=2 (structured) configurations:", n_struct)
print("candidate split primes (divide gcd of minor norms):", sorted(cand))

def roots16(p):
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), H, p) != 1)
    w = pow(g, (p - 1) // N, p); return w
def conf_vecs(c):
    R1, R2, R3 = (LOC[x][None] for x in c)
    return [det3(R1, R2, R3, cs)[0].tolist() for cs in colsets]
def field_level(vecs):
    # smallest j such that (all minors) times a common root of unity lie in Q(zeta_{2^j}): invariance under
    # Gal(Q(zeta_16)/Q(zeta_{2^j})) up to a common root of unity (checked on the stacked vector)
    flat = [v for v in vecs if any(v)]
    for j, gens in ((2, [5, 9, 13]), (3, [9])):
        ok = True
        for t in gens:
            found = False
            for s_ in range(N):
                rot = [gal_py(mono_list(s_), 1) for _ in [0]][0]
                if all(mul_py(gal_py(v, t), mono_list(s_)) == v for v in flat): found = True; break
            if not found: ok = False; break
        if ok: return j
    return 4
def mono_list(e): return mono_vec(e).tolist()

confirmed = {}
for p, idxs in sorted(cand.items()):
    w = roots16(p); levels = defaultdict(int); hit = 0
    pw = [pow(w, i, p) for i in range(H)]
    for idx in idxs:
        vecs = conf_vecs(configs[idx])
        for t in range(1, N, 2):
            wt = [pow(w, (i * t) % N, p) for i in range(H)]
            if all(sum(c * x for c, x in zip(v, wt)) % p == 0 for v in vecs):
                hit += 1; levels[field_level(vecs)] += 1; break
    if hit: confirmed[p] = (hit, dict(levels))
print("confirmed bad split primes (accident configurations, field levels):", confirmed)
