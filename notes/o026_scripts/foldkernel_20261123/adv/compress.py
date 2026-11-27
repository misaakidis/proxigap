"""Compression test: descend accident minors through the 2-power cyclotomic tower by relative norms (the fold).

alpha in Z[x]/(x^H + 1) (H = N/2, x = zeta_N).  Fold: alpha -> alpha(x) * alpha(-x), an even polynomial = beta(x^2) with beta in
Z[y]/(y^{H/2} + 1), y = zeta_{N/2}.  Per level: degree d = H_level, coefficient l1 length, log2 of max and min conjugate size,
per-conjugate height log2|N|/d.  Conductor: the smallest level 2^s such that zeta^t * alpha lies in Z[zeta_{2^s}] for some t.
Minors: the concurrency integers of euclid.py (triples of disjoint pairs), split into accident (some split p < pmax divides the
norm) and non-accident.
usage: python3 compress.py N pmax sample
"""
import sys, itertools, math, cmath, random
import numpy as np
N, PMAX, SAMPLE = map(int, sys.argv[1:4]); H0 = N // 2


def mulmod(u, v, H):
    r = [0] * H
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                if b:
                    k = i + j
                    if k < H: r[k] += a * b
                    else: r[k - H] -= a * b
    return r


def fold(u):
    H = len(u)
    v = [c if i % 2 == 0 else -c for i, c in enumerate(u)]           # alpha(-x)
    w = mulmod(u, v, H)                                              # even polynomial
    assert all(w[i] == 0 for i in range(1, H, 2))
    return [w[2 * i] for i in range(H // 2)]


def conj_sizes(u):
    H = len(u); M = 2 * H
    out = []
    for t in range(1, M, 2):
        z = cmath.exp(2j * math.pi * t / M)
        out.append(abs(sum(c * z ** i for i, c in enumerate(u))))
    return out


def conductor(u):
    H = len(u); M = 2 * H
    best = M
    for t in range(M):                                               # multiply by zeta^t
        v = [0] * H
        for i, c in enumerate(u):
            if c:
                k = (i + t) % M
                if k < H: v[k] += c
                else: v[k - H] -= c
        s = 1
        while (M // (2 * s)) >= 1 and all(v[i] == 0 for i in range(H) if i % (2 * s) != 0) and 2 * s <= H:
            s *= 2
        best = min(best, M // s)
    return best


def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True


def mono(e, H):
    M = 2 * H; e %= M; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def add(u, v): return [a + b for a, b in zip(u, v)]
def det3(P, Q, R, H):
    e1 = lambda i, j: add(mono(i, H), mono(j, H)); e2 = lambda i, j: mono(i + j, H)
    rows = [[mono(0, H), e1(*P), e2(*P)], [mono(0, H), e1(*Q), e2(*Q)], [mono(0, H), e1(*R), e2(*R)]]
    d = [0] * H
    for perm, sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
        term = mulmod(mulmod(rows[0][perm[0]], rows[1][perm[1]], H), rows[2][perm[2]], H)
        d = add(d, [sgn * c for c in term])
    return d


rng = random.Random(1)
pairs = [(i, j) for i in range(N) for j in range(i + 1, N)]
split = [p for p in range(N + 1, PMAX, N) if isprime(p)]
acc, non = [], []
tries = 0
while (len(acc) < SAMPLE or len(non) < SAMPLE) and tries < 200000:
    tries += 1
    P, Q, R = rng.sample(pairs, 3)
    if len({*P, *Q, *R}) < 6:
        continue
    a = det3(P, Q, R, H0)
    if not any(a):
        continue
    chain = [a]
    while len(chain[-1]) > 1:
        chain.append(fold(chain[-1]))
    nrm = abs(chain[-1][0])
    odd = nrm
    while odd and odd % 2 == 0: odd //= 2
    is_acc = any(odd % p == 0 for p in split)
    (acc if is_acc else non).append((a, chain, nrm))


def profile(group):
    levels = len(group[0][1])
    rows = []
    for lv in range(levels):
        d = len(group[0][1][lv])
        L1 = np.mean([sum(abs(c) for c in g[1][lv]) for g in group])
        if d >= 1:
            szs = [conj_sizes(g[1][lv]) for g in group]
            mx = np.mean([math.log2(max(s)) for s in szs]); mn = np.mean([math.log2(max(min(s), 1e-300)) for s in szs])
        rows.append((d, round(math.log2(L1), 2), round(mx, 2), round(mn, 2)))
    return rows


for name, grp in (('accident', acc[:SAMPLE]), ('non-accident', non[:SAMPLE])):
    if not grp:
        print(f"  {name}: none"); continue
    cond = {}
    for g in grp:
        c = conductor(g[0]); cond[c] = cond.get(c, 0) + 1
    lognorm = np.mean([math.log2(g[2]) for g in grp])
    print(f"N={N} {name} minors ({len(grp)}): mean log2|N| = {lognorm:.2f}; conductor distribution {dict(sorted(cond.items()))}",
          flush=True)
    for d, l1, mx, mn in profile(grp):
        print(f"    level degree {d:3d}: log2 l1-length {l1:7.2f} | log2 max conj {mx:8.2f} | log2 min conj {mn:8.2f} | "
              f"spread {mx - mn:7.2f} | per-conjugate height log2|N|/d {lognorm / d:7.2f}", flush=True)
