"""Dual pencil at degree 2: involutions of P^1 pairing points of mu_N (scroll note, section 25).  Exact.

Through two disjoint pairs of mu_N there is one involution sigma; count all pairs {x, sigma x} inside mu_N.
Dihedral involutions are x -> -x and x -> zeta^j / x, the involutions of the stabiliser of mu_N in PGL_2.
Claims asserted:
  [T] characteristic 0 (two 31-bit primes): dihedral involutions pair N/2 or N/2 - 1 pairs; every other involution
      pairs 2 (generic) or 3, never 4:  N = 16: 3408 and 1632;  N = 32: 84000 and 20160.
  [T] accidents (extra pairs mod p on non-dihedral involutions): N = 16: 1008 at p = 97, 96 at p = 193, none at
      p = 257 and 4001;  N = 32: present at p = 97, 193, 257 (up to 7 extra pairs), none at p = 4001.
Runtime: about 30 seconds.
"""
import itertools, sys
from collections import Counter
def census(N, p):
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]; S = set(X); out = {}
    pairs = list(itertools.combinations(range(N), 2))
    for (i, j), (k, l) in itertools.combinations(pairs, 2):
        if len({i, j, k, l}) < 4: continue
        a, b, c, d = X[i], X[j], X[k], X[l]
        u = ((a + b) % p, 1, -a * b % p); v = ((c + d) % p, 1, -c * d % p)
        al = (u[1] * v[2] - u[2] * v[1]) % p; be = (u[2] * v[0] - u[0] * v[2]) % p; ga = (u[0] * v[1] - u[1] * v[0]) % p
        if (al * al + be * ga) % p == 0: continue                      # degenerate
        m = 0; img = []
        for t, x in enumerate(X):
            den = (ga * x - al) % p
            if den == 0: continue
            y = (al * x + be) * pow(den, -1, p) % p
            if y in S and y != x: m += 1
        dihedral = (ga == 0 and be == 0) or (al == 0)                   # x -> -x, or x -> (be/ga)/x
        out[(i, j, k, l)] = (m // 2, dihedral)
    return out
if __name__ == "__main__":
    want0 = {16: {(2, False): 3408, (3, False): 1632, (7, True): 168, (8, True): 252}, 32: {(2, False): 84000, (3, False): 20160, (15, True): 1680, (16, True): 2040}}
    acc = {}
    for N in (16, 32):
        bigs = [q for q in range(2**31 - 1, 2**31 - 400000, -2) if q % N == 1 and all(q % r for r in range(3, 47000, 2))][:2]
        c0a, c0b = census(N, bigs[0]), census(N, bigs[1])
        c0 = {key: (min(c0a[key][0], c0b[key][0]), c0a[key][1]) for key in c0a if key in c0b}
        h0 = dict(Counter(c0.values())); print(f"N={N} characteristic 0: (pairs, dihedral) -> count {dict(sorted(h0.items()))}"); assert h0 == want0[N]
        for p in (97, 193, 257, 4001):
            cp = census(N, p); h = Counter()
            for key, (m, dih) in cp.items():
                if key in c0 and not dih and m > c0[key][0]: h[m - c0[key][0]] += 1
            acc[(N, p)] = sum(h.values()); print(f"   p={p:<5} extra pairs on non-dihedral involutions -> count {dict(sorted(h.items()))}")
    assert (acc[(16, 97)], acc[(16, 193)], acc[(16, 257)], acc[(16, 4001)], acc[(32, 4001)]) == (1008, 96, 0, 0, 0) and acc[(32, 257)] > 0
    print("PASS")
