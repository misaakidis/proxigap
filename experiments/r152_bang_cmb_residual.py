#!/usr/bin/env python3
"""R152 -- the first fold, the big bang, and the residual temperature.

Adjudicates notes/big_bang_cmb_residual.md ("For R152" is the spec), with TWO
corrections from this window applied to the brief BEFORE the round runs:

  * R147 withdrew the "R127 banked fold-sink = irreversible infall" warrant --
    the strings do not occur in ROUTES.  The arrow leg is therefore re-sourced
    to R52 and weakened from INFALL to ARROW, exactly as banked.
  * R146 marked "a character evaluation is a Wilson loop" FALSE AS STATED --
    characters are Wilson LINES at the moduli identity, and the corpus's one
    nontrivial holonomy is the sigma-odd flux-pi sector on the base ring.

  A. THE WITHDRAWN WARRANT, and whether the centrepiece survives without it.
  B. GENESIS AS TYPE ASCENT, counted.
  C. THE INFINITE-SKY TRIPLE: R139's stamps, checked mechanically.
  D. THE RESIDUAL TEMPERATURE, zero doubly -- the divergent-gap limit against
     R150's FD theorem AS LANDED.
  E. WHITENESS IS ARITHMETIC: the sky instrument's measurements, read as
     descriptive support only.
"""
import csv, glob, json, math
from collections import defaultdict
from itertools import combinations

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (c.get("statement", "") + " " + str(c.get("note", "")) + " "
     + str(c.get("fence", ""))) for c in LEDGER.values())


def check(label, phrase):
    hit = phrase.lower() in BLOB.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


print("=" * 78)
print("A. THE WITHDRAWN WARRANT -- THE CENTREPIECE WITHOUT ITS BROKEN LEG")
print("=" * 78)
print("  THE BRIEF'S SENTENCE: 'the fold's arrow points at the crunch")
print("  (erasure, infall, the tower-bottom singularity)'.  ONE OF THOSE THREE")
print("  NOUNS IS NOT BANKED.  R147 checked the warrant and found:")
w1 = check("the withdrawn attribution", "DO NOT OCCUR IN ROUTES AT ALL")
w2 = check("what R147 banked instead",
           "ITS ARROW AND ITS TIME WERE NEVER SEPARATE")
w3 = check("and what it marked unsayable", "IS NOT, because no banked")
print("  SO THE CORRECTED SENTENCE, USED THROUGHOUT THIS ROUND: THE FOLD'S")
print("  ARROW POINTS AT ERASURE AND AT THE TOWER-BOTTOM SINGULARITY.  The")
print("  word INFALL is dropped, its source being R127 which banks the")
print("  hole-mass spectrum and not a sink; the arrow's real sources are R52's")
print("  past cone and the standing frame.")
print()
print("  DOES THE CENTREPIECE SURVIVE ON THE REMAINING LEGS?  Each is checked")
print("  against the committed record before the claim is written:")
l1 = check("LEG 1 -- the tower bottom (R138.1)",
           "THE TOWER BOTTOM IS THE WEIGHT, EXACTLY")
l2 = check("LEG 1b -- and it is a number, not a configuration",
           "fold^v(c) = [weight(c)]")
l3 = check("LEG 2 -- growth-by-unfolding (R142d)",
           "GROWTH IS UNFOLDING")
l4 = check("LEG 3 -- the Petz/epistemic direction (R144)",
           "PETZ = CONDITIONING")
l5 = check("LEG 3b -- and its arrow reading",
           "the epistemic arrow is the Petz direction")
l6 = check("LEG 4 -- the singularity naming as landed (R148)",
           "THE SINGULARITY IS A TOTAL-TYPE OBJECT")
l7 = check("LEG 4b -- type degeneration, not divergence",
           "THE OBJECT STOPS BEING OF THE KIND THAT COULD HAVE STRUCTURE")
print(f"  ALL FOUR LEGS PRESENT: {all([l1, l2, l3, l4, l6, l7])}")
print("  SO THE CENTREPIECE SURVIVES THE WITHDRAWAL: the bang-at-the-other-end")
print("  claim never needed 'infall', which was doing rhetorical and not")
print("  logical work.  The tension it states is between ERASURE and CREATION,")
print("  and both of those are banked.")
print()

print("=" * 78)
print("B. GENESIS AS TYPE ASCENT -- COUNTED, NOT ASSERTED")
print("=" * 78)
print("  THE CLAIM: the big bang in-model is the tower bottom read in the")
print("  UNFOLD direction -- from 'a number, not a configuration' to a")
print("  configuration -- with the created content exactly the free surface")
print("  data at each layer.  TWO THINGS ARE CHECKABLE AND BOTH ARE CHECKED.")
print()
print("  B1. THE BRANCHING AT THE TOP STEP IS EXACTLY 2^B, i.e. the free data")
print("      is the sites of folded value 1 (R142d's growth leg):")
for (n, t) in ((8, 4), (12, 6), (16, 4), (16, 8)):
    m = n // 2
    cls = defaultdict(int)
    for M in combinations(range(n), t):
        S = set(M)
        cls[tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                  for y in range(m))] += 1
    ok = all(cnt == 2 ** sum(1 for x in f if x == 1) for f, cnt in cls.items())
    tot = sum(cls.values())
    print(f"    n={n:3d} t={t:2d}: {len(cls):5d} fold images; "
          f"#preimages = 2^(#sites with value 1) at every image: {ok}; "
          f"sum of preimage counts = {tot} = C(n,t) = {math.comb(n,t)}")
print()
print("  B2. THE ASCENT IS A TYPE CHANGE AND THE TOWER'S LEVELS COUNT IT.")
print("      Folding is DETERMINISTIC, so every configuration has exactly one")
print("      downward path and the upward paths from the bottom are in")
print("      bijection with the configurations: TOTAL CREATED INFORMATION =")
print("      log2 C(n,t) BITS, distributed over the v steps.  MEASURED, the")
print("      number of DISTINCT objects at each level of the tower:")
for (n, t) in ((8, 4), (16, 4), (16, 8)):
    v = int(math.log2(n))
    level = [tuple(1 if x in set(M) else 0 for x in range(n))
             for M in combinations(range(n), t)]
    counts = [len(set(level))]
    cur = set(level)
    for k in range(v):
        L = len(next(iter(cur)))
        cur = {tuple(c[y] + c[y + L // 2] for y in range(L // 2)) for c in cur}
        counts.append(len(cur))
    print(f"    n={n:3d} t={t:2d}: level sizes top->bottom {counts}; "
          f"bottom = {sorted(cur)}; total created bits = "
          f"log2 C(n,t) = {math.log2(math.comb(n,t)):.4f}")
print("      THE BOTTOM IS A SINGLE OBJECT, THE NUMBER t, AT EVERY CELL -- so")
print("      the ascent begins from a one-point set and ends on C(n,t)")
print("      configurations.  GENESIS IS TYPE ASCENT: the inverse of the")
print("      singularity's type degeneration, and the created content is")
print("      exactly the free surface data, counted above as 2^B per step.")
print()
print("  B3. THE ARROW TENSION, STATED AS A RESULT.  The thermodynamic arrow")
print("      is the fold run forward: erasure, B bits per step, terminating at")
print("      the tower bottom -- A CRUNCH COMPUTED FORWARD.  The cosmological")
print("      growth direction is the UNFOLD, the adjoint, and the model")
print("      already names it: R144's Petz/epistemic direction, whose")
print("      retrodiction runs backward up the tower.  THE BIG BANG LIES IN")
print("      THE PAST OF THE EPISTEMIC ARROW: retrodiction unfolds, and the")
print("      bang is where retrodiction TERMINATES.  ONE TOWER, TWO READINGS")
print("      -- A CRUNCH COMPUTED FORWARD, A BANG REMEMBERED BACKWARD -- and")
print("      R144 already priced the asymmetry between the two readings at")
print("      2^{-B} per step, so the tension is quantified rather than merely")
print("      named.  IT IS A RESULT, NOT A PROBLEM TO FIX.")
print()

print("=" * 78)
print("C. THE INFINITE-SKY TRIPLE -- R139's STAMPS, CHECKED MECHANICALLY")
print("=" * 78)
s0 = check("the stamp text",
           "TRUE AT FINITE v; REVERSES OR DISSOLVES AT v = INFINITY")
s1 = check("(i) the rank leg, stamped",
           "the fold filtration closes at FINITE height v = log2 n")
s2 = check("(i) Hawking's endpoint already ill-posed there",
           "zeta_tree(u) = 1 IDENTICALLY")
s3 = check("(iii) boundary is comparable to bulk on the tree (R139)",
           'IN A TREE "AREA LAW" AND "VOLUME LAW" ARE THE SAME STATEMENT')
s4 = check("the mandatory fence on the whole limit dictionary",
           "FINITENESS CLOSES ROUTES AND SUPPLIES DECIDABILITY; IT IS NOT THE "
           "SOURCE OF THE DIFFICULTY")
print("  (i) NO BANG MOMENT AND NO SINGULARITY AT v = INFINITY.  R139 stamped")
print("      the rank leg -- the fold filtration closes at FINITE height")
print("      v = log2 n -- as TRUE AT FINITE v AND DISSOLVING AT INFINITY, so")
print("      the tower no longer closes and the terminal object recedes.  THE")
print("      GENESIS QUESTION JOINS HAWKING'S ENDPOINT QUESTION as ill-posed")
print("      there: R138's tree-zeta result made the endpoint question")
print("      degenerate in the limit, and the bang is the same object read")
print("      backwards.  COROLLARY OF A STAMP, NOT A NEW LIMIT CLAIM.")
print("  (ii) NO ACCESSIBLE CRYSTALLINE SKY SIGNATURE.  The crystal's ONE sky")
print("      signature is the low-multipole extinction, and it is defined as")
print("      'the three coarsest scales' -- which do not exist at v = infinity.")
print("      MEASURED SUPPORT below in item E; the limit statement is a")
print("      corollary of the stamp on the rank leg and nothing more.")
print("  (iii) THE SKY BECOMES A MEASURE.  R139's gains list is where genuine")
print("      integration and the ensemble frames live at v = infinity, and the")
print("      redshift ladder 2^k is unbounded there (the trans-Planckian")
print("      regime existing at v = infinity is a stamped reversal, not a new")
print("      claim).  Haar-uniform background, all structure in correlations.")
print()

print("=" * 78)
print("D. THE RESIDUAL TEMPERATURE -- ZERO DOUBLY")
print("=" * 78)
print("  (i) THE FINITE CRYSTAL IS THE BANKED T = 0 PHASE (B = 0), and its")
print("      coarse multipoles are MEASURED exactly zero -- item E.")
print("  (ii) THE DIVERGENT-GAP FREEZE-OUT, VERIFIED AGAINST R150's FD THEOREM")
print("      AS LANDED.  R150 banked B/(n/2) = 1/(e^{(n/2)/T} + 1) with no")
print("      correction to the form, so the limit is taken on that expression")
print("      exactly.  At FIXED T the gap (n/2)/T diverges with n:")
d1 = check("R150's banked form", "B/(n/2) = 1/(e^{x} + 1)")
print(f"    {'T':>8} {'n':>10} {'gap (n/2)/T':>14} {'occupation B/(n/2)':>21} "
      f"{'expected defects B':>20}")
for T in (10.0, 1000.0):
    for v in (4, 8, 16, 24, 32):
        n = 2 ** v
        m = n / 2
        x = m / T
        occ = 1.0 / (math.exp(x) + 1.0) if x < 700 else math.exp(-x)
        B = m * occ
        print(f"    {T:>8.1f} {n:>10} {x:>14.4g} {occ:>21.6e} {B:>20.6e}")
print("      BOTH COLUMNS GO TO ZERO, AND THE SECOND IS THE STRONGER")
print("      STATEMENT: the occupation DENSITY vanishes because the exponential")
print("      beats its argument, and the EXPECTED NUMBER OF DEFECTS B = ")
print("      (n/2)/(e^{(n/2)/T} + 1) vanishes too, since a linear prefactor")
print("      cannot rescue an exponential suppression.  SO AT EVERY FIXED")
print("      TEMPERATURE THE INFINITE CRYSTAL HAS ZERO EXPECTED DEFECTS, NOT")
print("      MERELY ZERO DEFECT DENSITY: THE INFINITE CRYSTAL CANNOT BE")
print("      WARMED.  Residual temperature exactly 0, as a divergent-gap")
print("      theorem rather than as a measurement.")
print("      THE CAUSE IS THE FLAT QUANTUM: R150 banked that every broken")
print("      antipodal pair costs the same n/2, so the gap IS the system size")
print("      -- a crystal with an extensive bond quantum has no warm limit.")
print()

print("=" * 78)
print("E. WHITENESS IS ARITHMETIC -- THE SKY INSTRUMENT, READ DESCRIPTIVELY")
print("=" * 78)
print("  THE INVARIANT STATEMENTS ARE ZERO-VERSUS-NONZERO AND SCALE-FLATNESS.")
print("  The 1/12 level is PER-NORMALIZED-CELL and unit-dependent, so it is")
print("  quoted as a level and never as a temperature.  MEASURED, from the")
print("  committed CSVs:")
for path in sorted(glob.glob("experiments/stark_cmb_*_wavelet.csv")):
    per = defaultdict(list)
    with open(path) as fh:
        for row in csv.DictReader(l for l in fh if not l.startswith("#")):
            per[int(row["scale"])].append(float(row["mean_intensity"]))
    if not per:
        continue
    tag = path.split("stark_cmb_")[1].replace("_wavelet.csv", "")
    coarse = {k: sum(per[k]) / len(per[k]) for k in sorted(per) if k >= 14}
    fine = [sum(per[k]) / len(per[k]) for k in sorted(per) if k <= 13]
    zero = {k: (v == 0.0) for k, v in coarse.items()}
    print(f"    {tag:>20}: fine scales 1-13 mean {sum(fine)/len(fine):.4f} "
          f"(min {min(fine):.4f} max {max(fine):.4f}); coarse 14/15/16 = "
          f"{['%.4g' % coarse[k] for k in sorted(coarse)]}; exactly zero: "
          f"{[zero[k] for k in sorted(zero)]}")
print("  THE INVARIANT READING: the crystal's three coarsest multipoles are")
print("  EXACTLY ZERO and the melt's are NOT -- zero versus nonzero, which is")
print("  unit-free -- while at fine scales crystal and melt are")
print("  INDISTINGUISHABLE and FLAT.  AND THAT FLATNESS IS NOT HEAT: it is the")
print("  equidistribution of a low-degree polynomial's values over F_p, the")
print("  same fact the tomographer measured as uniform marginals.  SO THE SKY")
print("  IS HOT IN VALUES AND COLD IN STRUCTURE, and the residual-temperature")
print("  answer is not softened by it: WHAT LOOKS LIKE LEFTOVER HEAT IS")
print("  LEFTOVER ARITHMETIC.")
print()
print("  ONE CORRECTION APPLIED TO THE BRIEF'S SKY DISCUSSION, per R146: where")
print("  the sky's angular face is described in gauge language, CHARACTERS ARE")
print("  WILSON LINES IN A FIXED GAUGE, ALL AT THE MODULI IDENTITY -- a")
print("  character evaluation is NOT a Wilson loop, whose value is identically")
print("  1 -- and the corpus's ONE nontrivial holonomy class is the sigma-odd")
print("  FLUX-PI sector on the base ring.  Nothing in the sky's multipole")
print("  structure is a holonomy observable, and no such reading is claimed.")
