"""Bad primes of the fibre-size-2 stratum are norm divisors: the accidental primes are predicted exactly.

On mu_N (N = 16), three disjoint pairs {a,b}, {c,d}, {e,f} are fibres of one Moebius involution (a pencil of split
locators of degree 2 with 3 members) iff alpha = det[[1, a+b, ab], [1, c+d, cd], [1, e+f, ef]] = 0 (Fregier). Each alpha
lies in Z[zeta_16]. Accidental (mod p but not characteristic-0) pencils at a split prime p = 1 (mod 16) exist iff p divides
N(alpha) for some non-concurrent triple.

Claims checked exactly:
 1. Over all triples of disjoint pairs (rotation representatives), the split primes dividing some N(alpha) are exactly
    {17, 97, 113, 193}; no split divisor exceeds 193.
 2. The exhaustive pencil census (e = 2, t = 0) has accidental pencils (profile differs from characteristic 0) at
    p = 97, 113, 193 and at none of 241, 257, 337, 353, 401, 433, 449, 577, 641, 769, 1153, 65537.
    p = 113 was predicted by claim 1 before being tested (round note §263).
Runtime: about 2 seconds.
"""
import itertools
from collections import Counter, defaultdict
import numpy as np

N = 16; H = N // 2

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
    assert all(c == 0 for c in p[1:])
    return p[0]
def row(a, b): return [mono(0), add(mono(a), mono(b)), mono(a + b)]
def det3(R):
    (a, b, c), (d, e, f), (g, h, i) = R
    return add(add(mul(a, add(mul(e, i), neg(mul(f, h)))), neg(mul(b, add(mul(d, i), neg(mul(f, g)))))),
               mul(c, add(mul(d, h), neg(mul(e, g)))))
def split_divisors(n):
    n = abs(n); out = set(); d = 2
    while d * d <= n:
        while n % d == 0:
            if d % N == 1: out.add(d)
            n //= d
        d += 1
    if n > 1 and n % N == 1: out.add(n)
    return out

pairs = list(itertools.combinations(range(N), 2)); split = set(); seen = set()
for P1, P2, P3 in itertools.combinations(pairs, 3):
    if len(set(P1 + P2 + P3)) < 6 or 0 not in P1 + P2 + P3: continue
    al = det3([row(*P1), row(*P2), row(*P3)])
    if all(c == 0 for c in al) or tuple(al) in seen: continue
    seen.add(tuple(al)); split |= split_divisors(norm(al))
assert sorted(split) == [17, 97, 113, 193], sorted(split)
print("split primes dividing a concurrency norm:", sorted(split))

def root(p):
    for g in range(2, p):
        w = pow(g, (p - 1) // N, p)
        if pow(w, H, p) != 1: return w

def profile(p):
    """pencils of 2-subsets with t = 0: distinct pencils by number V of split members (orbit-weighted)."""
    w = root(p); dom = np.array([pow(w, i, p) for i in range(N)], dtype=np.int64)
    subs = list(itertools.combinations(range(N), 2)); n = len(subs)
    Ev = np.ones((n, N), dtype=np.int64)
    for i, s in enumerate(subs):
        for a in s: Ev[i] = Ev[i] * ((dom - dom[a]) % p) % p
    inv = np.zeros_like(Ev); nz = Ev != 0
    inv[nz] = np.array([pow(int(v), p - 2, p) for v in Ev[nz]], dtype=np.int64)
    bits = np.array([sum(1 << a for a in s) for s in subs]); sent = -1 - np.arange(N, dtype=np.int64)
    acc = defaultdict(float)
    for i in range(n):
        js = np.array([j for j in range(n) if j != i and not (bits[j] & bits[i])])
        R = np.where((Ev[i][None, :] != 0) & (Ev[js] != 0), Ev[i][None, :] * inv[js] % p, sent[None, :])
        S = np.sort(R, axis=1)
        start = np.ones(S.shape, dtype=bool); start[:, 1:] = S[:, 1:] != S[:, :-1]
        full = ((S[:, :-1] == S[:, 1:]) & start[:, :-1] & (S[:, :-1] >= 0)).sum(1)
        for v, c in zip(*np.unique(2 + full, return_counts=True)): acc[int(v)] += c
    return {v: round(c / (v * (v - 1)), 6) for v, c in acc.items()}

ref = profile(998244353)
assert ref == profile(2013265921)
bad, good = [], []
for p in (97, 113, 193, 241, 257, 337, 353, 401, 433, 449, 577, 641, 769, 1153, 65537):
    (bad if profile(p) != ref else good).append(p)
assert bad == [97, 113, 193], bad
print("accidental primes (census):", bad, "| clean:", good)
print("all claims hold")
