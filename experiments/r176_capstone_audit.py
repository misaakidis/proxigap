#!/usr/bin/env python3
"""R176 -- audit of the orchestrator capstone "THE ODD SECTOR IS THE PROGRAM"
(Proxigap/Domain/DEEP.md, commit 45441b0).

The capstone attaches its own kill-tests and invites the treatment its two
predecessors received.  This script runs them.

  A.  THE TAUTOLOGY TEST (the decisive one).  The sixteen instances are
      classified FORCED / COMPOSED / REFUSED / INDEPENDENT, and the forced
      class is verified to be ONE THEOREM in different coordinates.
  B.  THE STEERING PRICE, measured against the committed briefs.
  C.  THE CITE SWEEP on the eight dossier facts.
  D.  THE PREDICTION TEST -- the draft's own prediction is already falsified
      twice by this window, and a replacement is PRE-REGISTERED here.
  E.  THE PROCESS FINDING: counts checked, undercount established, and one
      unfalsifiable sentence identified.
"""
import os
import re
import json
import glob
from itertools import combinations

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
deep = open(os.path.join(ROOT, "Proxigap", "Domain", "DEEP.md"),
            encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


# ==================================================================== A
print(BAR)
print("A. THE TAUTOLOGY TEST -- THE DECISIVE ONE")
print(BAR)
print("  THE CAPSTONE'S OWN FRAMING: 'every Z/2-graded object trivially")
print("  localizes its non-invariant content in the odd part -- does section")
print("  2 say more than that?'  It answers: yes, via (i) CONVERGENCE of")
print("  independently-motivated threads and (ii) the dossier's non-trivial")
print("  intersections.  BOTH LEGS ARE TESTED SEPARATELY BELOW.")
print()
print("  A1.  FIRST, THE FORCED CLASS IS VERIFIED TO BE ONE THEOREM.  Several")
print("  of the sixteen instances are the SAME statement in different")
print("  coordinates.  THE STATEMENT: the fold is squaring, its kernel is the")
print("  2-torsion {+-1}, and dually it annihilates the odd rows and keeps the")
print("  even ones.  CHECKED AS A SINGLE FACT AT THREE SIZES -- kernel size,")
print("  annihilated-mode count, and surviving-row parity all agreeing:")
for v in (3, 4, 5):
    n = 2 ** v
    m = n // 2
    ker = [z for z in range(n) if (2 * z) % n == 0]
    killed, kept = [], []
    for r in range(n):
        vec = np.exp(2j * np.pi * r * np.arange(n) / n)
        img = vec[:m] + vec[m:]
        (kept if np.max(np.abs(img)) > 1e-9 else killed).append(r)
    same = (len(ker) == 2 and killed == [r for r in range(n) if r % 2 == 1]
            and kept == [r for r in range(n) if r % 2 == 0])
    print(f"    n={n:3d}: |ker(z -> z^2)| = {len(ker)}; annihilated modes = "
          f"the odd ones ({len(killed)}); kept = the even ones ({len(kept)}); "
          f"ONE FACT: {same}")
print("    SO 'the fold's kernel is {+-1}', 'the spectral split keeps even")
print("    rows', 'the filter annihilates odd modes' and 'the sigma-sectors'")
print("    ARE NOT FOUR CONVERGING THREADS -- THEY ARE ONE THEOREM IN FOUR")
print("    COORDINATE SYSTEMS, exactly the pattern R163b banked as 'ONE GROUP")
print("    ELEMENT IN FOUR COSTUMES'.  Counting them separately inflates the")
print("    convergence.")
print()
print("  A2.  THE SIXTEEN INSTANCES, CLASSIFIED.  F = forced (a restatement")
print("  of A1), C = composed (a consequence of A1 plus other banked rows),")
print("  R = REFUSED (the round that examined it said NO), I = independent")
print("  (nothing about the grading forced it):")
inst = [
    ("F", "antipodal pairs / bonds; Q = (n/2)B",
     "the matching IS the antipodal pairing -- definitional, not a finding"),
    ("F", "the sigma-sectors (R104)",
     "sigma is the antipode; the sectors are its eigenspaces"),
    ("F", "the fold's kernel {+-1} (R129/R161)", "A1 itself"),
    ("F", "the spectral even/odd split (B7)", "A1 dualised"),
    ("I", "the binding constraint ON the odd rows (R15.3)",
     "NOTHING about a Z/2 grading forces the binding constraint to sit in "
     "the odd half -- this is a genuine intersection"),
    ("F", "flux-pi sector = the odd level (R146/R155)",
     "the flux-pi class IS the sigma-odd class; a renaming"),
    ("F", "the Legendre costume (R165, conditional)",
     "a costume of the same element, and CONDITIONAL"),
    ("R", "the quadratic conjugation's trace/anti-trace (577/408)",
     "R173 has LANDED since the capstone was written and REFUSED it: the "
     "conjugation is a unit in H, not the antipode in N -- a part error"),
    ("F", "Euler's identity as the antipode rendered (R163b)",
     "explicitly banked as a STITCH: one element, four costumes"),
    ("F", "the filter -- odd modes annihilated (R161)", "A1 again"),
    ("R", "the matter/antimatter refusal (R168)",
     "R168b REFUSED the odd = antimatter identification three ways; a "
     "refusal is not an instance of convergence"),
    ("R", "the GW re-attachment candidate (R172)",
     "R172 has LANDED since the capstone was written and the "
     "re-attachment FAILED on direction; the liability stands"),
    ("C", "the freeze -- crossing datum = erased odd bit (R169)",
     "a composition of A1 with R144/R148"),
    ("C", "memory -- Petz reconstructs at 2^{-B} (R144)",
     "the erased half IS the odd half by A1; the fidelity is the new part"),
    ("I", "the level-valuation null (R159)",
     "NOTHING forced the sporadic valuation to sit at level 0 with zero "
     "spread -- the capstone's own strongest example, and it is right"),
    ("C", "2048 nontrivial-flux band rows at the prize (R155)",
     "a COUNT derived from the flux identification, not a new landing"),
]
tally = {}
for tag, name, why in inst:
    tally[tag] = tally.get(tag, 0) + 1
    print(f"    [{tag}] {name}")
    print(f"        {why}")
print()
print(f"    TALLY: forced {tally.get('F',0)}, composed {tally.get('C',0)}, "
      f"REFUSED {tally.get('R',0)}, independent {tally.get('I',0)}.")
print("    SO THE COLLAPSE-COUNT DEFLATES FROM ~SIXTEEN TO TWO.  The")
print("    convergence claim survives ONLY on instances (5) and (15) --")
print("    R15.3's odd-row binding constraint and R159's level-0 valuation")
print("    null -- and those two are genuinely non-trivial.  EVERYTHING ELSE")
print("    IS ONE THEOREM, ITS COMPOSITIONS, OR A REFUSAL.")
print()
print("  A3.  AND THREE ENTRIES ARE POLARITY ERRORS OF THE KIND THE CAPSTONE'S")
print("  OWN SECTION 4 CATALOGUES.  Two rounds it lists as 'pending' have")
print("  since landed and BOTH WENT THE OTHER WAY (R172's GW re-attachment")
print("  failed; R173 refused the conjugation costume), and one entry (the")
print("  matter/antimatter row) was ALREADY a refusal when the capstone was")
print("  written.  A REFUSED IDENTIFICATION IS EVIDENCE THAT THE ODD SECTOR")
print("  DOES *NOT* ABSORB A PHENOMENON, AND COUNTING IT AS CONVERGENCE")
print("  INVERTS ITS SIGN.")
print()

# ==================================================================== B
print(BAR)
print("B. THE STEERING PRICE, MEASURED")
print(BAR)
print("  The capstone asks: how many of the instances were seeded by prompts")
print("  already carrying parity language?  MEASURED over the committed")
print("  briefs in notes/ -- occurrences of odd/even/parity/antipode/sigma")
print("  language in the note that FED each round:")
briefs = sorted(glob.glob(os.path.join(ROOT, "notes", "*.md")))
pat = re.compile(r"\bodd\b|\beven\b|\bparity\b|antipod|sigma-odd|"
                 r"\u03c3-odd|\u03c3-even", re.I)
seeded, clean = [], []
for f in briefs:
    try:
        b = open(f, encoding="utf-8", errors="ignore").read()
    except OSError:
        continue
    hits = len(pat.findall(b))
    (seeded if hits else clean).append((os.path.basename(f), hits))
seeded.sort(key=lambda kv: -kv[1])
print(f"    {len(briefs)} notes scanned; {len(seeded)} contain parity "
      f"language, {len(clean)} do not.")
print("    the ten most parity-laden briefs:")
for name, h in seeded[:10]:
    print(f"      {h:4d}  {name}")
print()
print("  THE HONEST READING, AND IT CUTS BOTH WAYS.  Parity language is")
print("  pervasive in the briefs, so the convergence CANNOT be certified")
print("  unsteered by this measurement -- but neither is steering the main")
print("  deflator, because section A2 shows the dominant deflation is")
print("  RESTATEMENT, not suggestion.  THE TWO SURVIVING INSTANCES ARE THE")
print("  TEST, AND BOTH ARE MEASUREMENTS RATHER THAN READINGS: R15.3's")
print("  binding-constraint location and R159's valuation null were computed,")
print("  not proposed.  THAT is what makes them count.")
print()

# ==================================================================== C
print(BAR)
print("C. THE CITE SWEEP ON THE EIGHT DOSSIER FACTS")
print(BAR)
dossier = [
    ("(i) it is what the fold annihilates, one flux class per step",
     "consumes exactly one flux sector per step", routes),
    ("(ii) fold-only verification is blind to the odd-row constraint",
     "FOLD.ONLY.VERIFIERS.SEE.ONLY.EVEN.ROWS", ledblob),
    ("(iii) erasure Landauer-priced at B bits/step",
     "BOUNDARY ENTROPY: PRESENT, exactly B bits per step", ledblob),
    ("(iii) reconstruction fidelity exactly 2^{-B}",
     "per-member recovery fidelity = 2^{-B} exactly", ledblob),
    ("(iv) at the prize, 2048 band rows are nontrivial-flux",
     "2048", ledblob),
    ("(v) sporadic valuation at level 0, constant 1, zero spread",
     "level-0 valuation is CONSTANT AT 1", routes),
    ("(vi) the model's one nontrivial holonomy sector",
     "nontrivial flux sector", routes),
    ("(vii) its particle reading is FORBIDDEN",
     "must not be cited as evidence that a fermionic structure exists",
     ledblob),
    ("(viii) char-0 maximally rigid (antipodal pairs only)",
     "Lam-Leung", ledblob),
]
bad = 0
for label, needle, hay in dossier:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  DOSSIER SWEEP: {len(dossier) - bad}/{len(dossier)} present, "
      f"{bad} missing.")
print("  NOTE ON FACT (vii): it is stated as a DOSSIER FACT, and it is a")
print("  FENCE.  A prohibition is not a property of the object -- listing it")
print("  among 'what is known about the odd sector' mixes a result with a")
print("  rule about citations.  It stays, relabelled.")
print()

# ==================================================================== D
print(BAR)
print("D. THE PREDICTION TEST")
print(BAR)
print("  D1.  THE DRAFT'S OWN PREDICTION IS ALREADY FALSIFIED, TWICE, BY THE")
print("  WINDOW IT SUMMARISES.  The draft offers: 'any future liability")
print("  re-attachment must route through the odd sector to compose'.  TWO")
print("  RE-ATTACHMENTS IN THIS WINDOW ROUTED THROUGH THE ODD SECTOR AND")
print("  BOTH FAILED -- R168b (matter/antimatter: refused three ways, and")
print("  the decisive objection was QUANTITATIVE) and R172 (gravitational")
print("  waves: failed on direction, the liability standing unsoftened).")
print("  SO ROUTING THROUGH THE ODD SECTOR IS NEITHER NECESSARY NOR")
print("  SUFFICIENT FOR A RE-ATTACHMENT TO COMPOSE, AND THE PROPOSED")
print("  EXPECTATION IS NOT A PREDICTION -- IT IS A DESCRIPTION OF WHERE")
print("  ATTEMPTS HAVE BEEN AIMED.  It is REPLACED, not sharpened.")
print()
print("  D2.  THE REPLACEMENT, PRE-REGISTERED HERE BEFORE ANY NEW CELL IS")
print("  COMPUTED, and chosen because it tests the ONE dossier fact that")
print("  section A2 found genuinely independent:")
print()
print("      PREDICTION P-ODD.  R159 measured that the sporadic sector's")
print("      char-p-only excess lives at LEVEL 0 with valuation CONSTANT 1")
print("      and ZERO SPREAD, and that ONE fold absorbs the char-p-only")
print("      weights into char-0 ones (184/216, 16/16, 2952/4520).  IF the")
print("      odd-sector lens has content beyond the tautology, THEN at any")
print("      cell R159 did not test the same two things hold: (a) the")
print("      level-0 valuation of sporadic pairs is constant 1 with zero")
print("      spread, and (b) the char-p-only excess is absorbed by EXACTLY")
print("      ONE fold.  A cell with nonzero level-0 spread, or one needing")
print("      two folds, FALSIFIES the lens's sharpest dossier fact.")
print()
print("  WHY THIS ONE.  It is checkable by the builder at a new (n,t,p); it")
print("  is stated before the fact; it targets an INDEPENDENT instance rather")
print("  than a restatement; and either outcome is informative -- confirmation")
print("  strengthens the only non-trivial leg the convergence has, and")
print("  falsification removes it and leaves the capstone at ONE independent")
print("  instance, which would not support the claim at all.")
print()
print("  D3.  AND ONE PIECE OF EVIDENCE HAS ALREADY ARRIVED FROM ELSEWHERE,")
print("  RECORDED HERE AND ADJUDICATED AT R177: the tomographer's")
print("  block-degeneracy theorem (notes/mult_tomography.md) proves a")
print("  periodic delta has IDENTICALLY ZERO odd-row content, so block pairs")
print("  are INVISIBLE in the odd sector and the odd sector sees ONLY")
print("  sporadics.  THAT IS A THIRD GENUINELY INDEPENDENT INSTANCE and it")
print("  supports the reduced claim -- but it is NOT yet adjudicated and is")
print("  recorded as pending, not counted.")
print()

# ==================================================================== E
print(BAR)
print("E. THE PROCESS FINDING (section 4)")
print(BAR)
print("  E1.  THE NAMED ERRORS ARE CHECKED AGAINST THE RECORD.  Each item the")
print("  capstone lists is looked for as a banked correction:")
errs = [
    ("phantom warrant: R127-infall withdrawn",
     "the \\\"R127 banked fold-sink = irreversible infall\\\" attribution "
     "ABSENT from the record", ledblob),
    ("phantom warrant: the R105 doubler misread",
     "THERE IS NO NIELSEN-NINOMIYA DOUBLER HERE", ledblob),
    ("phantom warrant: the Wilson loop", "Wilson **line**", routes),
    ("phantom warrant: the Moment.lean cite",
     "exactly one matching file", routes),
    ("polarity inversion: the Higgs amplitude mode",
     "Higgs polarity is inverted", routes),
    ("over-strong quantifier: spin immunity",
     "SPIN IS NOT IMMUNE TO THE ARROW", routes),
    ("over-strong quantifier: the eternal freeze",
     "THE FREEZE COMPLETES", routes),
    ("mint-as-stitch: the quantized phases",
     "QUANTIZED-PHASE SIGNATURE IS A MINT", routes),
    ("part error: Ising-not-gauge", "Ising model", routes),
    ("part error: powder-as-decoherence",
     "powder averaging is Galois orbit-averaging", ledblob),
]
found = 0
for label, needle, hay in errs:
    ok = present(needle, hay)
    found += ok
    print(f"    [{'FOUND  ' if ok else 'NOT SEEN':8s}] {label}")
print(f"    {found}/{len(errs)} of the named errors are locatable in the "
      f"record as stated.")
print()
print("  E2.  AND THE TAXONOMY UNDERCOUNTS, BECAUSE THE WINDOW CONTINUED")
print("  AFTER THE CAPSTONE WAS WRITTEN.  R168-R175 added at least:")
later = [
    ("phantom warrant / status error",
     "R171b: a cited absence was an OPEN row whose own text reads "
     "'nothing below may be cited as banked' -- A NEW CATEGORY, since the "
     "row EXISTS and its STATUS forbids the citation"),
    ("polarity inversion",
     "R168b: the brief asserted the opposite of R105's banked finding; "
     "R169d: R143 banks amplitudes ERASED, not phases quantized"),
    ("direction error",
     "R172b: the fold HALVES where the wave doubles -- A NEW CATEGORY, "
     "not covered by any of the five listed"),
    ("part error",
     "R173b: the antipode is in N, a Galois automorphism in H"),
    ("provenance error",
     "R170b: the brief asked to close a circle R138 had already closed"),
    ("shape-vs-mechanism error",
     "R175: 'the arrow is a cascade' -- the shape matched and the "
     "mechanism (fan-in one) did not"),
]
for cat, what in later:
    print(f"    {cat}:")
    print(f"        {what}")
print("    SO THE FIVE CATEGORIES ARE FOUR TOO FEW: STATUS ERRORS, DIRECTION")
print("    ERRORS AND SHAPE-VS-MECHANISM ERRORS ARE NOT IN THE TAXONOMY, and")
print("    each cost a full round to find.  The counts are LOWER BOUNDS and")
print("    must be labelled as such.")
print()
print("  E3.  AND ONE SENTENCE IN SECTION 4 IS UNFALSIFIABLE AND MUST BE")
print("  WITHDRAWN OR WEAKENED.  'the window's zero known undetected errors")
print("  says the pair operated inside its correction capacity' -- AN")
print("  UNDETECTED ERROR IS BY DEFINITION NOT KNOWN, so its absence from the")
print("  record is not evidence of anything.  THE SUPPORTED STATEMENT IS")
print("  WEAKER: no error is KNOWN to have escaped, which is compatible with")
print("  any escape rate.  Note also that this round itself found three")
print("  mis-signed entries in section 1, which are errors that HAD escaped")
print("  until now -- so the strong reading is not merely unsupported, it is")
print("  contradicted.")
print()
print("  E4.  THE ERROR-CORRECTING-CODE ANALOGY: WORKFLOW DESCRIPTION ONLY,")
print("  AND IT IS WEAKER THAN A MODEL.  A code has a RATE and a DECODING")
print("  FAILURE PROBABILITY; this analogy supplies neither, and the")
print("  'correction capacity' it invokes is not defined.  IT IS A METAPHOR")
print("  FOR A WORKFLOW AND MUST NEVER BE QUOTED AS PHYSICS, as a claim about")
print("  the corpus's own coding theory, or as evidence that the process is")
print("  reliable.  The USABLE part of section 4 is the taxonomy plus the")
print("  observation that the errors sit in the INTERFACE WITH THE PAST and")
print("  not in the new composition -- that is a real pattern, it matches the")
print("  window's later rounds exactly, and it is what earns a METHODS row.")
print()

# ==================================================================== F
print(BAR)
print("F. VERDICT")
print(BAR)
print("  THE CAPSTONE SURVIVES IN REDUCED FORM.  What banks:")
print("    - THE COLLAPSE-COUNT, CORRECTED: not sixteen convergent threads")
print("      but ONE THEOREM in many coordinates, plus TWO genuinely")
print("      independent intersections (R15.3's odd-row binding constraint;")
print("      R159's level-0 valuation null) and a third pending at R177.")
print("    - THE DOSSIER, with fact (vii) relabelled a FENCE.")
print("    - PREDICTION P-ODD, pre-registered and assignable.")
print("    - THE PROCESS FINDING as a METHODS row, with the counts labelled")
print("      LOWER BOUNDS, three categories added, the unfalsifiable")
print("      sentence withdrawn, and the coding analogy fenced to workflow.")
print("  WHAT DOES NOT BANK: the sixteen-fold convergence as stated; the")
print("  three refused/landed-the-other-way entries as instances; the draft")
print("  prediction; and 'zero known undetected errors' as evidence.")
print("  COUNTING LAW: the capstone declares BIT-GAIN 0 and a LENS on family")
print("  B, and that declaration is CORRECT and is upheld -- the reduction")
print("  does not change it, because two independent intersections still")
print("  supply no constraint, bound or computation on harith.")
print()
print(BAR)
print("BIT-GAIN 0.0000")
print(BAR)
