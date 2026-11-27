"""Euclidean geometry of power-of-two cyclotomics on the prize's minors.

(A) smooth norms: every difference zeta^a - zeta^b (a != b) of N-th roots of unity has norm a power of 2 (a {2}-unit).
(B) the concurrency integers alpha = det[[1, a+b, ab], [1, c+d, cd], [1, e+f, ef]] over triples of disjoint pairs of mu_N (the
    accident minors of round note sections 263-264): exact norms, their odd parts, split prime divisors; torus-model prediction
    log|N(alpha)| ~ (phi/2)(log L - gamma), L = l1 length of alpha's coefficient vector.
(C) accident frequency: for split primes p = 1 mod N in a range, the number of alpha (up to rotation) with p | N(alpha) against the
    glass prediction (#alpha) * phi(N) / p.
(D) unit reduction (CDPR): log-embedding of alpha (one coordinate per conjugate pair), projected off the log-unit lattice
    spanned by cyclotomic units (1 - zeta^t)/(1 - zeta) (t odd); rounding in that basis; spread of the reduced embedding for
    accident versus non-accident alpha.
usage: python3 euclid.py N pmax
"""
import sys, itertools, math, cmath
from collections import Counter
import numpy as np

N, PMAX = int(sys.argv[1]), int(sys.argv[2]); H = N // 2; PHI = H


def mono(e):
    e %= N; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def add(u, v): return [x + y for x, y in zip(u, v)]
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
        if a:
            r = add(r, [a * c for c in mono(i * t)])
    return r
def norm(u):
    p = u[:]
    for t in range(3, N, 2):
        p = mul(p, gal(u, t))
    return p[0]
def emb(u, t):                       # sigma_t(u) as a complex number
    z = cmath.exp(2j * math.pi * t / N)
    return sum(c * z ** i for i, c in enumerate(u))


def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True


def oddpart(n):
    n = abs(n)
    while n and n % 2 == 0: n //= 2
    return n


# (A) smooth norms of differences
twos = all(oddpart(norm(add(mono(0), [-c for c in mono(k)]))) == 1 for k in range(1, N))
print(f"N={N}: (A) every 1 - zeta^k (k = 1..N-1) has norm a power of 2: {twos}", flush=True)

# (B) concurrency integers
pairs = [(i, j) for i in range(N) for j in range(i + 1, N)]
def e1(i, j): return add(mono(i), mono(j))
def e2(i, j): return mono(i + j)
def det3(P, Q, R):
    rows = [[mono(0), e1(*P), e2(*P)], [mono(0), e1(*Q), e2(*Q)], [mono(0), e1(*R), e2(*R)]]
    d = [0] * H
    for perm, sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
        term = mul(mul(rows[0][perm[0]], rows[1][perm[1]]), rows[2][perm[2]])
        d = add(d, [sgn * c for c in term])
    return d

seen = set(); alphas = []
for P, Q, R in itertools.combinations(pairs, 3):
    if len({*P, *Q, *R}) < 6:
        continue
    key = min(tuple(sorted(tuple(sorted(((x + s) % N, (y + s) % N))) for x, y in (P, Q, R))) for s in range(N))
    if key in seen:
        continue
    seen.add(key)
    al = det3(P, Q, R)
    if any(al):
        alphas.append(al)
nm = [norm(a) for a in alphas]
L1 = [sum(abs(c) for c in a) for a in alphas]
logN = np.array([math.log(abs(x)) for x in nm]); pred = np.array([PHI / 2 * (math.log(l) - 0.5772) for l in L1])
print(f"  (B) {len(alphas)} nonzero concurrency integers (up to rotation); mean log|N| = {logN.mean():.2f}, torus prediction "
      f"mean = {pred.mean():.2f}; correlation(log|N|, prediction) = {np.corrcoef(logN, pred)[0, 1]:.2f}", flush=True)

# (C) accident frequency by split prime
split = [p for p in range(N + 1, PMAX, N) if isprime(p)]
cnt = Counter()
for x in nm:
    o = oddpart(x)
    for p in split:
        if o % p == 0:
            cnt[p] += 1
rows = [(p, cnt[p], round(len(alphas) * PHI / p, 2)) for p in split]
print(f"  (C) split primes p (count of alpha with p | N(alpha), glass prediction #alpha*phi/p): {rows}", flush=True)
tot = sum(c for _, c, _ in rows); exp = sum(e for _, _, e in rows)
print(f"      total over split primes < {PMAX}: observed {tot}, predicted {exp:.1f}", flush=True)

# (D) unit reduction in the log-unit lattice
ts = [t for t in range(1, N, 2) if t < H]                     # one embedding per conjugate pair
def logemb(u):
    return np.array([math.log(abs(emb(u, t))) for t in ts])
units = []
for t in range(3, H, 2):
    num = add(mono(0), [-c for c in mono(t)]); den = add(mono(0), [-c for c in mono(1)])
    units.append(np.array([math.log(abs(emb(num, s))) - math.log(abs(emb(den, s))) for s in ts]))
B = np.array(units)                                           # (rank) x (#ts)
G = B @ B.T
cond = np.linalg.cond(B @ B.T)
def reduce(v):
    c = v - v.mean()
    coef = np.linalg.solve(G, B @ c)
    k = np.round(coef)
    return c - k @ B
spread_acc, spread_non = [], []
for a, x in zip(alphas, nm):
    o = oddpart(x)
    acc = any(o % p == 0 for p in split)
    s = float(np.std(reduce(logemb(a))))
    (spread_acc if acc else spread_non).append(s)
print(f"  (D) log-unit lattice: rank {len(units)}, condition number of the Gram matrix {cond:.2f} (CDPR: near-orthogonal); "
      f"spread of unit-reduced log-embedding: accident alpha mean {np.mean(spread_acc) if spread_acc else float('nan'):.3f} "
      f"(n={len(spread_acc)}), non-accident mean {np.mean(spread_non):.3f} (n={len(spread_non)})", flush=True)
