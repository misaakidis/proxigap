#!/usr/bin/env python3
"""NS1004 section 1 -- the complement expansion, and what it does and does not determine.

CLAIMS ASSERTED HERE (all exact, no sampling except where stated):

(CE) The complement expansion.  For a full section S of Z/h inside Z/2h and
     T = S \ {gamma_1, ..., gamma_w} (gamma_i = zeta^{s_i}),

         e_j(T) = sum_{i<=j} (-1)^{j-i} e_i(S) * h_{j-i}(gamma_1, ..., gamma_w)

     with h_m the complete homogeneous symmetric polynomial of the REMOVED points.
     Three lines from E_T(X) = E_S(X) * prod_i (1 + gamma_i X)^{-1} and the
     generating function prod (1+gamma X)^{-1} = sum_m (-1)^m h_m(gamma) X^m.
     This is NS1003 s70's partial-fractions statement, linearized: no denominators
     and no case split on w.  It is also NS1003 s67(FS) made exact -- s67 has
     ebar_j(T) = h_j(W) only modulo z^{h/2}; here the ground-state coefficients are
     restored and nothing is truncated.

(V0) Ground state (NS1003 s57, re-derived here as the w = 0 case):
         v(e_l([0,h))) = h - 2^{v_2(l)}          for 0 < l < h.

(V2) Two removed points (NS1003 s68, reproduced here as the w = 2 case of (CE)),
     with d = s_1 - s_2, e = v_2(d), b = v_2(m+1), lg = log_2 h:

         v(h_m) = 2^e (2^b - 1)      if e + b <  lg
         v(h_m) = h - 2^e            if e + b == lg
         h_m    = 0                  if e + b >  lg

     Checked exhaustively over every pair and every layer to h = 64.

(NEG) The pairwise 2-adic distance profile of the removed points does NOT determine
     v(h_m) once w >= 3.  Exhaustive at h = 16, w = 3: several profile classes carry
     more than one valuation.  By the bialternant

         v(h_m) = v(det[gamma_i^{m+w-1}, gamma_i^{w-2}, ..., 1]) - sum_{i<k} 2^{v_2(s_i - s_k)}

     the subtracted term IS the distance profile, so all of the extra dependence sits
     in the generalized-Vandermonde numerator.  That is the open object.

     [X] Retracted in place before banking: the failing classes at h = 16 show
     valuations [0,2,6,14,30] and [3,7,15,31], which looked like a 2^k - 2 ladder.
     A sweep over w <= 4 refutes that -- the globally attained set at h = 16 is
     {0..10, 12..21, 24, 28}.  What survives is only that the attained set has gaps
     (11, 22, 23, 25, 27 never occur at h = 16 or 32).

Valuation algorithm -- NOT NEW, and named here as what it is.  In Z[zeta_{2h}] = Z[x]/(x^h + 1)
write alpha in the pi-basis, pi = 1 - zeta.  The values h*v_2(c_k) + k are pairwise distinct modulo
h, so there are no ties and v(alpha) = min_k (h*v_2(c_k) + k) exactly.  Normalisation
v(1-zeta) = 1, v(2) = h.  This IS the escape-digit law (THE_BOOLEAN_CHART section 16, O026
section 38; corpus item M.escape_digit_law, tagged PROVED/LIVE), which states it for e_3 as
v_pi = min_k(k + h*v_2(a_k)).  It was banked in the O lane before this lane restated it; the only
thing new here is that the same law is used for every j, and in ns1004e for every prime power.

Runtime: about 3 minutes.  The prize is not proved.
"""

from itertools import combinations
from math import comb
from collections import defaultdict


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def mul(a, b, h):
    r = [0] * (2 * h - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    out = r[:h]
    for i in range(h, 2 * h - 1):
        out[i - h] -= r[i]                      # x^h = -1
    return out


def val(a, h):
    """exact v(alpha), normalised v(1-zeta) = 1; None iff alpha == 0"""
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for k in range(i + 1):
                c[k] += ai * comb(i, k) * (-1 if k % 2 else 1)
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = h * v2(ck) + k
            best = t if best is None else min(best, t)
    return best


def _mono(s, h):
    m = [0] * h
    ss = s % (2 * h)
    sgn = 1
    if ss >= h:
        ss -= h
        sgn = -1
    m[ss] = sgn
    return m


def esym(exps, h):
    e = [[0] * h for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, h)
            e[j] = [e[j][i] + t[i] for i in range(h)]
    return e


def hsym(exps, mmax, h):
    H = [[0] * h for _ in range(mmax + 1)]
    H[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        new = [r[:] for r in H]
        for d in range(1, mmax + 1):
            t = mul(new[d - 1], mono, h)
            new[d] = [new[d][i] + t[i] for i in range(h)]
        H = new
    return H


def main():
    # ---- (V0) ground state, the w = 0 case
    for h in (8, 16, 32):
        E = esym(list(range(h)), h)
        for l in range(1, h):
            assert val(E[l], h) == h - 2 ** v2(l), (h, l)
    print("(V0) ground state  v(e_l([0,h))) = h - 2^v2(l)  exact at h = 8, 16, 32")

    # ---- (CE) the complement expansion, exact in Z[zeta]
    for h in (8, 16):
        S = list(range(h))
        E = esym(S, h)
        for w in (1, 2, 3):
            for rem in combinations(S, w):
                T = [s for s in S if s not in rem]
                ET = esym(T, h)
                Hm = hsym(list(rem), h, h)
                for j in range(len(T) + 1):
                    lhs = ET[j]
                    rhs = [0] * h
                    for i in range(j + 1):
                        sgn = -1 if (j - i) % 2 else 1
                        t = mul(E[i], Hm[j - i], h)
                        rhs = [rhs[k] + sgn * t[k] for k in range(h)]
                    assert lhs == rhs, (h, rem, j)
    print("(CE) complement expansion exact in Z[zeta] at h = 8, 16 for every w <= 3, every layer")

    # ---- (V2) two removed points, reproducing NS1003 s68 including its boundary cases
    for h in (8, 16, 32, 64):
        lg = h.bit_length() - 1
        for a in range(h):
            for b in range(a + 1, h):
                e = v2(b - a)
                Hm = hsym([a, b], h, h)
                for m in range(h):
                    bb = v2(m + 1)
                    if e + bb < lg:
                        pred = 2 ** e * (2 ** bb - 1)
                    elif e + bb == lg:
                        pred = h - 2 ** e
                    else:
                        pred = None
                    assert val(Hm[m], h) == pred, (h, a, b, m)
    print("(V2) two-point law reproduces NS1003 s68 exactly, every pair and layer, h = 8..64")

    # ---- (NEG) the distance profile does not determine v(h_m) for w >= 3
    h = 16
    groups = defaultdict(set)
    for S in combinations(range(h), 3):
        prof = tuple(sorted(v2(b - a) for a, b in combinations(S, 2)))
        Hm = hsym(list(S), h, h)
        for m in range(h):
            groups[(prof, v2(m + 1))].add(val(Hm[m], h))
    bad = [k for k, v in groups.items() if len(v) > 1]
    assert len(groups) == 30 and len(bad) == 6, (len(groups), len(bad))
    print("(NEG) h = 16, w = 3: %d profile classes, %d carry more than one valuation"
          % (len(groups), len(bad)))

    # the retracted ladder: the globally attained set is not {2^k-2} u {2^k-1}
    attained = set()
    for w in (2, 3, 4):
        for S in combinations(range(h), w):
            Hm = hsym(list(S), h, h)
            for m in range(h):
                x = val(Hm[m], h)
                if x is not None:
                    attained.add(x)
    ladder = {2 ** k - 2 for k in range(1, 8)} | {2 ** k - 1 for k in range(1, 8)}
    assert attained - ladder, "the ladder reading would have been consistent -- it is not"
    for gap in (11, 22, 23, 25, 27):
        assert gap not in attained, gap
    print("(NEG) [X] ladder reading refuted: attained set at h = 16 is %s"
          % sorted(attained))
    print("      gaps 11, 22, 23, 25, 27 are never attained (w <= 4)")

    print("PASS: (CE) exact; it reproduces s57 at w = 0 and s68 at w = 2; "
          "the distance profile fails at w >= 3. The prize is not proved.")


if __name__ == "__main__":
    main()
