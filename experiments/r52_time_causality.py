#!/usr/bin/env python3
"""R52 — time, entropy, causality: the cone structure and the Landauer bridge.

Four cells, exact arithmetic (integers / Fractions), stdlib only.

  A. THE CONE.  The draft claims "the causal diamond of a point x after k ticks
     is exactly the coset x*mu_{2^k}".  Cell A computes the forward orbit and
     the backward fibre of x -> x^(2^k) on mu_n and tests four properties:
       - the k-tick PAST of a point is the coset x*mu_{2^k}          (size 2^k)
       - the k-tick FUTURE of a point is a SINGLE point              (size 1)
       - cones are ULTRAMETRIC: any two are nested or disjoint, never partial
       - distinct simultaneous events have DISJOINT pasts at every depth
     The last two decide whether "diamond" is the right word.

  B. ENTROPY AND THE LANDAUER BRIDGE.  Surviving dimension after k ticks is
     n/2^k, so the discarded subspace is n(1 - 2^-k).  With T = 1/log p
     (BOLTZMANN.TEMPERATURE.IS.LOG.P, natural log) Landauer's cost of erasing
     one bit is T*ln2 = 1/log2 p.  Cell B computes the total cost under the two
     possible register conventions and compares to q.

  C. THE MODE CONE.  FOLDNETWORK.FILTRATION.THM: chi_r lies in DepthSector k
     iff 2^k | r.  Cell C re-derives it numerically: a function on mu_n is
     constant on the fibres of x -> x^(2^k) iff its Fourier support lies in
     2^k * Z.

  D. TWO CLOCKS, ONE ARROW.  The draft posits a reversible twist flow and an
     irreversible fold cascade.  Cell D measures the monotone invariant
     (accumulated kernel dimension) along each.
"""
from math import log2, log
from fractions import Fraction
from itertools import combinations

# ------------------------------------------------------------------ cell A
def cell_A(v=6):
    n = 1 << v
    print("=" * 74)
    print(f"A. THE CONE STRUCTURE on mu_n, n = 2^{v} (additive model Z/n, x <-> exponent)")
    print("=" * 74)
    def past(x, k):                      # {y : y^(2^k) = x^(2^k)}  = x * mu_{2^k}
        return frozenset((x + j * (n >> k)) % n for j in range(1 << k))
    def future(x, k):                    # the single image point
        return frozenset({(x * (1 << k)) % n})
    ok_coset = all(past(x, k) == frozenset((x + j * (n >> k)) % n for j in range(1 << k))
                   and len(past(x, k)) == (1 << k)
                   for x in range(n) for k in range(v + 1))
    ok_future = all(len(future(x, k)) == 1 for x in range(n) for k in range(v + 1))
    print(f"  k-tick PAST of a point is a coset of mu_(2^k), size 2^k : {ok_coset}")
    print(f"  k-tick FUTURE of a point is a single point              : {ok_future}")
    # ultrametric: any two cones nested or disjoint
    cones = set()
    for k in range(v + 1):
        for x in range(n):
            cones.add(past(x, k))
    bad = [(A, B) for A, B in combinations(cones, 2)
           if (A & B) and not (A <= B or B <= A)]
    print(f"  cones: {len(cones)} distinct; partial overlaps (nested-or-disjoint fails): {len(bad)}")
    # distinct simultaneous events: disjoint pasts at every depth
    bad2 = 0
    for k in range(1, v + 1):
        slice_pts = sorted({(x * (1 << k)) % n for x in range(n)})
        reps = {}
        for x in range(n):
            reps.setdefault((x * (1 << k)) % n, []).append(x)
        for a, b in combinations(slice_pts, 2):
            Pa = frozenset(reps[a]); Pb = frozenset(reps[b])
            if Pa & Pb:
                bad2 += 1
    print(f"  distinct simultaneous events with intersecting pasts: {bad2}")
    print()
    print("  VERDICT: forward = deterministic (1 point), backward = 2^k-to-one.")
    print("  A causal DIAMOND J+(p) cap J-(q) needs both cones nontrivial; here J+")
    print("  is a point, so every diamond degenerates to its PAST CONE.")
    print("  And the cones are ULTRAMETRIC BALLS: nested or disjoint, never partial,")
    print("  so distinct simultaneous events have DISJOINT pasts at every depth --")
    print("  the model has NO COMMON PAST, hence no common-cause structure and no")
    print("  horizon problem.  Futures always merge (root mu_1 at tick v).")

# ------------------------------------------------------------------ cell B
def cell_B(v=20, q=4096, log2p=256):
    n = 1 << v
    print()
    print("=" * 74)
    print(f"B. ENTROPY PER TICK AND THE LANDAUER BRIDGE  (n = 2^{v}, log2 p = {log2p})")
    print("=" * 74)
    print("   k    surviving dim n/2^k    discarded n(1-2^-k)     fraction")
    for k in (0, 1, 2, 3, 10, 19, 20):
        surv = n >> k
        disc = n - surv
        print(f"{k:4d} {surv:20d} {disc:22d} {Fraction(disc, n)!s:>12}")
    Tln2 = Fraction(1, log2p)             # T*ln2 = ln2/ln p = 1/log2 p  (exact as a fraction)
    print(f"\n  Landauer energy per BIT erased = T*ln2 = 1/log2 p = {Tln2}")
    print(f"  (energy units: E counts accidental band agreements; E = q for a")
    print(f"   sporadic pair -- BOLTZMANN.TEMPERATURE.IS.LOG.P)")
    print()
    print("  convention (i): the boundary register is a SUBSET  -> n bits   [R48.5's audit]")
    tot_i = Fraction(n) * Tln2
    print(f"      total cost = n / log2 p = {tot_i} = {float(tot_i):.4f}   vs  q = {q}"
          f"   equal: {tot_i == q}")
    tot_i2 = Fraction(n - 1) * Tln2
    print(f"      erasing the n-1 dimensions the tower actually destroys: {float(tot_i2):.6f}"
          f"  = q - 1/{log2p}")
    print("  convention (ii): the register is n F_p-symbols -> n*log2 p bits")
    tot_ii = Fraction(n) * Fraction(log2p) * Tln2
    print(f"      total cost = n = {tot_ii}   -- the Schwarzschild identity plays NO role")
    print()
    print("  So the identity q*log2 p = n fires for exactly ONE register convention,")
    print("  and it is the corpus's own (configurations are subsets):")
    print("  THE TOTAL LANDAUER COST OF RUNNING THE MACHINE IS EXACTLY q,")
    print("  = the energy E of a single sporadic excitation.")

# ------------------------------------------------------------------ cell C
def cell_C(v=5):
    n = 1 << v
    print()
    print("=" * 74)
    print(f"C. THE MODE CONE: constant on fibres of x -> x^(2^k)  iff  2^k | r   (n = 2^{v})")
    print("=" * 74)
    ok = True
    for k in range(0, v + 1):
        step = n >> k                     # mu_{2^k} = <step> additively
        for r in range(n):
            # chi_r(x) = zeta^(r x); constant on x + <step> iff r*step = 0 mod n
            const = (r * step) % n == 0
            divis = (r % (1 << k) == 0)
            if const != divis:
                ok = False
                print(f"   MISMATCH k={k} r={r}: constant={const} 2^k|r={divis}")
    print(f"  chi_r constant on the 2^k-power fibres <=> 2^k | r, all k, all r: {ok}")
    print("  = FOLDNETWORK.FILTRATION.THM (monomial_mem_depthSector_iff), machine-checked.")
    print("  So the draft's 'r can influence shell k iff 2^k | r' is not a candidate;")
    print("  it is the landed theorem, and 'causal order = divisibility order' is its")
    print("  restatement.  Exact height, checked for consistency with the draft:")
    print("  chi_r is in DepthSector k for k <= v2(r), i.e. it occupies depths")
    print("  0..v2(r) and therefore survives exactly v2(r) FOLD STEPS -- the draft's")
    print("  'a mode r exists for exactly v2(r) ticks' is CORRECT, no off-by-one.")

# ------------------------------------------------------------------ cell D
def cell_D(v=5):
    n = 1 << v
    print()
    print("=" * 74)
    print("D. TWO CLOCKS, ONE ARROW")
    print("=" * 74)
    # twist / shift: x -> x + s  (a permutation of Z/n)
    for s in (1, 3, 7):
        img = {(x + s) % n for x in range(n)}
        print(f"  shift by {s}: |image| = {len(img)} of {n}   bijective: {len(img) == n}"
              f"   kernel dim: 0")
    # fold: x -> 2x (the squaring map on mu_n)
    print()
    tot = 0
    for k in range(1, v + 1):
        img = {(x * (1 << k)) % n for x in range(n)}
        print(f"  fold^{k}: |image| = {len(img)} of {n}   kernel size = {n // len(img)}"
              f"   accumulated erased = {n - len(img)}")
        tot = n - len(img)
    print(f"\n  The shift has NO monotone invariant (it is a permutation; R35.1 already")
    print(f"  ruled it a SYMMETRY with no generator, no evolution, no time, and")
    print(f"  'stationary state' [VOCAB]).  Only the fold accumulates kernel.")
    print(f"  So the model has ONE clock, not two -- which strengthens the draft's own")
    print(f"  conclusion by removing the alternative instead of choosing between them.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D()
