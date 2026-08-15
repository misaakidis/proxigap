#!/usr/bin/env python3
"""PRIZE ROUND 30 -- the partial-pullback stratum with e = 2 loose points.

REGISTERED (SESSION_SYNTHESIS 8.1).  The corpus's first non-block PTE family appears at n = 32 at
size a = d_0 + 2: "a union of blocks PLUS TWO LOOSE POINTS".  The MCA analogue of that shape is
Round 17's PARTIAL PULLBACK stratum (Theorem P-P3) with e = 2: an agreement set consisting of `a`
full cosets of mu_m together with e = 2 further points in e distinct further cosets.

FIRST DRAFT OF THIS SCRIPT MEASURED THE WRONG THING and the correction is recorded here.  It ran
the stratum against RANDOM pairs (f1,f2) and compared with N_stratum * q^{1-sigma_s}.  That
prediction is wrong for random pairs: P-P3 is a CONSTRUCTION, and its descent requires f1+gamma f2
to be constant on each full coset, which a random pair satisfies only with probability q^{-(m-1)a}.
Measured: at (m,a,e) = (4,3,1) the random-pair count was 0 against a "pullback" prediction of 11.5
per trial and a generic prediction of 1.3e-5 -- i.e. random pairs follow the GENERIC law, exactly as
they should.  The stratum is a statement about ADVERSARIAL pairs, so the pairs here are pullbacks.

WHAT IS MEASURED NOW, and the kill criterion, fixed before running:

  (A) DESCENT IS EXACT ON THE STRATUM.  For f_i = g_i(x^m) a pullback pair, every bad direction
      witnessed by a stratum set (a full cosets + e loose points) must be a bad direction of
      (g1,g2) at level s = n/m with surplus sigma_s = a + e - k/m.  KILL: if the stratum's
      direction set equals the level-s direction set, e = 2 adds nothing and the corpus's
      non-block shape has no MCA analogue.

  (B) IS THERE ANYTHING OFF THE STRATUM?  At n = 16, where C(n, k+sigma) is affordable, enumerate
      EVERY agreement set for the same pullback pair and ask whether any bad direction is witnessed
      only by sets that are not partial pullbacks.  KILL: if every witness is a partial pullback,
      the two functors are complete FOR PULLBACK PAIRS at n = 16.

Run:  python3 experiments/prize_round30_partial_pullback_20260815.py [--trials 40]
"""

import argparse
import functools
import itertools
from math import comb

import numpy as np

print = functools.partial(print, flush=True)


def mu(n, q):
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError(f"no mu_{n} in F_{q}")


def parity_check(dom, A, q, k):
    """Basis of the left kernel of the |A| x k Vandermonde -- shape (|A|-k, |A|)."""
    M = np.array([[pow(dom[i], j, q) for j in range(k)] for i in A], dtype=np.int64)
    m = len(A)
    aug = np.concatenate([M % q, np.eye(m, dtype=np.int64)], axis=1)
    r = 0
    for c in range(k):
        piv = next((i for i in range(r, m) if aug[i, c] % q), None)
        if piv is None:
            continue
        aug[[r, piv]] = aug[[piv, r]]
        aug[r] = aug[r] * pow(int(aug[r, c]), q - 2, q) % q
        for i in range(m):
            if i != r and aug[i, c] % q:
                aug[i] = (aug[i] - aug[i, c] * aug[r]) % q
        r += 1
    return aug[r:, k:] % q


def directions(dom, sets, f1, f2, q, k):
    """All (alpha:beta) with alpha f1 + beta f2 close on some set of `sets`; with witnesses."""
    out = {}
    for A in sets:
        H = parity_check(dom, A, q, k)
        if H.size == 0:
            continue
        u = H.dot(np.array([f1[i] for i in A], dtype=object)) % q
        v = H.dot(np.array([f2[i] for i in A], dtype=object)) % q
        if not (u.any() or v.any()):
            continue
        if any((int(u[i]) * int(v[j]) - int(v[i]) * int(u[j])) % q
               for i in range(len(u)) for j in range(i + 1, len(u))):
            continue
        j0 = next(i for i in range(len(u)) if u[i] % q or v[i] % q)
        al, be = int(v[j0]) % q, (-int(u[j0])) % q
        d = (al * pow(be, q - 2, q) % q, 1) if be else (1, 0)
        out.setdefault(d, []).append(tuple(A))
    return out


def cosets(n, m):
    step = n // m
    return [[i + t * step for t in range(m)] for i in range(step)]


def stratum_sets(n, m, a, e):
    cos = cosets(n, m)
    step = n // m
    out = []
    for S in itertools.combinations(range(step), a):
        rest = [c for c in range(step) if c not in S]
        for E in itertools.combinations(rest, e):
            base = [x for c in S for x in cos[c]]
            for pick in itertools.product(*(cos[c] for c in E)):
                out.append(tuple(sorted(base + list(pick))))
    return out


def is_partial_pullback(A, n, m):
    """Return (a, e) if A is `a` full cosets + e points in e distinct further cosets, else None."""
    step = n // m
    per = {}
    for i in A:
        per.setdefault(i % step, []).append(i)
    a = sum(1 for v in per.values() if len(v) == m)
    part = [v for v in per.values() if len(v) != m]
    if any(len(v) != 1 for v in part):
        return None
    return (a, len(part))


def partA(q, n, k, m, a, e, trials, seed):
    dom = mu(n, q)
    s, kp = n // m, k // m
    sigma_s = a + e - kp
    sigma = m * sigma_s - (m - 1) * e
    assert a * m + e == k + sigma
    sets_n = stratum_sets(n, m, a, e)
    dom_s = mu(s, q)
    # match the level-s domain to the quotient of the level-n one
    pi = [dom.index(x) if False else None for x in dom]
    quo = [dom_s.index(pow(x, m, q)) for x in dom]
    sets_s = list(itertools.combinations(range(s), a + e))
    rng = np.random.default_rng(seed)
    agree, extra_n, extra_s = 0, 0, 0
    for _ in range(trials):
        g1 = [int(x) for x in rng.integers(0, q, s)]
        g2 = [int(x) for x in rng.integers(0, q, s)]
        f1 = [g1[quo[i]] for i in range(n)]
        f2 = [g2[quo[i]] for i in range(n)]
        Dn = set(directions(dom, sets_n, f1, f2, q, k))
        Ds = set(directions(dom_s, sets_s, g1, g2, q, kp))
        agree += (Dn == Ds)
        extra_n += len(Dn - Ds)
        extra_s += len(Ds - Dn)
    return dict(q=q, n=n, k=k, m=m, a=a, e=e, s=s, kp=kp, sigma_s=sigma_s,
                sigma=sigma, N=len(sets_n), trials=trials, agree=agree,
                extra_n=extra_n, extra_s=extra_s)


def partB(q, n, k, m, sigma, trials, seed):
    """Exhaustive over ALL agreement sets, for pullback pairs.  n small."""
    dom = mu(n, q)
    s, kp = n // m, k // m
    dom_s = mu(s, q)
    quo = [dom_s.index(pow(x, m, q)) for x in dom]
    allsets = list(itertools.combinations(range(n), k + sigma))
    rng = np.random.default_rng(seed)
    tot, off, offdir = 0, 0, 0
    shapes = {}
    for _ in range(trials):
        g1 = [int(x) for x in rng.integers(0, q, s)]
        g2 = [int(x) for x in rng.integers(0, q, s)]
        f1 = [g1[quo[i]] for i in range(n)]
        f2 = [g2[quo[i]] for i in range(n)]
        D = directions(dom, allsets, f1, f2, q, k)
        tot += len(D)
        for d, wits in D.items():
            sh = [is_partial_pullback(A, n, m) for A in wits]
            for x in sh:
                shapes[x] = shapes.get(x, 0) + 1
            off += sum(1 for x in sh if x is None)
            if all(x is None for x in sh):
                offdir += 1
    return dict(q=q, n=n, k=k, m=m, sigma=sigma, trials=trials, n_sets=len(allsets),
                dirs=tot, witnesses_off_stratum=off, dirs_only_off_stratum=offdir,
                shapes=dict(sorted(shapes.items(), key=lambda kv: -kv[1])[:8]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=40)
    args = ap.parse_args()
    print("PRIZE ROUND 30 -- partial pullback, e loose points, ADVERSARIAL (pullback) pairs")
    print()
    print("PART A -- does the e-loose-point stratum descend EXACTLY to level s?")
    print(f"{'q':>5} {'n':>4} {'k':>3} {'m':>3} {'a':>2} {'e':>2} {'s':>3} {'sig_s':>5} "
          f"{'sig':>4} {'N':>7} {'trials':>6} {'D_n==D_s':>9} {'extra@n':>8} {'extra@s':>8}")
    for (q, n, k, m, a, e) in [(97, 32, 8, 4, 3, 2), (193, 32, 8, 4, 3, 2),
                               (97, 32, 8, 4, 2, 2), (97, 32, 8, 4, 4, 2),
                               (97, 32, 8, 8, 2, 2), (193, 32, 8, 8, 2, 2),
                               (97, 32, 8, 4, 3, 1), (97, 16, 4, 4, 3, 2),
                               (193, 16, 4, 4, 3, 2), (97, 16, 4, 2, 3, 2)]:
        try:
            r = partA(q, n, k, m, a, e, args.trials, seed=q + n + m)
        except AssertionError:
            continue
        print(f"{q:>5} {n:>4} {k:>3} {m:>3} {a:>2} {e:>2} {r['s']:>3} {r['sigma_s']:>5} "
              f"{r['sigma']:>4} {r['N']:>7} {r['trials']:>6} "
              f"{str(r['agree']) + '/' + str(r['trials']):>9} "
              f"{r['extra_n']:>8} {r['extra_s']:>8}")
    print()
    print("PART B -- exhaustive at n = 16: is every witness of a pullback pair a partial pullback?")
    print(f"{'q':>5} {'n':>4} {'k':>3} {'m':>3} {'sig':>4} {'#sets':>8} {'trials':>6} "
          f"{'dirs':>6} {'wit off':>8} {'dirs only off':>13}   shapes(a,e)")
    for (q, n, k, m, sigma) in [(97, 16, 4, 2, 2), (97, 16, 4, 4, 2), (97, 16, 8, 2, 2),
                                (193, 16, 4, 4, 2), (97, 16, 4, 4, 3), (97, 16, 8, 4, 3)]:
        if comb(n, k + sigma) > 20000:
            print(f"{q:>5} {n:>4} {k:>3} {m:>3} {sigma:>4}   skipped (too many sets)")
            continue
        r = partB(q, n, k, m, sigma, max(4, args.trials // 8), seed=q + m)
        print(f"{q:>5} {n:>4} {k:>3} {m:>3} {sigma:>4} {r['n_sets']:>8} {r['trials']:>6} "
              f"{r['dirs']:>6} {r['witnesses_off_stratum']:>8} "
              f"{r['dirs_only_off_stratum']:>13}   {r['shapes']}")


if __name__ == "__main__":
    main()
