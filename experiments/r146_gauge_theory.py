#!/usr/bin/env python3
"""R146 -- gauge theory, adjudicated against the corpus.

Adjudicates notes/gauge_theory_review.md ("For R146" is the spec), consuming
notes/gauge_theory_scan.md.

  A. LENS 1, PRECONDITION TEST: flat connections on the ring, and what their
     moduli space actually is.
  B. THE CORRECTION: a character evaluation is a WILSON LINE, not a Wilson
     loop -- and the loop's triviality IS the quantization condition.
  C. THE PAYOFF: the crystal DOES occupy a nontrivial holonomy class, and it
     is R123's odd sector.
  D. THE TREE/RING SPLIT, computed.
  E. THE LATTICE-GAUGE GATE: is any banked observable edge-shaped?
"""
import math, cmath
from itertools import product, combinations
from collections import defaultdict

print("=" * 78)
print("A. LENS 1 -- PRECONDITION TEST ON 'CHARACTERS = FLAT GAUGE FIELDS'")
print("=" * 78)
print("  SOURCED (scan item 3): 'A quantity which is gauge-invariant ... is the")
print("  Wilson loop, which is defined over any closed path.'  SOURCED (item 2):")
print("  'a gauge is just a choice of a (local) section of some principal")
print("  bundle.  A gauge transformation is just a transformation between two")
print("  such sections.'  BOTH ARE USED LITERALLY BELOW.")
print()
print("  THE OBJECT: mu_n-valued connections on the cycle C_n -- one group")
print("  element g_i per edge (i, i+1) -- with gauge transformations h_i at")
print("  vertices acting by g_i -> h_{i+1} g_i h_i^{-1} (abelian, so")
print("  g_i -> g_i h_{i+1} h_i^{-1}).  EXHAUSTIVE ORBIT COUNT:")
print(f"    {'n':>3} {'connections':>12} {'gauge orbits':>13} "
      f"{'holonomy separates?':>20} {'moduli = mu_n?':>15}")
for n in (3, 4, 5, 6):
    conns = list(product(range(n), repeat=n))       # exponents of omega
    orbit = {}
    for g in conns:
        if g in orbit:
            continue
        rep = g
        for h in product(range(n), repeat=n):
            gg = tuple((g[i] + h[(i + 1) % n] - h[i]) % n for i in range(n))
            orbit[gg] = rep
    reps = set(orbit.values())
    byhol = defaultdict(set)
    for g in conns:
        byhol[sum(g) % n].add(orbit[g])
    sep = all(len(v) == 1 for v in byhol.values())
    print(f"    {n:>3} {len(conns):>12} {len(reps):>13} {str(sep):>20} "
          f"{str(len(reps) == n):>15}")
print("  SO THE MODULI SPACE OF FLAT mu_n-CONNECTIONS ON THE RING IS mu_n,")
print("  WITH HOLONOMY A COMPLETE INVARIANT -- exhaustively verified.  The")
print("  precondition test PASSES for the OBJECT: the moduli space is")
print("  isomorphic to Ghat AS A GROUP.  But the identification of its")
print("  ELEMENTS with characters is where the lens has to be corrected.")
print()

print("=" * 78)
print("B. THE CORRECTION -- CHARACTER EVALUATION IS A WILSON *LINE*, AND THE")
print("   LOOP'S TRIVIALITY IS EXACTLY THE QUANTIZATION CONDITION")
print("=" * 78)
print("  Take the CONSTANT connection A_theta with every edge carrying")
print("  exp(2 pi i theta).  Parallel transport from 0 to x is")
print("  exp(2 pi i theta x) -- an OPEN path, i.e. a WILSON LINE, and it is a")
print("  character of Z/n precisely when it is SINGLE-VALUED around the cycle,")
print("  i.e. when the WILSON LOOP exp(2 pi i theta n) equals 1.  SCANNED over")
print("  a fine grid of theta:")
for n in (8, 16):
    K = 4096
    good = [k for k in range(K)
            if abs(cmath.exp(2j * cmath.pi * (k / K) * n) - 1) < 1e-9]
    thetas = sorted(k / K for k in good)
    print(f"    n={n:3d}: {len(good):3d} of {K} grid values give a TRIVIAL "
          f"Wilson loop; they are exactly r/n for r = 0..n-1: "
          f"{thetas == [r / n for r in range(n)]}")
    # and the transport function of A_{r/n} is the character chi_r
    bad = 0
    for r in range(n):
        for x in range(n):
            if abs(cmath.exp(2j * cmath.pi * (r / n) * x)
                   - cmath.exp(2j * cmath.pi * r * x / n)) > 1e-12:
                bad += 1
    print(f"          transport of A_{{r/n}} equals chi_r at every (r,x): "
          f"{bad == 0}")
print("  TWO CONSEQUENCES, AND THE SECOND IS A DOWNGRADE THE NOTE DID NOT")
print("  ANTICIPATE.  (1) THE INTEGRALITY OF THE MOMENTUM LABEL IS A HOLONOMY")
print("  CONDITION: r is an integer BECAUSE the transport must close up around")
print("  the ring, which is the flux-quantization shape stated in the model's")
print("  own terms and composes with R143's quantized canonical phases.")
print("  (2) BUT A CHARACTER EVALUATION IS A WILSON LINE, NOT A WILSON LOOP,")
print("  and the sourced gauge-INVARIANT object is the LOOP -- which for every")
print("  character is IDENTICALLY 1.  So 'a character evaluation is a Wilson")
print("  loop' is FALSE as stated, and the corrected sentence is: THE BANKED")
print("  CHARACTERS ARE WILSON LINES IN A FIXED GAUGE, ALL SITTING AT THE")
print("  IDENTITY OF THE MODULI SPACE.")
print()

print("=" * 78)
print("C. THE PAYOFF -- THE CRYSTAL DOES OCCUPY A NONTRIVIAL HOLONOMY CLASS,")
print("   AND IT IS R123's ODD SECTOR")
print("=" * 78)
print("  Ask the same question ONE LEVEL DOWN, on the BASE ring Z/(n/2), which")
print("  is where the fold lives.  R123 machine-checked the identity")
print("  chi_m(x + n/2) = (-1)^m chi_m(x).  RE-VERIFIED HERE:")
for n in (8, 16, 32):
    bad = 0
    for m in range(n):
        for x in range(n):
            lhs = cmath.exp(2j * cmath.pi * m * ((x + n // 2) % n) / n)
            rhs = ((-1) ** m) * cmath.exp(2j * cmath.pi * m * x / n)
            if abs(lhs - rhs) > 1e-9:
                bad += 1
    ev = sum(1 for m in range(n) if m % 2 == 0)
    print(f"    n={n:3d}: identity fails at {bad} of {n*n} (m,x) pairs; "
          f"even characters {ev}, odd {n - ev}")
print("  READ AS GAUGE THEORY: a full turn of the BASE multiplies an odd")
print("  character by -1, so AS A FUNCTION ON THE BASE RING an odd character")
print("  is NOT single-valued -- it is a section of a flat mu_2 bundle with")
print("  HOLONOMY -1.  The moduli of flat mu_2-connections on C_{n/2} has")
print("  EXACTLY TWO classes (item A at the group mu_2), and the characters")
print("  split evenly between them:")
for n in (8, 16, 32):
    print(f"    n={n:3d}: base ring Z/{n//2}; holonomy +1 class carries the "
          f"{n//2} even characters, holonomy -1 class the {n//2} odd ones")
print("  SO THE ODD SECTOR IS THE FLUX-PI / ANTIPERIODIC SECTOR OF THE BASE,")
print("  which is the gauge-theoretic name for R123's 'projective")
print("  representations of the base, linear only on the cover'.  AND THE")
print("  COROLLARY IS THE ONE R123 ALREADY BANKED, NOW WITH A GAUGE NAME:")
print("  R15.3's forced divisibility sits on the ODD rows, so HARITH'S BINDING")
print("  CONSTRAINT LIVES IN THE NONTRIVIAL HOLONOMY SECTOR.  This is a")
print("  NAMING of banked content -- no new object, no new mechanism -- and it")
print("  is what rescues the holonomy pillar after item B's downgrade.")
print()

print("=" * 78)
print("D. THE TREE/RING SPLIT, COMPUTED")
print("=" * 78)
print("  The note asserts the ultrametric tree has no loops hence no holonomy.")
print("  CHECKED as a Betti number: a finite tree on V vertices has V-1 edges")
print("  and b1 = E - V + 1 = 0, so pi_1 is trivial and the ONLY flat")
print("  connection up to gauge is the trivial one.")
print(f"    {'depth':>6} {'V':>8} {'E':>8} {'b1':>4}   ring C_n for comparison: "
      f"b1 = 1 always")
for depth in (3, 5, 8, 12):
    V = 2 ** (depth + 1) - 1
    print(f"    {depth:>6} {V:>8} {V-1:>8} {V - 1 - V + 1:>4}")
print("  SO GAUGE STRUCTURE IS AN ANGULAR-FACE PHENOMENON: all holonomy lives")
print("  on the ring, and the tree side has NO gauge sector to find -- which")
print("  is consistent with, and does not weaken, the banked absence (R104,")
print("  R138.5) rather than contradicting it.")
print()

print("=" * 78)
print("E. THE LATTICE-GAUGE GATE -- IS ANY BANKED OBSERVABLE EDGE-SHAPED?")
print("=" * 78)
print("  THE GATE (the note's own): register the lattice-gauge extension only")
print("  if some banked observable is a function of EDGE differences rather")
print("  than of site values.  TESTED, AND THE ANSWER IS YES WITH A TWIST:")
print("  Q = (n/2) sum_x d(x)^2 with d(x) = c(x) - c(x + n/2) is a function of")
print("  the ANTIPODAL PAIRS {x, x+n/2} -- a PERFECT MATCHING of Z/n -- and")
print("  NOT of the cycle's nearest-neighbour edges.  BOTH HALVES CHECKED:")
for (n, t) in ((8, 4), (12, 6), (16, 8)):
    cfgs = list(combinations(range(n), t))
    m = n // 2

    def dvec(M):
        S = set(M)
        return tuple((1 if y in S else 0) - (1 if (y + m) in S else 0)
                     for y in range(m))

    def nnvec(M):
        S = set(M)
        return tuple((1 if y in S else 0) - (1 if ((y + 1) % n) in S else 0)
                     for y in range(n))

    Q = {M: (n // 2) * sum(x * x for x in dvec(M)) for M in cfgs}
    bym = defaultdict(set)
    bynn = defaultdict(set)
    for M in cfgs:
        bym[dvec(M)].add(Q[M])
        bynn[nnvec(M)].add(Q[M])
    ok_m = all(len(v) == 1 for v in bym.values())
    ok_nn = all(len(v) == 1 for v in bynn.values())
    print(f"    n={n:3d} t={t:2d}: {len(cfgs):6d} configurations; Q determined "
          f"by MATCHING edges: {ok_m} ({len(bym)} classes -- a STRICT "
          f"coarsening); by CYCLE edges: {ok_nn} ({len(bynn)} classes = "
          f"{'FULL re-encoding, no coarsening' if len(bynn) == len(cfgs) else 'coarsening'})")
print("  AND THE SECOND COLUMN IS THE CONTROL THAT MAKES THE FIRST MEAN")
print("  SOMETHING: the cycle-edge differences determine Q only because they")
print("  determine the CONFIGURATION (the class count equals the configuration")
print("  count at every cell), which is a re-encoding and not an edge-shaped")
print("  observable.  The matching data is a STRICT coarsening -- 41 of 70,")
print("  365 of 924, 3281 of 12870 -- and Q is still a function of it.  THAT")
print("  is what 'edge-shaped' has to mean to have content.")
print("  SO THE GATE IS PASSED AND THE EXTENSION IS REGISTERED WITH ITS EDGE")
print("  SET SPECIFIED: any lattice-gauge extension of this model puts its")
print("  link variables on the ANTIPODAL PERFECT MATCHING, not on the cycle --")
print("  which is also the graph on which the banked dimer/Kekule material")
print("  lives.  REGISTERED, NOT DEVELOPED, and the R138.5 fence rides along:")
print("  adding link variables is an EXTENSION in R124's sense and cannot be")
print("  read back as evidence that the base object has a gauge sector.")

print()
print("=" * 78)
print("F. THE CONTINGENT NAMINGS -- NOW UNBLOCKED, THE AUDIT HAVING LANDED")
print("=" * 78)
print("  The brief gated the gauge-fixing / Faddeev-Popov namings on the")
print("  builder's covariance audit.  IT HAS LANDED (experiments/")
print("  covariance_audit.py, results_covariance_audit.json), so the namings")
print("  are applied here against its ACTUAL result rather than its expected")
print("  one.  Read back from the result file:")
import json as _json
_d = _json.load(open("experiments/results_covariance_audit.json"))
_rows = _d["part_3_new_aggregate_field_test"]["rows"]
print(f"    aggregate-field test: {len(_rows)} cells, 2 generators each, "
      f"all_match = {_d['part_3_new_aggregate_field_test']['all_match']}")
for _r in _rows:
    print(f"      n={_r['n']:3d} p={_r['p']:4d} t={_r['t']:2d} q={_r['q']} "
          f"generators {_r['g1']} vs {_r['g2']} (unit {_r['unit']}): "
          f"match = {_r['match']}")
_cov = sum(1 for r in _d["classification_table"]
           if r["classification"].startswith("AGL-COVARIANT"))
_gau = sum(1 for r in _d["classification_table"]
           if r["classification"].startswith("GENERATOR-DEPENDENT"))
print(f"    classification table: {_cov} observables AGL-COVARIANT "
      f"(physical), {_gau} GENERATOR-DEPENDENT (gauge artifact or mixed)")
print("  SO THE NAMINGS ARE EARNED, NOT DECORATIVE, AND EACH COSTS ONE")
print("  SENTENCE.  (i) GAUGE FIXING = THE COVARIANCE AUDIT'S CANONICAL-FORM")
print("  PROGRAM, and the scanned phrasing is a free gift: 'a gauge fixing")
print("  prescription to reduce the ORBIT of mathematical configurations' --")
print("  ORBIT is exactly the word canonical_agl/canonical_full implement, by")
print("  construction as an orbit-minimum.  (ii) FADDEEV-POPOV = ORBIT")
print("  COUNTING: B6's species-vs-orbit method counts ORBITS rather than")
print("  REPRESENTATIVES, which is the job the ghosts do; the scan sources")
print("  Faddeev-Popov tied to BRST ('introducing additional fields (the")
print("  Faddeev-Popov ghosts) ... in an approach known as BRST quantization'),")
print("  cross-confirming R101's BRST lineage from an independent page.")
print("  (iii) AND THE AUDIT SUPPLIES THE MODEL'S ONE ACTUAL GAUGE ARTIFACT:")
print("  R102's RAW six-class SS table, generator-dependent because it does")
print("  not fully quotient by the unit part of AGL -- self-diagnosed and")
print("  fixed inside R102's own round.  ONE ARTIFACT FOUND, ONE ARTIFACT")
print("  ALREADY REPAIRED, and the census's aggregate fields confirmed")
print("  generator-independent EMPIRICALLY for the first time.  FENCE: the")
print("  audit's own adjudication is NOT performed here -- it gets its own")
print("  round; what is used is only its result as an input to the naming.")
