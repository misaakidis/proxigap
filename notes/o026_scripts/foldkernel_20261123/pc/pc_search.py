"""Projective census test (§51/§55) at a horizon: RS[F_p, mu_N, N-D], excess a, e = D - a. Exact distinct bad
challenges (non-CA) for structured line families: u = x^i (1 + c x^m) , v = x^j (1 + c' x^m') and sums of monomials.
PC predicts max <= C(N/M + 1, D/M - 1) for a = M + 1.
usage: python3 pc_search.py N D a p
"""
import sys, itertools, random
import numpy as np
from math import comb

N, D, a, p = map(int, sys.argv[1:5])
e = D - a
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]
subs = list(itertools.combinations(range(N), e))
L = np.zeros((len(subs), e + 1), dtype=np.int64)
for k, E in enumerate(subs):
    c = [1]
    for i in E:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p
            nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    L[k] = c


def syn(word):
    return [sum(word[i] * pow(dom[i], j, p) for i in range(N)) % p for j in range(1, D + 1)]


def moments(s):
    out = np.zeros((len(subs), a), dtype=np.int64)
    for r in range(a):
        acc = np.zeros(len(subs), dtype=np.int64)
        for i in range(e + 1):
            acc = (acc + L[:, i] * s[r + i]) % p
        out[:, r] = acc
    return out


def inv(v):
    r = np.ones_like(v); b = v.copy(); ex = p - 2
    while ex:
        if ex & 1: r = r * b % p
        b = b * b % p; ex >>= 1
    return r


def bad_count(u, v):
    A, B = moments(syn(u)), moments(syn(v))
    ca = np.all(A == 0, axis=1) & np.all(B == 0, axis=1)
    if ca.any():
        return None
    ok = np.ones(len(subs), dtype=bool)
    for r1 in range(a):
        for r2 in range(r1 + 1, a):
            ok &= (A[:, r1] * B[:, r2] - A[:, r2] * B[:, r1]) % p == 0
    zs = set()
    idx = np.where(ok)[0]
    for k in idx:
        rr = next((r for r in range(a) if B[k, r]), None)
        zs.add('inf' if rr is None else int((-A[k, rr] * pow(int(B[k, rr]), p - 2, p)) % p))
    return len(zs)


M = 1 << (a - 1).bit_length() - 1
pc = comb(N // M + 1, D // M - 1)
print(f"N={N} D={D} a={a} e={e} p={p} M={M}: PC bound C({N//M+1},{D//M-1})={pc}, clique C({N//M},{D//M-1})={comb(N//M, D//M-1)}", flush=True)
rng = random.Random(55)
best = (0, None)
cands = []
X = dom
for i in range(N):
    for j in range(N):
        if i == j: continue
        for m in (1, 2, 4):
            for c in [0] + [dom[t] for t in range(0, N, 2)]:
                cands.append(([pow(x, i, p) * (1 + c * pow(x, m, p)) % p for x in X],
                              [pow(x, j, p) * (1 + c * pow(x, m, p)) % p for x in X], ('mono*pt', i, j, m, c)))
for _ in range(600):
    terms_u = rng.sample(range(N), rng.randint(1, 3)); terms_v = rng.sample(range(N), rng.randint(1, 3))
    cu = [rng.randrange(1, p) for _ in terms_u]; cv = [rng.randrange(1, p) for _ in terms_v]
    cands.append(([sum(cc * pow(x, t, p) for cc, t in zip(cu, terms_u)) % p for x in X],
                  [sum(cc * pow(x, t, p) for cc, t in zip(cv, terms_v)) % p for x in X], ('sparse', terms_u, terms_v)))
hist = {}
for u, v, tag in cands:
    b = bad_count(u, v)
    if b is None:
        continue
    hist[b] = hist.get(b, 0) + 1
    if b > best[0]:
        best = (b, tag)
print(f"lines tested={len(cands)} max distinct bad={best[0]} by {best[1]}; top of histogram {sorted(hist.items())[-6:]}", flush=True)
