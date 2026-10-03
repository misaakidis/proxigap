# General n1: the Galois-descended condition  G = Q2(y) Q1(y') + Q2(y') Q1(y) + 2(n1-1) Q1(y) Q1(y') = 0,
# y = s + 1/s, y' = i (s - 1/s) (the octave conjugate), s = t^k, k = 1 mod 4.  Exact 2-adic valuation of G.
import sys, itertools, random
import numpy as np
from math import comb
from collections import Counter
n = int(sys.argv[1]); n1 = int(sys.argv[2]); cnt_max = int(sys.argv[3]) if len(sys.argv) > 3 else None
SH = np.array([[comb(j, k) if k <= j else 0 for j in range(n)] for k in range(n)], dtype=object)
def val(a):
    d = SH.dot(a); best = None
    for k in range(n):
        if d[k] != 0:
            c = int(d[k]); w = k + n*((c & -c).bit_length()-1)
            if best is None or w < best: best = w
    return best
def T(k):
    k %= 2*n; r = np.zeros(n, dtype=object)
    if k < n: r[k] = 1
    else: r[k-n] = -1
    return r
def mul(a, c):
    r = np.zeros(2*n, dtype=object)
    for i in range(n):
        if a[i] != 0: r[i:i+n] += a[i]*c
    return r[:n] - r[n:]
ONE = T(0); ZERO = np.zeros(n, dtype=object); r2 = T(n//4) + T(-n//4); I = T(n//2)
def r2pow(k):
    p = ONE
    for _ in range(k): p = mul(p, r2)
    return p
R2P = [r2pow(k) for k in range(n1+1)]
def Qs(ys):
    e = [ONE]
    for y in ys: e = [e[0]] + [e[k] + mul(e[k-1], y) for k in range(1, len(e))] + [mul(e[-1], y)]
    e += [ZERO]*4
    Se = sum((mul(e[k], R2P[n1-1-k]) for k in range(0, n1, 2)), ZERO); So = sum((mul(e[k], R2P[n1-k]) for k in range(1, n1+1, 2)), ZERO)
    return mul(e[1], Se) - So, mul(e[3], Se) - mul(e[2], So)
ks = [k for k in range(1 - 4*(n//4), n, 4) if -n < k < n]
klein = lambda k: min(k % n, (-k) % n)
rng = random.Random(21)
if cnt_max is None: confs = [c for c in itertools.combinations(ks, n1) if len({klein(k) for k in c}) == n1]
else:
    confs = set()
    while len(confs) < cnt_max:
        c = tuple(sorted(rng.sample(ks, n1)))
        if len({klein(k) for k in c}) == n1: confs.add(c)
    confs = sorted(confs)
cnt = Counter(); ex = {}
for kk in confs:
    y = [T(k) + T(-k) for k in kk]; yp = [mul(I, T(k) - T(-k)) for k in kk]
    Q1, Q2 = Qs(y); Q1p, Q2p = Qs(yp)
    G = mul(Q2, Q1p) + mul(Q2p, Q1) + 2*(n1-1)*mul(Q1, Q1p)
    vs = 0
    for a in range(n1):
        for b in range(a+1, n1): vs += val(T(kk[a]) - T(kk[b]))
    key = (val(G), val(Q1), val(Q1p), vs); cnt[key] += 1; ex.setdefault(key, kk)
print(f"n = {n}, n1 = {n1}: {len(confs)} configurations.  (v(G), v(Q1), v(Q1'), v(Vandermonde of the points)) : count")
for k, v in sorted(cnt.items(), key=lambda kv: (kv[0][0] is None, kv[0])): print("  ", k, ":", v, "  v(G) - v(Vd) =", None if k[0] is None else k[0]-k[3])
