#!/usr/bin/env python3
"""Is the non-block PTE family the SAME object at every prime?  Derivation first, then the test.

MOTIVATION.  The 14-prime sweep (recurrence test) gave 8/14 primes with a non-block orbit against a
chance expectation of 1.34/14.  Chance is dead; a universal construction would have given 14/14, so
that is dead too.  Before inventing a third theory, derive what the alternatives actually predict.

THE DERIVATION.
  Fix exponent sets A, B subset Z/n, |A| = |B| = a, disjoint, and put over Z[X]

        f_r(X) = sum_{i in A} X^{r i}  -  sum_{i in B} X^{r i},        r = 1..w.

  A non-block PTE pair at p (with h a primitive n-th root of unity mod p) is exactly
  f_r(h) = 0 mod p for r = 1..w.  Two regimes, and they are exhaustive for a FIXED (A,B):

   (i) IDENTITY.  Phi_n | gcd(f_1,...,f_w) over Q.  Then (A,B) is a PTE pair in Z[zeta_n] and
       therefore solves at EVERY p = 1 mod n.  Prediction: 14/14.
  (ii) ACCIDENT.  gcd = 1 over Q, so the resultant is a fixed NONZERO integer R(A,B) and the pair
       solves mod p only for the finitely many p | R.  Prediction for a random pair: the Poisson
       null, 1.34/14.

  Observed 8/14 is neither.  So EITHER the pair is not fixed across primes (a different accident
  each time, but drawn from a set far denser than chance), OR it is fixed and regime (i)-(ii) is the
  wrong dichotomy because the exponent labelling is not canonical.  Which brings the real point:

THE SYMMETRY I HAD BEEN QUOTIENTING BY IS TOO SMALL.
  The intrinsic object is a pair of SUBSETS OF mu_n.  Exponents are defined only after choosing a
  primitive n-th root h; another choice h^u (u in (Z/n)^*) relabels every exponent i -> u i.  So the
  exponent description is well defined only modulo the AFFINE group

        i  |->  u i + t ,      u in (Z/n)^*,  t in Z/n        (order  phi(n) * n  =  512  at n = 32)

  not modulo translations alone (order 32).  Every earlier orbit count in this corpus quotiented by
  translation only.  Cross-prime comparison of representatives is meaningless without the u part,
  because different primes get different primitive roots from primitive_root().

THE TEST AND ITS NULL, STATED BEFORE LOOKING.
  Compute the affine-canonical form of the orbit representative at each positive prime and compare.
  Under (ii) the pairs at distinct primes are independent draws from
        C(32,10) * C(22,10) / 512  ~  8e10  affine classes,
  so the chance that any two of the eight coincide is ~ 1e-10 (birthday over 28 pairs).  Therefore:

        ANY coincidence at all  =>  the family is ONE arithmetic object, not eight accidents,
        and the 6 absent primes are a Frobenius/splitting condition to be derived;
        NO coincidence         =>  it is a dense family of genuinely distinct solutions, and the
        question becomes why the density is ~6x the random-syndrome null.

Both outcomes are informative.  That is the point of fixing the null first.

Usage:  python3 experiments/nonblock_pte_cross_prime.py [--primes 1153 1217 ...]
"""

import argparse
import sys
from collections import defaultdict
from math import comb, exp, prod

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from decode_nonblock_pte import find, bits  # noqa: E402

N, W, A = 32, 4, 10


def units(n):
    from math import gcd
    return [u for u in range(1, n) if gcd(u, n) == 1]


def affine_canon(setA, setB, n):
    """Canonical form of the unordered pair {A,B} under i -> u*i + t."""
    best = None
    for u in units(n):
        ua = [(u * i) % n for i in setA]
        ub = [(u * i) % n for i in setB]
        for t in range(n):
            x = tuple(sorted((i + t) % n for i in ua))
            y = tuple(sorted((i + t) % n for i in ub))
            c = min((x, y), (y, x))
            if best is None or c < best:
                best = c
    return best


def trans_canon(setA, setB, n):
    best = None
    for t in range(n):
        x = tuple(sorted((i + t) % n for i in setA))
        y = tuple(sorted((i + t) % n for i in setB))
        c = min((x, y), (y, x))
        if best is None or c < best:
            best = c
    return best


def poisson_binomial_tail(ps, k):
    """P(X >= k) for independent Bernoulli(ps)."""
    dist = [1.0]
    for q in ps:
        nd = [0.0] * (len(dist) + 1)
        for i, v in enumerate(dist):
            nd[i] += v * (1 - q)
            nd[i + 1] += v * q
        dist = nd
    return sum(dist[k:])


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--primes", type=int, nargs="+", default=None)
    args = ap.parse_args()
    ps = args.primes or [1153, 1217, 1249, 1409, 1889, 2273, 2593, 2689]
    allp = [q for q in range(N * N, 4 * N * N) if isprime(q) and (q - 1) % N == 0][:14]

    print("=" * 100)
    print("PART 0 -- the null for the 14-prime sweep, computed exactly (Poisson-binomial).")
    print("=" * 100)
    lam = {p: comb(N, A) * comb(N - A, A) / 2 / p ** W / N for p in allp}
    pr = [1 - exp(-lam[p]) for p in allp]
    print(f"  sum of E[orbits] over the 14 primes : {sum(lam.values()):.3f}")
    print(f"  expected # primes with >= 1 orbit   : {sum(pr):.3f}")
    print(f"  observed                            : 8")
    print(f"  P(X >= 8) under the chance null     : {poisson_binomial_tail(pr, 8):.3e}")
    print(f"  P at the 4 largest primes alone     : "
          f"{prod(pr[-4:]) if False else poisson_binomial_tail(pr[-4:], 2):.3e}  (>=2 of last 4)")

    print()
    print("=" * 100)
    print("PART 1 -- affine-canonical representatives across primes.  Null: coincidence ~ 1e-10.")
    print("=" * 100)
    print(f"{'p':>6} {'#pairs':>7} {'orbits(trans)':>14} {'orbits(affine)':>15}  affine-canonical A | B")
    seen = defaultdict(list)
    for p in ps:
        pairs, d0, B, mu = find(N, p, W, A)
        torb = defaultdict(list)
        aorb = defaultdict(list)
        for x, y in pairs:
            sa, sb = bits(x, N), bits(y, N)
            torb[trans_canon(sa, sb, N)].append((x, y))
            aorb[affine_canon(sa, sb, N)].append((x, y))
        for rep in aorb:
            seen[rep].append(p)
        rep = sorted(aorb)[0] if aorb else None
        s = "" if rep is None else f"{list(rep[0])} | {list(rep[1])}"
        print(f"{p:>6} {len(pairs):>7} {len(torb):>14} {len(aorb):>15}  {s}")
        sys.stdout.flush()

    print()
    print("=" * 100)
    print("PART 2 -- verdict inputs")
    print("=" * 100)
    shared = {r: v for r, v in seen.items() if len(v) > 1}
    print(f"  distinct affine classes over all primes : {len(seen)}")
    print(f"  classes appearing at >1 prime           : {len(shared)}")
    for r, v in sorted(shared.items(), key=lambda kv: -len(kv[1])):
        print(f"     at {len(v)} primes {v}:  A={list(r[0])}  B={list(r[1])}")
    if not shared:
        print("     NONE -- eight genuinely distinct solutions; the question is the 6x density.")


if __name__ == "__main__":
    main()
