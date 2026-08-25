# R525 — the incidence theorem: bad challenges = the ratio image (equality), exactly.
# rank M(S) = 0  <=> line contained in W_S  <=> correlated agreement on S
# rank M(S) = 1 (lam(f1) != 0) <=> exactly one bad challenge, gamma_S = -lam_i(f0)/lam_i(f1)
# Verified against brute force; monomial pair reproduces gap e_1..e_{a-1}=0, cert = ±e_a(T),
# and at the corner (|T| = a) the admissible T are exactly the mu_a-cosets (n/a challenges).
from itertools import combinations
p = 97
def inv(x): return pow(x, p-2, p)
def nullspace(rows, ncols):
    M = [r[:] for r in rows]; piv = {}; r = 0
    for c in range(ncols):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        iv = inv(M[r][c]); M[r] = [x*iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        piv[c] = r; r += 1
    basis = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [0]*ncols; v[fc] = 1
        for c, ri in piv.items(): v[c] = (-M[ri][fc]) % p
        basis.append(v)
    return basis
def e_sym(T, j):
    acc = [1] + [0]*len(T)
    for t in T:
        for i in range(len(T), 0, -1): acc[i] = (acc[i] + t*acc[i-1]) % p
    return acc[j] % p
n, k = 16, 8
g = pow(5, 6, p); D = [pow(g, j, p) for j in range(n)]
import random; random.seed(11)
for a in (2, 4):
    sz = k + a
    duals = {S: nullspace([[pow(D[x], j, p) for x in S] for j in range(k)], sz)
             for S in combinations(range(n), sz)}
    def lam(S, f): return [sum(m*f[x] for m, x in zip(mu, S)) % p for mu in duals[S]]
    for trial in range(2):
        f0 = [random.randrange(p) for _ in range(n)]; f1 = [random.randrange(p) for _ in range(n)]
        ratios, r1 = set(), 0
        for S in duals:
            L0, L1 = lam(S, f0), lam(S, f1)
            if not any((L0[i]*L1[j]-L0[j]*L1[i]) % p for i in range(a) for j in range(a)) and any(v % p for v in L1):
                i = next(i for i in range(a) if L1[i] % p)
                ratios.add((-L0[i]*inv(L1[i])) % p); r1 += 1
        brute = {gm for gm in range(p)
                 if any(all(v == 0 for v in lam(S, [(f0[x]+gm*f1[x]) % p for x in range(n)])) for S in duals)}
        print(f"a={a} trial{trial}: rank1 sets={r1} -> ratios={len(ratios)}  brute={len(brute)}  EQUAL={brute==ratios}  fibre={r1/max(1,len(ratios)):.1f}")
    f1 = [pow(x, k, p) for x in D]; f0 = [pow(x, k+a, p) for x in D]
    adm, gaps, certs, cert_ok = [], set(), set(), True
    for S in duals:
        T = [D[x] for x in range(n) if x not in S]
        L0, L1 = lam(S, f0), lam(S, f1)
        if not any((L0[i]*L1[j]-L0[j]*L1[i]) % p for i in range(a) for j in range(a)) and any(v % p for v in L1):
            i = next(i for i in range(a) if L1[i] % p)
            gam = (-L0[i]*inv(L1[i])) % p
            adm.append((S, T)); gaps.add(tuple(e_sym(T, j) for j in range(1, a))); certs.add(gam)
            if gam not in (e_sym(T, a), (-e_sym(T, a)) % p): cert_ok = False
    coset = all(sorted(T) == sorted([T[0]*pow(g, n//a*i, p) % p for i in range(a)]) for _, T in adm) if a == 4 else None
    print(f"a={a} MONOMIAL: admissible={len(adm)}  gap always 0: {gaps=={(0,)*(a-1)}}  cert=±e_{a}(T): {cert_ok}  "
          f"challenges={len(certs)}  |T|={n-k-a}" + (f"  T = mu_{a}-cosets: {coset}" if coset is not None else ""))
