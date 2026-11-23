"""§84 test: the accidental primes of fibre-size-2 pencils on mu_N are the split prime divisors of the norms of the
concurrency integers alpha = det[[1, a+b, ab], [1, c+d, cd], [1, e+f, ef]] over triples of disjoint pairs of mu_N.
Exact: alpha in Z[x]/(x^{N/2}+1) as an integer coefficient vector; N(alpha) = Res(Phi_N, alpha) computed exactly by
multiplying the Galois conjugates in Z[x]/(x^{N/2}+1) (Galois: x -> x^t, t odd) and reading the constant.
usage: python3 involution_norms.py N
"""
import sys, itertools
from collections import Counter

N = int(sys.argv[1]); H = N // 2

def mono(e):                      # x^e in Z[x]/(x^H + 1)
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
def gal(u, t):                    # x -> x^t
    r = [0] * H
    for i, a in enumerate(u):
        if a:
            m = mono(i * t); r = add(r, [a * c for c in m])
    return r
def norm(u):
    p = u[:]
    for t in range(3, N, 2):
        p = mul(p, gal(u, t))
    assert all(c == 0 for c in p[1:])
    return p[0]

def row(a, b): return [mono(0), add(mono(a), mono(b)), mono(a + b)]
def det3(R):
    (a, b, c), (d, e, f), (g, h, i) = R
    t1 = mul(a, add(mul(e, i), neg(mul(f, h))))
    t2 = mul(b, add(mul(d, i), neg(mul(f, g))))
    t3 = mul(c, add(mul(d, h), neg(mul(e, g))))
    return add(add(t1, neg(t2)), t3)

def factor(n):
    n = abs(n); f = Counter(); d = 2
    while d * d <= n:
        while n % d == 0: f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f

pairs = list(itertools.combinations(range(N), 2))
primes = Counter(); zero = 0; seen = set(); tot = 0
for P1, P2, P3 in itertools.combinations(pairs, 3):
    if len(set(P1) | set(P2) | set(P3)) < 6: continue
    if 0 not in P1 + P2 + P3: continue                 # rotation representative
    al = det3([row(*P1), row(*P2), row(*P3)])
    tot += 1
    if all(c == 0 for c in al): zero += 1; continue
    key = tuple(al)
    if key in seen: continue
    seen.add(key)
    for p in factor(norm(al)):
        primes[p] += 1
split = sorted(p for p in primes if p % N == 1)
print(f"N={N}: triples (rotation reps) {tot}, concurrent in char 0 {zero}, distinct nonzero alpha {len(seen)}")
print(f"  all prime divisors of norms: {sorted(primes)}")
print(f"  split primes (p = 1 mod {N}) dividing some norm: {split}")
