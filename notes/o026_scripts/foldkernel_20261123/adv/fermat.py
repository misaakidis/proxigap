"""Fermat delta with orthogonality: I(l) = sum_E delta(G_l(E)) = C(N,e) - sum_E G(E)^{p-1} in F_p (a = 2), versus the true
incidence count.  Shows the identity is exact but determines the count only mod p.
usage: python3 fermat.py N D p lines seed"""
import sys, itertools, random
from math import comb
N, D, p, L, S = map(int, sys.argv[1:6]); a = 2; e = D - a
rng = random.Random(S)
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1); w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]
def loc(E):
    c = [1]
    for i in E:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p; nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    return c
subs = list(itertools.combinations(range(N), e)); LC = [loc(E) for E in subs]
for t in range(L):
    su = [rng.randrange(p) for _ in range(D)]; sv = [rng.randrange(p) for _ in range(D)]
    true = 0; fsum = 0; ca = 0
    for c in LC:
        A = [sum(c[i] * su[r + i] for i in range(e + 1)) % p for r in range(a)]
        B = [sum(c[i] * sv[r + i] for i in range(e + 1)) % p for r in range(a)]
        if all(x == 0 for x in A + B):
            ca += 1; continue
        G = (A[0] * B[1] - A[1] * B[0]) % p
        true += (G == 0)
        fsum = (fsum + pow(G, p - 1, p)) % p
    fermat = (len(subs) - ca - fsum) % p
    print(f"line {t}: true incidence count {true}; Fermat-orthogonality value (mod {p}) {fermat}; true mod {p} = {true % p}; "
          f"agree: {fermat == true % p}; determines the count: {true < p}")
