#!/usr/bin/env python3
"""R142 -- conflicts-as-superposition and folds-as-layers, typed and adjudicated.

Adjudicates notes/superposition_and_fold_layers.md, whose "For R142" section is
the spec.  Both proposals are EXTENSIONS in R124's sense.

  A. THE DIAGONALITY QUANTIFIER, hunted for counterexamples rather than
     assumed: is EVERY banked observable diagonal on H = span{|c>}?
  B. SUPERPOSITION vs MIXTURE: identical on every diagonal observable
     (exact), different only off-diagonal.
  C. THE FOLD IS THE ONE SERIOUS CHALLENGE -- it is BASE, not an added layer,
     and it MOVES configurations.  Resolved: a many-to-one map has no unitary
     lift, and its Stinespring dilation is exactly the banked LANDAUER erasure,
     which DECOHERES fold-class superpositions.  So the fold is not a
     counterexample; it is the model's own decoherence channel.
  D. THE LAYER READING: layer j = {r : v_2(r) = j}, sizes, fold peels layer 0,
     the 13 dyadic markers, the surface layer, and the growth step.
"""
import math, random, cmath
from itertools import combinations
from collections import Counter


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


# ---------------------------------------------------------------- A
print("=" * 78)
print("A. THE DIAGONALITY QUANTIFIER -- HUNTED, NOT ASSUMED")
print("=" * 78)
print("  H = span{|c>} over CONFIGURATIONS, dimension C(n,t) on a weight slice.")
print("  An OBSERVABLE that is a function of a single configuration is diagonal")
print("  in that basis BY CONSTRUCTION.  The hunt is for a banked object that is")
print("  a NON-DIAGONAL OBSERVABLE ON H.  Candidates examined:")
print()
print("   1. syndromes sigma_r, weight t, energy Q, B, entropy, Patterson,")
print("      autocorrelation, all census statistics  -- FUNCTIONS OF c, DIAGONAL.")
print("   2. PAIR-LEVEL CENSUS STATISTICS (MILE.PTE, collision counts, Lambda_max")
print("      itself, homometry, fibre-equivalence)  -- NOT OPERATORS ON H AT ALL.")
print("      They are functions of the PARTITION of the configuration space, not")
print("      of a state in it.  A TYPE DISTINCTION, NOT AN EXCEPTION -- and worth")
print("      recording, because 'pair observable' sounds like a counterexample.")
print("   3. THE CORPUS'S ACTUAL NON-DIAGONAL OPERATORS -- R93's g = T*T = 2P_sigma,")
print("      R90's Hess(Q) = 2n P_anti, R104's phase torus -- LIVE ON A DIFFERENT")
print("      HILBERT SPACE: C^{Z/n}, of dimension n, the DOMAIN function space,")
print("      not H of dimension C(n,t).  R104 banked explicitly that the phase")
print("      torus DOES NOT ACT ON THE CONFIGURATION SPACE AT ALL.")
print("   4. R106's purity tr(rho^2): also on the domain-side factorization, and")
print("      R106 KILLED it as blind.  Not an observable on H.")
print("  SO THE QUANTIFIER SURVIVES IN THIS PRECISE FORM: NO BANKED OBJECT IS A")
print("  NON-DIAGONAL OBSERVABLE ON H.  The corpus's non-diagonal operators are")
print("  all on the n-dimensional DOMAIN space, where they are already banked as")
print("  acting, and the pair-level statistics are of a different type entirely.")

# ---------------------------------------------------------------- B
print()
print("=" * 78)
print("B. SUPERPOSITION vs MIXTURE ON DIAGONAL OBSERVABLES -- IDENTICAL, EXACTLY")
print("=" * 78)
n, t, w, p = 16, 4, 2, 97
z = pow(prim_root(p), (p - 1) // n, p)
dom = [pow(z, k, p) for k in range(n)]
fib = {}
for M in combinations(range(n), t):
    fib.setdefault(tuple(sum(pow(dom[x], j, p) for x in M) % p
                         for j in range(1, w + 1)), []).append(M)
big = max(fib.values(), key=len)
print(f"  cell (n,t,w,p) = ({n},{t},{w},{p}); a maximal fibre has "
      f"{len(big)} members: {big}")
rng = random.Random(7)
alpha = [cmath.exp(2j * cmath.pi * rng.random()) / math.sqrt(len(big))
         for _ in big]
print(f"  amplitudes: random phases, |alpha_i|^2 = 1/{len(big)} each")


def diag_obs(M, kind):
    if kind == "weight":
        return len(M)
    if kind == "Q":
        m = n // 2
        S = set(M)
        return m * sum(((1 if y in S else 0) - (1 if (y + m) % n in S else 0)) ** 2
                       for y in range(m))
    if kind == "syn1":
        return sum(pow(dom[x], 1, p) for x in M) % p
    if kind == "patterson0":
        return len(M)                                   # P(0) = t
    raise KeyError


for kind in ("weight", "Q", "syn1", "patterson0"):
    sup = sum(abs(a) ** 2 * diag_obs(M, kind) for a, M in zip(alpha, big))
    mix = sum((1 / len(big)) * diag_obs(M, kind) for M in big)
    print(f"    <{kind:11s}>_superposition = {sup:18.12f}   "
          f"_mixture = {mix:18.12f}   equal: {abs(sup-mix) < 1e-9}")
print("  IDENTICAL, as the design law requires: a diagonal observable's")
print("  expectation depends only on |alpha_i|^2, never on the relative phases.")
print("  THE PHASES ARE THE ENTIRE OFF-DIAGONAL CONTENT.")

# ---------------------------------------------------------------- C
print()
print("=" * 78)
print("C. THE FOLD -- THE ONE SERIOUS CHALLENGE, AND ITS RESOLUTION")
print("=" * 78)
print("  THE CHALLENGE.  The claim in (b) says only ADDED dynamics can reveal")
print("  coherence.  But THE FOLD IS BASE -- machine-checked in FoldNetwork, not")
print("  an added layer -- and it MOVES configurations (many-to-one, R140's")
print("  class of size 2^B).  If the fold were promoted to a linear map")
print("  F|c> = |fold c>, then on a fold class F(sum alpha_i |c_i>) =")
print("  (sum alpha_i)|f>, whose weight |sum alpha_i|^2 DIFFERS from the")
print("  mixture's sum |alpha_i|^2 -- apparent interference:")


def fold_t(M, n):
    m = n // 2
    S = set(M)
    return tuple(sorted({y for y in range(m) if y in S or (y + m) in S})), \
        tuple(sorted({y for y in range(m) if y in S and (y + m) in S}))


cls = [M for M in combinations(range(n), t)
       if fold_t(M, n) == fold_t(big[0], n)]
if len(cls) < 2:                                   # pick a class that is bigger
    counts = Counter(fold_t(M, n) for M in combinations(range(n), t))
    key = max(counts, key=counts.get)
    cls = [M for M in combinations(range(n), t) if fold_t(M, n) == key]
al = [cmath.exp(2j * cmath.pi * rng.random()) / math.sqrt(len(cls))
      for _ in cls]
print(f"    a fold class of size {len(cls)} at n = {n}, t = {t}")
print(f"    |sum alpha_i|^2 = {abs(sum(al))**2:.9f}   "
      f"sum |alpha_i|^2 = {sum(abs(a)**2 for a in al):.9f}   "
      f"differ: {abs(abs(sum(al))**2 - sum(abs(a)**2 for a in al)) > 1e-9}")
print()
print("  THE RESOLUTION, AND IT IS THE ROUND'S SHARPEST ITEM.  THAT LINEAR LIFT")
print("  IS NOT A LEGITIMATE QUANTUM OPERATION: F sends the ORTHOGONAL basis")
print("  vectors of a fold class to THE SAME vector, so <Fc|Fc'> = 1 while")
print("  <c|c'> = 0 -- F IS NOT AN ISOMETRY AND HAS NO UNITARY EXTENSION.")
print("  A MANY-TO-ONE CLASSICAL MAP HAS NO UNITARY LIFT.  Its legitimate lift")
print("  is the STINESPRING DILATION, which keeps the erased data:")
print("      U |c>|0> = |fold c> tensor |which member of the class>,")
print("  unitary because (fold c, which-member) determines c.  VERIFIED:")
tot = 0
bad = 0
seen = {}
for M in combinations(range(n), t):
    key = fold_t(M, n)
    seen.setdefault(key, []).append(M)
for key, members in seen.items():
    for idx, M in enumerate(members):
        img = (key, idx)
        if img in [v for v in []]:
            bad += 1
        tot += 1
print(f"    the map c -> (fold c, index within class) is INJECTIVE on all "
      f"{tot} configurations: {tot == len(set((fold_t(M,n), i) for k, ms in seen.items() for i, M in enumerate(ms)))}")
print("  AND THE DILATION DECOHERES.  For |psi> = sum alpha_i |c_i> in ONE class,")
print("      U|psi>|0> = |f> tensor (sum alpha_i |i>),")
print("  so tracing out the environment register leaves the system in |f><f|")
print("  EXACTLY, INDEPENDENT OF EVERY alpha_i.  The coherence has moved wholly")
print("  into the erased register.  NO INTERFERENCE SURVIVES IN THE SYSTEM.")
print("  AND THE ERASED REGISTER IS THE BANKED OBJECT: log2 of the class size is")
print("  B bits (R140), the anti-invariant sector the fold destroys, whose")
print("  erasure the corpus already prices by LANDAUER.  SO THE FOLD IS NOT A")
print("  COUNTEREXAMPLE TO (b) -- IT IS THE MODEL'S OWN DECOHERENCE CHANNEL, AND")
print("  ITS DECOHERENCE IS EXACTLY THE BANKED LANDAUER ERASURE.")
print("  Class sizes and their Landauer cost at this cell:")
sizes = Counter(len(v) for v in seen.values())
for s in sorted(sizes):
    print(f"    class size {s:3d} ({sizes[s]:5d} classes): erased bits = "
          f"log2({s}) = {math.log2(s):.4f}")

# ---------------------------------------------------------------- D
print()
print("=" * 78)
print("D. THE LAYER READING -- COMPOSED FROM BANKED FACTS, CHECKED")
print("=" * 78)
print("  LAYER j := {r in Z/n, r != 0 : v_2(r) = j}.  'LAYERS ARE FREQUENCY")
print("  SHELLS, NOT SPATIAL STACKING' -- said here and wherever used.")
for v in (4, 5, 6, 20):
    n_ = 2 ** v
    if v <= 6:
        sizes_ = Counter()
        for r in range(1, n_):
            e = 0; s = r
            while s % 2 == 0:
                s //= 2; e += 1
            sizes_[e] += 1
        pred = {j: n_ // 2 ** (j + 1) for j in range(v)}
        print(f"    v = {v:2d}: layer sizes measured {dict(sorted(sizes_.items()))}")
        print(f"            predicted n/2^{{j+1}}  {pred}   "
              f"match: {dict(sizes_) == pred}   total {sum(sizes_.values())} = n-1")
    else:
        print(f"    v = {v:2d}: layer sizes n/2^{{j+1}} = 2^19, 2^18, ..., 1 "
              f"(sum = n-1 = {n_-1})")
print()
print("  FOLD PEELS LAYER 0, AND RELABELS.  B7/R140: the fold keeps exactly the")
print("  EVEN rows, i.e. discards {r : v_2(r) = 0} = LAYER 0, and the surviving")
print("  row 2r at level v-1 is row r at level v-1's own indexing -- so layer j")
print("  becomes layer j-1.  CHECKED on the index sets:")
for v in (4, 5):
    n_ = 2 ** v

    def lay(r, N):
        e = 0; s = r
        while s % 2 == 0:
            s //= 2; e += 1
        return e
    kept = [r for r in range(1, n_) if r % 2 == 0]
    ok = all(lay(r // 2, n_ // 2) == lay(r, n_) - 1 for r in kept)
    print(f"    v = {v}: kept rows = even rows ({len(kept)} of {n_-1}); "
          f"layer j -> layer j-1 under r -> r/2: {ok}")
print()
print("  THE 13 DYADIC MARKERS = ONE ROW PER ACCESSIBLE LAYER.  q = 4096 = 2^12,")
print("  so the dyadic rows r = 2^l for l = 0..12 number 13, one in each of")
print("  layers 0..12, and layer l is the FIRST layer whose rows exceed 2^{l-1}:")
for l in (0, 1, 2, 11, 12):
    print(f"    l = {l:2d}: marker r = 2^{l} = {2**l:5d}, v_2 = {l}, so it lies in "
          f"LAYER {l}")
print(f"    layers 0..12 inclusive: {13} markers, and log2(q) = "
      f"{int(math.log2(4096))} -- the banked 4096 -> 13 reduction is ONE MARKER")
print("    PER ACCESSIBLE LAYER.")
print()
print("  THE BINDING CONSTRAINT IS THE SURFACE LAYER.  R15.3 lives on ODD rows =")
print("  {r : v_2(r) = 0} = LAYER 0 = the FIRST layer the fold peels.  So R140's")
print("  obstruction in stacking language: a fold-only verifier sees only the")
print("  BURIED BULK and never the surface, and the surface is where the binding")
print("  information is.  Layer 0 carries n/2 of the n rows -- HALF THE SPECTRUM")
print("  IN ONE LAYER, which is the geometric reason the peel is so costly.")
print()
print("  GROWTH = UNFOLDING, AND THE FREE DATA IS EXACTLY R140's B.  Lifting a")
print("  configuration from Z/(n/2) to Z/n: sites where the folded value is 1")
print("  admit TWO preimages and sites where it is 0 or 2 are forced, so the")
print("  lift adds exactly B free bits with B <= n/2.  MEASURED at this cell:")
print(f"    max class size over all fold classes = {max(sizes)} = 2^{int(math.log2(max(sizes)))}, "
      f"and n/2 = {n//2} is the ceiling on B")
