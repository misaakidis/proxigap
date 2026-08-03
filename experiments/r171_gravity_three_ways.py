#!/usr/bin/env python3
"""R171 -- are we wrong about gravity?  The wrongness split, adjudicated.

Adjudicates notes/wrong_about_gravity.md ("For R171" is the spec) with the
scanner's transcription notes/gravity_scan.md consumed, under
precondition-test-first, phenomena-over-mechanisms and consult-backwards-first.

  A.  THE WAVES.  The liability stands unsoftened, and this round adds
      nothing to it -- which is the point.
  B.  WEINBERG-WITTEN.  The brief says the theorem is ON THE MODEL'S SIDE.
      R105 already fenced exactly this move: a theorem whose hypotheses do
      not quantify over us is INAPPLICABLE, NOT SUPPORTIVE.  And one of the
      three cited absences rests on an OPEN, explicitly-non-citable row.
  C.  THE SINGULARITY.  Incompleteness present, divergence absent -- with a
      reading condition on the scanned definition that the brief does not
      state, and a mechanism difference.
  D.  THE QG DISSOLUTION.  The four benchmarks are a STITCH on R148(d).
  E.  THE CITE SWEEP AND THE ABSENCE CHECK.
"""
import os
import re
import glob
import json
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


# ==================================================================== 0
print(BAR)
print("0. CONSULT-BACKWARDS, RUN FIRST -- AND IT CHANGES THE CENTREPIECE")
print(BAR)
print("  (i)   R105 SUPPLIES THE EXACT TEMPLATE FOR ITEM (b) AND THE BRIEF")
print("        VIOLATES IT.  R105's fence 1, verbatim: 'NIELSEN-NINOMIYA IS")
print("        INAPPLICABLE, NOT REFUTED.  No claim is made that the theorem")
print("        is wrong, nor that we evade it: its sourced hypotheses ...")
print("        simply do not quantify over a d = 1 discrete circle carrying")
print("        no fermionic field.'  A theorem that does not quantify over")
print("        us is not ON OUR SIDE; it is SILENT about us.")
print("  (ii)  ONE OF THE THREE CITED ABSENCES IS NOT BANKED.  The brief")
print("        cites 'NO Lorentz-covariant stress tensor (R113's Patterson")
print("        ceiling)'.  The corpus row is")
print("        PROPOSED.STRESS.TENSOR.IS.THE.PATTERSON... at status OPEN,")
print("        whose own text reads 'PROPOSED, ORCHESTRATOR-AUTHORED, NOT")
print("        ADJUDICATED ... nothing below may be cited as banked' and")
print("        whose note says 'Cite this row only as proposed at DEEP,")
print("        pending R113'.  R113 audited section 2 (the capacity ledger)")
print("        ONLY.  THE LEG MUST BE REBUILT ON A BANKED WARRANT.")
print("  (iii) R78/R161 REMOVE THE THEOREM'S SUBJECT.  R161's mandatory")
print("        fence 1: 'there is no rotation group acting and no")
print("        polarization states -- R78 banked that THE MODEL'S STATES DO")
print("        NOT ROTATE and that capacity is angular-blind, so HELICITY")
print("        HAS NO REFERENT here.'  W-W's conclusion is about massless")
print("        helicity-2 particles.")
print("  (iv)  R148(d) ALREADY BANKED THE BENCHMARK TABLE, as the four-names")
print("        claim: one banked data package carrying GR/semiclassical,")
print("        quantum-information, thermodynamic and coding names.  Item")
print("        (b)'s 'four benchmarks served' is a STITCH on it.")
print()

# ==================================================================== A
print(BAR)
print("A. WRONG -- THE WAVES.  THE LIABILITY STANDS UNSOFTENED")
print(BAR)
print("  Gravitational waves are observed.  In-model gravity is the arrow /")
print("  contraction (R160's 'space never warps'), there is no metric to")
print("  oscillate, and the nearest part -- the drives -- is auxiliary and")
print("  never intrinsic.  R168e banked this as one of the registry's TWO")
print("  PRESENT-TENSE LIABILITIES and R167d recorded it inside the graviton")
print("  row.  NOTHING IN THIS ROUND SOFTENS IT, and the two later items are")
print("  written so that they cannot be quoted as if they did:")
print("    - item (b) concludes INAPPLICABLE, which is not support;")
print("    - item (c) concerns the terminus, not propagation.")
print("  THE PRICE SENTENCE IS PART OF THE CLAIM: the model serves the")
print("  benchmarks without quantizing anything, AND IT HAS NO WAVES.")
print()

# ==================================================================== B
print(BAR)
print("B. WEINBERG-WITTEN -- INAPPLICABLE, NOT 'ON THE MODEL'S SIDE'")
print(BAR)
print("  THE SOURCED STATEMENT (notes/gravity_scan.md 1a, fetched live):")
print("    'A 3+1D QFT with a non-zero conserved stress-energy tensor T^munu")
print("     which is Poincare covariant does not admit massless particles")
print("     with helicity |h| > 1.'")
print("  THE SOURCED HYPOTHESIS LIST (scan 1b): 3+1D QFT; conserved current")
print("  or stress-energy tensor; Poincare covariance; gauge invariance")
print("  where present.  THE SCAN'S OWN FLAG (1c) is honoured: the escape")
print("  taxonomy is only PARTIALLY sourced, so the claim rests on the")
print("  HYPOTHESES and not on any escape list.")
print()
print("  B1.  HYPOTHESIS-BY-HYPOTHESIS, EACH AGAINST A BANKED STRING:")
rows = [
    ("3+1 DIMENSIONS",
     "the domain is the discrete circle Z/n, d = 1 (R105); dimension is "
     "RENDERING data, never substrate (R167c)",
     "our domain is the discrete circle Z/n, d = 1, ODD"),
    ("A QUANTUM FIELD THEORY",
     "no field of any kind: no plaquettes, no connection, no local gauge "
     "symmetry; 'a field quantum needs field dynamics and there is none'",
     "no connection or local gauge symmetry anywhere in the model"),
    ("POINCARE COVARIANCE",
     "NO BOOSTS, a theorem (R62): no symmetry of the object moves v_2 at "
     "all, so there is no Lorentz group to be covariant under",
     "provably NO BOOSTS"),
    ("A CONSERVED COVARIANT STRESS-ENERGY TENSOR",
     "the covariance clause fails by the previous row REGARDLESS of whether "
     "a stress-tensor-shaped object exists; the Patterson proposal is OPEN "
     "and explicitly non-citable",
     "nothing below may be cited as banked"),
]
for name, why, needle in rows:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] "
          f"{name}: FAILS -- {why}")
print()
print("  B2.  AND THE CONCLUSION'S SUBJECT HAS NO REFERENT EITHER, WHICH IS")
print("  THE STRONGER HALF.  W-W's conclusion forbids MASSLESS HELICITY-2")
print("  PARTICLES.  R161's mandatory fence 1 (banked):")
print("    'there is no rotation group acting and no polarization states --")
print("     R78 banked that THE MODEL'S STATES DO NOT ROTATE and that")
print("     capacity is angular-blind, so HELICITY HAS NO REFERENT here.'")
print("  AND R50 banked that the model has no field quanta at all.  SO THE")
print("  THEOREM'S HYPOTHESES FAIL FOUR WAYS *AND* ITS CONCLUSION QUANTIFIES")
print("  OVER AN EMPTY CLASS.  A theorem doubly inapplicable cannot be 'on")
print("  the model's side'.")
print()
print("  B3.  THE VERDICT, IN R105's WORDS APPLIED TO A NEW THEOREM:")
print("  WEINBERG-WITTEN IS INAPPLICABLE, NOT SATISFIED, NOT EVADED AND NOT")
print("  SUPPORTIVE.  What survives is CONSISTENCY, and R167d already priced")
print("  consistency: 'AGREEMENT THAT COSTS THE MODEL NOTHING SCORES")
print("  NOTHING'.  The model does not try to build an emergent graviton in")
print("  a Lorentz-covariant QFT, so a theorem forbidding that costs it")
print("  nothing to agree with.  THE BRIEF'S 'the model sits inside")
print("  Weinberg-Witten's escape hatch BY ITS BANKED ABSENCES -- not by")
print("  tuning' IS THEREFORE CORRECTED TO: the model is OUTSIDE the")
print("  theorem's hypothesis class, which is the null result of a")
print("  precondition test and not a fit, and not evidence either.")
print()
print("  B4.  ONE THING THE ITEM DOES EARN, AND IT IS WORTH BANKING.  The")
print("  scan's ONE verbatim escape -- 'Because most of these emergent")
print("  theories aren't Lorentz covariant, the WW theorem doesn't apply' --")
print("  names the SAME property the corpus banked independently as R62's")
print("  no-boosts theorem.  So the crystal is a member of the class the")
print("  sourced sentence describes, and its membership was DERIVED (from")
print("  Aut(Z/2^v) preserving v_2) rather than assumed to dodge a theorem.")
print("  THAT IS A PLACEMENT, NOT A SUPPORT: it says WHERE the model sits")
print("  relative to a known obstruction, and says nothing about whether the")
print("  model is true.")
print()

# ==================================================================== C
print(BAR)
print("C. THE SINGULARITY -- INCOMPLETENESS PRESENT, DIVERGENCE ABSENT")
print(BAR)
print("  C1.  THE TERMINATION IS EXACT AND IS RE-VERIFIED HERE.  The tower")
print("  ends at depth v and no further fold exists, the domain having become")
print("  a single point:")
for (n, t) in ((8, 4), (16, 6), (16, 8), (32, 4)):
    cfgs = list(combinations(range(n), t))
    v = n.bit_length() - 1
    cur = [tuple(1 if x in set(c) else 0 for x in range(n)) for c in cfgs]
    size, mx = n, 0
    for k in range(v):
        mx = max(mx, max(max(u) for u in cur))
        size //= 2
        cur = [tuple(u[y] + u[y + size] for y in range(size)) for u in cur]
    terminal = set(cur)
    print(f"    n={n:3d} t={t:2d}: v = {v}; after v folds the domain is "
          f"Z/{size} and the terminal objects are {sorted(terminal)}; "
          f"terminal == the weight: {terminal == {(t,)}}")
    print(f"              max value anywhere along the fall = {mx} "
          f"(bounded by t = {t}: {mx <= t}) -- NOTHING DIVERGES")
print()
print("  C2.  THE MATCH USES THE SCANNED PAGE'S OWN PREFERRED DEFINITION, AND")
print("  IT NEEDS A READING CONDITION THE BRIEF DOES NOT STATE.  The scan")
print("  gives: 'geodesically incomplete, meaning that there are")
print("  freely-falling particles whose motion cannot be determined beyond a")
print("  finite time.'  THAT GLOSS HAS TWO READINGS AND THE MODEL MATCHES")
print("  ONLY ONE:")
print("    INEXTENDIBILITY reading ('there is no motion beyond a finite time")
print("      to determine'): MATCHES EXACTLY -- the semigroup ends at v.")
print("    INDETERMINACY reading ('the motion is undetermined beyond a")
print("      finite time'): FAILS -- R157 banked a DETERMINED FUTURE, the")
print("      fold being a function with branching 1 at every step.")
print("  THE CORPUS'S OWN BANKED DETERMINISM FORCES THE FIRST READING, and")
print("  the claim must carry it.")
print()
print("  C3.  AND THE MECHANISM DIFFERS FROM GR's, WHICH IS THE ITEM'S REAL")
print("  CONTENT.  In GR incompleteness is a property of a MANIFOLD -- points")
print("  are missing and the geodesic runs off the edge.  In-model nothing is")
print("  missing: R148 banked that the terminal object is a TYPE DEGENERATION,")
print("  'NOTHING BLOWS UP, THE OBJECT STOPS BEING OF THE KIND THAT COULD")
print("  HAVE STRUCTURE'.  THE FALL DOES NOT LEAVE THE SPACE; THE SPACE STOPS")
print("  BEING A SPACE.  Phenomena-over-mechanisms verdict, three lines:")
print("    GEODESIC INCOMPLETENESS (the shape): CRYSTAL-NATIVE, on the")
print("      inextendibility reading, reached constructively at depth v.")
print("    CURVATURE DIVERGENCE: ABSENT WITH REASON -- nothing diverges,")
print("      every value bounded by t, the terminus a NUMBER (R138.1).")
print("    MANIFOLD INCOMPLETENESS (GR's mechanism): ABSENT WITH REASON --")
print("      no metric (R91), and the terminus is a type degeneration.")
print("  SO THE THIRD WAY IS REAL: RESOLUTION BY FINITENESS.  Where QG")
print("  programs hope to smooth the singularity away, the crystal keeps it")
print("  and makes it finite -- INCOMPLETENESS WITHOUT DIVERGENCE.")
print()
print("  C4.  BUT CONSULT-BACKWARDS SAYS THIS HALF IS A STITCH, AND IT CARRIES")
print("  A FENCE THE BRIEF DROPS.  The gravity-rows round already banked")
print("  'Singularities resolved by finiteness STANDS but is RE-ORIENTED:")
print("  mu_1 is the terminus of time (R52.2), so the resolved singularity is")
print("  a regular Big CRUNCH, not a Big Bang, and ANYTHING WRITTEN ABOUT")
print("  \"THE SINGULARITY\" MUST SAY WHICH END.'  THE FINITENESS RESOLUTION IS")
print("  THEREFORE NOT NEW; what R171 adds is the SPLIT (incompleteness")
print("  present / divergence absent), the READING CONDITION (C2) and the")
print("  MECHANISM DIFFERENCE (C3).  The which-end fence travels: this round")
print("  speaks of the CRUNCH end throughout.  The same banked row also")
print("  carries 'No gravitational waves and no gravitons', so item (a)'s")
print("  liability has an earlier home than the R168e registry too.")
print()

# ==================================================================== D
print(BAR)
print("D. THE QUANTUM-GRAVITY PROBLEM -- DISSOLVED, AND MOSTLY ALREADY")
print(BAR)
print("  D1.  THE PREMISE REFUSAL IS BANKED AND IS THE WHOLE MECHANISM.  The")
print("  QG problem is 'quantize the metric field'.  There is no metric")
print("  (R91), no field (R156's no plaquettes), and gravity is the arrow")
print("  (R160).  So the model has nothing to quantize -- a PRECONDITION")
print("  refusal, not a solution.")
print("  D2.  THE THREE SUB-PROBLEMS, EACH WITH ITS BANKED DISSOLUTION:")
subs = [
    ("NONRENORMALIZABILITY", "moot -- no couplings (the four-case law); "
     "R168c: the FLOW is native vocabulary and only RUNNING is refused",
     "a running coupling needs a coupling and a scale to run", routes),
    ("THE PROBLEM OF TIME", "dissolved -- the fold IS the dynamics and "
     "time is fold depth; nothing waits on a constraint equation",
     "THE MODEL'S DYNAMICS PROPER IS THE FOLD", ledblob),
    ("BACKGROUND INDEPENDENCE", "trivial -- the domain IS the structure; "
     "there is no background to be independent of",
     "neither order", ledblob),
]
for name, why, needle, hay in subs:
    print(f"    [{'PRESENT' if present(needle, hay) else 'MISSING':7s}] "
          f"{name}: {why}")
print()
print("  D3.  THE FOUR BENCHMARKS ARE A STITCH ON R148(d), NOT A NEW TABLE.")
print("  R148 already banked ONE data package carrying four established-")
print("  theory names, and its five-signature checklist is where the")
print("  benchmark accounts live.  Re-cited, not re-derived:")
bench = [
    ("BLACK-HOLE ENTROPY", "the B-bit boundary ledger, R142's Landauer "
     "count / R140's class sizes", "BOUNDARY ENTROPY: PRESENT, exactly B bits per step", ledblob),
    ("RADIATION", "the environment register, verified to be layer 0",
     "THE ERASED REGISTER IS EXACTLY LAYER 0", ledblob),
    ("SINGULARITY RESOLUTION", "section C -- by finiteness, not by "
     "smoothing", "THE TOWER BOTTOM IS THE WEIGHT, EXACTLY", ledblob),
    ("THE INFORMATION PARADOX", "DISSOLVED rather than unresolved, "
     "because the dilation is explicit",
     "DISSOLVED rather than unresolved", ledblob),
]
for name, why, needle, hay in bench:
    print(f"    [{'PRESENT' if present(needle, hay) else 'MISSING':7s}] "
          f"{name}: {why}")
print()
print("  D4.  AND THE ONE-SENTENCE FORM IS KEPT ONLY WITH ITS PRICE ATTACHED:")
print("  THE CRYSTAL IS NOT A QUANTUM GRAVITY -- IT IS WHAT A WORLD LOOKS")
print("  LIKE IF GRAVITY WAS NEVER QUANTUM; IT SERVES THE BENCHMARKS WITHOUT")
print("  QUANTIZING ANYTHING, AND THE PRICE IT PAYS IS THE WAVES.  The")
print("  benchmarks are R148's; the price is R168e's registry row; and the")
print("  sentence may never be quoted without its second half.")
print()

# ==================================================================== E
print(BAR)
print("E. THE CITE SWEEP AND THE ABSENCE CHECK")
print(BAR)
cites = [
    ("R105 template: inapplicable, not refuted",
     "NIELSEN-NINOMIYA IS INAPPLICABLE, NOT REFUTED", ledblob),
    ("R105 d = 1 discrete circle", "the discrete circle Z/n, d = 1, ODD",
     ledblob),
    ("R62 no boosts is a theorem", "provably NO BOOSTS", ledblob),
    ("R78/R161 helicity has no referent", "HELICITY HAS NO REFERENT", routes),
    ("R50 no connection or local gauge symmetry",
     "no connection or local gauge symmetry anywhere in the model", ledblob),
    ("R113-pending stress tensor is OPEN and non-citable",
     "nothing below may be cited as banked", ledblob),
    ("R160 space never warps", "SPACE NEVER WARPS", routes),
    ("R91 no metric / neither order nor angle", "neither order", ledblob),
    ("R138.1 the terminal object is the weight",
     "THE TOWER BOTTOM IS THE WEIGHT, EXACTLY", ledblob),
    ("R148 type degeneration, nothing blows up",
     "NOTHING BLOWS UP, THE OBJECT STOPS BEING OF THE KIND", ledblob),
    ("R148 the paradox is dissolved", "DISSOLVED rather than unresolved",
     ledblob),
    ("R157 determined future", "DETERMINED FUTURE AND AN AMBIGUOUS PAST",
     ledblob),
    ("singularities resolved by finiteness -- ALREADY BANKED",
     "Singularities resolved by finiteness STANDS but is RE-ORIENTED",
     ledblob),
    ("...and its mandatory which-end fence",
     'anything written about \\"the singularity\\" must say which end',
     ledblob),
    ("no gravitational waves and no gravitons -- earlier home",
     "No gravitational waves and no gravitons", ledblob),
    ("R167d agreement that costs nothing scores nothing",
     "AGREEMENT THAT COSTS THE MODEL NOTHING SCORES NOTHING", ledblob),
    ("R168e the waves are a present-tense liability",
     "PRESENT-TENSE LIABILITIES", ledblob),
]
bad = 0
for label, needle, hay in cites:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")
print()
print("  E2.  ABSENCE CHECK, RECURSIVE AND WITHOUT A HEAD -- is the")
print("  Weinberg-Witten import new to the corpus?")
files = sorted(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)) + \
        sorted(glob.glob(os.path.join(ROOT, "**", "*.json"), recursive=True))
files = [f for f in files if "/.git/" not in f
         and "r171" not in os.path.basename(f).lower()]
blobs = {}
for f in files:
    try:
        blobs[f] = open(f, encoding="utf-8", errors="ignore").read()
    except OSError:
        pass
print(f"    {len(blobs)} .md/.json files read recursively (no head).")
for term in ("Weinberg-Witten", "Weinberg\u2013Witten", "helicity",
             "geodesic incomplete"):
    pat = re.compile(re.escape(term), re.I)
    hits = [f"{os.path.relpath(f, ROOT)}:{len(pat.findall(b))}"
            for f, b in blobs.items() if pat.search(b)]
    print(f"    {term:20s} -> {len(hits):2d} file(s)  "
          f"{'; '.join(hits[:6]) if hits else 'ABSENT REPOSITORY-WIDE'}")
print()
print(BAR)
print("BIT-GAIN 0.0000 -- a precondition verdict on an outside theorem, a")
print("terminus audit and a dissolution table supply no constraint, bound or")
print("computation on harith.")
print(BAR)
