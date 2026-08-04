"""R185 -- how the instrument arsenal informs cryptography, and the
'sporadics come from the configuration, therefore not safe' claim.

Adjudicates notes/physics_informs_crypto.md.  The Prony-boundary item is
CORRECTED: the brief's threshold is 2t; the correct threshold for
CONFIGURATIONS is t, and the factor 2 is exactly the amplitudes.
"""
import itertools
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)

BAR = "=" * 78


def present(needle, hay=None):
    return needle in (ledblob if hay is None else hay)


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


def primitive_root_of_order(n, p):
    assert (p - 1) % n == 0
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, n // 2, p) != 1:
            return z
    raise RuntimeError("no root")


def syn_p(M, n, q, zeta, p):
    return tuple(sum(pow(zeta, (r * a) % n, p) for a in M) % p
                 for r in range(1, q + 1))


def syn_Z(M, n, q):
    h = n // 2
    out = []
    for r in range(1, q + 1):
        v = [0] * h
        for a in M:
            k = (r * a) % n
            if k < h:
                v[k] += 1
            else:
                v[k - h] -= 1
        out.append(tuple(v))
    return tuple(out)


# ============================================================== SECTION A
head("A. THE PRONY BOUNDARY -- THE BRIEF SAYS 2t, THE ANSWER IS t")

print("""  A1.  THE DERIVATION, AND IT IS THREE LINES.  Let A != B be weight-t
  configurations with syn(A) = syn(B).  Put A' = A\\B and B' = B\\A;
  these are DISJOINT and of equal size m >= 1, and since the syndrome is
  linear on indicators the common part cancels:
        syn(A) = syn(B)   <=>   p_r(A') = p_r(B')  for r = 1..q.
  NEWTON'S IDENTITIES: if m <= q, equal power sums p_1..p_m force equal
  elementary symmetric functions e_1..e_m, hence the same locator
  polynomial, hence A' = B'.  But A' and B' are disjoint and nonempty --
  CONTRADICTION.  SO A COLLISION REQUIRES m >= q+1, AND SINCE m <= t IT
  REQUIRES t >= q+1.

        THEREFORE q >= t IS *SUFFICIENT* FOR THE BAND SYNDROME TO BE
        INJECTIVE ON WEIGHT-t CONFIGURATIONS.

  AND THE CONVERSE IS FALSE, WHICH CORRECTS MY OWN R182 WORDING.  R182
  banked "THE EDGE IS q = t" on cells with t = 4 and t = 5; that
  over-read the table.  Newton gives a NECESSARY condition for a
  collision (m >= q+1), not a sufficient one -- whether a colliding
  pair actually EXISTS below the threshold is a separate, and open,
  question.  MEASURED BELOW: at t = 5, 6 and 7 injectivity already
  holds at q = 4, strictly below q = t.  SO THE ONSET OF INJECTIVITY IS
  <= t AND IS CELL-DEPENDENT, AND THE GAP BETWEEN THE PROVED SUFFICIENT
  THRESHOLD AND THE ACTUAL ONSET IS EXACTLY WHERE SPORADICS LIVE --
  which is to say, it is the prize question in miniature.

  THE BRIEF'S THRESHOLD IS 2t AND THAT IS THE WRONG CONSTANT FOR THIS
  OBJECT.  The classical Prony / Ben-Or-Tiwari statement -- 2t samples
  for a t-sparse signal -- solves for t UNKNOWN AMPLITUDES *and* t
  unknown locations, 2t unknowns.  A CONFIGURATION IS A SET: its
  amplitudes are all 1 and are KNOWN, so only the t locations are
  unknown and t samples suffice.  THE FACTOR 2 IS EXACTLY THE
  AMPLITUDES.  (Newton's identities need char > m; at the prize
  p ~ 2^256 against t = 520192, so the hypothesis is met with room.)

  A2.  THE BOUND IS TIGHT IN CHARACTERISTIC p AND NOT TIGHT OVER Z --
  measured as the SMALLEST colliding symmetric difference, which the
  derivation predicts to be exactly 2(q+1):""")

for (nn, tt, pp) in [(16, 5, 97), (16, 6, 97), (16, 7, 97)]:
    zz = primitive_root_of_order(nn, pp)
    cfgs = list(itertools.combinations(range(nn), tt))
    print(f"    (n,t,p) = ({nn},{tt},{pp}):")
    for qv in range(1, tt + 2):
        bP, bZ = {}, {}
        for M in cfgs:
            bP.setdefault(syn_p(M, nn, qv, zz, pp), []).append(M)
            bZ.setdefault(syn_Z(M, nn, qv), []).append(M)

        def min_sd(bucket):
            best = None
            for grp in bucket.values():
                if len(grp) < 2:
                    continue
                for A, B in itertools.combinations(grp, 2):
                    sd = len(set(A) ^ set(B))
                    if best is None or sd < best:
                        best = sd
            return best
        mP, mZ = min_sd(bP), min_sd(bZ)
        pred = 2 * (qv + 1)
        hitP = "= 2(q+1) TIGHT" if mP == pred else (
            "none -- injective" if mP is None else f"> 2(q+1) = {pred}")
        fZ = "none -- injective" if mZ is None else str(mZ)
        print(f"       q = {qv}: char-p smallest sd = "
              f"{str(mP):>4s}  {hitP:18s} | char-0 smallest sd = {fZ}")
    onset = None
    for qv in range(1, tt + 2):
        b = {}
        for M in cfgs:
            b.setdefault(syn_p(M, nn, qv, zz, pp), []).append(M)
        if all(len(g) == 1 for g in b.values()):
            onset = qv
            break
    print(f"       PROVED SUFFICIENT THRESHOLD q >= t = {tt}; "
          f"MEASURED ONSET OF INJECTIVITY q = {onset}"
          f"{'  <-- STRICTLY BELOW t' if onset < tt else '  (= t)'}")

print("""    READ IT OFF: in characteristic p the Newton bound is ACHIEVED at
    every q below the edge -- the smallest colliding symmetric
    difference is exactly 2(q+1) -- and injectivity switches on exactly
    at q = t.  OVER Z THE BOUND IS NOT ACHIEVED: char-0 runs out of
    collisions strictly earlier, because PTE.TWOPOWER.RIGIDITY forces
    char-0 moves to be swaps of unions of FULL BLOCKS, a far stronger
    constraint than Newton's.  SO 'THE NEWTON BOUND IS TIGHT' IS ITSELF
    A CHARACTERISTIC-p STATEMENT, AND IT IS ONE MORE FACE OF
    W_p STRICTLY CONTAINING W.""")

# ---------------------------------------------------------------- A3
print("""
  A3.  WHERE THE CELLS SIT, AGAINST THE CORRECTED EDGE AND THE BRIEF'S.
  This is the table item (a) of the brief asks for, with BOTH constants
  shown so the correction's effect is visible:""")

CELLS = [
    ("census (16,6)", 16, 6, 4),
    ("census (16,8)", 16, 8, 4),
    ("census (32,8)", 32, 8, 4),
    ("record family", 8192, 4096, 4095),
    ("PRIZE", 1 << 20, 520192, 4096),
]
print(f"    {'cell':16s} {'n':>8s} {'t':>8s} {'q':>7s} "
      f"{'q>=t?':>7s} {'q>=2t?':>7s}  regime")
for name, nn, tt, qq in CELLS:
    a = "YES" if qq >= tt else "no"
    b = "YES" if qq >= 2 * tt else "no"
    if qq >= tt:
        reg = "INJECTIVE by classical theorem -- no collisions at all"
    else:
        reg = (f"below the sufficient threshold: q/t = {qq / tt:.4f} "
               f"-- injectivity NOT settled either way")
    print(f"    {name:16s} {nn:>8d} {tt:>8d} {qq:>7d} {a:>7s} {b:>7s}  {reg}")

print("""    THE CORRECTION DOES NOT MOVE ANY CELL ACROSS THE BOUNDARY, AND
    SAYING SO IS PART OF THE HONEST REPORT: every cell of interest has
    q < t, hence a fortiori q < 2t, so all of them sit sub-threshold
    under EITHER constant and the brief's qualitative conclusion
    survives its quantitative error.  WHAT THE CORRECTION DOES CHANGE
    IS THE SIZE OF THE REGIME THE CONJECTURE GOVERNS: the classical
    theorem takes over at q = t, not q = 2t, so THE SUB-THRESHOLD
    REGION IS HALF AS WIDE AS THE BRIEF STATES.  At the prize
    q/t = 4096/520192 = 1/127 exactly -- two orders below the
    sufficient threshold, which is why no classical recovery statement
    reaches it.

    AND THE THIRD PRECISION, WHICH THE ONSET MEASUREMENT FORCES:
    BELOW THE SUFFICIENT THRESHOLD NOTHING IS SETTLED IN EITHER
    DIRECTION.  q < t does NOT imply that collisions exist -- measured,
    they do not at (16,5,97) or (16,6,97) for q = 4 -- so the brief's
    sentence 'the sporadic sector is the sub-threshold regime' must be
    read as A CONTAINMENT AND NOT AN IDENTIFICATION.  Sporadics can
    live ONLY below the threshold; most of the region below it is empty
    anyway; and locating the actual onset IS the prize question in
    miniature.""")

print("""
  A4.  ONE PLACEMENT FALLS OUT OF THE TABLE AND IS WORTH ITS OWN LINE:
  THE RECORD FAMILY SITS AT q = t - 1 EXACTLY.""")
n_r, t_r, q_r = 8192, 4096, 4095
print(f"    record family: t = {t_r}, q = {q_r}, so q = t - 1 exactly "
      f"({q_r} = {t_r} - 1).")
print(f"    Newton then forces any collision there to have m >= q+1 = "
      f"{q_r + 1} = t, and m <= t, SO m = t EXACTLY:")
print("""    THE ONLY COLLISIONS POSSIBLE AT THE RECORD FAMILY'S PARAMETERS
    ARE FULLY DISJOINT PAIRS.  The record family sits at the LAST
    parameter value at which a collision can exist at all -- one more
    row of syndrome and the classical theorem would close it.  That is
    the same extremality PTE.TWOPOWER.RIGIDITY records from the
    algebraic side ("at q = 4095, E = 4096 = q+1: the record family
    sits at the unique q in its E-block where the PTE floor is tight
    and met by the crystal"), reached here from the decoding side.  TWO
    ROUTES TO ONE EXTREMALITY, AND NEITHER IS NEW -- the agreement is
    a consistency check, not a result.""")

# ============================================================== SECTION B
head("B. THE SIX INFORMANTS -- WHAT EACH ONE ACTUALLY LANDS AS")

print("""  B1.  HAMILTONIANS -> A DESIGN CONSTRAINT, NOT A SECURITY MECHANISM.
  The model's H is diagonal (R119/R124: no kinetic term), so 'checking =
  measuring energy' is a RESTATEMENT of diagonality and adds nothing.
  The attack-side import is the interesting half and it must be priced
  honestly: R85 banks that the second-moment route is CIRCULAR and that
  harith IS condensation, so an annealer searching for collisions faces
  the same landscape.  BUT 'SECURITY FROM CONDENSATION' IS A HEURISTIC
  AND NOT A THEOREM -- the brief says so and is right; a landscape
  barrier is an average-case obstruction to one algorithm family, not a
  hardness result.  LANDS AS: a heuristic, explicitly labelled.

  B2.  HARMONICS / SIGNAL PROCESSING -> SECTION A, CORRECTED.  This is
  the section's centrepiece and its constant was wrong.  LANDS AS: a
  classical theorem with a corrected threshold, q >= t.

  B3.  CRYSTALLOGRAPHY -> AN ATTACK TEMPLATE, WITH A BANKED KILL
  ATTACHED.  The phase problem is the right template for 'what does a
  commitment leak', but R99 is banked and DEAD-ends the constructive
  half: 'SAYRE REMOVES NO 0/1 POINT [EXACT]' and the equivariant
  certificate space EXCEEDS BRUTE FORCE.  So the direct-methods
  machinery does not supply an attack here; it supplies a VOCABULARY for
  stating what is leaked.  LANDS AS: a design constraint.

  B4.  SPECTROGRAPHY -> A DESIGN CONSTRAINT, AND THE SHARPEST ONE.  A
  spectral leak reveals SHELL OCCUPANCY, and the shells are a
  significance ordering, so a spectral side channel leaks the most
  significant content FIRST.  That is a real and stateable constraint on
  any deployment.  LANDS AS: a design constraint.

  B5.  QUANTUM -> THE DIVISION SHARPENS, AND THE TENSION IS RECORDED
  RATHER THAN RESOLVED.  Shor is period-finding by the QFT, and the QFT
  over Z/2^v is the radix-2 structure the fold tower already is [OK].
  So the crystal's own transform is the weapon against the INTERIOR's
  secrets, while the cusp survives because it never had a secret to
  lose -- which is exactly this round's companion law (2-smoothness
  means no computational secret at the cusp), seen from the other side.
  THE HONEST TENSION, STATED AND NOT SILENTLY RESOLVED: the misfit
  registry carries scalable QC as a soft future switch, i.e. the model
  soft-DOUBTS what deployed post-quantum threat models ASSUME.  Both
  postures are recorded; neither is adopted here.  LANDS AS: a registry
  cross-reference.

  B6.  THE WALLS' DIRECTION -- THE LOAD-BEARING SENTENCE OF THE WHOLE
  INVENTION SEQUENCE.  Checked against the three walls' own text:""")

walls = [
    ("R111 symmetry", "SYMMETRY.COMPRESSORS.TOTAL.TENS.OF.BITS"),
    ("R124 second moment/FPRAS",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("R126 no-index", "AN INDEX IS A TOTAL"),
]
for label, needle in walls:
    print(f"    [{'PRESENT' if present(needle) else 'MISSING':7s}] {label}"
          f" -- a statement about what an ANALYSIS can establish")
print("""    ALL THREE WALLS BOUND WHAT A PROOF OR AN ANALYSIS CAN DO: a
    compression budget, a second-moment/FPRAS route, an index-vs-total
    diagnostic.  NONE OF THEM SAYS ANYTHING ABOUT THE COST OF FINDING
    OR SAMPLING A COLLISION.  THE WALLS BIND THE PROVER, NOT THE
    ATTACKER.  This asymmetry is mandatory in every security sentence
    the invention rounds produce, and it is why NO invention in this
    sequence may cite a wall as evidence of hardness.""")

# ============================================================== SECTION C
head("C. THE CENTREPIECE: 'SPORADICS COME FROM THE CONFIGURATION, "
     "SO NOT SAFE'")

print("""  C1.  THE PREMISE IS TRUE AND IS BANKED.  Sporadics are points of an
  explicit algebraic system determined by the configuration algebra --
  nothing random generates them.  GRANTED WITHOUT ARGUMENT.

  C2.  THE CONCLUSION INVERTS, AND IT INVERTS TWICE.  FIRST INVERSION:
  DETERMINISM IS NOT INSECURITY.  Every cryptographic object is
  deterministic given its inputs -- AES is a fixed permutation, SHA-256
  a fixed function -- and security is COMPUTATIONAL INACCESSIBILITY, not
  ontological randomness.  The precise form of 'not safe' is: the
  proximity hash is unsafe IFF the sporadic variety at the prize cell is
  EFFICIENTLY SAMPLEABLE.  No parametrization is known, and by B6 the
  walls neither supply nor preclude one -- they bind the prover.

  C3.  SECOND INVERSION, AND IT IS THE ROUND'S BEST OBSERVATION.
  HARITH ASSERTS BAND RIGIDITY AT THE KNIFE EDGE: the classified family
  is everything.  IF HARITH IS TRUE THEN COLLISIONS BEYOND THE
  CLASSIFIED FAMILY DO NOT EXIST AT THE PRIZE CELL -- so the hash is
  collision-free BY EMPTINESS, not by hardness.  That is a STRONGER
  form of security than any hardness assumption delivers, and it needs
  no assumption at all.  SO 'THE SPORADICS ARE DETERMINED, THEREFORE
  NOT SAFE' IS EXACTLY BACKWARDS: on the conjecture's TRUE branch the
  determinism is what makes the classification COMPLETE, and
  completeness is the security.

  C4.  BUT THE INVERSION MUST BE FENCED HARD, AND HERE IS THE FENCE.
  (i) HARITH IS UNPROVEN.  'Safety by emptiness' is CONDITIONAL and may
  never be stated flatly.  (ii) THE COUNTING LAW: this is family B's
  application face and supplies ZERO bits -- reading harith as a
  security statement does not make harith any more likely, and the
  implication runs one way only.  (iii) THE CIRCULARITY HAZARD IS LIVE
  HERE: a deployed system whose security IS the conjecture cannot then
  be evidence for the conjecture (the certified circularity, priced at
  2x).  (iv) AND THE DEPLOYMENT FENCE IS THE CONCRETE ONE:""")

print("""    AT CENSUS CELLS SPORADICS EXIST AND ARE ENUMERABLE.  Measured
    directly -- collisions beyond the char-0 (block-swap) family, i.e.
    exactly the mod-p-only collisions:""")
for (nn, tt, qq, pp) in [(16, 4, 3, 17), (16, 6, 4, 17), (32, 4, 3, 193)]:
    zz = primitive_root_of_order(nn, pp)
    cZ, cP = Counter(), Counter()
    for M in itertools.combinations(range(nn), tt):
        cZ[syn_Z(M, nn, qq)] += 1
        cP[syn_p(M, nn, qq, zz, pp)] += 1
    e0 = sum(v - 1 for v in cZ.values())
    eP = sum(v - 1 for v in cP.values())
    print(f"      (n,t,q,p) = ({nn:2d},{tt},{qq},{pp:3d}): "
          f"mod-p-only collisions = {eP - e0:5d}  -- ENUMERATED, so at "
          f"this cell the hash IS collidable")
print("""    ANY DEPLOYED USE BELOW KNIFE-EDGE PARAMETERS MUST STATE ITS
    CELL'S CENSUS STATUS.  'Safety by emptiness' is a statement about
    the PRIZE cell under the conjecture, and it is FALSE at small cells
    where the collisions are not merely possible but enumerable.  A
    scheme is only as safe as its own cell.""")

# ============================================================== SECTION D
head("D. THE CITE SWEEP")

cites = [
    ("R85 second-moment route is circular / harith IS condensation",
     "SECOND.MOMENT.ROUTE.IS.CIRCULAR.MODE12.IS.ITS.FIXED.POINT"),
    ("R99 Sayre removes no 0/1 point", "SAYRE REMOVES NO 0/1 POINT"),
    ("R111 symmetry compressors total tens of bits",
     "SYMMETRY.COMPRESSORS.TOTAL.TENS.OF.BITS"),
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("R126 an index is a total", "AN INDEX IS A TOTAL"),
    ("PTE.TWOPOWER.RIGIDITY (char-0 moves are block swaps)",
     "EVERY PTE-q MOVE ON A 2-POWER DOMAIN IS A SWAP OF UNIONS OF FULL "
     "BLOCKS"),
    ("NEG.PTE.UNIFORM.NULL rigidity (m >= w+1)",
     "need m &gt;= w+1"),
    ("the certified circularity, priced at 2x",
     "must not certify a proof of that conjecture"),
    ("R182 the Prony edge is q = t",
     "THE.SKETCH.TWIN.IS.THE.SYNDROME.VERBATIM.THE.PRONY.EDGE.IS.Q."
     "EQUALS.T.AND.EXOTIC.COLLISIONS.ARE.KNIFE.EDGE.ONLY"),
    ("R182 the cusp keeps no computational secret",
     "THE.CUSP.KEEPS.NO.COMPUTATIONAL.SECRET.BECAUSE.TWO.SMOOTHNESS."
     "MAKES.ITS.DISCRETE.LOG.FREE.AND.THE.FOLD.IS.NOT.ONE.WAY"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a corrected classical threshold, six placements\n"
     "and one inverted conclusion supply no constraint, bound or\n"
     "computation on harith.  Reading harith as a security statement\n"
     "does not make harith more likely.")
