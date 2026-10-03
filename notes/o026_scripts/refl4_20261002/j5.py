# Exact 2-adic valuation of the five-point quantity  J = N2(u) N1(w) - N2(w) N1(u),
# N_k(f) = det[1, c, c^2, c^3, c^k f] over the five unpaired nodes, c = 2cos(2 theta), u = 2cos(theta), w = its octave conjugate.
# zhat = t^k, k = 1 mod 4 (t of order 2n): u = zhat + 1/zhat, w = i (zhat - 1/zhat), c = zhat^2 + zhat^-2.
import sys, itertools, random
import numpy as np
from math import comb
from collections import Counter
n = int(sys.argv[1])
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
ONE = T(0)
def det(M):
    m = len(M)
    if m == 1: return M[0][0]
    s = np.zeros(n, dtype=object)
    for j in range(m):
        minor = [row[:j] + row[j+1:] for row in M[1:]]
        term = mul(M[0][j], det(minor)); s = s + term if j % 2 == 0 else s - term
    return s
ks = [k for k in range(-n+1, n, 4) if True]          # k = 1 mod 4 in (-n, n): one representative per reflection pair
ks = [k for k in range(1 - 4*(n//4), n, 4) if -n < k < n]
def klein(k):   # Klein orbit of the pair +-k : c = 2cos(2 pi k / n) -> invariant under k -> k+n (mod 2n) i.e. the antipode
    return min(k % n, (-k) % n)
def J(kk):
    c = [T(2*k) + T(-2*k) for k in kk]; u = [T(k) + T(-k) for k in kk]; w = [mul(T(n//2), T(k) - T(-k)) for k in kk]
    def Nk(f, p):
        rows = []
        for i in range(5):
            c2 = mul(c[i], c[i]); c3 = mul(c2, c[i]); last = mul(c[i] if p == 1 else c2, f[i])
            rows.append([ONE, c[i], c2, c3, last])
        return det(rows)
    return mul(Nk(u, 2), Nk(w, 1)) - mul(Nk(w, 2), Nk(u, 1)), c
rng = random.Random(11); cnt = Counter(); ex = {}
if n == 32: confs = [c for c in itertools.combinations(ks, 5) if len({klein(k) for k in c}) == 5]
else:
    confs = []
    while len(confs) < int(sys.argv[2]):
        c = tuple(sorted(rng.sample(ks, 5)))
        if len({klein(k) for k in c}) == 5: confs.append(c)
for kk in confs:
    j, c = J(kk)
    vd = 0
    for a in range(5):
        for b_ in range(a+1, 5): vd += val(c[a] - c[b_])
    key = (val(j), vd); cnt[key] += 1; ex.setdefault(key, kk)
print("n", n, "configs", len(confs), " (v(J), v(Vandermonde)) : count  [example]")
for k, v in sorted(cnt.items(), key=lambda kv: (kv[0][0] is None, kv[0])): print("  ", k, ":", v, ex[k])
