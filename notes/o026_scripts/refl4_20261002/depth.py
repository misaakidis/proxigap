# Exact 2-adic depth of the one remaining equation of the reflection case at level 4 (theta = 0, s = -1, |E| = N-2).
# Ring Z[t]/(t^n+1), t of order 2n; polygon = even powers of t; x = t^4; uniformiser u = t-1, v(u) = 1, v(2) = n.
# v(sum_k d_k u^k) = min_k (k + n v_2(d_k)).
import sys, itertools, pickle
import numpy as np
from math import comb
n = int(sys.argv[1]); N = n//2; M = 4; npr = n//M; b = N-2; k0 = 1 + npr
SH = np.array([[comb(j, k) if k <= j else 0 for j in range(n)] for k in range(n)], dtype=object)   # t^j = sum_k C(j,k) u^k
def val(a):
    d = SH.dot(np.array([int(v) for v in a], dtype=object)); best = None
    for k in range(n):
        if d[k] != 0:
            c = int(d[k]); v2 = (c & -c).bit_length()-1; w = k + n*v2
            if best is None or w < best: best = w
    return best
def mul(a, c):
    r = np.convolve(a, c); out = r[:n].copy(); out[:len(r)-n] -= r[n:]; return out
def shift(a, k):   # multiply by t^k
    k %= 2*n; s = 1
    if k >= n: k -= n; s = -1
    out = np.empty(n, dtype=np.int64); out[k:] = a[:n-k]; out[:k] = -a[n-k:]; return s*out
pairs = []; seen = set()
for a in range(n):
    if a in seen: continue
    c = (k0-a) % n; seen |= {a, c}; pairs.append((a, c))
def D_of(E):
    V = np.zeros((len(E)+1, n), dtype=np.int64); V[0, 0] = 1; deg = 0
    for a in E:
        new = np.zeros_like(V); new[1:deg+2] += V[:deg+1]
        for k in range(deg+1): new[k] -= shift(V[k], 2*a)
        V = new; deg += 1
    def Lam(q):
        s = np.zeros(n, dtype=np.int64)
        for i in range(npr):
            if q+4*i <= deg: s += shift(V[q+4*i], 4*i)
        return s
    iox = np.zeros(n, dtype=np.int64); iox[0] = 0
    iox = shift(np.eye(1, n, 0, dtype=np.int64)[0], 4*(npr//2) - 4)       # iota/x = x^{n'/2 - 1}
    T1 = mul(Lam(3), V[2] + iox); T2 = mul(Lam(2), V[3])
    return T1, T2
if __name__ == "__main__":
    out = []
    gen = itertools.combinations(range(N), b//2) if len(sys.argv) < 3 else None
    if gen is None:
        import random; rng = random.Random(7); gen = (tuple(sorted(rng.sample(range(N), b//2))) for _ in range(int(sys.argv[2])))
    for S in gen:
        E = [p for i in S for p in pairs[i]]; T1, T2 = D_of(E)
        out.append((tuple(sorted(E)), val(T1), val(T2), val(T1-T2)))
    pickle.dump((n, pairs, out), open(f"depth{n}.pkl", "wb"))
    from collections import Counter
    print(Counter((r[1], r[2], r[3]) for r in out))
