"""THE GAMMA-IMAGE, AT THE PRIZE'S OWN SHAPE.

R361-A: a monomial pencil's bad set is the image of an ADDRESS MAP on a VANISHING LOCUS.
In complement coordinates T = S^c (|T| = m = n - s0), the pencil (x^{s0+j-1}, x^{s0-2}) has

        family   F_j = { T : e_j(T) = 0 }          (h_j(S) = 0, R320 complement identity)
        gamma    Phi(T) = (-1)^j e_{j+1}(T)        (= -h_{j+1}(S), hook Schur s_{(j,1)} on F_j)

Phi is EQUIVARIANT of weight j+1 for the rotation action T -> zeta.T, so the image is a union
of mu_{n/g}-cosets, g = gcd(j+1, n), plus possibly {0}.  Hence  |image| ~ |F_j| / (g * D).

CRUCIAL: R362/R363 measured at m = n/2 (rate (n/2-2)/n).  The prize has k = 128, s0 = 130,
so m = n/2 - 2 and rate EXACTLY 1/2 -- and then j+1 = m/2+1 = n/4, so g = n/4 exactly
cancels the (n/4) family gain.  This run uses the prize's shape.
"""
import itertools, sys
from math import comb, log2, gcd
import numpy as np
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

def orbits_of_sets(fam, n):
    """mu_n-rotation orbits of a family of index-subsets of Z/n."""
    seen, sizes = set(), []
    for T in fam:
        if T in seen: continue
        orb = {tuple(sorted((t + r) % n for t in T)) for r in range(n)}
        seen |= orb; sizes.append(len(orb))
    return sizes

def orbits_of_values(img, mu, p):
    """mu-cosets covered by a set of field values; returns (#orbits, exact, has_zero)."""
    rest = set(img); has0 = 0 in rest; rest.discard(0)
    cnt, exact = 0, True
    while rest:
        v = next(iter(rest)); orb = {v * u % p for u in mu}
        if not orb <= rest: exact = False
        rest -= orb; cnt += 1
    return cnt, exact, has0

import os
NS = [int(a) for a in sys.argv[1:]] or [12, 16, 20, 24]
JS = [int(x) for x in os.environ.get('JS', '').split(',') if x]   # restrict j's for big n
for n in NS:
    s0 = n // 2 + 2; m = n - s0; k = s0 - 2                 # rate k/n = 1/2 EXACTLY, rung a = 2
    p = find_p(n, 10**6); L = np.array(domain(n, p), dtype=np.int64)
    JJ = JS or list(range(1, m))
    fam = {j: [] for j in JJ}; img = {j: set() for j in JJ}
    it = itertools.combinations(range(n), m)
    while True:
        batch = list(itertools.islice(it, 200000))
        if not batch: break
        V = L[np.array(batch, dtype=np.int64)]
        e = np.zeros((len(batch), m + 1), dtype=np.int64); e[:, 0] = 1
        for t in range(m):
            x = V[:, t][:, None]; e[:, 1:] = (e[:, 1:] + x * e[:, :-1]) % p
        for j in JJ:
            for h in np.nonzero(e[:, j] == 0)[0]:
                fam[j].append(batch[h]); img[j].add(int(((-1) ** j * e[h, j + 1]) % p))
        del V, e
    print(f"\n=== n = {n}   s0 = {s0}  k = {k}  (rate {k}/{n} = 1/2)   m = |T| = {m}   "
          f"delta = {m}/{n}   crystal C({n//2},{m//2}) = {comb(n//2, m//2)} ===")
    print(f"{'j':>3} {'w=j+1':>6} {'g':>3} {'grain':>6} | {'|F_j|':>8} {'orbF':>6} | "
          f"{'|image|':>8} {'orbI':>6} {'exact':>6} {'0?':>3} | {'D':>5} {'bits vs crystal':>16}")
    cry = comb(n // 2, m // 2)
    best = (0, None)
    for j in JJ:
        if not fam[j]: continue
        w = j + 1; g = gcd(w, n); grain = n // g
        mu = sorted({int(pow(int(x), w, p)) for x in L})
        oc, exact, has0 = orbits_of_values(img[j], mu, p)
        sizes = orbits_of_sets(fam[j], n)
        D = (len(sizes) / oc) if oc else float('nan')
        b = log2(len(img[j]) / cry)
        tag = '  <== MIDDLE' if j == m // 2 else ('  <== antipodal' if j == 1 else '')
        print(f"{j:>3} {w:>6} {g:>3} {grain:>6} | {len(fam[j]):>8} {len(sizes):>6} | "
              f"{len(img[j]):>8} {oc:>6} {str(exact):>6} {str(has0):>3} | {D:>5.2f} {b:>16.2f}{tag}")
        if len(img[j]) > best[0]: best = (len(img[j]), j)
    print(f"    argmax_j |image| = j = {best[1]}  with {best[0]}   "
          f"(middle j = {m//2}: {len(img[m//2]) if m//2 in img else '-'}, "
          f"antipodal j = 1: {len(img[1])})   "
          f"gap middle-vs-antipodal = {log2(len(img[m//2])/len(img[1])):.2f} bits")
    sys.stdout.flush()
