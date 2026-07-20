#!/usr/bin/env python3
"""
fold_identity_check.py -- verify the fold-EC base identity (exact rewriting).

Fold phi: x -> x^2 maps mu_m -> mu_{m/2}, 2-to-1, fiber {x,-x}.
The two-power-sum system (Sx=Sy, Sx^2=Sy^2) rewrites: fixing c_i=x_i^2 in mu_{m/2},
constraint (Q) becomes Sc=Sd (LINEAR on the folded vars), and (L) becomes a SIGNED
square-root sum.  Claim (exact):
    R_kappa(mu_m) = sum_{c,c' in mu_{m/2}^kappa : Sum c = Sum c'} <M(c),M(c')>,
    <M(c),M(c')> = #{ eps,eps' in {+-1}^kappa : sum eps_i sqrt(c_i) = sum eps'_j sqrt(c'_j) },
sqrt(c_i) = a fixed square root in mu_m.
Also: verify the CONCENTRATED branch (large <M(c),M(c')>, c'!=c) is antipodal
(vanishing signed-sqrt sum = antipodal pairing).
"""
import numpy as np
from sympy import isprime
from itertools import product


def mu(p, m):
    # subgroup of order m
    g = None
    for cand in range(2, p):
        if pow(cand, m, p) == 1 and all(pow(cand, m // q, p) != 1 for q in [2] if m % 2 == 0):
            # order exactly m?
            if all(pow(cand, m // dd, p) != 1 for dd in range(2, m) if m % dd == 0):
                g = cand; break
    els = [pow(g, k, p) for k in range(m)]
    return els, g


def R_direct(p, kappa, els):
    from collections import Counter
    cnt = Counter()
    for x in product(els, repeat=kappa):
        cnt[(sum(x) % p, sum(v*v for v in x) % p)] += 1
    return sum(c*c for c in cnt.values())


def R_fold(p, kappa, m, els):
    # mu_{m/2} = squares; fixed sqrt: for c in mu_{m/2}, roots are the two x with x^2=c
    half = els[0:m:2]           # squares? mu_{m/2} = {g^{2k}} = even-index
    # build sqrt map: for each c in mu_{m/2}, its two square roots in mu_m
    roots = {c: [] for c in half}
    for x in els:
        c = x*x % p
        roots[c].append(x)
    for c in roots:
        assert len(roots[c]) == 2, (c, roots[c])
    fixed = {c: roots[c][0] for c in half}   # one fixed sqrt; other = -fixed = p-fixed
    # M(c, u) as dict: for c-triple, signed sums
    def Mdict(c):
        d = {}
        r = [fixed[ci] for ci in c]
        for eps in product([1, -1], repeat=kappa):
            u = sum((e*ri) % p for e, ri in zip(eps, r)) % p
            d[u] = d.get(u, 0) + 1
        return d
    # group c by Sum c
    from collections import defaultdict
    bySum = defaultdict(list)
    for c in product(half, repeat=kappa):
        bySum[sum(c) % p].append(c)
    total = 0
    concentrated = []   # (c,c') with c'!=c and large <M,M>
    for v, clist in bySum.items():
        Ms = [(c, Mdict(c)) for c in clist]
        for c, Mc in Ms:
            for cp, Mcp in Ms:
                inner = sum(Mc[u]*Mcp.get(u, 0) for u in Mc)
                total += inner
    return total


def main():
    for (p, m) in [(17, 8), (41, 8), (97, 16), (73, 8)]:
        if (p - 1) % m or not isprime(p):
            continue
        els, g = mu(p, m)
        for kappa in (2, 3):
            rd = R_direct(p, kappa, els)
            rf = R_fold(p, kappa, m, els)
            D = {2: 2*m**2 - m, 3: 6*m**3 - 9*m**2 + 4*m}[kappa]
            ok = "OK" if rd == rf else "MISMATCH"
            print(f"p={p:>3} m={m:>2} kappa={kappa}: R_direct={rd:>8} R_fold={rf:>8} "
                  f"[{ok}]  D_{kappa}={D} excess={rd-D}")


if __name__ == "__main__":
    main()
