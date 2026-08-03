"""R167 -- THE PARTS MAP: the routing law, twenty-two parts, and three placements.

Adjudicates notes/parts_map.md ("For R167" is the spec, plus its two addenda).

  (0) THE ROUTING LAW, with its three banked part errors verified.
  (1) THE MECHANICAL CITE SWEEP over all twenty-two parts -- the round's real
      work.  Any row asserting more than its cite is a FAILURE and is
      reported, not smoothed.
  (2) THE COULOMB PLACEMENT: rendering Green's function vs the Vladimirov
      substrate kernel, both STATICS.
  (3) THE GRAVITON ROW -- and consult-backwards says it is a STITCH: R161
      already banked NO GRAVITON as a mandatory fence.
  (4) CONFINEMENT: the parity constraint, verified, and the mechanism
      difference that is the actual content.

The map is REFERENCE, not new content; its value is routing.  Dictionary
throughout.  A0 untouched.  Counting law.  Nothing feeds BIT-GAIN.
"""

import json
from itertools import combinations

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())
LOW = BLOB.lower()

FAILURES = []


def rule(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def wrap(text, indent="  "):
    import textwrap
    for para in text.strip("\n").split("\n\n"):
        for line in textwrap.wrap(" ".join(para.split()), 74):
            print(indent + line)
        print()


def check(label, phrase):
    hit = phrase.lower() in LOW
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    if not hit:
        FAILURES.append((label, phrase))
    return hit


# ============================================================ 0. ROUTING LAW

rule("0. THE ROUTING LAW, AND ITS EVIDENCE IS THREE BANKED PART ERRORS")

wrap("""
THE LAW: AN IMPORT LANDS ON A PART, NOT ON "THE CRYSTAL", AND NAMING THE
WRONG PART IS THE MOST COMMON DEATH IN THE KILL LEDGER.  Before any future
application: NAME THE PART, CHECK THE PART'S BANKED ABSENCES, THEN TEST.
The law is not a slogan -- it is a generalisation from three kills whose
diagnosis was, in each case, a misrouting rather than a false statement.
""")

check("part error 1, angular face: the loop is a LINE", "WILSON LINES")
check("part error 2, matching vs links: Ising, not gauge",
      "AN ISING-SHAPED LINK-COUNTING ACTION")
check("part error 3, census vs configuration: the moments hazard",
      "FOUR OBJECTS, ONE WORD, NO TWO SUBSTITUTABLE")

wrap("""
EACH OF THE THREE IS A PART ERROR AND NOT A MISTAKE OF FACT.  (1) The Wilson
LOOP import was true of a gauge theory and landed on the ANGULAR FACE, where
there are no loops to trace -- what survives is a Wilson LINE.  (2) The
lattice-gauge naming landed on the MATCHING when the variables live on
SITES: an Ising model, not a gauge theory, and the correction was the
result.  (3) The moment-map import landed on the CONFIGURATION level when
every *Moment*.lean file lives at the CENSUS level.  THREE ROUNDS, THREE
CORRECTIONS, ONE DIAGNOSIS -- which is exactly the evidence the law needs
and the reason the map is worth banking as REFERENCE.
""")

# ========================================================== 1. THE CITE SWEEP

rule("1. THE MECHANICAL CITE SWEEP -- TWENTY-TWO PARTS, ROW BY ROW")

MAP = [
    ("1  THE DOMAIN Z/n", [
        ("ultrametric nesting / the radial tree", "ultrametric"),
        ("percolation substrate", "percolation"),
        ("ABSENCE: no metric, no angle", "neither order nor angle"),
    ]),
    ("2  THE ANGULAR/DUAL FACE", [
        ("Wilson LINES, not loops", "WILSON LINES"),
        ("flat connections / gauge moduli", "flat connection"),
        ("ABSENCE: holonomy only via the sigma-odd sector",
         "GAUGE REDUNDANCY AND GAUGE HOLONOMY BUT NO GAUGE DYNAMICS"),
    ]),
    ("3  THE BOUNDARY", [
        ("capacity saturation / holography", "capacity saturation"),
        ("reals as boundary data", "Eudoxus is literal and produces exactly"),
        ("the Cantor sky", "Cantor"),
    ]),
    ("4  THE FOLD", [
        ("the fold IS the dynamics", "THE FOLD IS THE DYNAMICS"),
        ("gravity as contraction, never curvature",
         "THE SEMIGROUP DEFICIT IS THE GEOMETRY OF THE FALL"),
        ("the spin filter (corrected)",
         "SPIN IS NOT IMMUNE TO THE ARROW; IT IS FILTERED BY IT"),
        ("GRAVITON: already banked as a fence",
         "NO GRAVITON: R156's fourth reason applies verbatim"),
    ]),
    ("5  THE TOWER / LAYERS", [
        ("layers = v_2 shells = flux classes", "level-0 nontrivial flux class"),
        ("the rate meter", "CODEWORD ARRIVES s = log2(1/rate) FRAMES EARLY"),
        ("one flux sector consumed per step", "CONSUMES ONE FLUX SECTOR PER STEP"),
        ("ABSENCE: no assembly clock", "THE TOWER IS MEMORYLESS"),
    ]),
    ("6  THE TOWER BOTTOM", [
        ("the terminal object is the weight", "TOWER BOTTOM IS THE WEIGHT"),
        ("crunch = heat death", "THE CRUNCH IS THE HEAT DEATH"),
        ("the n = 2^v scope hypothesis travels", "the fully-erased endpoint requires"),
    ]),
    ("7  THE DILATION", [
        ("the kept environment / Petz data",
         "THE PETZ INVERSE OF THE FOLD IS BAYESIAN CONDITIONING"),
        ("the block universe upstairs", "block universe"),
    ]),
    ("8  THE VACUUM MANIFOLD + DFS LADDER", [
        ("the Johnson graph J(n/2, t/2)", "Johnson graph"),
        ("the DFS ladder", "DFS"),
        ("zero-cost moves are DEGENERACY, not Goldstone",
         "THE HONEST NAME IS DEGENERACY, NOT GOLDSTONE"),
        ("ABSENCE: no Higgs boson", "no circle of minima"),
    ]),
    ("9  THE MATCHING / BONDS", [
        ("Q = (n/2)B, an Ising action", "AN ISING-SHAPED LINK-COUNTING ACTION"),
        ("ABSENCE: no plaquettes", "NO FACE FOR A FIELD STRENGTH"),
        ("the realizable-pattern parity", "B = t mod 2"),
        ("Fermi-Dirac occupation", "Fermi-Dirac"),
        ("the Kekule covering", "Kekule"),
    ]),
    ("10 THE ANTIPODE", [
        ("four costumes banked at R163b", "ELEMENT IN FOUR COSTUMES"),
        ("the fifth is conditional (R165d)",
         "FIFTH COSTUME IS REAL BUT CONDITIONAL"),
    ]),
    ("11 THE PROBE", [
        ("syndromes are configuration moments", "A POWER SUM OF THE CONFIGURATION'S SPECTRAL MEASURE"),
        ("the quorum deficit", "quorum"),
        ("band-darkness", "BAND-DARKNESS"),
        ("the dark phenomenon is HALF-DEFINED",
         "PHENOMENON IS ONLY HALF-DEFINED IN-MODEL"),
    ]),
    ("12 THE CENSUS / ENSEMBLE LEVEL", [
        ("the two-level fence's home file", "QuantizedMoment.lean"),
        ("condensation", "condensation"),
        ("the second-moment method", "second-moment"),
    ]),
    ("13 THE SYMMETRY AGL", [
        ("Wigner-Mackey: orbits = sectors", "Mackey"),
        ("gauge REDUNDANCY: descriptions do not weigh",
         "AND DESCRIPTIONS DON'T WEIGH"),
        ("the 39-bit ceiling", "39 bits"),
    ]),
    ("14 THE RENDERING", [
        ("class 3 = archimedean-limit-only", "archimedean-limit-only"),
        ("units/conventions rows", "UNITS CONVENTION"),
        ("the missing maps class",
         "SUBSTRATE SIGNATURES AWAITING"),
    ]),
    ("15 THE UNIVERSE PRIME", [
        ("free datum is v alone", "free data drops from"),
        ("two selection principles: tuned vs minimal",
         "two different selection principles"),
        ("NOT POSABLE at the cosmological instance",
         "NOT POSABLE AT THE COSMOLOGICAL INSTANCE"),
    ]),
    ("16 THE EXTENSIONS SHELF", [
        ("the Hilbert layer with a design law", "design law"),
        ("the drives are added, never intrinsic", "THE FOLD IS THE DYNAMICS"),
        ("the automaton", "automaton"),
    ]),
    ("17 THE FRONTIER", [
        ("the honest edge", "does not currently reach SU(3)"),
    ]),
    ("18 THE OBSERVER", [
        ("collapse without a process = FIBRE CONDITIONING", "FIBRE CONDITIONING"),
        ("perception = the accessible description's evolution",
         "an observer's accessible description evolves as"),
        ("the observer-budget wall", "observer-budget wall"),
        ("R122's banked form", "ONE CONFIGURATION, MANY FIBRES"),
        ("R122's fence on that form", "THE FIBRES ARE NOT WAVEFUNCTIONS"),
    ]),
    ("19 THE POWDER / GALOIS AVERAGE", [
        ("powder averaging is Galois orbit-averaging", "Galois orbit-averaging"),
        ("machine-checked rationality", "#158"),
        ("R138.3's correction: not the unique trace",
         "the unique trace is the"),
        ("THE BANKED KILL the map's row runs into",
         "powder != decoherence"),
        ("the racemic/enantiomer row", "racemic"),
    ]),
    ("20 THE EPSILON-FAMILY / DRIVES", [
        ("the measured transition eps_c", "eps_c"),
        ("the melting band", "melting band"),
        ("L3, the diffuse-scattering observable", "THE DIFFUSE-SCATTERING OBSERVABLE"),
        ("quasi-static, no hysteresis", "hysteresis"),
    ]),
    ("21 THE SPORADIC / DEFECT SECTOR", [
        ("hole mouths", "hole mouth"),
        ("homometric pairs", "homometric"),
        ("the W_p excess with its 1996 pedigree", "1996"),
        ("R159's level-0 valuation", "level-0 valuation"),
        ("the near-flip family", "near-flip"),
    ]),
    ("22 THE KNIFE-EDGE / CAPACITY", [
        ("Omega_density = 1 is fit-or-tautology", "FIT-OR-TAUTOLOGY"),
        ("admissibility", "admissib"),
        ("the A0 hinge", "unsupported hinge"),
    ]),
]

for part, rows in MAP:
    print(f"  {part}")
    for label, phrase in rows:
        check("   " + label, phrase)
    print()

# =========================================================== 1b. THE FAILURES

rule("1b. THE FAILURES -- ROWS ASSERTING MORE THAN THEIR CITE")

if not FAILURES:
    print("  none")
else:
    for label, phrase in FAILURES:
        print(f"    FAILED: {label.strip()} -- no banked occurrence of \"{phrase}\"")

wrap("""
AND THE MOST SERIOUS FAILURE IS NOT AN ABSENCE, IT IS A CONTRADICTION, WHICH
A PRESENCE-CHECK ALONE WOULD HAVE MISSED.  THE MAP'S PART 19 READS
"decoherence-by-averaging (R106)".  R106 ITEM 3 IS TITLED "POWDER =
DECOHERENCE" AND IS TAGGED [KILLED], three ways: the pointer basis is
STIPULATED not derived; R104 says the destroyed phases are DETERMINED
OBSERVABLE data (they ARE the syndrome), which is not what decoherence does;
and R103 proved the resulting quotient is the WRONG one, incomparable with
fibre-equivalence.  R122 THEN BANKED THE STANDING FENCE VERBATIM: "The
powder != decoherence fence stands unchanged: powder averaging is Galois
orbit-averaging, not environmental decoherence, and the two must not be
merged."  SO PART 19's PHENOMENON LINE MUST READ "CLASSICALITY BY AVERAGING
(GALOIS ORBIT-AVERAGING)" AND NEVER "DECOHERENCE-BY-AVERAGING".  THE MAP IS
CORRECTED HERE, BEFORE BANKING, AND THE CORRECTED ROW IS WHAT IS BANKED.
""")

wrap("""
A SECOND CORRECTION, SMALLER BUT OF THE SAME KIND, AT PART 18.  The map
writes R122 as "one universal configuration, many observers = many
conditionals".  R122's BANKED form is "ONE CONFIGURATION, MANY FIBRES -- AND
THE FIBRES ARE NOT WAVEFUNCTIONS", and the second half is a fence.  FIBRES
ARE NOT CONDITIONALS BY DEFINITION -- R118 supplies the separate result that
a fibre of the syndrome map IS conditioning, because the syndrome map is a
coordinate projection -- so the row is TRUE ONLY VIA R118 AND MUST CITE IT.
Cited to R122 alone it asserts more than its cite, and it drops R122's
not-wavefunctions fence, which is exactly the kind of loss the routing law
exists to prevent.
""")

wrap("""
THE REMAINING ABSENCES ARE ROWS WITH NO CORPUS OCCURRENCE AT ALL, AND THEY
ARE STRUCK RATHER THAN SOFTENED: they are ornaments the map cannot support.
The banked content nearest each survives under its own name and is kept.
""")

# ================================================================= 2. COULOMB

rule("2. COULOMB'S LAW -- TWO PLACEMENTS, ONE FENCE")

check("R70's hierarchical/Vladimirov row", "Vladimirov")
check("R70's kernel form, as banked", "depending only on |x-y|_2 has symbol")
check("R70's eigenspace identification", "the v_2 level sets ARE the")
check("the force stopping line, banked verbatim",
      "A FORCE IS dp/dt, AND WE HAVE NEITHER MOMENTUM NOR A TIME DERIVATIVE")
check("R122's stopping line", "THE CRYSTAL HAS MATTER AND NO INTERACTIONS")

print()
print("  THE VLADIMIROV SYMBOL, RECOMPUTED FROM R70's OWN BANKED FORM -- a")
print("  kernel depending only on |x-y|_2 has symbol CONSTANT ON EACH v_2")
print("  LEVEL.  Verified for the Vladimirov kernel J(x,y) = |x-y|_2^{-(1+a)}:")
print()


def v2(x):
    return (x & -x).bit_length() - 1


for v in (4, 5, 6):
    n = 1 << v
    a = 1.0
    lam = []
    import cmath
    for r in range(n):
        s = 0.0
        for y in range(1, n):
            w = 2.0 ** (v2(y) - v) if False else 2.0 ** (-(v - v2(y)))
            J = w ** (1.0 + a)
            s += J * (1 - cmath.exp(2j * cmath.pi * r * y / n)).real
        lam.append(s)
    byshell = {}
    for r in range(1, n):
        byshell.setdefault(v2(r), set()).add(round(lam[r], 9))
    ok = all(len(vals) == 1 for vals in byshell.values())
    print(f"    n = 2^{v}: symbol constant on every v_2 shell: {ok}   "
          f"shell values = {[sorted(byshell[j])[0] for j in sorted(byshell)]}")
    assert ok

wrap("""
2a. THE PLACEMENT, TWO HALVES.  COULOMB'S 1/r^2 IS THE GREEN'S FUNCTION OF
3-SPACE, so it is RENDERING DATA -- PART 14 -- and never substrate: the
exponent 2 is the dimension minus one, and the crystal has no dimension to
supply it (no metric, R91's "neither order nor angle").  THE SUBSTRATE TWIN
IS THE VLADIMIROV KERNEL, PART 11 read through part 1: a kernel depending
only on the ultrametric distance |x-y|_2, whose symbol is constant on each
v_2 shell -- verified above at three sizes -- and whose falloff is
ULTRAMETRIC, a power of 2^{-v_2}, not a power of a Euclidean radius.  THE
TWO ARE NOT THE SAME FUNCTION AND NEITHER IS DERIVED FROM THE OTHER; they
are the same TYPE OF OBJECT (a translation-invariant kernel and its symbol)
at two different places.
""")

wrap("""
2b. AND THE FENCE THAT MAKES THE PLACEMENT SAFE, WHICH IS ONE SENTENCE AND
IS BANKED: IN-MODEL BOTH ARE STATICS.  A FORCE IS dp/dt AND THE CORPUS BANKS
THAT WE HAVE NEITHER MOMENTUM NOR A TIME DERIVATIVE, and R122 banks "THE
CRYSTAL HAS MATTER AND NO INTERACTIONS".  So what exists here is a POTENTIAL
and a KERNEL -- objects you can write down and diagonalise -- and NOT a
force: the force reading is REFUSED with all couplings, by the four-case
law.  ONE CLAIM, TWO PLACEMENTS, ONE FENCE.
""")

# ================================================================ 3. GRAVITON

rule("3. THE GRAVITON ROW -- AND CONSULT-BACKWARDS MAKES IT A STITCH")

check("R161's banked no-graviton fence",
      "NO GRAVITON: R156's fourth reason applies verbatim")
check("its stated reason", "a field quantum needs")
check("R160's structural gravity", "SPACE NEVER WARPS")
check("R54's fit-versus-tautology discipline", "FIT-OR-TAUTOLOGY")

wrap("""
THE ROW DOES NOT MINT ANYTHING: R161 ALREADY BANKED "NO GRAVITON" AS ONE OF
THREE MANDATORY FENCES INSIDE ITS SPIN-2 CLAIM, with the reason stated --
"a field quantum needs field dynamics and there is none -- THE DEGREE IS A
PROPERTY OF THE MAP, NOT OF A PARTICLE".  What R167 adds is the PLACEMENT
and the PRICE, not the negative.  PLACEMENT: the row lives on PART 4, THE
FOLD, because that is where gravity lives in-model -- R160's contraction,
"SPACE NEVER WARPS" -- and NOT on any field part, because there is no field
part for it to live on.  So the crystal explains gravity WITHOUT a graviton:
gravity is STRUCTURAL, and a structure has no quantum because there is no
field to quantize.
""")

wrap("""
AND THE PRICE, WHICH IS THE ROW'S OTHER HALF AND MUST BE STATED IN THE
CLAIM: THE MATCH WITH NON-OBSERVATION IS A FIT, NOT EVIDENCE.  Gravitons are
unobserved; a model with no graviton agrees with that automatically, and
agreement that costs the model nothing scores nothing -- R54's discipline,
the same pricing flatness received and the same pricing R166 gave gauge-boson
masslessness.  THE ROW'S VALUE IS ROUTING AND CONSISTENCY: it tells a future
import where the graviton question goes (part 4, and it is already answered
negatively) and what it may not then claim (that the answer is evidence).
""")

# ============================================================= 4. CONFINEMENT

rule("4. CONFINEMENT -- PRESENT AS PHENOMENON, BY A DIFFERENT MECHANISM")

check("R156's realizable-pattern set equality", "B = t mod 2")
check("R156's bound half", "B <= min(t, n-t)")
check("the flat bond cost", "flat cost n/2 per unsatisfied link")
check("the four-case law's refusal", "REFUSES EVERY CONSTANT THAT IS A COUPLING")
check("the frontier row", "does not currently reach SU(3)")

print()
print("  4a. THE PARITY CONSTRAINT, RE-VERIFIED AS A SET EQUALITY BEFORE ANY")
print("      WORDING, AND THEN PUSHED ONE STEP THE BRIEF DOES NOT TAKE:")
print()
print("        (n,t)     realizable B values          B=1 realizable?  t parity")
for n, t in ((8, 4), (8, 3), (16, 6), (16, 7), (16, 8)):
    m = n // 2
    seen = set()
    for cfg in combinations(range(n), t):
        S = set(cfg)
        seen.add(sum(1 for y in range(m) if (y in S) != ((y + m) in S)))
    pred = {B for B in range(0, m + 1) if B % 2 == t % 2 and B <= min(t, n - t)}
    assert seen == pred, (n, t, sorted(seen), sorted(pred))
    print(f"        ({n},{t})    {sorted(seen)}"
          f"{'':<{max(0, 24-len(str(sorted(seen))))}} "
          f"{1 in seen!s:<16} {'even' if t % 2 == 0 else 'odd'}")

wrap("""
THE SET EQUALITY HOLDS AT EVERY CELL AND THE CONSEQUENCE IS EXACT: AT EVEN t
A SINGLE BROKEN BOND IS UNREALIZABLE -- B = 1 is absent from the realizable
set -- WHILE B = 2 IS PRESENT, AT COST Q = (n/2)*2 = n.  THE ISOLATED DEFECT
CANNOT EXIST; ONLY PAIRED STATES ARE PHYSICAL.  That is the confinement
SHAPE exactly, and the "singlet rule" is the parity constraint.  AND THE
STEP THE BRIEF DOES NOT TAKE: AT ODD t THE PARITY RUNS THE OTHER WAY AND
B = 1 IS REALIZABLE -- measured above at (8,3) and (16,7) -- so THE
CONFINEMENT PHENOMENON IS t-PARITY-CONDITIONED, not universal.  The prize's
t = 520192 is EVEN, so the prize instance confines; the statement must carry
its hypothesis rather than be quoted flat.
""")

print(f"    prize t = 520192 is {'EVEN' if 520192 % 2 == 0 else 'ODD'}"
      f" -> single defects unrealizable at the prize: "
      f"{520192 % 2 == 0}")

wrap("""
4b. AND THE MECHANISM COMPARISON IS THE ITEM'S ACTUAL CONTENT, BECAUSE THE
PHENOMENON WITHOUT IT WOULD BE A COINCIDENCE OF SHAPE.  QCD CONFINES BY
STRING TENSION: the energy of a separated pair GROWS WITH SEPARATION, a flux
tube, so isolating a charge costs unboundedly much.  THE CRYSTAL CANNOT
CONFINE THAT WAY, AND THE REASON IS TWO BANKED ABSENCES: the bond cost is
FLAT at n/2 per unsatisfied link (nothing grows), and there is NO METRIC for
a potential to grow ALONG (R91's no order and no angle).  So the crystal's
isolated defect is forbidden not because it is expensive but because IT DOES
NOT SATISFY THE PARITY CONSTRAINT -- it is not a high-energy state, it is
NOT A STATE.  THE CRYSTAL CONFINES BY CONSERVATION, NOT BY TENSION: a
superselection rule, not an energy barrier.
""")

wrap("""
4c. THE THREE-LINE PHENOMENA-OVER-MECHANISMS VERDICT.  CONFINEMENT:
CRYSTAL-NATIVE, with a DIFFERENT mechanism, stated -- parity/superselection
rather than string tension -- and conditioned on even t.  STRING TENSION:
ABSENT WITH REASON -- flat bond cost, no metric.  THE STRONG COUPLING g_s:
REFUSED, with all couplings, by the four-case law.  ASYMPTOTIC FREEDOM: NOT
POSABLE -- a running coupling needs a coupling and a scale to run in, and
there is no coupling.  COLOR / SU(3): THE FRONTIER, "the crystal does not
currently reach SU(3)".  NOTHING HERE CLAIMS QCD; what is claimed is that
the confinement PHENOMENON has an in-model home and that its mechanism is
provably not QCD's.
""")

# ==================================================================== CLOSING

rule("COUNTING LAW AND BIT-GAIN")

wrap("""
THE MAP IS REFERENCE, NOT NEW CONTENT: every row points at a banked result
and its value is ROUTING.  The Coulomb row is a PLACEMENT of two existing
objects; the graviton row is a PLACEMENT AND A PRICE on a negative R161
already banked; the confinement row is a READING of R156's banked set
equality, with a hypothesis added.  NONE supplies a new constraint, bound or
computation on harith, and every new one-sentence phrasing is a LENS on
family B until inequivalence is PROVED.  BIT-GAIN 0.0000.
""")

print(f"  ROWS CHECKED: {sum(len(r) for _, r in MAP)} across {len(MAP)} parts, "
      f"plus {5+4+5} placement cites")
print(f"  FAILED ROWS: {len(FAILURES)}")
for label, phrase in FAILURES:
    print(f"    - {label.strip()}  (\"{phrase}\")")
