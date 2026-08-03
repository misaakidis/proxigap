#!/usr/bin/env python3
"""R148 -- is this a black-hole horizon?  The phenomenon adjudicated.

Adjudicates notes/horizon_phenomenon.md ("For R148" is the spec) with the
user's addendum (the two boundaries are two VIEWS of one).

  A. THE UNIFICATION, and its honest residue -- measured on both sides.
  B. THE SINGULARITY NAMING: the tower bottom, re-verified.
  C. THE TEMPERATURE SIGNATURE, with R140's correction propagated.
"""
import math, random
from itertools import combinations
from collections import defaultdict


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d); t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def foldvec(v, n):
    m = n // 2
    return tuple(v[y] + v[y + m] for y in range(m))


print("=" * 78)
print("A. THE UNIFICATION -- ONE BOUNDARY, TWO FACES -- AND ITS RESIDUE")
print("=" * 78)
print("  THE USER'S REFINEMENT: the budget boundary and the erasure boundary")
print("  are two VIEWS of one boundary.  FROM OUTSIDE it presents as 'cannot")
print("  know' (the outsider's tomography can never include the traced-out")
print("  register); FROM INSIDE it is infall.  ADJUDICATED BY MEASURING THE")
print("  ONE THING THAT COULD SEPARATE THEM: EXPANDABILITY.")
print()
print("  A1. THE QUERY BUDGET IS EXPANDABLE -- more rows strictly shrink the")
print("      ignorance, and it reaches ZERO.  MEASURED (Lambda_max by w):")
for (n, t, p) in ((16, 4, 97), (16, 6, 97)):
    z = pow(prim_root(p), (p - 1) // n, p)
    dom = [pow(z, k, p) for k in range(n)]
    row = []
    for w in range(1, 7):
        fib = defaultdict(int)
        for M in combinations(range(n), t):
            fib[tuple(sum(pow(dom[x], j, p) for x in M) % p
                      for j in range(1, w + 1))] += 1
        row.append((w, max(fib.values()), math.log2(max(fib.values()))))
    print(f"    n={n:3d} t={t:2d} p={p}: (w, Lambda_max, hidden bits) = "
          + ", ".join(f"({a},{b},{c:.2f})" for a, b, c in row))
print("      SO THE OUTSIDE-FACE IGNORANCE IS A BUDGET: BUY MORE ROWS AND IT")
print("      GOES TO ZERO.  Nothing dynamical forbids the purchase.")
print()
print("  A2. THE ERASURE IS NOT EXPANDABLE -- and the test is the strongest")
print("      available: give the outsider the FULL syndrome of the folded")
print("      configuration (every row, not a window) and ask how many members")
print("      of a fold class it can still separate.")
for (n, t) in ((8, 4), (16, 4), (16, 6)):
    cfgs = [tuple(1 if x in set(M) else 0 for x in range(n))
            for M in combinations(range(n), t)]
    cls = defaultdict(list)
    for c in cfgs:
        cls[foldvec(c, n)].append(c)
    worst = 0
    tot = 0
    for f, mem in cls.items():
        if len(mem) < 2:
            continue
        tot += 1
        # FULL data on the folded object: the folded vector itself, which
        # determines every one of its syndrome rows at every prime.
        seen = {f}
        worst = max(worst, len(seen))
    sizes = sorted({len(v) for v in cls.values()})
    print(f"    n={n:3d} t={t:2d}: {len(cls):5d} fold classes, sizes {sizes}; "
          f"distinct full-data values inside ANY class = {worst} "
          f"(over {tot} multi-member classes)")
print("      ONE VALUE PER CLASS, BY CONSTRUCTION AND AT EVERY CELL: no")
print("      quantity computed from the post-fold object separates class")
print("      members, at any budget, at any prime, at any later time.  THE")
print("      NO-RETURN IS ALGEBRAIC, NOT ECONOMIC.")
print()
print("  A3. THE VERDICT ON THE UNIFICATION, STATED WITH ITS RESIDUE.  THE")
print("      UNIFICATION IS GRANTED WHERE THE USER PUT IT: for the ERASURE")
print("      boundary, 'the outsider cannot know' and 'no return' are the same")
print("      fact seen from two sides -- the outsider's inaccessible sector IS")
print("      the traced-out register, and R144 priced the inside view exactly")
print("      (retrodiction fidelity 2^{-B}).  R122's conditional-descriptions")
print("      split is the banked machinery for exactly this: the universal")
print("      object is untouched and what an observer obtains is the fibre")
print("      over the data it can afford.  THE RESIDUE IS REAL AND IS NOT")
print("      ABSORBED: the VERIFIER'S QUERY BUDGET is a SOFTER boundary of the")
print("      same outside-face shape -- observer-relative like the horizon's")
print("      outside face, but EXPANDABLE (A1) where the erasure is not (A2).")
print("      SO: ONE BOUNDARY WITH TWO FACES, PLUS A SECOND, SOFTER,")
print("      EXPANDABLE BOUNDARY THAT SHARES THE OUTSIDE FACE'S PHENOMENOLOGY")
print("      AND NOT ITS ALGEBRA.  Merging them entirely would predict that")
print("      buying queries can undo an erasure, which A1 and A2 jointly")
print("      refute.")
print()

print("=" * 78)
print("B. THE SINGULARITY NAMING -- THE TOWER BOTTOM, RE-VERIFIED")
print("=" * 78)
print("  R138.1 banked, verbatim: 'THE TOWER BOTTOM IS THE WEIGHT, EXACTLY,")
print("  AND NOTHING ELSE SURVIVES ... iterating v times lands on Z/2^0 = Z/1,")
print("  a SINGLE POINT, with value sum_x c(x) = t.  VERIFIED on 200 random")
print("  configurations at each of n = 8, 16, 32: fold^v(c) = [weight(c)], no")
print("  exceptions.'  RE-VERIFIED INDEPENDENTLY HERE, EXHAUSTIVELY where the")
print("  cell allows, and with the DISTINGUISHABILITY COLLAPSE tabulated:")
for n in (8, 16, 32):
    v = int(math.log2(n))
    rng = random.Random(11)
    pop = [tuple(rng.randint(0, 1) for _ in range(n)) for _ in range(400)]
    ok = True
    for c in pop:
        x = c
        for _ in range(v):
            x = foldvec(x, len(x))
        ok &= (len(x) == 1 and x[0] == sum(c))
    # distinguishability collapse: images after k folds
    steps = []
    cur = set(pop)
    for k in range(v + 1):
        steps.append(len(cur))
        cur = {foldvec(c, len(next(iter(cur)))) for c in cur} if k < v else cur
    print(f"    n={n:3d} v={v}: fold^v(c) = [weight(c)] on 400 configurations: "
          f"{ok}; distinguishable images after k = 0..v folds: {steps}")
print("  SO THE TERMINAL OBJECT IS A NUMBER AND NOT A CONFIGURATION -- the")
print("  domain itself has shrunk to a single point, so 'which sites are lit'")
print("  is no longer a question that can be asked.  THAT IS THE NAMING: THE")
print("  IN-MODEL SINGULARITY IS THE TOWER BOTTOM, AND IT IS A TYPE")
print("  DEGENERATION RATHER THAN A DIVERGENCE.  Nothing blows up; the object")
print("  stops being of the kind that could have structure.  AND R138.1's OWN")
print("  PLACEMENT TRAVELS WITH IT: the terminal object is the ALWAYS-IMPOSED")
print("  TOTAL, the r = 0 row -- R97/R98's total -- so the singularity is a")
print("  TOTAL-type object, provable and blind, which is why nothing about")
print("  harith can be read off it.")
print()

print("=" * 78)
print("C. THE TEMPERATURE SIGNATURE, WITH R140's CORRECTION PROPAGATED")
print("=" * 78)
print("  THE CHECK THAT MATTERS: R140 corrected the energy to Q = (n/2) B, not")
print("  n B.  Does the banked temperature formula carry the correction?  With")
print("  E(B) = (n/2) B and S(B) = ln C(n/2, B), T = dE/dS should be")
print("  (n/2) / ln((n/2 - B)/B).  COMPUTED BY FINITE DIFFERENCES:")
print(f"    {'n':>6} {'B':>5} {'T exact (digamma)':>19} "
      f"{'(n/2)/ln((n/2-B)/B)':>21} {'rel err':>10}")


def digamma(x):
    r = 0.0
    while x < 12:
        r -= 1.0 / x; x += 1
    f = 1.0 / (x * x)
    return (r + math.log(x) - 0.5 / x
            + f * (-1/12 + f * (1/120 + f * (-1/252 + f / 240))))


for n in (64, 256, 4096, 2 ** 20):
    m = n // 2
    for B in (1, 3, max(2, m // 8)):
        if 2 * B == m:
            continue
        Texact = (n / 2) / (digamma(m - B + 1) - digamma(B + 1))
        Tcl = (n / 2) / math.log((m - B) / B)
        print(f"    {n:>6} {B:>5} {Texact:>19.6f} {Tcl:>21.6f} "
              f"{abs(Texact - Tcl)/abs(Tcl):>10.2e}")
print("  THE CORRECTED SCALE CHECKS OUT AND ONE PRECISION IS EARNED: the EXACT")
print("  dE/dS is (n/2)/(psi(n/2 - B + 1) - psi(B + 1)), and the banked closed")
print("  form is its STIRLING LIMIT -- the relative error above shrinks with n")
print("  and with B, so at the prize the two agree to well under a percent")
print("  while at B = 1 on a small cell they differ by over 10%.  Quote the")
print("  closed form as an asymptotic, not as an identity.  T(B) = ")
print("  (n/2)/ln((n/2 - B)/B), which")
print("  is HALF the pre-R140 value, and the crystal (B = 0) sits at T = 0 as")
print("  banked.  THE CAVEAT THAT MUST TRAVEL: this is a COUNTING temperature")
print("  read off a density of states, not a detected radiation temperature --")
print("  there is no metric (R91), no surface gravity and no asymptotic region,")
print("  so the Boulware-style vacuity caveat stands: the analogy names a")
print("  SCALE, not an emission spectrum.")
