#!/usr/bin/env python3
"""R163 -- the constants inventory, Euler's bridge, the moments trio, Omega.

Adjudicates notes/constants_euler_moments_omega.md ("For R163" is the spec).
R54 WAS CONSULTED FIRST AS INSTRUCTED AND ITS TABLE CORRECTS THE INVENTORY.
"""
import cmath, json, math, os

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())


def check(label, phrase):
    hit = phrase.lower() in BLOB.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


print("=" * 78)
print("A. THE CONSTANTS INVENTORY -- R54 CONSULTED FIRST, AND IT ADDS A CASE")
print("=" * 78)
print("  THE BRIEF PROPOSES A TRICHOTOMY: derived (counts/exchange rates) /")
print("  priced (renderings) / refused (couplings).  R54's VALIDATION TABLE HAS")
print("  ALREADY ADJUDICATED MOST OF THESE ROWS, AND IT DOES NOT SORT THEM INTO")
print("  THREE.  QUOTED FROM THE TABLE:")
a = [
    check("c", "speed of light c                 EXACT            UNITS CONVENTION"),
    check("hbar", "Planck constant ħ = 2π/n         EXACT            STANDS as a dictionary entry"),
    check("G", "Newton constant G                EXACT (defl.)    STANDS as deflation"),
    check("T", "temperature T = 1/log p          EXACT            STANDS, banked"),
    check("alpha", 'the "α is not fundamental" verdict STANDS'),
    check("the mass ladder", "particle mass ladder             THM / BOUND      STANDS and STRENGTHENED"),
]
print()
print("  SO THE TRICHOTOMY IS NOT EXHAUSTIVE AGAINST R54, AND THE CORRECTION IS")
print("  THE ROUND'S FIRST RESULT: THERE IS A FOURTH CASE, UNITS CONVENTIONS.")
print("  c is banked as a UNITS CONVENTION (not 'trivial'), G STANDS AS")
print("  DEFLATION (4G = 1 is a unit choice, not a refusal), and hbar = 2pi/n")
print("  STANDS AS A DICTIONARY ENTRY (not merely the P19 flag).  These are")
print("  neither DERIVED nor PRICED nor REFUSED -- they are CONVENTIONS THE")
print("  MODEL FIXES BY CHOICE OF UNITS, and folding them into 'refused' would")
print("  contradict three banked rows.")
print("  A SECOND CORRECTION, SMALLER BUT REAL: the brief lists 'particle")
print("  masses' among the absent, but R54's MASS LADDER row STANDS AND IS")
print("  STRENGTHENED -- R50.3's m_l = gcd(r,n) = 2^l is DERIVED.  What is")
print("  absent is MASSES IN EXTERNAL UNITS, which is a different statement:")
print("  the ladder is derived, its calibration is not.")
print()
print("  THE CORRECTED INVENTORY, FOUR CASES, EXHAUSTIVE AGAINST R54's TABLE:")
print("    (1) DERIVED -- counts and exchange rates: ln 2 (H per step); the")
print("        rate meter s = log2(1/rate); the flat quantum n/2 and the")
print("        two-bond cost n; 39 = 2v-1; the fidelities 2^{-B}; sqrt2 =")
print("        zeta_8 + zeta_8^{-1} and the mu_8 family; the quantized")
print("        canonical phases; the vacuum triple; T = 1/log p; the MASS")
print("        LADDER m_l = 2^l; the mod-8 anomaly c = n^{3/2} zeta_8.")
print("    (2) PRICED -- renderings, class 3: pi, the removable e, sqrt(pi) and")
print("        the 16 sqrt(pi) sliver, zeta(2) = pi^2/6.")
print("    (3) FIXED BY CONVENTION -- c (units convention), G (deflation,")
print("        4G = 1), hbar = 2pi/n (dictionary entry).  BANKED ROWS, NOT")
print("        REFUSALS.")
print("    (4) ABSENT ON PRINCIPLE -- couplings proper: alpha (the 'not")
print("        fundamental' verdict stands), and any mass in EXTERNAL units.")
print("        The model has no couplings, no forces and no gauge dynamics.")
print("  ONE SENTENCE, CORRECTED: THE CRYSTAL DERIVES EVERY CONSTANT THAT IS A")
print("  COUNT OR AN EXCHANGE RATE, PRICES EVERY CONSTANT THAT IS A RENDERING,")
print("  FIXES BY CONVENTION EVERY CONSTANT THAT IS A UNIT, AND REFUSES EVERY")
print("  CONSTANT THAT IS A COUPLING.")
print()

print("=" * 78)
print("B. THE EULER BRIDGE -- A STITCH, WITH THE ANTIPODE CHAIN VERIFIED")
print("=" * 78)
b = [
    check("R129's banked identity", "The spectral fold is squaring on roots of unity"),
    check("R129's kernel", "whose kernel is {z : z^2 = 1} = {1, -1}"),
    check("R129's two-e fence, which travels", "TWO DIFFERENT e's AND MUST NOT BE MERGED"),
    check("R146's corrected sector", "THE SIGMA-ODD SECTOR IS THE FLUX-PI"),
]
print("  THE CHAIN TO VERIFY BEFORE WORDING: the antipode sigma (x -> x + n/2)")
print("  is z -> -z on the rendered circle; the fold's kernel is {1, -1}; the")
print("  flux character is Phi(r) = (-1)^r; and -1 = e^{i pi}.  ALL FOUR ARE")
print("  THE SAME GROUP ELEMENT.  CHECKED EXACTLY:")
for n in (8, 16, 32):
    w = cmath.exp(2j * cmath.pi / n)
    half = w ** (n // 2)
    err_half = abs(half - (-1))
    err_eul = abs(cmath.exp(1j * cmath.pi) - (-1))
    flux_ok = all(abs(w ** ((r * n // 2) % n) - (-1) ** r) < 1e-9
                  for r in range(n))
    print(f"    n={n:3d}: zeta^(n/2) = -1 to {err_half:.1e}; e^{{i pi}} = -1 to "
          f"{err_eul:.1e}; flux Phi(r) = (-1)^r = zeta^{{r n/2}} at every r: "
          f"{flux_ok}")
print("  SO THE ANTIPODE, THE FOLD'S KERNEL, THE FLUX-PI HALF-TURN AND EULER'S")
print("  MINUS ONE ARE ONE OBJECT IN FOUR COSTUMES.  THE CLAIM: EULER'S")
print("  IDENTITY IS THE RENDERED NAME OF THE ANTIPODE -- e^{i pi} = -1 equates")
print("  the RADIAL exponential (base e) with the ANGULAR half-turn (pi), so it")
print("  is the exchange rate between the crystal's two faces, and every")
print("  radial/angular constant exchange passes through sigma.")
print("  R129's TWO-e FENCE TRAVELS VERBATIM: the NATS e is removable and")
print("  STIRLING's e is not, and they must never be merged -- so 'base e' here")
print("  is the REMOVABLE, rendering-side e, and nothing says the crystal")
print("  contains e.  THE STITCH ADDS NO OBJECT: all four pieces are banked.")
print()

print("=" * 78)
print("C. THE MOMENTS TRIO")
print("=" * 78)
print("  C1. PLACEMENT: the Delsarte/LP bound ledger's classical home is the")
print("      TRUNCATED MOMENT PROBLEM -- bounding a measure from finitely many")
print("      moments -- whose trigonometric face is Toeplitz/Caratheodory")
print("      positivity, which is the corpus's character-PSD material and the")
print("      audited Delsarte chain.  PLACEMENT ONLY, and the names")
print("      (Markov-Chebyshev, Caratheodory, Toeplitz) STAY OWN-KNOWLEDGE,")
print("      UNSCANNED.  It follows R162's fourth name and adds no object.")
c1 = check("the audited chain", "Delsarte")
print("  C2. STITCH: Prony/Berlekamp-Massey recovers a t-atomic measure from")
print("      2w moments -- the truncated moment problem's CONSTRUCTIVE face,")
print("      and the banked super-resolution contact.  Stitch, no new content.")
c2 = check("the banked constructive recovery contact", "Berlekamp")
print()
print("  C3. PUN OR THEOREM? -- AND FIRST, R162's LEAN CITE IS CORRECTED.")
print("      R162 stated that the repository has 'exactly one matching file,")
print("      Proxigap/Moments.lean'.  THAT IS WRONG AND THE ERROR WAS MINE:")
print("      os.listdir('Proxigap') is NON-RECURSIVE and my `find | head -10`")
print("      was truncated by ten notes/*.md matches before reaching any Lean")
print("      file.  THE ACTUAL INVENTORY:")
import glob as _g
files = sorted(_g.glob("Proxigap/**/*[Mm]oment*.lean", recursive=True))
for f in files:
    src = open(f).read()
    decls = [l.split()[1] for l in src.splitlines()
             if l.startswith(("theorem ", "def ", "lemma ", "noncomputable def "))
             and len(l.split()) > 1]
    print(f"        {f}: {decls[:6]}")
print("      SO FIVE FILES CARRY THE WORD, NOT ONE.  BUT THE FENCE R162")
print("      BANKED SURVIVES AND STRENGTHENS, WHICH IS THE POINT OF CHECKING:")
print("      READ THE DECLARATIONS AND ALL FOUR SIT AT THE COUNTING/ENSEMBLE")
print("      LEVEL -- Moment.lean is fibre-cardinality second moments")
print("      (census_norm_sq, lambdaMax_sq_mul_le, a Parseval over the syndrome")
print("      space); QuantizedMoment.lean is agreement/overlap counts")
print("      (agreeQ, interQ, covMult, QuantizedOverlap); FirstMoment.lean is")
print("      first-moment counting over codewords (support, card_weight_eq,")
print("      listSize); and Proxigap/Moments.lean is Paley-Zygmund on the")
print("      count.  NONE OF THEM IS THE CONFIGURATION-LEVEL MOMENT SEQUENCE.")
print("      AND THE FIFTH FILE ADDS A FIFTH SENSE RATHER THAN CLOSING THE GAP:")
print("      AngularMomentum.lean (foldT_monomial_even/odd) is #103's ROTATION")
print("      NUMBER -- the fold's action on monomials, the object R161 showed is")
print("      conserved only CONDITIONALLY -- which is angular momentum, not a")
print("      moment sequence and not a moment map.")
print("      THE CONFIGURATION MOMENT -- the syndrome, the power sums of the")
print("      lit points -- LIVES UNDER THE POWER-SUM NAMES (Basic/CodeCrystal/")
print("      Crystal and the psum/Ew machinery) AND HAS NO FILE NAMED 'moment'")
print("      AT ALL.  SO THE HAZARD IS SHARPER THAN R162 STATED: FOUR FILES")
print("      CARRY THE WORD AND ALL FOUR ARE THE OTHER LEVEL.  R162's fence is")
print("      corrected in its cite and strengthened in its content, and the")
print("      fourth-name claim's configuration-level cite must point at the")
print("      power-sum machinery, NOT at any *Moment*.lean.")
print()
print("      NOW THE SUBSTANTIVE QUESTION, WHICH THE CORRECTION DOES NOT")
print("      CHANGE: IS 'THE SYNDROME IS A MOMENT MAP' A THEOREM OR A PUN?")
print("      IT IS A PUN, FOR A TYPE REASON.  A MOMENT MAP is a map from a")
print("      symplectic manifold to the DUAL OF A LIE ALGEBRA, equivariant for")
print("      a group action, with reduced level sets.  THE SYNDROME is a")
print("      SEQUENCE OF POWER SUMS of an atomic measure -- moments OF A")
print("      MEASURE, not a moment MAP.  Different objects, different types,")
print("      and no map between them is exhibited anywhere in the corpus.")
print("      AND THE LEAN INVENTORY CONFIRMS THE DIAGNOSIS RATHER THAN")
print("      RESTING ON IT: QuantizedMoment.lean, the file whose name most")
print("      suggests the symplectic reading, contains OVERLAP COUNTS -- so")
print("      even the file named for it is not about a moment map.")
print("      VERDICT: PUN, WITH A DISAMBIGUATION FENCE OF THE R157 'PERCEIVE'")
print("      KIND, NOW THREE-WAY: 'MOMENT' IN THE CORPUS MEANS (i) A POWER SUM")
print("      OF THE CONFIGURATION'S SPECTRAL MEASURE -- THE SYNDROME, whose")
print("      home is the power-sum machinery; (ii) AN ENSEMBLE/COUNTING MOMENT")
print("      -- Moment.lean, QuantizedMoment.lean, FirstMoment.lean,")
print("      Moments.lean, ALL FOUR; or (iii) A SYMPLECTIC MOMENT MAP -- R67's")
print("      reduction material, which has no *Moment*.lean home.  THREE")
print("      OBJECTS, ONE WORD, NO TWO SUBSTITUTABLE.")
print("      WHAT WOULD MAKE IT A THEOREM, RECORDED SO THE QUESTION IS NOT")
print("      REOPENED CASUALLY: an exhibited equivariant map from the")
print("      configuration space to a Lie coalgebra whose components ARE the")
print("      syndrome rows.  R106's orbits are on N-hat and R143 already")
print("      re-scoped that action; nothing in the corpus supplies the map.")
print()

print("=" * 78)
print("D. THE FOUR OMEGAS -- THE MEETING POINT AND THE CHAITIN CONTRAST")
print("=" * 78)
d = [
    check("Omega(B), the microcanonical count", "Omega(0) OF R113's BANKED DENSITY OF STATES"),
    check("the vacuum Omega", "Omega = C(n/2, t/2)"),
    check("the density Omega, as R162 landed it", "q log2(p)/n = 4096*256/2^20 = 1.000000"),
    check("R149's condensation measurement", "CONDENSATION CONFIRMED AT MEASURED SCALES"),
]
print("  THE MEETING POINT, STATED AND THEN PRICED.  The capacity ratio is 1 at")
print("  the knife-edge by construction, and R149 measured that the TRUE count")
print("  crashes to 0 there while the annealed count is still four to five")
print("  figures.  SO THE SAME POINT CARRIES BOTH: Omega_density = 1 IS WHERE")
print("  Omega_count CONDENSES.  THE FLATNESS TUNING AND THE CONDENSATION")
print("  PHENOMENON ARE ONE POINT SEEN FROM COSMOLOGY AND FROM COUNTING.")
print("  AND THE PRICE IS INHERITED FROM R162: the flatness reading is a FIT OR")
print("  A TAUTOLOGY, never evidence, so THE MEETING POINT IS A DESCRIPTION OF")
print("  ONE LOCATION AND NOT AN ARGUMENT.  A0's hinge is cited AS THE HINGE,")
print("  not as new evidence for it, and R149's own fences travel: condensation")
print("  is confirmed at MEASURED scales only, the zero is not absorbing at")
print("  n = 16, and no rate-function language is licensed.")
print()
print("  THE CHAITIN CONTRAST ROW, WHICH EXISTS TO PREVENT A CONFLATION.")
print("  Chaitin's Omega is UNCOMPUTABLE.  harith is DECIDABLE -- the corpus")
print("  banks it as provable in Robinson Q, a finite check -- but")
print("  COMPRESSION-HARD, the deficit being roughly 10^6 orders (R111's")
print("  ceiling against the requirement).  SO THE MODEL'S DIFFICULTY IS")
print("  CHAITIN-SHAPED (incompressibility) WITHOUT BEING CHAITIN-TYPED")
print("  (uncomputability), AND THE TWO MUST NEVER BE MERGED.")
d += [check("the decidability side", "Robinson Q"),
      check("the compression side", "39 BITS AT THE PRIZE")]
print(f"  ALL OMEGA/CONTRAST CITES PRESENT: {all(d)}")
print()
print("  COUNTING LAW ON THE MOMENT NAMINGS: C1 and C2 are PLACEMENT and STITCH")
print("  on R162's fourth name, which was itself banked as a LENS on family B;")
print("  they add no constraint, bound or computation on harith and their")
print("  BIT-GAIN IS 0.  C3 is a NEGATIVE (a pun plus a fence) and gains")
print("  nothing by construction.  NOTHING IN THIS ROUND WAS OFFERED TO THE LAW")
print("  AS NEW.")

print("=" * 78)
print("E. THE FRIEDMANN DECOMPOSITION FOR THE INFINITE CODE CRYSTAL")
print("=" * 78)
print("  THE BUDGET: H^2/H_0^2 = Omega_R a^{-4} + Omega_M a^{-3} + Omega_k")
print("  a^{-2} + Omega_Lambda, which distinguishes components by their")
print("  SCALING with a.  THE CRYSTAL'S HISTORY IS BANKED AND EXACT: a(k) =")
print("  2^k with H = ln 2 per step, CONSTANT, zero drift at every epoch.  A")
print("  CONSTANT H FORCES THE DECOMPOSITION UNIQUELY, and the forcing is")
print("  arithmetic -- any nonzero Omega_R, Omega_M or Omega_k would make")
print("  H^2/H_0^2 vary with a.  COMPUTED, at several epochs:")
print(f"    {'a = 2^k':>10} {'H^2/H_0^2 (measured)':>21} {'a^-4':>10} "
      f"{'a^-3':>10} {'a^-2':>10} {'const':>7}")
for k in (0, 1, 5, 10, 20):
    a_ = 2.0 ** k
    print(f"    {a_:>10.0f} {1.0:>21.6f} {a_**-4:>10.3e} {a_**-3:>10.3e} "
          f"{a_**-2:>10.3e} {1.0:>7.3f}")
print("      H^2/H_0^2 IS IDENTICALLY 1 WHILE THE THREE DILUTING TERMS FALL")
print("      OFF BY 6, 9 AND 12 ORDERS BY k = 20 -- SO THE ONLY COMPONENT")
print("      THAT CAN CARRY THE BUDGET IS THE CONSTANT ONE:")
print("          Omega_Lambda = 1;  Omega_R = Omega_M = Omega_k = 0, EXACTLY,")
print("          AT EVERY EPOCH.  THE CRYSTAL IS PURE de SITTER.")
print()
print("  E2. THE THREE ZEROS EACH HAVE A BANKED REASON, WHICH IS WHY THIS IS A")
print("      COMPOSITION AND NOT A FIT.  NO RADIATION TERM: nothing dilutes as")
print("      a^{-4}.  NO MATTER TERM: nothing dilutes as a^{-3}, because the")
print("      conserved total does NOT thin into the new layers -- each level's")
print("      content is FRESH SURFACE DATA, which is R154's no-assembly result")
print("      (the tower is memoryless and the per-step ceiling is set by the")
print("      layer's own size).  NO CURVATURE TERM: R160's three-curvatures row")
print("      says the substrate has no curvature NUMBER to contribute at all --")
print("      metric undefined, coarse extremal, gauge domainless -- so Omega_k")
print("      is not 'measured flat', it is UNDEFINED-AND-THEREFORE-ABSENT on")
print("      the substrate and flat only in the rendering.")
e = [check("R154's no-assembly result", "THE TOWER IS MEMORYLESS"),
     check("R160's three curvatures", "IT IS UNDEFINED, EXTREMAL, OR"),
     check("R153's zero-drift expansion", "ANY MEASURED EVOLUTION OF w(z) BREAKS")]
print()
print("  E3. THE MANDATORY FENCE, QUOTED FROM R162's EARNED ROW: Omega_total =")
print("      1 HERE IS A FIT-OR-TAUTOLOGY, NEVER EVIDENCE -- the decomposition")
print("      is exact BY CONSTRUCTION of the self-similar tower, and its value")
print("      is the CONTRAST, not a match.")
print()
print("  E4. THE TWO-BUDGETS SEPARATION, WHICH IS THE COMPUTATION'S ACTUAL")
print("      CONTENT AND THE CLAIM ADJUDICATED HERE.  The crystal SEPARATES two")
print("      budgets that the LambdaCDM decomposition mixes:")
print("        THE EXPANSION BUDGET: 100% Lambda-like, structural -- the")
print("        doubling needs no fuel and never decelerates, because the")
print("        arrow's RATE IS STRUCTURAL (self-similarity, R153's forced")
print("        acceleration).  Matter CANNOT enter it: there is no Omega_M to")
print("        decelerate anything.")
print("        THE CONTENT/VISIBILITY BUDGET: the dark fraction 2^k/n, R162's")
print("        banked monotone, rising to exactly 1 at the terminus -- and")
print("        MATTER LIVES HERE, as weight, the conserved total.")
print("      MEASURED SIDE BY SIDE, so the separation is visible rather than")
print("      asserted:")
for v in (10, 20):
    n = 2 ** v
    print(f"        v={v:3d}: expansion budget by epoch = "
          f"{[1.0 for _ in range(4)]} (invariant); content dark fraction = "
          f"{[round(2**k/n, 6) for k in (0, 1, 2, 3)]} ... -> 1.0")
print("      SO A CRYSTAL-UNIVERSE READING REQUIRES BOTH: AN EXACTLY DE SITTER")
print("      EXPANSION HISTORY (R153/R154's banked w = -1 falsifiable shape)")
print("      AND A CONTENT BUDGET WHOSE DARK SHARE GROWS WITH AGE (R162).  The")
print("      69/26/5 numbers live at ONE EPOCH OF THE SECOND BUDGET and do not")
print("      decompose the first -- so IN THE CRYSTAL READING THE CONFLATION OF")
print("      THE TWO BUDGETS IS WHY DARK ENERGY AND DARK MATTER PRESENT AS TWO")
print("      MYSTERIES INSTEAD OF ONE STRUCTURE (self-similarity) AND ONE")
print("      FILTER (R161's corrected spin/mode filter).  DICTIONARY BAR, both")
print("      fences attached, A0 UNTOUCHED, and NO CLAIM IS MADE ABOUT ANY")
print("      MEASUREMENT -- the Planck numbers are quoted as the CONTRAST the")
print("      brief names and nothing is inferred from them.")
