#!/usr/bin/env python3
"""R278 -- the accidental-degeneracy frame (degenerate levels / Runge-Lenz),
adjudicated as a NAMING under R211's fence, counting law at ABSOLUTE full
strength (the prize object itself).

  A  THE CANONICAL SENTENCE against family B -- the R214 restatement test
  B  THE THREE CITED ROWS, each consulted verbatim; the brief's R126 gloss
  C  THE SCOPE SPLIT: forced vs sporadic degeneracy -- what R100 may be
     quoted for, and what the frame's assertion form would assert
  D  THE ONE COMPOSITION NOT BANKED: any symmetry forcing a sporadic
     degeneracy must fail to commute with the eps-family (derived, scoped)
  E  THE LIFTING QUESTION: presupposition audit, and where the 'novel
     sentence' actually lives
  F  THE COSTUME GUARD: three senses of 'degenerate', kept apart, and the
     word 'level'
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def st(cid):
    return L[cid]["statement"] if cid in L else ""


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<58} got={str(got):<12} want={str(want):<12} "
          f"CONSISTENT={got == want}")


R20 = "HARITH.IS.FIBRE.TRANSITIVITY"
R126 = "NEG.NO.PROTECTED.INDEX.SEES.HARITH.AN.INDEX.IS.A.TOTAL.AND.PROTECTION.IMPLIES.BLINDNESS"
R202 = "THE.EPS.RESPONSE.IS.THE.SUPPORT.SPECTRUM.LAW.SO.Q.RESELECTS.THE.POPULATION.RATHER.THAN.COUPLING.TO.IT"
HOLE = "HOLE.MASS.SPECTRUM.MEASURED.ONE.MAXIMAL.FORCED.HOLE.PLUS.A.GAS.OF.ONE.BIT.HOLES"
R65 = "CRYSTAL.OWNS.MILGRAM.BUT.SITS.AT.THE.WRONG.RESIDUE"

# ---------------------------------------------------------------------------
rule("A  THE CANONICAL SENTENCE against family B -- the restatement test")

print("  THE FRAME'S SENTENCE: 'the vacuum level's degeneracy equals exactly")
print("  the symmetry-forced count -- no accidental degeneracy'.")
print()
print("  FAMILY B IS A CLOSED THREE-MEMBER LIST, banked with a standing law:")
row("family B is 'exactly three: fibre transitivity, vacuum",
    "fibre transitivity, vacuum uniqueness, band-separates" in routes, True)
row("  ... and 'no fourth family-B member is minted'",
    "no fourth family-B member is minted" in routes, True)
row("R20's equivalence: harith <=> every fibre a single orbit",
    "harith &lt;=&gt; every fibre is a single orbit of the known symmetry group"
    in st(R20) or "every fibre is a single orbit" in st(R20), True)
print()
print("  THE TEST.  'Degeneracy of the vacuum level' = the fibre size at the")
print("  vacuum syndrome; 'symmetry-forced count' = the orbit size of the known")
print("  group; 'equals exactly' = the fibre IS a single orbit.  THE SENTENCE")
print("  IS R20's FIBRE-TRANSITIVITY EQUIVALENCE, WORD FOR CONCEPT, IN QM")
print("  VOCABULARY.  R214's restatement test FIRES: the frame is a LENS on")
print("  family B and banks as vocabulary at most -- the same verdict the")
print("  counting law has now delivered on wormholes, holes, DFS and four")
print("  other lens instances.  NOT A FOURTH MEMBER.")
lens_count = sum("LENS on family B" in st(c) or "LENS ON FAMILY B" in st(c)
                 for c in L)
row("prior lens-on-family-B instances in the ledger", lens_count >= 5, True)
print()
print("  AND THE SENTENCE HAS A MEASURED INSTANCE ALREADY, WHICH THE FRAME")
print("  WOULD HAVE TO CITE RATHER THAN COVER: R127's hole-mass row measured")
print("  that the vacuum's own fibre 'is exactly the forced one and carries")
print("  no unforced degeneracy' -- at MEASURED cells, radial and spectral.")
row("the vacuum-fibre measurement is banked",
    "carries no unforced degeneracy" in st(HOLE), True)

# ---------------------------------------------------------------------------
rule("B  THE THREE CITED ROWS, CONSULTED -- and the brief's R126 gloss")

print("  R20 -- the brief calls it 'hidden-symmetry bound'.  CONSULTED:")
row("R20: a symmetry group gives a LOWER bound on fibres, never upper",
    "A SYMMETRY GROUP GIVES A LOWER BOUND ON FIBRES, NEVER AN UPPER ONE"
    in st(R20), True)
row("R20: 'no hidden symmetry, up to certified accidents'",
    "no hidden symmetry, up to certified accidents" in st(R20), True)
row("R20: the anomaly's transitivity failure certified ACCIDENTAL",
    "certified accidental by pairSep" in st(R20), True)
print("  The gloss is fair -- with the direction stated: the bound runs the")
print("  UNHELPFUL way (symmetry bounds fibres from BELOW; forcing needs the")
print("  converse), which is R20's own point and the frame must carry it.")
print()
print("  R100 -- 'the crystal Runge-Lenz question'.  CONSULTED, actual verdict:")
row("R100's verdict is NOT-A-RESULT (hypothesis fails first)",
    "the Runge-Lenz template needs an ACCIDENTAL degeneracy" in routes, True)
row("R100: our degeneracy is FORCED (place-2 polar decomposition)",
    "it is a FORCED one" in routes, True)
row("R106 ANSWERED it: the symmetry is H = (Z/n)^x, MANIFEST",
    "SYMMETRY IS NOT HIDDEN" in routes, True)
print("  So the question is not open: R106 answered it in R100's own direction")
print("  -- 'nothing is hidden, so nothing can be discovered'.  ANY citation of")
print("  R100 as a live question mis-states the record.")
print()
print("  R126 -- THE BRIEF'S GLOSS, AND IT IS A TYPE ERROR.  The brief writes:")
print("  'R126 ... which in this frame reads: no known symmetry accounts for")
print("  the residual degeneracy'.  CONSULTED: R126 is about deformation-")
print("  invariant OBSERVABLES (indices), not about symmetries:")
row("R126 argument 1: AN INDEX IS A TOTAL",
    "AN INDEX IS A TOTAL" in st(R126), True)
row("R126 argument 2: PROTECTION IS EXACTLY WHAT MAKES IT BLIND",
    "PROTECTION IS EXACTLY WHAT MAKES IT BLIND" in st(R126), True)
row("R126's conclusion is about INDICES ('no eps-INVARIANT QUANTITY')",
    "NO eps-INVARIANT QUANTITY IS SENSITIVE TO THE SPORADIC SECTOR"
    in st(R126), True)
row("R126's fence: says nothing about harith's truth value",
    "says nothing about harith's truth value" in L[R126].get("fence", ""),
    True)
print("  'No index can SEE the sporadics' is a statement about DETECTORS.")
print("  'No symmetry ACCOUNTS FOR the degeneracy' is a statement about CAUSES.")
print("  R126 asserts the first and is silent on the second -- the brief's")
print("  reading substitutes cause for detector, AND THE FRAME INHERITS THE")
print("  ERROR IF BANKED AS BRIEFED.  (Streak: eleven.)")

# ---------------------------------------------------------------------------
rule("C  THE SCOPE SPLIT the frame ignores -- forced vs sporadic")

print("  TWO DIFFERENT DEGENERACIES ARE IN PLAY AND THE FRAME'S SEED MERGES")
print("  THEM.  (1) THE FORCED ONE: the v2 triple invariant's collision-")
print("  degeneracy -- R100/R106's object.  Verdict banked: FORCED, the")
print("  isotropy order of a MANIFEST group; Pauli's hypothesis (an accidental")
print("  coincidence) fails BEFORE the construction starts.  (2) THE SPORADIC")
print("  ONE: a census collision, two configurations one syndrome, NOT related")
print("  by the known group -- R20's transitivity failure, 'certified")
print("  accidental' where measured.  THE SPORADIC SECTOR IS THE CANDIDATE")
print("  ACCIDENTAL DEGENERACY, AND R100 SAYS NOTHING ABOUT IT: quoting")
print("  R100/R106's 'nothing hidden, nothing to discover' FOR THE SPORADICS")
print("  would transfer a verdict about object (1) to object (2).")
print()
print("  AND THE ASSERTION FORM OF THE FRAME IS FORBIDDEN OUTRIGHT.  'No")
print("  accidental degeneracy, no hidden Runge-Lenz for the sporadic sector'")
print("  IS harith -- by R20's own equivalence chain ('the char-p commutant is")
print("  no larger than the char-0 one'), a hidden operator explaining a")
print("  sporadic collision is exactly a char-p commutant element beyond")
print("  char-0.  harith IS OPEN.  The frame may NAME the question; the")
print("  physicist's declarative sentence may never be written as a fact.")
row("R20's third equivalence (char-p commutant) is banked",
    "the char-p commutant is no larger than the char-0 one" in st(R20), True)

# ---------------------------------------------------------------------------
rule("D  THE ONE COMPOSITION NOT BANKED -- derived here, with its scope")

print("  THE BRIEF ASKS: do R126 + R20 jointly bound WHICH symmetries could")
print("  force the sporadic degeneracy, and is that composition banked?")
print("  SEARCHED: no banked row states it (the nearest, R127's hole row, is")
print("  about the vacuum fibre).  DERIVED HERE, in R20's own vocabulary:")
print()
print("  Let T be fibre-preserving FOR EVERY MEMBER of the eps-family --")
print("  E_eps(T a) = E_eps(a) for all eps.  If a sporadic pair (a, b) is")
print("  T-related (T a = b) then at EVERY eps, a and b lie in one E_eps-fibre")
print("  -- the collision PERSISTS along the family.  MEASURED (R126's own")
print("  hypothesis, from #163 and R112): the sporadic count crashes to")
print("  EXACTLY ZERO along eps -- collisions do NOT persist.  CONTRADICTION.")
print("  HENCE: NO SYMMETRY THAT COMMUTES WITH THE WHOLE eps-FAMILY RELATES")
print("  THE MEMBERS OF ANY SPORADIC PAIR.  Any hidden Runge-Lenz for the")
print("  sporadic sector, if one exists, is eps-FRAGILE -- broken by the very")
print("  deformation that lifts the degeneracy it would explain.")
row("R126's measured hypothesis (crash to exactly zero) is banked",
    "reaches EXACTLY ZERO" in st(R126), True)
row("R126 argument 2's index version is banked (the twin)",
    "an index cannot see states that can be lifted" in st(R126), True)
print()
print("  TYPED: this is the SYMMETRY-SIDE TWIN of R126's argument 2 -- same")
print("  measured hypothesis, same one-step logic, different conclusion type")
print("  (causes, not detectors).  It is what the brief's R126 gloss SHOULD")
print("  have said.  SCOPE, MANDATORY, INHERITED FROM R126's FENCE VERBATIM:")
print("  the lifting is MEASURED at n = 32 and three further cells and")
print("  'ASSUMED at the prize where the eps-deformation is not defined in")
print("  the same form' -- so this bounds candidate symmetries AT THE")
print("  MEASURED CELLS and asserts nothing at the prize.  And it does NOT")
print("  decide harith in either direction: it narrows where an explanation")
print("  could live, not whether one exists.")
row("R126's fence carries the assumed-at-the-prize scope",
    "ASSUMED at the prize" in L[R126].get("fence", ""), True)

# ---------------------------------------------------------------------------
rule("E  THE LIFTING QUESTION -- presupposition audit")

print("  THE BRIEF'S DICHOTOMY: are the sporadics 'UNLIFTABLE-because-")
print("  invisible rather than unliftable-because-protected'?")
print()
print("  THE PRESUPPOSITION FAILS: THE SPORADICS ARE LIFTABLE, AND THAT IS")
print("  MEASURED.  The eps-family splits them to exactly zero -- that IS the")
print("  QM perturbation test, and the sporadics land on the ACCIDENTAL side")
print("  of Pauli's dichotomy by the only test the corpus owns.  Neither")
print("  'unliftable' branch of the question is available.")
print()
print("  AND THE CORRECTED SENTENCE IS ALREADY BANKED, INSIDE R126, VERBATIM:")
print("  'an index cannot see states that can be lifted' -- LIFTABLE is the")
print("  CAUSE and INVISIBLE (to protected indices) is the EFFECT.  The")
print("  frame's 'one novel sentence' exists and is R126's, so nothing is")
print("  minted here.")
print()
print("  THE CITE CORRECTION: the brief offers R202 as the perturbation")
print("  analogue's owner.  R202 measured the RESPONSE LAW (population-")
print("  determined, q reselects); THE LIFTING itself is #163 and R112,")
print("  both cited inside R126.  Right family, wrong row:")
row("R202's content is the support-spectrum response law",
    "support-size" in st(R202) or "SUPPORT" in st(R202).upper(), True)
row("the lifting's owners are #163/R112 (inside R126's row)",
    "#163" in st(R126) and "R112" in st(R126), True)

# ---------------------------------------------------------------------------
rule("F  THE COSTUME GUARD -- three senses of 'degenerate', kept apart")

print("  The brief flags itself as a seventh-costume risk.  ADJUDICATED: the")
print("  risk is real and it is WORD-LEVEL, not relation-level -- three banked")
print("  senses of 'degenerate' now coexist and none may borrow another's")
print("  content:")
print("    SENSE 1  fibre-size degeneracy (this round's object): two")
print("             configurations, one syndrome.  Owner: R20 / the census.")
print("    SENSE 2  a SINGULAR MEMBER of an operator family: R277's L_0,")
print("             'the degenerate member of the pencil'.  Owner: R277.")
print("    SENSE 3  a construction that COLLAPSES: 'the RT cut is degenerate',")
print("             'FOLDTRANS.INDUCTION.DEGENERATE'.  Owners: R263, R21-era.")
row("sense-2 row exists (R277's two-case line)",
    "THE.KER.FORM.LINE.IS.DERIVED.IN.TWO.CASES.BECAUSE.L.ZERO.IS.SINGULAR"
    in L, True)
row("sense-3 rows exist", "FOLDTRANS.INDUCTION.DEGENERATE" in L, True)
print("  NO INFERENCE MAY CROSS THE SENSES.  In particular 'the crystal sits")
print("  at the degenerate member (R277)' and 'the vacuum level is non-")
print("  degenerate (harith)' USE DIFFERENT WORDS THAT HAPPEN TO BE SPELLED")
print("  THE SAME, and composing them would be exactly the two-relations trap.")
print()
print("  AND THE WORD 'LEVEL' GETS THE SAME GUARD: the census collision is a")
print("  degeneracy of the SYNDROME map E.  The seed's 'energy level' imports")
print("  a Hamiltonian eigenvalue; the corpus's energy Q (broken bonds) is a")
print("  DIFFERENT map from E, and no banked row identifies E-fibres with")
print("  Q-levels.  The frame must be stated for E and drop the word 'energy'.")
print()
print("  R65's mod-8 exclusion: untouched -- nothing here touches Milgram,")
print("  sigma, or rank.")
row("R65's row stands", L.get(R65, {}).get("status"), "DERIV")
print()
print("  COUNTING LAW AT ABSOLUTE FULL STRENGTH: a lens verdict, a corrected")
print("  gloss, a scoped symmetry bound at measured cells, and a costume guard")
print("  supply no constraint, bound or computation on harith -- and the")
print("  frame's assertion form is refused precisely BECAUSE it would be a")
print("  harith assertion.  Family-B shape-sharing is ZERO BITS: the frame")
print("  names the question and is evidence for neither answer.")
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
