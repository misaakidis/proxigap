#!/usr/bin/env python3
r"""THE DEFECT DEPTH: the real structure of the accident primes.

THREE ARITHMETIC HYPOTHESES DIED (accident_primes_20260813): small registration
index d(p), low NAF weight, and the Proth cofactor all FAILED to predict excess,
and two of them ran BACKWARDS (structured primes are RIGID: d = 1 gives ratio
0.000 exactly).  So the accident structure is not a prime family.

THE LATTICE ALTERNATIVE.  asym(p) is the weighted count of points of the
syndrome lattice L(p) = {w in Z^16 : sum w_c zeta_32^c in p} inside the box
{0,+-1}^16.  Lattice theory says excess box points come from a DENSE LOW-RANK
SUBLATTICE, i.e. from short vectors.  So define the

    DEFECT DEPTH  s_min(p) := min{ |supp w| : w in {0,+-1}^16 \ 0, p | N(alpha_w) }

-- the smallest support that can host an accident at p.  Equivalently: p first
appears as a divisor of the norm of an s-term ternary cyclotomic integer.  This
is an intrinsic, Galois-invariant, and completely enumerable invariant: the
accident primes at depth s are EXACTLY the prime divisors of the finite set of
s-term ternary norms.

PRE-REGISTERED: (i) s_min >= 3 always (2-term norms are powers of 2: the
Vandermonde/W1 floor, so no odd p can appear); (ii) excess ratio DECREASES
monotonically in s_min -- shallow defects mean more box points; (iii) the
rigid primes (ratio ~ 0) are those with the DEEPEST s_min in range.
"""
import math
from itertools import combinations, product
from collections import Counter, defaultdict

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def census(p, n=32):
    w = pow(primitive_root(p), (p - 1) // n, p)
    dom = np.array([pow(w, e, p) for e in range(n)], dtype=np.int64)
    lo = np.zeros(1, dtype=np.int64)
    for x in dom[:16]:
        lo = np.concatenate([lo, (lo + x) % p])
    hi = np.zeros(1, dtype=np.int64)
    for x in dom[16:]:
        hi = np.concatenate([hi, (hi + x) % p])
    tab = np.bincount(lo, minlength=p)
    return int(tab[(p - hi) % p].sum()) - 65536


def main():
    SMAX = 6
    zc = np.exp(2j * np.pi * np.arange(16) / 32.0)     # zeta_32^c, c = 0..15
    emb = np.array([[np.exp(2j * np.pi * (t * c) / 32.0) for c in range(16)]
                    for t in range(1, 32, 2)])          # 16 x 16 embeddings

    print("=" * 104)
    print(f"(A) THE s-TERM TERNARY NORM CATALOGUE, s = 2..{SMAX}"
          f"  (alpha = sum over supp of +-zeta_32^c)")
    print("=" * 104)
    from itertools import combinations, product
    norms_by_s = {}
    for s in range(2, SMAX + 1):
        vecs = []
        for supp in combinations(range(16), s):
            base = np.zeros((1, 16))
            for signs in product((1, -1), repeat=s - 1):
                v = np.zeros(16)
                v[supp[0]] = 1                       # fix first sign (+-w same norm)
                for j, sg in enumerate(signs):
                    v[supp[j + 1]] = sg
                vecs.append(v)
        V = np.array(vecs)
        vals = V @ emb.T                              # (#vecs, 16) complex
        N = np.rint(np.abs(np.prod(vals, axis=1))).astype(np.int64)
        norms_by_s[s] = N
        odd = N[N > 0].copy()
        while np.any(odd % 2 == 0):
            odd = np.where(odd % 2 == 0, odd // 2, odd)
        print(f"    s = {s}: {len(N):>8,} vectors;  norms:"
              f" min {N.min():>10,}  median {int(np.median(N)):>10,}"
              f"  max {N.max():>12,};  all even: "
              f"{'YES' if np.all(N[N > 0] % 2 == 0) else 'no':>3}"
              f";  max odd part {odd.max():>10,}"
              f"  (odd part > 1 for {100 * np.mean(odd > 1):>5.1f}% of vectors)")

    lo_p, hi_p = 1000, 200000
    sieve = bytearray([1]) * (hi_p + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(hi_p ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    primes = [q for q in range(lo_p, hi_p) if sieve[q] and q % 32 == 1]

    smin = {}
    for s in range(2, SMAX + 1):
        N = norms_by_s[s]
        Nn = N[N > 0]
        for p in primes:
            if p in smin:
                continue
            if np.any(Nn % p == 0):
                smin[p] = s

    print("\n" + "=" * 104)
    print("(B) DEFECT DEPTH vs EXCESS: the correlation the arithmetic"
          " hypotheses failed to find")
    print("=" * 104)
    rows = []
    for p in primes:
        a = census(p)
        ann = (2.0 ** 32 - 2 ** 16) / p
        rows.append((p, a / ann, smin.get(p, SMAX + 1)))
    print(f"    {'depth s_min':>12} {'#p':>6} {'mean ratio':>11} {'median':>9}"
          f" {'min':>8} {'max':>8}")
    for s in range(2, SMAX + 2):
        v = sorted(r for _, r, sm in rows if sm == s)
        if not v:
            continue
        lbl = f"{s}" if s <= SMAX else f"> {SMAX}"
        print(f"    {lbl:>12} {len(v):>6} {sum(v) / len(v):>11.4f}"
              f" {v[len(v) // 2]:>9.4f} {v[0]:>8.4f} {v[-1]:>8.4f}")
    xs = np.array([sm for _, _, sm in rows], float)
    ys = np.array([r for _, r, _ in rows], float)
    print(f"\n  Pearson corr(s_min, ratio) = {np.corrcoef(xs, ys)[0, 1]:+.4f}"
          f"   (pre-registered: negative)")
    print(f"  Spearman-ish (rank) corr ="
          f" {np.corrcoef(np.argsort(np.argsort(xs)), np.argsort(np.argsort(ys)))[0, 1]:+.4f}")

    print("\n" + "=" * 104)
    print("(C) WHERE IT LIVES ON THE CRYSTAL: the supports of the shallowest"
          " defects")
    print("=" * 104)
    print(f"  for the shallowest primes, the minimal-support witnesses and"
          f" their gap structure in the class index Z/16:")
    shallow = sorted([r for r in rows if r[2] <= 4], key=lambda x: -x[1])[:6]
    for p, ratio, sm in shallow:
        N = norms_by_s[sm]
        idx = np.nonzero(N % p == 0)[0]
        wits = []
        k = 0
        for supp in combinations(range(16), sm):
            for signs in product((1, -1), repeat=sm - 1):
                if k in idx:
                    wits.append((supp, (1,) + signs))
                k += 1
                if len(wits) >= 3:
                    break
            if len(wits) >= 3:
                break
        gaps = []
        for supp, _ in wits:
            g = sorted(((supp[(i + 1) % len(supp)] - supp[i]) % 16)
                       for i in range(len(supp)))
            gaps.append(tuple(g))
        print(f"    p = {p:>7,} ratio {ratio:>6.3f} depth {sm}:"
              f" witnesses {[(s_, sg) for s_, sg in wits[:2]]}")
        print(f"      cyclic gap profiles: {gaps[:3]}")
    print("\n  a defect at depth s is a RELATION among s points of mu_32 --"
          " a chord polygon on the crystal circle;")
    print("  its gap profile is the polygon's shape, and the prime is the norm"
          " of that polygon's closure defect.")

    print("\n" + "=" * 104)
    print("(D) THE ENUMERABILITY STATEMENT")
    print("=" * 104)
    tot = {s: len(np.unique(norms_by_s[s])) for s in range(3, SMAX + 1)}
    print(f"  distinct norms per depth: {tot}")
    print(f"  => the depth-s accident primes are exactly the prime divisors of"
          f" a FINITE explicit set;")
    print(f"     at n = 32, depths 3..{SMAX} already account for"
          f" {sum(1 for _, _, sm in rows if sm <= SMAX)}/{len(rows)} of primes"
          f" in ({lo_p:,}, {hi_p:,}).")


if __name__ == "__main__":
    main()
