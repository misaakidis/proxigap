"""Law line under attack: inside the law subspace of (R, M, j0) force k pair-free incidences (random supports, random
challenges); classify every bad challenge: law family / forced / other; and level (coset depth)."""
import sys, random
from math import comb
exec(open("birth.py").read().split('print(f"(N,M,a,q,rho)')[0])
import numpy as np
TRIALS = LINES
def law_basis(R):
    Rc = locator(R); Lm = D - rho
    params = [("s", i) for i in range(rho)] + [("t", m) for m in range(Lm) if m % Mg == J0 % Mg]
    cols = []
    for kind, idx in params:
        t = [0] * Lm; s = [0] * D
        if kind == "s": s[idx] = 1
        else: t[idx] = 1
        for m in range(Lm):
            acc = sum(Rc[l] * s[m + l] for l in range(rho)) % p
            s[m + rho] = (t[m] - acc) % p
        cols.append(s)
    return [list(c) for c in zip(*cols)]          # D x dimLaw
def Kmat(E):
    lc = locator(subs[E] if isinstance(E, int) else E)
    M_ = [[0] * D for _ in range(a)]
    for r in range(a):
        for i in range(e + 1): M_[r][r + i] = lc[i]
    return M_
def ns_(rows, nc):
    Mx = [list(map(int, r)) for r in rows]; rk = 0; piv = []
    for c in range(nc):
        q_ = next((i for i in range(rk, len(Mx)) if Mx[i][c] % p), None)
        if q_ is None: continue
        Mx[rk], Mx[q_] = Mx[q_], Mx[rk]; inv = pow(Mx[rk][c], -1, p); Mx[rk] = [v * inv % p for v in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][c] % p:
                f = Mx[i][c]; Mx[i] = [(Mx[i][j] - f * Mx[rk][j]) % p for j in range(nc)]
        piv.append(c); rk += 1
    out = []
    for fc in [c for c in range(nc) if c not in piv]:
        v = [0] * nc; v[fc] = 1
        for r, pc in zip(Mx[:rk], piv): v[pc] = (-r[fc]) % p
        out.append(v)
    return out
def matmul(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) % p for j in range(len(Y[0]))] for i in range(len(X))]
pairfree = [k for k, S in enumerate(subs) if not any(((x + N // 2) % N) in S for x in S)]
print(f"(N,M,a,q,rho)=({N},{Mg},{a},{q},{rho}) e={e} D={D}; pair-free supports {len(pairfree)}")
for tr in range(TRIALS):
    R = tuple(sorted(rng.sample(range(N), rho))); A = law_basis(R); dl = len(A[0])
    kmax = (2 * dl - 1) // a
    for k in sorted({kmax, max(kmax - 1, 0)}):
        targets = [(rng.choice(pairfree), rng.randrange(1, p)) for _ in range(k)]
        rows = []
        for E, lam in targets:
            KA = matmul(Kmat(E), A)
            for r in range(a): rows.append(KA[r] + [(lam * x) % p for x in KA[r]])
        ns = ns_(rows, 2 * dl) if rows else [[int(i == j) for j in range(2 * dl)] for i in range(2 * dl)]
        if not ns: print(f"  trial {tr} k={k}: no line"); continue
        cf = [rng.randrange(p) for _ in ns]; theta = [sum(c * v[i] for c, v in zip(cf, ns)) % p for i in range(2 * dl)]
        su = [sum(A[d][j] * theta[j] for j in range(dl)) % p for d in range(D)]
        sv = [sum(A[d][j] * theta[dl + j] for j in range(dl)) % p for d in range(D)]
        b = bad(su, sv)
        if b is None: print(f"  trial {tr} k={k}: CA"); continue
        forced = {lam for _, lam in targets}
        law = forc = other = 0; lev_other = {}
        for lam, ks in b.items():
            if any(is_pin(subs[kk], R) for kk in ks): law += 1
            elif lam in forced: forc += 1
            else:
                other += 1; L_ = max(depth(subs[kk]) for kk in ks); lev_other[L_] = lev_other.get(L_, 0) + 1
        pred = comb(step - len({i % step for i in R}), q)
        print(f"  trial {tr}: dimLaw {dl}, forced k={k}: challenges {len(b)} = law {law} (pred {pred}) + forced {forc} + other {other} {lev_other}")
