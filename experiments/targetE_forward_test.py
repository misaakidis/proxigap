"""Idea 3, forward test: is the exceptional set predictable from a listed family?

Backward direction (done): take a bad prime, look at its collision invariants,
find they have tiny norm of resonance form.  Forward direction (this file): list
the small-norm weight-6 invariants A PRIORI, take the primes dividing their norms,
and check the empirically bad primes all appear.  Only the forward direction makes
the exceptional set PREDICTABLE, which is what idea 3's dichotomy needs.

CRUCIAL SCOPING.  Listing *all* weight-6 invariants is useless: for any prime p in
the window, ~(#invariants)/p of them lie in a given prime above p, so essentially
every prime divides some norm and the "list" is all primes.  The content is
entirely in the NORM BOUND -- the resonances have |N(x)| ~ 2^k * p ~ s^2, against
a maximum of 6^{phi(s)} (= 6^8 = 1.68e6 at s = 16).  So the test is:

    list  L(H) := { x : x = sum_3 zeta - sum_3 zeta,  0 < |N(x)| <= H }
    predict  P(H) := { p = 1 mod s in the window : p | N(x) for some x in L(H) }
    compare  B := { p in the window : excess(p, s) > 0 }        [measured]

and ask (i) is B contained in P(H), and (ii) is P(H) small -- i.e. does the norm
cut actually buy sparsity, or does it degenerate to all primes?

Norms are exact: N(x) = det of multiplication-by-x on Z[t]/(t^{s/2}+1), the
negacyclic circulant of the coefficient vector.  Floating det filters first; the
survivors are re-done exactly.
"""

from collections import defaultdict
from itertools import combinations_with_replacement

import numpy as np
import sympy as sp

from experiments.targetE_growth import excess_and_types, primes_window


def negacyclic_matrix(c, half):
    """Multiplication-by-x matrix on Z[t]/(t^half + 1)."""
    M = np.zeros((half, half), dtype=np.int64)
    for i in range(half):
        for j in range(half):
            d = i - j
            M[i][j] = c[d] if d >= 0 else -c[d + half]
    return M


def enumerate_invariants(s):
    """Distinct coefficient vectors of x = sum_3 zeta^a - sum_3 zeta^b."""
    half = s // 2
    mu = list(range(s))
    seen = set()
    for A in combinations_with_replacement(mu, 3):
        cA = [0] * half
        for L in A:
            cA[L - half if L >= half else L] += -1 if L >= half else 1
        for B in combinations_with_replacement(mu, 3):
            c = list(cA)
            for L in B:
                c[L - half if L >= half else L] += 1 if L >= half else -1
            seen.add(tuple(c))
    return seen


def run(s, H, lo=0.5, hi=2.0):
    half = s // 2
    print(f"=== s={s}, norm bound H={H} (max possible 6^{half} = {6**half}) ===")
    vecs = enumerate_invariants(s)
    print(f"    distinct invariants x: {len(vecs)}")

    # float filter
    cand = []
    for c in vecs:
        if all(v == 0 for v in c):
            continue
        d = abs(np.linalg.det(negacyclic_matrix(c, half).astype(float)))
        if d <= H * 1.5:
            cand.append(c)
    print(f"    survive float filter (|N| <= 4H): {len(cand)}")

    # exact (only for float-filter survivors; 8x8 int dets with entries <= 6 are
    # far inside float64 precision at this size, so round-and-verify is safe)
    small = {}
    for c in cand:
        M = negacyclic_matrix(c, half)
        N = abs(int(round(np.linalg.det(M.astype(float)))))
        if 0 < N <= H:
            Ne = abs(int(sp.Matrix(M.tolist()).det(method='berkowitz')))
            if 0 < Ne <= H:
                small[c] = Ne
    print(f"    exact |N(x)| <= H: {len(small)}")

    ps = primes_window(s, lo, hi)
    predicted = set()
    for N in set(small.values()):
        for p in ps:
            if N % p == 0:
                predicted.add(p)

    bad = set()
    for p in ps:
        e, _ = excess_and_types(p, s)
        if e > 0:
            bad.add(p)

    print(f"    window primes: {len(ps)}  -> {sorted(ps)}")
    print(f"    PREDICTED P(H): {len(predicted)} -> {sorted(predicted)}")
    print(f"    MEASURED  B   : {len(bad)} -> {sorted(bad)}")
    print(f"    B subset of P(H)? {bad <= predicted}   missing: {sorted(bad - predicted)}")
    print(f"    P(H) covers {len(predicted)}/{len(ps)} = "
          f"{len(predicted)/len(ps):.2f} of window primes")


if __name__ == "__main__":
    # H swept: the resonance scale is |N| ~ 2^k * p ~ 10^3 in this window,
    # against a 6^8 = 1.7e6 maximum.  A loose H degenerates to "all primes".
    for H in [2000, 5000, 20000]:
        run(16, H)
        print()
