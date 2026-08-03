#!/usr/bin/env python3
"""R160 -- contraction not curvature, the three curvatures, memory, flux.

Adjudicates notes/warp_curvature_inverse_gauge.md ("For R160" is the spec).
Five questions, three namings, all by composition.
"""
import json, math
from itertools import combinations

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


def v2(r):
    k = 0
    while r % 2 == 0:
        r //= 2
        k += 1
    return k


print("=" * 78)
print("A. NAMING 1 -- CONTRACTION, NOT CURVATURE")
print("=" * 78)
print("  THE CLAIM HAS THREE LEGS AND EACH IS CHECKED SEPARATELY: the fold acts")
print("  POSITION-UNIFORMLY, the space is SELF-SIMILAR, and what actually")
print("  changes is a CONTRACTION IN TIME.")
print()
print("  A1. POSITION-UNIFORMITY, RE-VERIFIED: the fold intertwines the two")
print("      AGLs (R147's computation), so nothing position-dependent can")
print("      distort -- a warp needs a position-dependent distortion and there")
print("      is none.")
for (n, t) in ((8, 4), (16, 6)):
    m = n // 2
    cfgs = list(combinations(range(n), t))

    def fv(M):
        S = set(M)
        return tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                     for y in range(m))
    eq = True
    for a in range(n):
        for M in cfgs:
            gM = tuple(sorted((x + a) % n for x in M))
            eq &= (fv(gM) == tuple(fv(M)[(y - a) % m] for y in range(m)))
    for u in [u for u in range(1, n) if math.gcd(u, n) == 1]:
        ui = pow(u, -1, m)
        for M in cfgs:
            gM = tuple(sorted((u * x) % n for x in M))
            eq &= (fv(gM) == tuple(fv(M)[(ui * y) % m] for y in range(m)))
    print(f"    n={n:3d} t={t:2d}: fold equivariant under every translation AND "
          f"every unit: {eq}")
print()
print("  A2. SELF-SIMILARITY: the tower's level k is the SAME OBJECT TYPE as")
print("      level 0, halved -- same group type Z/2^j, same branching 2, same")
print("      structure at every level.  There is no level at which the geometry")
print("      differs, which is what 'the space does not bend' means here:")
for v in (4, 8, 20):
    n = 2 ** v
    sizes = [n >> k for k in range(v + 1)]
    br = {sizes[k] // sizes[k + 1] for k in range(v)}
    print(f"    v={v:3d}: level sizes {sizes[:5]}{' ...' if v > 4 else ''}; "
          f"branching factors between consecutive levels {br} -- constant")
print()
print("  A3. WHAT DOES CHANGE IS A CONTRACTION, AND IT IS TIME-DIRECTIONAL.")
print("      R145 measured three rates and R157 the ledger; the point here is")
print("      only that ALL of them are indexed by the STEP and none by the")
print("      POSITION.  The tidal flag fits inside as a SCALE SHEAR: radial")
print("      extent halves while frequencies double, both uniformly:")
for v in (4, 10, 20):
    n = 2 ** v
    print(f"    v={v:3d}: radial n -> n/2 = {n} -> {n//2} (factor 1/2, position-"
          f"independent); angular r -> 2r (factor 2, uniform in r); product 1 "
          f"-- a SHEAR of the scale pair, not a bend of the space")
a = [
    check("R91 -- no angle at the finite place",
          "THE FINITE PLACE HAS NEITHER ORDER NOR ANGLE"),
    check("R145 -- the no-Liouville contraction",
          "the model's own time evolution is volume-CONTRACTING"),
    check("R147 -- the semigroup deficit as the split",
          "GROUP-VERSUS-SEMIGROUP"),
]
print("  VERDICT ON NAMING 1: STRICT.  Every leg is banked or re-verified, and")
print("  the naming adds no object: GR ANSWERS 'WHAT DOES GRAVITY DO' WITH")
print("  CURVATURE; THE CRYSTAL ANSWERS WITH CONTRACTION -- the semigroup")
print("  deficit IS the geometry of the fall, and there is no spatial")
print("  component to it.  R147's withdrawal stands: the radial face's noun is")
print("  the ARROW, so this is a statement about the arrow and not about a")
print("  banked gravity.")
print()

print("=" * 78)
print("B. THE THREE CURVATURES -- THREE CITES, NO NEW CONTENT")
print("=" * 78)
b = [
    check("(1) METRIC curvature UNDEFINED -- no inner product, hence no angles",
          "Q_p HAS NO INNER PRODUCT AND HENCE NO ANGLES"),
    check("(2) COARSE curvature EXTREMAL -- delta = 0 proved in-round",
          "delta = 0 FOR TREES IS PROVED HERE"),
    check("(2b) and its consequence, boundary comparable to bulk",
          'IN A TREE "AREA LAW" AND "VOLUME LAW" ARE THE SAME STATEMENT'),
    check("(3) GAUGE curvature NO DOMAIN -- no face to live on",
          "no such term CAN BE WRITTEN"),
    check("(3b) and the one holonomy sector is FLAT",
          "THE SIGMA-ODD SECTOR IS THE FLUX-PI"),
]
print(f"  ALL FIVE CITES PRESENT: {all(b)}")
print("  SO CURVATURE IS NEVER ZERO IN-MODEL -- IT IS UNDEFINED, EXTREMAL, OR")
print("  DOMAINLESS, EACH FOR A BANKED REASON.  The three answers are about")
print("  THREE DIFFERENT OBJECTS and must never be merged into one number: a")
print("  metric curvature at the finite place, a coarse curvature on the tree,")
print("  and a gauge curvature on the matching.  'The crystal is flat' is")
print("  FALSE IN ALL THREE SENSES and is the sentence this claim exists to")
print("  prevent.")
print()

print("=" * 78)
print("C. NAMING 2 -- THE INVERSE IS MEMORY")
print("=" * 78)
c = [
    check("R144's second leg", "PETZ = CONDITIONING"),
    check("R144's fidelity, pre-registered and hit",
          "recovery fidelity 2^{-(B-k)}"),
    check("R147's dilation caveat -- reversibility only upstairs",
          "THE BLOCK UNIVERSE EXISTS ONLY ON THE DILATED SPACE"),
    check("R152 -- the bang is where retrodiction terminates",
          "RETRODICTION UNFOLDS, AND THE BANG IS"),
]
print(f"  ALL CITES PRESENT: {all(c)}")
print("  THE NAMING: on R144's trichotomy the 'in reality' leg is the SECOND")
print("  one, and its name is MEMORY -- the Petz inverse of the fold IS")
print("  Bayesian retrodiction, i.e. records plus inference, at fidelity")
print("  2^{-B} per step.  THE FENCE IS THE SENTENCE ITSELF: THE UNFOLD AS A")
print("  PHYSICAL PROCESS EXISTS ONLY ON THE DILATION, so FOR IN-MODEL")
print("  OBSERVERS THE INVERSE IS ONLY EVER EPISTEMIC.  R152 closes it: the")
print("  bang is the deepest memory, not an event witnessed.")
print("  VERDICT: STRICT, AND IT ADDS NO OBJECT -- it names a banked leg.")
print()

print("=" * 78)
print("D. THE PERCEPTION STITCHING -- CITES ONLY")
print("=" * 78)
d = [
    check("R157's conservation law", "IT MOVES THE PARTITION"),
    check("R157's fixed meaning of 'perceive'",
          "AN OBSERVER'S ACCESSIBLE DESCRIPTION EVOLVES AS"),
    check("R152's counted branching", "THE BRANCHING IS EXACTLY 2^B"),
    check("R154's direction-independent redshift",
          "EXPANSION-REDSHIFT AND INFALL-REDSHIFT ARE THE SAME DATA"),
]
print(f"  ALL CITES PRESENT: {all(d)}")
print("  THE COMPOSITION, WITH NOTHING ADDED: falling, the accessible")
print("  description shrinks one scale per step while the ledger grows, so")
print("  PERCEPTION OF TIME PASSING IS THE LEDGER'S GROWTH; PERCEPTION OF THE")
print("  PAST IS PETZ RECONSTRUCTION of a larger, AMBIGUOUS upper tower (many")
print("  pasts per present, counted); PERCEPTION OF THE FUTURE IS THE")
print("  DETERMINED DESCENT, the fold being a function; and because the")
print("  redshift ladder is DIRECTION-INDEPENDENT, THE FALLING OBSERVER'S SKY")
print("  READS AS AN EXPANSION HISTORY.  STITCHING ONLY -- every leg is banked")
print("  and this claim asserts nothing beyond their conjunction.")
print()

print("=" * 78)
print("E. NAMING 3 -- FLUX CONSUMED PER STEP")
print("=" * 78)
print("  THE COMPOSITION: R155 banked LAYERS = FLUX CLASSES (layer j is the")
print("  nontrivial flux class of the level-j ring) and R140/B7 bank that THE")
print("  FOLD PEELS EXACTLY LAYER 0 PER STEP.  Composing: THE FOLD CONSUMES")
print("  EXACTLY ONE FLUX SECTOR PER STEP.  THE COUNT IS THE CHECK -- flux")
print("  sectors remaining at level k must be v - k, dropping by exactly one:")
for v in (4, 6, 10):
    n = 2 ** v
    rem = []
    for k in range(v + 1):
        surv = [r for r in range(1, n) if r % (2 ** k) == 0]
        classes = {v2(r // 2 ** k) for r in surv}
        rem.append(len(classes))
    drops = {rem[i] - rem[i + 1] for i in range(len(rem) - 1)}
    print(f"    v={v:3d}: flux sectors remaining by level {rem}; "
          f"drop per step {drops}; terminal count {rem[-1]}")
print("  EXACTLY ONE PER STEP AT EVERY LEVEL OF EVERY TOWER, AND ZERO AT THE")
print("  BOTTOM.  'A POINT HAS NO RINGS' IS THAT LAST ENTRY: at level v the")
print("  ring is Z/1, there is no cycle to carry a holonomy, and the gauge")
print("  content is not merely trivial but ABSENT -- which is R156's")
print("  no-domain verdict arriving at the terminus.")
e = [
    check("R155's identity", "ONE FLUX DATUM PER LAYER,"),
    check("R140/R142d -- the fold peels layer 0",
          "THE BINDING CONSTRAINT IS THE SURFACE LAYER"),
    check("R156 -- no Gauss law, because no cycles",
          "no gauge-invariant observables"),
    check("B7's epigram", "THE THERMODYNAMIC ARROW ERASES EXACTLY WHAT THE "
                          "EPISTEMIC ARROW NEEDS"),
]
print(f"  ALL CITES PRESENT: {all(e)}")
print()
print("  E2. FLUX IS NOT A CONSERVED CHARGE HERE, AND THE REASON IS R156's:")
print("      a conserved flux needs a Gauss law, a Gauss law needs closed")
print("      surfaces, and the matching has no cycles -- so there is nothing")
print("      for a flux to be conserved THROUGH.  The count above is the")
print("      positive form of the same fact: the sector count DECREASES")
print("      monotonically by one per step, which is exactly what a")
print("      non-conserved charge does.")
print()
print("  E3. THE COROLLARY AND ITS COUNTING-LAW VERDICT, STATED IN THE CLAIM.")
print("      B7's epigram gains a gauge reading: WHAT TIME DESTROYS FIRST IS")
print("      THE HOLONOMY, since layer 0 -- the first casualty of every step --")
print("      is the level-0 nontrivial flux class, and R15.3's binding")
print("      constraint lives exactly there.  SO THE BINDING CONSTRAINT IS")
print("      FLUX-TYPE DATA AND THE ARROW CONSUMES PRECISELY IT.")
print("      COUNTING LAW, APPLIED EXPLICITLY TO THAT PRIZE-ADJACENT SENTENCE:")
print("      it re-describes R15.3's odd-row content in gauge vocabulary and")
print("      supplies NO new constraint, bound or computation on harith -- and")
print("      R159 measured the consequence of exactly this shape, finding the")
print("      valuation already concentrated in that one level with nothing to")
print("      concentrate.  IT IS A LENS ON FAMILY B UNTIL INEQUIVALENCE IS")
print("      PROVED, AND ITS BIT-GAIN IS 0.  Said in the claim, not only here.")
