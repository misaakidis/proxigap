"""L = 2 pencils at larger N: every Moebius involution sigma swapping two disjoint pairs of mu_N (first pair through 1,
by rotation), m(sigma) = #{x in mu_N : sigma(x) in mu_N} (membership by num^N == den^N, N a power of 2).
m = N iff sigma stabilizes mu_N (dihedral: x -> -x, x -> zeta/x). Accidental = m < N. A pencil of pairs has
V = 2 + (m - 4)/2 split members beyond its generators (pairs inside mu_N). Prediction: accidental max m bounded by
Stepanov / Corvaja-Zannier (~ N^{2/3}) when N < p^{3/4}; random model ~ 4 + O(N^5/p) in total.
usage: python3 involutions.py N p
"""
import sys
import numpy as np
from collections import Counter

N, p = int(sys.argv[1]), int(sys.argv[2])
assert (p - 1) % N == 0
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p)
dom = np.array([pow(w, i, p) for i in range(N)], dtype=np.int64)
k = N.bit_length() - 1


def powN(v):
    for _ in range(k):
        v = v * v % p
    return v


a = dom[0]
trip = [(b, c, d) for b in range(1, N) for c in range(1, N) for d in range(c + 1, N) if c != b and d != b]
T = np.array(trip, dtype=np.int64)
cnt = Counter(); best = []
for s in range(0, len(T), 20000):
    B, C, D = dom[T[s:s + 20000, 0]], dom[T[s:s + 20000, 1]], dom[T[s:s + 20000, 2]]
    gam = (a + B - C - D) % p
    alp = (a * B - C * D) % p
    bet = (gam * (a * B % p) - alp * ((a + B) % p)) % p
    X = dom[None, :]
    num = (alp[:, None] * X + bet[:, None]) % p
    den = (gam[:, None] * X - alp[:, None]) % p
    ok = (num != 0) & (den != 0) & (powN(num.copy()) == powN(den.copy()))
    m = ok.sum(1)
    for v, c in zip(*np.unique(m, return_counts=True)):
        cnt[int(v)] += int(c)
acc = {v: c for v, c in cnt.items() if v < N}
mx = max(acc) if acc else 0
print(f"N={N} p={p} p^(3/4)={p**0.75:.0f} N^(2/3)={N**(2/3):.1f} involution-triples={len(T)} m-distribution={dict(sorted(cnt.items()))} "
      f"max accidental m={mx}", flush=True)
