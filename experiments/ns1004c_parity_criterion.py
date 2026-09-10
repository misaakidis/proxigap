#!/usr/bin/env python3
"""NS1004 section 3 -- the parity criterion: the odd half of the parity step, proved.

(P1) THE PARITY CRITERION [P].  Let R be the local ring at the ramified prime, whose
     residue field is F_2.  For any finite decomposition x = sum_i c_i with
     v_0 := min_i v(c_i):

         v(x) = v_0    <=>    #{i : v(c_i) = v_0}  is ODD.

     Proof.  Each minimal term is u_i pi^{v_0} with u_i a unit, and every unit is
     = 1 mod pi because the residue field is F_2.  So x = pi^{v_0}(N + O(pi)) with N the
     number of minimal terms, and v(x) = v_0 iff N is odd.  QED

     Through section 1's complement expansion e_j(T) = sum_{i<=j} (-1)^{j-i} e_i(S) h_{j-i}(W):

         v(e_j(T)) = min_i (v(e_i(S)) + v(h_{j-i}(W)))   <=>   that min is attained oddly,

     for an ARBITRARY full section S -- i.e. for sectioned folds, not just the ground state.
     This extends section 67(FS), which decides the record only modulo z^{h/2}, to every
     depth, conditional on a count that is explicit and computable.

(P2a) THE SHALLOW REGIME [P].  For every full section S, E_S(X)E_S(-X) = 1 - X^{2h} forces
     v(e_i(S)) >= h/2 for 0 < i < h, while v(e_0(S)) = 0.  So the i = 0 term of (CE), which
     is exactly +-h_j(W), is the UNIQUE minimiser whenever v(h_j(W)) < h/2 -- count 1, odd --
     giving

         v(e_j(T)) = v(h_j(W))     whenever  v(h_j(W)) < h/2.

     This recovers section 67(FS) without the truncation and without completing to a section
     by hand.

(P2b) DEPTH IS A FOLD CONDITION, QUANTITATIVELY [P].  Hence depth >= 1 (v >= h) REQUIRES
     v(h_j(W)) >= h/2 -- a necessary condition on the fold alone, sharpening section 67's
     qualitative statement.  For |W| = 2 it reproduces section 68 a third way: the two-point
     law makes v(h_j) >= h/2 possible only when v_2(d) + v_2(j+1) >= log2 h.

(P2c) THE EVEN FAMILY [M], and one refutation [X].
     On the GROUND STATE (W contained in [0,h), no sign flips) the even-count records occur
     only at layers  j = 3, 6, 7 (mod 8)  -- exhaustively at h = 8, 16, 32 over |W| <= 3,
     about 180000 records, with zero even counts at the other five residues.
     [X] That congruence is a GROUND-STATE phenomenon and is FALSE once the fold is
     sectioned.  Explicit counterexample, reproduced here:
         h = 16, S = [0..7, 24, 9..15]  (fold position 8 lifted to 8 + h = 24),
         W = {0, 6, 24, 10},  j = 2 and j = 10  (both = 2 mod 8),
         minimiser counts 2 and 4 (even), min = 14, actual v = 16.
     So the congruence must not be used as a general criterion.

WHAT REMAINS.  When the count is EVEN the leading terms cancel and the valuation is decided
by the next p-adic layer.  That is exactly THE_COMPLETE_CHAIN section 5's "second-order
Frenkel", and section 29(e) proves no argument factoring through reduction mod 2 can reach it.
The odd half is a theorem; the even half IS (K1).

Runtime: about 4 minutes.  The prize is not proved.
"""

from itertools import combinations
from math import comb
from collections import Counter
import random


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
        out[i - h] -= r[i]
    return out


def val(a, h):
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


def records(S, idx, h):
    """yield (j, min, N, actual v) for T = S minus the points at positions idx"""
    ES = esym(S, h)
    A = [val(ES[i], h) for i in range(h + 1)]
    rem = [S[v] for v in idx]
    T = [s for k, s in enumerate(S) if k not in idx]
    Hm = hsym(rem, h, h)
    phi = [val(Hm[m], h) for m in range(h + 1)]
    ET = esym(T, h)
    for j in range(1, len(T)):
        cand = [A[i] + phi[j - i] for i in range(j + 1)
                if A[i] is not None and phi[j - i] is not None]
        if not cand:
            continue
        mn = min(cand)
        N = sum(1 for c in cand if c == mn)
        yield j, mn, N, val(ET[j], h), phi[j]


def main():
    random.seed(3)

    # ---- (P1) both directions, ground state, exhaustive
    tot = odd = even = 0
    for h in (8, 16, 32):
        S = list(range(h))
        for w in (1, 2, 3):
            for idx in combinations(range(h), w):
                for j, mn, N, a, _ in records(S, list(idx), h):
                    tot += 1
                    if N % 2 == 1:
                        odd += 1
                        assert a == mn, ("P1 odd", h, idx, j, mn, N, a)
                    else:
                        even += 1
                        assert a is None or a > mn, ("P1 even", h, idx, j, mn, N, a)
    print("(P1) ground state, exhaustive |W| <= 3 at h = 8,16,32: %d records, %d odd (v = min), "
          "%d even (v > min), 0 violations" % (tot, odd, even))

    # ---- (P1) both directions, GENERAL full sections (sectioned folds)
    tot2 = odd2 = even2 = 0
    for h in (8, 16, 32):
        trials = 60 if h < 32 else 25
        for _ in range(trials):
            S = [v + h * random.randint(0, 1) for v in range(h)]
            for w in (1, 2, 3, 4, 5):
                idx = sorted(random.sample(range(h), w))
                for j, mn, N, a, _ in records(S, idx, h):
                    tot2 += 1
                    if N % 2 == 1:
                        odd2 += 1
                        assert a == mn, ("P1 odd sectioned", h, S, idx, j, mn, N, a)
                    else:
                        even2 += 1
                        assert a is None or a > mn, ("P1 even sectioned", h, S, idx, j, mn, N, a)
    print("(P1) general full sections (SECTIONED folds), |W| <= 5: %d records, %d odd, %d even, "
          "0 violations" % (tot2, odd2, even2))

    # ---- (P2a) shallow regime, and (P2b) depth >= 1 needs v(h_j) >= h/2
    shallow = deep = 0
    for h in (8, 16, 32):
        S = list(range(h))
        for w in (1, 2, 3):
            for idx in combinations(range(h), w):
                for j, mn, N, a, pj in records(S, list(idx), h):
                    if pj is not None and pj < h // 2:
                        shallow += 1
                        assert a == pj, ("P2a", h, idx, j, pj, a)
                    if a is not None and a >= h:
                        deep += 1
                        assert pj is None or pj >= h // 2, ("P2b", h, idx, j, pj, a)
    print("(P2a) shallow regime v(e_j(T)) = v(h_j(W)) on %d records, 0 mismatches" % shallow)
    print("(P2b) %d records of depth >= 1, every one with v(h_j(W)) >= h/2" % deep)

    # ---- (P2c) the ground-state congruence [M] ...
    cens = {}
    for h in (8, 16, 32):
        S = list(range(h))
        ev = Counter()
        for w in (1, 2, 3):
            for idx in combinations(range(h), w):
                for j, mn, N, a, _ in records(S, list(idx), h):
                    if N % 2 == 0:
                        ev[j % 8] += 1
        assert set(ev) <= {3, 6, 7}, ("P2c ground state", h, dict(ev))
        cens[h] = dict(sorted(ev.items()))
    print("(P2c) [M] ground state: even counts only at j = 3,6,7 mod 8 -- %s" % cens)

    # ---- ... and its refutation once the fold is sectioned [X]
    h = 16
    S = [0, 1, 2, 3, 4, 5, 6, 7, 24, 9, 10, 11, 12, 13, 14, 15]
    assert sorted(x % h for x in S) == list(range(h))
    idx = [0, 6, 8, 10]
    hits = [(j, mn, N, a) for j, mn, N, a, _ in records(S, idx, h)
            if N % 2 == 0 and j % 8 not in (3, 6, 7)]
    assert [(j, N) for j, _, N, _ in hits] == [(2, 2), (10, 4)], hits
    print("(P2c) [X] refuted once sectioned: h = 16, W = {0,6,24,10} (24 = 8+h), "
          "j = 2 and 10 (= 2 mod 8) have even counts %s" % [(j, N) for j, _, N, _ in hits])

    print("PASS: (P1) holds in both directions on ground-state and sectioned folds; (P2a),(P2b) "
          "follow; the mod-8 congruence is ground-state only. The prize is not proved.")


if __name__ == "__main__":
    main()
