#!/usr/bin/env python3
"""Cross-check of the curve (powers-of-one-challenge) batching bounds.

Backs `Proxigap/CurveAgreement.lean` and `Proxigap/CurveProtocol.lean`.
Everything here is a *measurement*: it cannot prove the theorems, only
falsify them, and it reports how much slack the proved bounds carry.

Setting: RS[F_97, L, k] with L = mu_16 (a smooth domain: 16 | 96), k = 3,
so delta_min = 1 - (k-1)/n = 14/16 = 0.875.  For each arity ell we use the
largest convenient radius satisfying the theorem's hypothesis
(ell + 2) * delta < delta_min.

Checks
------
A. root cap (`card_curve_roots_le`): a nonzero coefficient vector of length
   ell+1 is annihilated by at most ell challenges.
B. challenge cap (`card_fold_curve_close_le`): if two coefficient tuples are
   farther apart than delta, at most ell*n challenges bring their curve
   points within delta.
C. main bound (`card_le_of_forall_curveCloseTo`): if the tuple is NOT
   delta-close to the interleaved code, at most ell*n challenges carry the
   curve point into the delta-ball of the code.
D. attack (`curveBatchSoundnessGE_of_roots`): a claim polynomial with ell
   distinct roots is accepted on exactly ell challenges, so the soundness
   error really is at least ell/|F|.

Run: python3 experiments/curve_batching_ud.py
"""

import itertools
import random

P = 97
N = 16
K = 3
G = 8  # element of order 16 in F_97^*  (checked below)

random.seed(20260829)


def inv(a):
    return pow(a, P - 2, P)


def domain():
    pts = [pow(G, i, P) for i in range(N)]
    assert len(set(pts)) == N, "generator does not have order 16"
    return pts


L = domain()


def interpolate_on(idxs, vals):
    """Lagrange interpolation through {(L[i], vals[i]) : i in idxs}, evaluated
    on all of L.  len(idxs) must be K (degree < K)."""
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


KSUBSETS = list(itertools.combinations(range(N), K))


def dist_to_rs(word):
    """Exact minimum Hamming distance from `word` to RS[F,L,K]."""
    best = N
    for idxs in KSUBSETS:
        c = interpolate_on(idxs, [word[i] for i in idxs])
        d = sum(1 for m in range(N) if c[m] != word[m])
        if d < best:
            best = d
            if best == 0:
                break
    return best


def restricted_is_codeword(word, S):
    """Is word|_S the restriction of a degree-<K polynomial?"""
    S = list(S)
    if len(S) < K:
        return True
    c = interpolate_on(S[:K], [word[i] for i in S[:K]])
    return all(c[i] == word[i] for i in S)


def tuple_is_close(tup, e):
    """Is the coefficient tuple within relative distance e/n of the
    interleaved code?  Equivalently: is there a coordinate set S with
    |S| >= n - e on which every coefficient word is a codeword?"""
    for S in itertools.combinations(range(N), N - e):
        if all(restricted_is_codeword(w, S) for w in tup):
            return True
    return False


def curve_point(tup, gamma):
    ell1 = len(tup)
    return [sum(pow(gamma, j, P) * tup[j][i] for j in range(ell1)) % P
            for i in range(N)]


def tuple_dist(u, c):
    return sum(1 for i in range(N)
               if any(u[j][i] != c[j][i] for j in range(len(u))))


# radius per arity: the largest e/16 with (ell+2)*e/16 < 14/16
RADIUS = {1: 4, 2: 3, 3: 2}


def check_A(trials=20000):
    worst = 0
    for _ in range(trials):
        ell = random.choice([1, 2, 3])
        a = [random.randrange(P) for _ in range(ell + 1)]
        if all(x == 0 for x in a):
            continue
        roots = sum(1 for g in range(P)
                    if sum(pow(g, j, P) * a[j] for j in range(ell + 1)) % P == 0)
        assert roots <= ell, ("root cap violated", a, roots)
        worst = max(worst, roots)
    return worst


def poly_from_roots(roots, lead):
    """Coefficients (low-to-high) of lead * prod (X - r), length len(roots)+1."""
    co = [lead % P]
    for r in roots:
        new = [0] * (len(co) + 1)
        for i, c in enumerate(co):
            new[i + 1] = (new[i + 1] + c) % P
            new[i] = (new[i] - c * r) % P
        co = new
    return co


def designed_pair(ell, e):
    """A coefficient tuple `u` and a codeword tuple `g` that are far apart
    (they differ on e+1 coordinates) yet whose curve points agree to within
    `e` on ell*(e+1) challenges: at each of the e+1 differing coordinates the
    difference vector is a degree-ell polynomial with its own ell distinct
    roots, so each such root explains exactly one coordinate and leaves e
    disagreements.  Returns (u, g, expected_good)."""
    g = []
    for _ in range(ell + 1):
        idxs = random.sample(range(N), K)
        g.append(interpolate_on(idxs, [random.randrange(P) for _ in range(K)]))
    D = random.sample(range(N), e + 1)
    pool = random.sample(range(P), ell * (e + 1))
    u = [list(w) for w in g]
    rootsets = []
    for t, i in enumerate(D):
        R = pool[t * ell:(t + 1) * ell]
        rootsets.append(R)
        a = poly_from_roots(R, random.randrange(1, P))
        for j in range(ell + 1):
            u[j][i] = (g[j][i] + a[j]) % P
    return u, g, sum(len(R) for R in rootsets)


def check_B(trials=60):
    report = {}
    for ell in (1, 2, 3):
        e = RADIUS[ell]
        worst = 0
        for _ in range(trials):
            u = [[random.randrange(P) for _ in range(N)] for _ in range(ell + 1)]
            # a codeword tuple
            c = []
            for _ in range(ell + 1):
                idxs = random.sample(range(N), K)
                c.append(interpolate_on(idxs, [random.randrange(P) for _ in range(K)]))
            if tuple_dist(u, c) <= e:
                continue
            good = sum(1 for g in range(P)
                       if sum(1 for i in range(N)
                              if curve_point(u, g)[i] != curve_point(c, g)[i]) <= e)
            assert good <= ell * (e + 1), ("sharp challenge cap violated", ell, good)
            worst = max(worst, good)
        # designed extremal instances
        for _ in range(20):
            u, c, expect = designed_pair(ell, e)
            assert tuple_dist(u, c) > e
            good = sum(1 for g in range(P)
                       if sum(1 for i in range(N)
                              if curve_point(u, g)[i] != curve_point(c, g)[i]) <= e)
            assert good <= ell * (e + 1), ("sharp challenge cap violated", ell, good)
            assert good >= expect, ("designed instance underperformed", good, expect)
            worst = max(worst, good)
        report[ell] = (worst, ell * (e + 1), ell * N)
    return report


def check_C(trials=40):
    """Adversarial-ish: build tuples that are close to the code on a large
    subset, so that many challenges decode, then check the bound."""
    report = {}
    for ell in (1, 2, 3):
        e = RADIUS[ell]
        worst = 0
        nfar = 0
        for _ in range(trials):
            # start from a codeword tuple and corrupt each word independently,
            # which is exactly the regime where the tuple is far but every
            # single fold may still decode
            tup = []
            for _ in range(ell + 1):
                idxs = random.sample(range(N), K)
                w = interpolate_on(idxs, [random.randrange(P) for _ in range(K)])
                for i in random.sample(range(N), e):
                    w[i] = random.randrange(P)
                tup.append(w)
            if tuple_is_close(tup, e):
                continue
            nfar += 1
            good = sum(1 for g in range(P) if dist_to_rs(curve_point(tup, g)) <= e)
            assert good <= ell * (e + 1), ("sharp main bound violated", ell, good)
            worst = max(worst, good)
        # designed extremal instances: far tuple, many decoding challenges
        for _ in range(10):
            u, _g, expect = designed_pair(ell, e)
            if tuple_is_close(u, e):
                continue
            nfar += 1
            good = sum(1 for g in range(P) if dist_to_rs(curve_point(u, g)) <= e)
            assert good <= ell * (e + 1), ("sharp main bound violated", ell, good)
            assert good >= expect, ("designed instance underperformed", good, expect)
            worst = max(worst, good)
        report[ell] = (worst, ell * (e + 1), ell * N, nfar)
    return report


def check_D():
    """The attack: a claim polynomial with ell distinct roots wins on exactly
    those ell challenges."""
    report = {}
    for ell in (1, 2, 3):
        roots = random.sample(range(P), ell)
        # coefficients of prod (X - r), degree ell, so mu has length ell+1
        mu = [1]
        for r in roots:
            new = [0] * (len(mu) + 1)
            for i, co in enumerate(mu):
                new[i + 1] = (new[i + 1] + co) % P
                new[i] = (new[i] - co * r) % P
            mu = new
        assert len(mu) == ell + 1
        assert any(x != 0 for x in mu)
        won = [g for g in range(P)
               if sum(pow(g, j, P) * mu[j] for j in range(ell + 1)) % P == 0]
        assert sorted(won) == sorted(r % P for r in roots)
        report[ell] = (len(won), ell)
    return report


if __name__ == "__main__":
    print(f"RS[F_{P}, mu_{N}, k={K}]   delta_min = {1 - (K-1)/N}")
    print()

    w = check_A()
    print(f"A. root cap            : max roots seen {w}, bound ell   -- OK")

    rb = check_B()
    for ell, (worst, sharp, coarse) in sorted(rb.items()):
        tight = "TIGHT" if worst == sharp else f"slack {sharp - worst}"
        print(f"B. challenge cap ell={ell}: max {worst:3d}  sharp bound {sharp:3d}"
              f"  ({tight})   coarse l*n = {coarse:3d}   delta = {RADIUS[ell]}/{N}")

    rc = check_C()
    for ell, (worst, sharp, coarse, nfar) in sorted(rc.items()):
        tight = "TIGHT" if worst == sharp else f"slack {sharp - worst}"
        print(f"C. main bound    ell={ell}: max {worst:3d}  sharp bound {sharp:3d}"
              f"  ({tight})   coarse l*n = {coarse:3d}   {nfar} far tuples")

    rd = check_D()
    for ell, (won, want) in sorted(rd.items()):
        print(f"D. attack        ell={ell}: winning challenges {won} = ell {want}"
              f"   -> error >= {won}/{P}")

    print()
    print()
    print("No bound exceeded.  The designed instances reach ell*(floor(delta*n)+1)")
    print("exactly, so the SHARP Lean cap is attained and cannot be improved as a")
    print("worst-case statement; the coarser l*n form is loose by ~1/delta.  The")
    print("attack of check D meets ell/|F| exactly.")
