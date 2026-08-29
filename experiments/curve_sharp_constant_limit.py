#!/usr/bin/env python3
"""Where does the sharp curve constant l*(floor(delta*n)+1) stop being the truth?

Backs `Proxigap/CurveSharpLimit.lean`, and CORRECTS the claim made by
`experiments/curve_full_radius_ud.py` (which sampled designed/perturbed/random
families and found no violation -- but was not exhaustive).

Two claims are in play.

  A. `card_le_of_forall_curveCloseTo_sharp` (Proxigap/CurveAgreement.lean):
     a FAR coefficient tuple has at most l*(e+1) good challenges, PROVIDED
     (l+2)*delta < delta_min.  [THEOREM]

  B. the natural conjecture: the same constant holds on the whole
     unique-decoding band delta < delta_min/2, which `Proxigap/CurveUDCard.lean`
     reaches with the worse constant (k+2)*l*(e+1)+l.   [NOW REFUTED]

This script refutes B by EXHAUSTIVE search, and locates the break exactly.

Method.  For each (l, q, n, k, e) with k + 2e <= n, range over a transversal of
the code -- coefficient words vanishing on the first k coordinates, one per
coset, since RS is MDS -- and for every tuple NOT e-close to the interleaved
code, count the challenges gamma with dist(u(gamma), RS) <= e.  Decoding is by
subset interpolation, so no q^k enumeration is needed.

Finding.
  (l+2)*delta <  delta_min  ->  the maximum is EXACTLY l*(e+1).
  (l+2)*delta >= delta_min  ->  the maximum JUMPS to ~ l*n.

So the elementary constant is exactly as strong as its hypothesis: it is sharp
on its own band and false immediately outside it.  The k-factor of
`Proxigap.CurveUDCard` is therefore not pure proof slack -- some loss above the
elementary band is FORCED.  The [BCIKS20] shape l*n is what the data supports.

Run: python3 experiments/curve_sharp_constant_limit.py
"""

import itertools
import sys
from fractions import Fraction as Fr


def decoder(q, n, k, e, L):
    """near(w): is w within e of RS[F_q, L, k]?   cw_on(w, j): is w|_{S_j} a
    codeword?  Both by interpolation on subsets of size n-e."""
    inv = [0] * q
    for a in range(1, q):
        inv[a] = pow(a, q - 2, q)
    subs = list(itertools.combinations(range(n), n - e))
    data = []
    for S in subs:
        base = S[:k]
        M = [[0] * k for _ in range(n)]
        for t, bt in enumerate(base):
            den = 1
            for s in base:
                if s != bt:
                    den = den * (L[bt] - L[s]) % q
            di = inv[den % q]
            for i in range(n):
                num = di
                for s in base:
                    if s != bt:
                        num = num * (L[i] - L[s]) % q
                M[i][t] = num % q
        data.append((S, base, M))

    def cw_on(w, j):
        S, base, M = data[j]
        v = [w[b] for b in base]
        return all(sum(M[i][t] * v[t] for t in range(k)) % q == w[i] for i in S)

    def near(w):
        return any(cw_on(w, j) for j in range(len(subs)))

    return near, cw_on, len(subs)


def extremum(q, n, k, e, ell, L=None):
    """Exhaustive maximum of the good-challenge count over FAR tuples."""
    L = L if L is not None else list(range(n))
    near, cw_on, ns = decoder(q, n, k, e, L)
    free = list(range(k, n))

    def lift(t):
        u = [0] * n
        for j, i in enumerate(free):
            u[i] = t[j]
        return u

    lifted = [lift(t) for t in itertools.product(range(q), repeat=len(free))]
    okS = [frozenset(j for j in range(ns) if cw_on(u, j)) for u in lifted]
    best, wit = -1, None
    for combo in itertools.product(range(len(lifted)), repeat=ell + 1):
        common = okS[combo[0]]
        for c in combo[1:]:
            common = common & okS[c]
            if not common:
                break
        if common:                       # tuple is e-close: not a candidate
            continue
        us = [lifted[c] for c in combo]
        g = 0
        for gam in range(q):
            pw = [pow(gam, j, q) for j in range(ell + 1)]
            w = [sum(pw[j] * us[j][i] for j in range(ell + 1)) % q
                 for i in range(n)]
            if near(w):
                g += 1
        if g > best:
            best, wit = g, [tuple(u) for u in us]
    return best, wit


# (l, q, n, k, e).  The default set runs in ~2 minutes; --full adds the two
# cases whose transversal is millions of pairs.  Those were run once and agree
# with the dichotomy:
#    1  7  6  2  1 | (l+2)d = 1/2, d_min = 5/6  INSIDE  | att 2 = l(e+1)
#    1  5  5  1  2 | (l+2)d = 6/5, d_min = 1    outside | att 4 > l(e+1) = 3
CASES = [(1, 5, 3, 1, 1), (1, 5, 4, 1, 1), (1, 5, 4, 2, 1), (1, 7, 5, 1, 1),
         (1, 7, 5, 2, 1), (1, 7, 5, 3, 1), (1, 7, 6, 3, 1), (1, 7, 6, 4, 1),
         (1, 7, 7, 5, 1), (1, 11, 7, 5, 1), (2, 7, 4, 2, 1), (2, 7, 5, 3, 1)]
SLOW = [(1, 7, 6, 2, 1), (1, 5, 5, 1, 2)]


def sweep():
    print("EXHAUSTIVE extremum of the good-challenge count over FAR tuples")
    print("(k + 2e <= n throughout, i.e. inside the full unique-decoding radius)")
    print()
    hdr = (f"{'l':>2} {'q':>3} {'n':>3} {'k':>3} {'e':>3} | {'(l+2)d':>7} "
           f"{'d_min':>6} {'band':>8} | {'att':>4} {'l(e+1)':>6} {'l*n':>4} | verdict")
    print(hdr)
    print("-" * len(hdr))
    ok = True
    cases = CASES + (SLOW if "--full" in sys.argv else [])
    for (ell, q, n, k, e) in cases:
        if q < n or k + 2 * e > n:
            continue
        d, dmin = Fr(e, n), Fr(n - k + 1, n)
        inside = (ell + 2) * d < dmin
        best, _ = extremum(q, n, k, e, ell)
        sharp = ell * (e + 1)
        if inside and best != sharp:
            ok = False
        if (not inside) and best <= sharp:
            ok = False
        v = ("EXCEEDS l(e+1)" if best > sharp
             else "= l(e+1)" if best == sharp else "< l(e+1)")
        print(f"{ell:>2} {q:>3} {n:>3} {k:>3} {e:>3} | {str((ell + 2) * d):>7} "
              f"{str(dmin):>6} {'INSIDE' if inside else 'outside':>8} | "
              f"{best:>4} {sharp:>6} {ell * n:>4} | {v}")
        sys.stdout.flush()
    print()
    print("DICHOTOMY" + (" holds on every case above." if ok else " VIOLATED -- inspect."))
    return ok


def lean_witness():
    """The instance banked as Lean in Proxigap/CurveSharpLimit.lean."""
    P, n, k, e, ell = 97, 4, 2, 1, 1
    L = sorted(x for x in range(1, P) if pow(x, 4, P) == 1)   # mu_4
    u0 = [0, 0, 0, 1]
    u1 = [0, 0, 1, 1]
    cws = [[(a + b * x) % P for x in L] for a in range(P) for b in range(P)]

    def near(w):
        return min(sum(1 for i in range(n) if w[i] != c[i]) for c in cws) <= e

    good = [g for g in range(P)
            if near([(u0[i] + g * u1[i]) % P for i in range(n)])]
    far = not any(
        sum(1 for i in range(n) if (u0[i], u1[i]) != (c0[i], c1[i])) <= e
        for c0 in cws for c1 in cws)
    print()
    print("THE LEAN WITNESS (Proxigap/CurveSharpLimit.lean, Mu4)")
    print(f"  L = mu_4 = {L}   (order-4 subgroup of F_97^*: a smooth domain)")
    print(f"  k = {k}, n = {n}, e = {e}, delta = 1/4")
    print(f"  delta_min = 3/4,  delta_min/2 = 3/8  -> delta INSIDE the full radius")
    print(f"  (l+2)*delta = 3/4 = delta_min        -> delta OUTSIDE the elementary band")
    print(f"  u0 = {tuple(u0)}, u1 = {tuple(u1)}")
    print(f"  good challenges = {good}  (count {len(good)})")
    print(f"  tuple far       = {far}")
    print(f"  => bad fraction >= {len(good)}/97, against l(e+1)/97 = {ell*(e+1)}/97")
    assert far and len(good) == 4, "witness broken"
    return far and len(good) == ell * n


if __name__ == "__main__":
    a = sweep()
    b = lean_witness()
    sys.exit(0 if (a and b) else 1)
