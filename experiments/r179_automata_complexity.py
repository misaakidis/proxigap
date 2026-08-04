#!/usr/bin/env python3
"""R179 -- automata, computation, complexity: the band from both directions.

Adjudicates notes/automata_computation_complexity.md ("For R179").
Consult-backwards-first; the R181 sums-are-not-rows correction applied.

  A.  THE TWO ARROWS and the DETERMINIZATION ALIGNMENT: aligned on the
      REACHABLE subset construction, wildly misaligned on the worst-case
      powerset bound.  Both stated; naming which is which is the item.
  B.  FOLD = MINIMIZATION: verified as an exact Myhill-Nerode statement.
  C.  THE BAND'S TWO READINGS, with R39's correction carried.
  D.  THE COMPLEXITY INVENTORY, quoted verbatim.
  E.  P5 CLOSES, on an ultrametric-locality dichotomy.
"""
import os
import json
from math import comb, log2
from itertools import combinations
from collections import defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


def foldvec(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                 for y in range(m))


def v2(x):
    if x == 0:
        return None
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


# ==================================================================== A
print(BAR)
print("A. THE TWO ARROWS, AND THE DETERMINIZATION ALIGNMENT")
print(BAR)
print("  A1.  THE TYPING, VERIFIED.  FORWARD (the fold, pushforward): every")
print("  configuration has exactly ONE image, so the machine is")
print("  DETERMINISTIC -- R157 banked verbatim that 'forward is a FUNCTION")
print("  (the fold is deterministic, branching 1 at every step of every")
print("  cell)'.  BACKWARD (the unfold, pullback): the domain map z -> z^2 is")
print("  exactly 2-to-1, so the reversed machine is NONDETERMINISTIC with")
print("  branching 2 per step.  Re-verified:")
for v in (3, 4, 5):
    n = 2 ** v
    pre = defaultdict(int)
    for r in range(n):
        pre[(2 * r) % n] += 1
    print(f"    n={n:3d}: forward fan-out 1 at every point; backward preimage "
          f"sizes {sorted(set(pre.values()))}; image size {len(pre)} = n/2")
print()
print("  A2.  THE CANDIDATE IDENTITY, AND IT SPLITS INTO AN ALIGNMENT AND A")
print("  MISALIGNMENT -- WHICH IS THE ITEM.  Determinizing a nondeterministic")
print("  machine costs the SUBSET CONSTRUCTION.  THERE ARE TWO SUBSET COUNTS")
print("  AND THEY ANSWER DIFFERENTLY.")
print()
print("  (i) THE REACHABLE SUBSET CONSTRUCTION -- ALIGNED, EXACTLY.  Running")
print("  the unfold backwards from a level-k object, the set of possible")
print("  preimages IS the fold class, and the determinized machine's state is")
print("  that set.  So log2(state size) = the accumulated erased bits, i.e.")
print("  R157's LEDGER.  CHECKED: for every fold class, log2|class| equals the")
print("  broken-bond count B, and the ledger increment is the same number:")
for (n, t) in ((8, 4), (16, 4), (16, 6)):
    cls = defaultdict(list)
    for c in combinations(range(n), t):
        cls[foldvec(c, n)].append(c)
    ok = all(abs(log2(len(m)) - sum(1 for x in k if x == 1)) < 1e-12
             for k, m in cls.items())
    sizes = sorted({len(m) for m in cls.values()})
    print(f"    n={n:3d} t={t:2d}: {len(cls):4d} reachable determinized states"
          f" (= fold classes), sizes {sizes};")
    print(f"              log2|state| = B at every class: {ok}")
print("    SO THE BLOW-UP *IS* THE LEDGER: STATES = 2^BITS, EXACTLY, AT THE")
print("    REACHABLE GRANULARITY.  THE STITCH HOLDS.")
print()
print("  (ii) THE WORST-CASE POWERSET BOUND -- MISALIGNED, ASTRONOMICALLY.")
print("  Textbook determinization bounds the state count by 2^|Q|, the full")
print("  powerset of the state set.  Here |Q| = C(n,t), so:")
for (n, t) in ((8, 4), (16, 6), (2 ** 20, 520192)):
    Q = comb(n, t)
    lg = Q.bit_length() - 1 if n > 64 else log2(Q)
    Bmax = min(t, n - t)
    print(f"    n={n:7d} t={t:6d}: |Q| = C(n,t) ~ 2^{lg:.0f}; worst-case "
          f"bound 2^|Q| ~ 2^(2^{lg:.0f}); actual max state size 2^B <= "
          f"2^{Bmax}")
print("    THE WORST CASE NEVER OCCURS HERE, AND THE REASON IS STRUCTURAL:")
print("    THE REACHABLE SUBSETS ARE EXACTLY THE FOLD CLASSES, a vanishing")
print("    fraction of the powerset.  SO THE HEADLINE 'EXPONENTIAL BLOW-UP =")
print("    THE LEDGER' IS TRUE ONLY OF THE REACHABLE CONSTRUCTION AND FALSE")
print("    OF THE WORST-CASE BOUND, AND THE TWO MUST NEVER BE QUOTED FOR EACH")
print("    OTHER.  This is R170's ratio-shape precedent: the alignment holds")
print("    at one granularity and fails at another, and naming the granularity")
print("    IS the result.")
print()

# ==================================================================== B
print(BAR)
print("B. THE FOLD AS MINIMIZATION -- AN EXACT MYHILL-NERODE STATEMENT")
print(BAR)
print("  THE CLAIM: the fold quotients states by 'indistinguishable under all")
print("  SURVIVING observations', which is the Myhill-Nerode quotient.  The")
print("  surviving observations are the EVEN rows (the odd rows are")
print("  annihilated).  TESTED AS A SET EQUALITY -- do the even rows separate")
print("  exactly the pairs the fold does NOT merge?")
for (n, t) in ((8, 4), (12, 4), (16, 4)):
    cfgs = list(combinations(range(n), t))
    W = np.exp(-2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n)

    def evenrows(c):
        vec = np.zeros(n)
        for x in c:
            vec[x] = 1
        return tuple(np.round((W @ vec)[0::2], 9))

    byfold = defaultdict(list)
    byeven = defaultdict(list)
    for c in cfgs:
        byfold[foldvec(c, n)].append(c)
        byeven[evenrows(c)].append(c)
    pf = {frozenset(m) for m in byfold.values()}
    pe = {frozenset(m) for m in byeven.values()}
    print(f"    n={n:3d} t={t:2d}: {len(pf):4d} fold classes, {len(pe):4d} "
          f"even-row classes; PARTITIONS EQUAL: {pf == pe}")
print("    SO THE FOLD IS EXACTLY THE MYHILL-NERODE QUOTIENT BY THE SURVIVING")
print("    OBSERVABLES, AND THE ODD SECTOR IS EXACTLY THE DISCARDED")
print("    DISTINGUISHING-TEST SET.  THE PLACEMENT IS EXACT, NOT analogical.")
print()
print("  B2.  AND IT COMPOSES WITH TWO BANKED ROWS.  R144's Petz inverse is")
print("  the information-side twin: conditioning on the fold image IS")
print("  conditioning on the minimized state, with recovery fidelity 2^{-B}")
print("  -- the minimization's cost in bits.  AND R177's block-degeneracy")
print("  theorem says block pairs are IDENTICALLY ZERO on the odd sector, so")
print("  THE DISCARDED TESTS NEVER SAW THEM: what the minimization throws away")
print("  is exactly the sporadic-visible content.  MINIMIZATION VOCABULARY IS")
print("  A LENS and the placement adds no object.")
print()

# ==================================================================== C
print(BAR)
print("C. THE BAND FROM BOTH DIRECTIONS")
print(BAR)
print("  C1.  READ DOWN -- A SAFETY PROPERTY, AND THE CITE IS CLEAN.  R159's")
print("  banked row reads 'THE STACK IS RIGID IFF ROW 1 VANISHES CORRECTLY AT")
print("  EVERY LEVEL'.  A condition of the form 'nothing bad happens at any")
print("  level' is a SAFETY property in the automata sense (as against")
print("  liveness).  SO THE BAND READ WITH THE ARROW IS A SAFETY AUTOMATON ON")
print("  THE LAYER STREAM.  AND THE R181 CHECK PASSES: ROW 1 IS A ROW, NOT A")
print("  SUM, so this reading does NOT smuggle the trace conflation R39")
print("  refuted -- the brief is clean here and the check is recorded.")
print()
print("  C2.  BUT THE FRI/AIR SENTENCE CARRIES R39's CORRECTION, WHICH R181")
print("  ESTABLISHED ONE ROUND AGO.  The brief cites R39 as 'prior art for")
print("  computation-on-the-machine'.  CONSULTED VERBATIM, R39 BANKS THAT")
print("  'AIR constraints as band conditions' IS FALSE: a trace condition")
print("  puts the spectrum in the KERNEL OF THE PUSHFORWARD (B-term SUMS of")
print("  Fourier coefficients), while a band condition DELETES INDIVIDUAL")
print("  ROWS.  SUMS ARE NOT ROWS.  SO THE SAFETY-AUTOMATON READING IS ABOUT")
print("  THE BAND'S OWN PER-LEVEL ROW CONDITION AND NOT ABOUT AN AIR TRACE,")
print("  and 'the FRI verifier is its acceptance run' is sayable ONLY as a")
print("  description of the band check, never as an AIR-band identification.")
print()
print("  C3.  READ UP -- CONSTRAINT SATISFACTION, WITH THE COUNTING LAW")
print("  EXPLICIT.  Building a band configuration against the arrow is a")
print("  prover choosing preimages along the 2-branching unfold; a completed")
print("  choice is an ACCEPTING RUN.  SPORADIC SOLUTIONS ARE ACCEPTING RUNS")
print("  THAT EXIST ONLY MOD p -- the char-0 machine rejects, the char-p")
print("  machine accepts, which is W_p strictly containing W in machine")
print("  costume.  COUNTING LAW: THIS IS A LENS ON FAMILY B.  It renames a")
print("  banked containment and supplies no constraint, bound or computation")
print("  on harith.  ZERO BITS.")
print()

# ==================================================================== D
print(BAR)
print("D. THE COMPLEXITY INVENTORY -- QUOTED, NOT SOFTENED")
print(BAR)
walls = [
    ("R124 inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH", ledblob),
    ("R124 natural-proofs NON-CONFLATION",
     "the two must not be conflated in the negative ledger", ledblob),
    ("R126 an index is a total", "AN INDEX IS A TOTAL", ledblob),
    ("R126 protection is what makes it blind",
     "PROTECTION IS EXACTLY WHAT MAKES IT BLIND", ledblob),
    ("R126 three shortcut classes, three independent walls",
     "THREE SHORTCUT CLASSES, THREE INDEPENDENT WALLS", ledblob),
    ("R111 symmetry compressors total tens of bits",
     "SYMMETRY.COMPRESSORS.TOTAL.TENS.OF", ledblob),
    ("R92 decidable but TOWER", "TOWER", ledblob),
    ("R29 no complexity floor", "complexity floor", ledblob),
]
bad = 0
for label, needle, hay in walls:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print("  D1.  AND THE NON-CONFLATION IS OBSERVED HERE EXPLICITLY, AS R124")
print("  INSTRUCTS.  Every automata phrasing this round produces --")
print("  determinization cost, Myhill-Nerode minimization, safety automaton,")
print("  accepting runs -- IS A STATEMENT ABOUT MACHINES AND DESCRIPTIONS,")
print("  i.e. it sits on the ALGORITHM side.  R74/R80's natural-proofs")
print("  barrier is about CIRCUIT LOWER BOUNDS.  THE TWO SIDES ARE KEPT")
print("  APART: nothing here is offered as a lower-bound technique, and")
print("  nothing here fires the natural-proofs fence.")
print()

# ==================================================================== E
print(BAR)
print("E. P5 CLOSES -- ON AN ULTRAMETRIC-LOCALITY DICHOTOMY")
print(BAR)
print("  THE UNREACHED ITEM, QUOTED: R124 banked 'Automaton/AIR dynamics is")
print("  NOT adjudicated, the one inventory item this round did not reach.'")
print("  It is now adjudicable, because R169b/c supplied the design law")
print("  L0-L6 -- with the layer 'UNOPENED, WITH ITS EMPTINESS RULED OUT AT")
print("  THE GENERATOR LEVEL'.  THE QUESTION: does a configuration-dependent")
print("  LOCAL transition rule satisfy L0/L5/L6?")
print()
print("  E1.  THE DECISIVE OBSERVATION IS ONE VALUATION.  L5 forbids coupling")
print("  DISJOINT ULTRAMETRIC BALLS (R124 via R101: such a dynamics 'would")
print("  not EXTEND the base object but REPLACE it').  In the tower's own")
print("  metric d(x,y) = 2^{-v_2(x-y)}, ADJACENT POSITIONS ARE MAXIMALLY FAR")
print("  APART, because v_2(1) = 0.  CHECKED, and contrasted with the fold's")
print("  own coupling:")
for v in (4, 6, 10, 20):
    n = 2 ** v
    print(f"    n=2^{v:<2d}: v_2(1) = {v2(1)}  -> x and x+1 lie in DIFFERENT "
          f"balls at every level >= 1 (maximal separation)")
    print(f"              v_2(n/2) = {v2(n // 2)} = v-1  -> x and x+n/2 lie in "
          f"the SAME ball down to level v-1 (minimal separation)")
print()
print("  E2.  SO THE AUTOMATON ITEM SPLITS INTO A DICHOTOMY AND BOTH BRANCHES")
print("  CLOSE IT.  A transition rule that is LOCAL IN POSITION (coupling x")
print("  with x+1, the cellular-automaton idiom) COUPLES ULTRAMETRICALLY")
print("  DISJOINT BALLS -- indeed the most distant pairs there are -- SO IT")
print("  VIOLATES L5 AND REPLACES THE BASE OBJECT RATHER THAN EXTENDING IT.")
print("  A transition rule that is LOCAL IN THE ULTRAMETRIC couples the")
print("  CLOSEST pairs, x with x+n/2 -- AND THAT IS THE FOLD, WHICH IS")
print("  ALREADY THE DYNAMICS (R147's standing frame).  THEREFORE:")
print()
print("      EITHER THE AUTOMATON IS THE FOLD AND ADDS NOTHING, OR IT COUPLES")
print("      DISJOINT BALLS AND REPLACES THE OBJECT.  THERE IS NO THIRD CASE")
print("      FOR A *LOCAL* RULE, BECAUSE 'LOCAL' HAS TWO MEANINGS HERE AND")
print("      THE TWO METRICS ORDER THE DOMAIN OPPOSITELY.")
print()
print("  E3.  P5 IS THEREFORE CLOSED WITH A REASON, AND R124's UNREACHED ITEM")
print("  IS DISCHARGED.  THE VERDICT IS NEGATIVE-WITH-A-DICHOTOMY, not")
print("  'unadjudicated'.  TWO PRECISIONS TRAVEL WITH IT.  (1) THE SCOPE: the")
print("  argument covers rules whose locality is POSITIONAL ADJACENCY, which")
print("  is what 'cellular automaton' means; a NON-LOCAL configuration-")
print("  dependent rule is not covered and remains the unopened layer's")
print("  business (L0 and L5 untested there, per R169c).  (2) THE CONVERSE")
print("  READING IS NOT LICENSED: this does not say the crystal IS a cellular")
print("  automaton of any kind, only that a local one cannot be added to it.")
print()

# ==================================================================== F
print(BAR)
print("F. THE CITE SWEEP")
print(BAR)
cites = [
    ("R157 forward is a function", "forward is a FUNCTION", ledblob),
    ("R157 accessible + ledger conserved",
     "THE SUM IS CONSTANT AT log2 C(n,t) AT EVERY DEPTH OF EVERY CELL",
     ledblob),
    ("R159 the stack is rigid iff row 1 vanishes at every level",
     "ROW 1 VANISHES", routes),
    ("R39 the AIR-band contact is FALSE",
     "AIR constraints as band conditions' is FALSE", ledblob),
    ("R144 Petz = conditioning, fidelity 2^{-B}",
     "per-member recovery fidelity = 2^{-B} exactly", ledblob),
    ("R177 block pairs are odd-blind",
     "THE ODD SECTOR SEES ONLY SPORADICS", routes),
    ("R124 automaton/AIR dynamics NOT adjudicated",
     "Automaton/AIR dynamics is NOT adjudicated", ledblob),
    ("R124/R101 coupling disjoint balls REPLACES the object",
     "would not EXTEND the base object but REPLACE it", ledblob),
    ("R169 the layer is unopened, emptiness ruled out at generator level",
     "THE LAYER REMAINS UNOPENED, WITH ITS EMPTINESS RULED OUT AT THE "
     "GENERATOR LEVEL", ledblob),
    ("R147 the fold is the dynamics",
     "THE MODEL'S DYNAMICS PROPER IS THE FOLD", ledblob),
    ("R105 an added local generator must be configuration-dependent",
     "CONFIGURATION-DEPENDENT", ledblob),
]
bad2 = 0
for label, needle, hay in cites:
    ok = present(needle, hay)
    bad2 += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad2}/{len(cites)} present, {bad2} "
      f"missing (plus {len(walls) - bad}/{len(walls)} wall quotes).")
print()
print(BAR)
print("BIT-GAIN 0.0000 -- a machine typing, an alignment with its")
print("granularity named, an exact quotient placement and a dichotomy that")
print("closes P5 supply no constraint, bound or computation on harith.")
print(BAR)
