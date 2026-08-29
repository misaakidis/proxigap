#!/usr/bin/env python3
"""Measurement at the FULL unique-decoding radius for curve batching.

*** CORRECTION (2026-08-29, same day) ***
This script SAMPLES three structured families (designed / perturbed / random).
It found no instance exceeding ell*(e+1) and this was read, in an earlier
version of notes/DELTA_MIN_HALF_REACHED_20260829.md, as evidence that the
sharp elementary constant survives to delta_min/2.  THAT READING IS RETRACTED.
An EXHAUSTIVE search -- experiments/curve_sharp_constant_limit.py -- shows
ell*(e+1) is attained exactly when (ell+2)*delta < delta_min and is EXCEEDED
immediately outside that band, jumping to ~ ell*n.  A machine-checked
counterexample is Proxigap/CurveSharpLimit.lean.  What this script measures is
still valid: it is the extremum over these three families, not over all tuples.
*** end correction ***


Backs `Proxigap/CurveUniqueDecoding.lean` and `Proxigap/CurveUDCard.lean`.
Everything here is a *measurement*: it cannot prove the theorems, only
falsify them, and it reports how much slack the proved bound carries.

Setting: RS[F_97, L, k] with L = mu_16 (a smooth domain: 16 | 96) and k = 3,
so n = 16 and delta_min = 1 - (k-1)/n = 14/16.

Two radius conditions are in play.

  elementary  (`Proxigap.CurveAgreement`)      (ell + 2) * e / n  <  delta_min
  full        (`Proxigap.CurveUniqueDecoding`)  k + 2e <= n, i.e. delta < delta_min/2

At k = 3, n = 16 the full condition is e <= 6 for every arity, while the
elementary one is e <= 4 (ell = 1), e <= 3 (ell = 2), e <= 2 (ell = 3).  The
band this file measures is the difference: the error counts the elementary
theorem cannot reach.

What is measured
----------------
For coefficient tuples `u` that are NOT e-close to the interleaved code, the
number of challenges gamma with dist(u(gamma), RS) <= e.  Three reference
values:

  attained        the measured maximum
  sharp           ell * (e + 1)     -- proved by `card_fold_curve_close_le_sharp`
                                       only inside the elementary band
  proved (full)   curveUDBound = (k+2) ell (e+1) + ell
                                    -- proved by `curveBatchSoundnessLE_RS_fullRadius`
                                       on the whole full band

Over F_97 the proved full-band constant is vacuous (it exceeds |F| = 97);
the constant is O(ell k e) and needs a large field.  So this run cannot falsify
the proved bound.  What it CAN do -- and does -- is test whether the sharp
elementary constant ell*(e+1) survives into the band where the elementary
theorem no longer applies.  If it does, the proved constant is loose; if
some instance exceeds it, that is a genuine obstruction to sharpening.

Run: python3 experiments/curve_full_radius_ud.py
"""

import itertools
import random

P = 97
N = 16
K = 3
G = 8  # element of order 16 in F_97^*

random.seed(20260829)


def inv(a):
    return pow(a, P - 2, P)


L = [pow(G, i, P) for i in range(N)]
assert len(set(L)) == N, "generator does not have order 16"


def interpolate_on(idxs, vals):
    """Lagrange interpolation through {(L[i], vals[t]) : i = idxs[t]},
    evaluated on all of L.  len(idxs) must be K (degree < K)."""
    out = [0] * N
    for t, i in enumerate(idxs):
        num_den = 1
        for s in idxs:
            if s != i:
                num_den = num_den * (L[i] - L[s]) % P
        coef = vals[t] * inv(num_den) % P
        for m in range(N):
            prod = coef
            for s in idxs:
                if s != i:
                    prod = prod * (L[m] - L[s]) % P
            out[m] = (out[m] + prod) % P
    return out


def close_subsets(e):
    """3-subsets of the first e+3 positions.  A codeword within distance e
    agrees with the word on at least 3 of any e+3 positions, so restricting
    the search to these subsets is exhaustive."""
    return list(itertools.combinations(range(min(N, e + K)), K))


def within(word, e, subsets):
    """Is `word` within Hamming distance e of RS[F,L,K]?"""
    for idxs in subsets:
        c = interpolate_on(idxs, [word[i] for i in idxs])
        if sum(1 for m in range(N) if c[m] != word[m]) <= e:
            return True
    return False


def restricted_is_codeword(word, S):
    S = list(S)
    if len(S) < K:
        return True
    c = interpolate_on(S[:K], [word[i] for i in S[:K]])
    return all(c[i] == word[i] for i in S)


def tuple_is_close(tup, e):
    """Is there a coordinate set S with |S| >= n - e on which every
    coefficient word is a codeword?"""
    for S in itertools.combinations(range(N), N - e):
        if all(restricted_is_codeword(w, S) for w in tup):
            return True
    return False


def curve_point(tup, gamma):
    ell1 = len(tup)
    return [sum(pow(gamma, j, P) * tup[j][i] for j in range(ell1)) % P
            for i in range(N)]


def good_challenges(tup, e, subsets):
    return sum(1 for g in range(P) if within(curve_point(tup, g), e, subsets))


def poly_from_roots(roots, lead):
    co = [lead % P]
    for r in roots:
        new = [0] * (len(co) + 1)
        for i, c in enumerate(co):
            new[i + 1] = (new[i + 1] + c) % P
            new[i] = (new[i] - c * r) % P
        co = new
    return co


def random_codeword():
    idxs = random.sample(range(N), K)
    return interpolate_on(idxs, [random.randrange(P) for _ in range(K)])


def designed(ell, e):
    """The extremal shape of `card_fold_curve_close_le_sharp`: a codeword
    tuple corrupted on e+1 coordinates, the difference vector at each
    corrupted coordinate a degree-ell polynomial with its own ell distinct
    roots.  Each root kills exactly one coordinate and leaves e
    disagreements, so ell*(e+1) challenges should be good."""
    g = [random_codeword() for _ in range(ell + 1)]
    D = random.sample(range(N), e + 1)
    pool = random.sample(range(1, P), ell * (e + 1)) if ell > 0 else []
    u = [list(w) for w in g]
    for t, i in enumerate(D):
        R = pool[t * ell:(t + 1) * ell]
        a = poly_from_roots(R, random.randrange(1, P))
        for j in range(ell + 1):
            u[j][i] = (g[j][i] + a[j]) % P
    return u


def perturbed(ell, e):
    """A codeword tuple corrupted on e+1 random coordinates with random
    difference vectors."""
    g = [random_codeword() for _ in range(ell + 1)]
    D = random.sample(range(N), e + 1)
    u = [list(w) for w in g]
    for i in D:
        a = [random.randrange(P) for _ in range(ell + 1)]
        while all(x == 0 for x in a):
            a = [random.randrange(P) for _ in range(ell + 1)]
        for j in range(ell + 1):
            u[j][i] = (g[j][i] + a[j]) % P
    return u


def random_tuple(ell):
    return [[random.randrange(P) for _ in range(N)] for _ in range(ell + 1)]


def curve_ud_bound(ell, e):
    return (K + 2) * (ell * (e + 1)) + ell


def elementary_band(ell):
    """largest e with (ell+2)*e < n*delta_min = n - k + 1"""
    return [e for e in range(0, N) if (ell + 2) * e < N - K + 1]


def full_band():
    return [e for e in range(0, N) if K + 2 * e <= N]


def run(ell, e, designed_trials, perturbed_trials, random_trials):
    subsets = close_subsets(e)
    worst = 0
    worst_kind = None
    violations = 0
    checked = 0
    for kind, trials, maker in (("designed", designed_trials, designed),
                                ("perturbed", perturbed_trials, perturbed),
                                ("random", random_trials,
                                 lambda l, _e: random_tuple(l))):
        for _ in range(trials):
            u = maker(ell, e)
            gc = good_challenges(u, e, subsets)
            if gc == 0:
                continue
            close = tuple_is_close(u, e)
            checked += 1
            if close:
                continue
            if gc > worst:
                worst, worst_kind = gc, kind
            if gc > curve_ud_bound(ell, e):
                violations += 1
    return worst, worst_kind, violations, checked


def main():
    print("RS[F_97, mu_16, k=3]:  n = 16, delta_min = 14/16, |F| = 97")
    print("full band (k + 2e <= n):         e in", full_band())
    print()
    header = ("ell   e   band        attained   sharp l(e+1)   "
              "proved (full)   vacuous?")
    print(header)
    print("-" * len(header))
    exceeded_sharp = []
    for ell in (1, 2, 3):
        eb = elementary_band(ell)
        for e in full_band():
            if e == 0:
                continue
            band = "elementary" if e in eb else "NEW"
            dt, pt, rt = (40, 40, 40) if e <= 4 else (25, 25, 25)
            worst, kind, viol, checked = run(ell, e, dt, pt, rt)
            assert viol == 0, ("proved full-band bound violated", ell, e)
            sharp = ell * (e + 1)
            proved = curve_ud_bound(ell, e)
            vac = "yes" if proved > P else "no"
            flag = ""
            if worst > sharp:
                flag = "  <-- EXCEEDS SHARP"
                exceeded_sharp.append((ell, e, worst, sharp))
            print(f"{ell:3d} {e:3d}   {band:10s}  {worst:8d}   {sharp:12d}   "
                  f"{proved:13d}   {vac:8s}{flag}")
    print()
    if exceeded_sharp:
        print("MEASURED: the sharp elementary constant ell*(e+1) does NOT")
        print("survive into the new band.  Instances exceeding it:")
        for ell, e, w, s in exceeded_sharp:
            print(f"  ell={ell} e={e}: attained {w} > {s}")
    else:
        print("MEASURED (over these three families only): no instance exceeded")
        print("ell*(e+1).  This does NOT mean the constant extends -- the search")
        print("is not exhaustive.  See experiments/curve_sharp_constant_limit.py,")
        print("which refutes ell*(e+1) above the band (l+2)*delta < delta_min.")
    print()
    print("No instance exceeded the proved full-band bound (it is vacuous")
    print("over F_97: the constant needs a large field).")


if __name__ == "__main__":
    main()
