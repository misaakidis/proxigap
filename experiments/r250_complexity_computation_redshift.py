#!/usr/bin/env python3
"""
R250 -- COMPLEXITY / COMPUTATION / REDSHIFT.
Adjudicating notes/complexity_computation_redshift.md.

Consult-backwards checks, not new physics:

  A. R174 IS A REFUTATION, NOT A BANK OF CHAOS.  Re-run its precondition
     test.  And check whether R174 already banked the per-configuration
     ledger production that R248 (this reasoner's own prior round)
     re-measured without citing it.
  B. THE FORWARD-TRIVIAL / BACKWARD-MAXIMAL ONE-LINER under R214.
  C. R176's AUDIT VERDICTS against section 2's composition.
  D. R153 ITEM e1's LADDER, verified, and the z = 2^dk - 1 form typed:
     which leg is banked and which is an import.
"""

from itertools import combinations
from math import comb, log2, gcd
import cmath


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def v2(x):
    return (x & -x).bit_length() - 1 if x else 99


# ============================================================== SECTION A
rule("A. R174 IS A REFUTATION.  'Chaos here is depth becoming visible' "
     "imports an object R174 removed.")

print("  R174's HEADLINE, VERBATIM: 'the placement lands and then FAILS ITS OWN")
print("  PRECONDITION TEST AT EVERY ADMISSIBLE INSTANCE: chaos needs an")
print("  infinite state space, and on mu_n the squaring map absorbs EVERY")
print("  orbit into the fixed point in exactly v steps ... so CHAOS IS A")
print("  v = INFINITY PHENOMENON and R139's scope stamp fires in the MIRROR")
print("  direction.'")
print()
print("  RE-RUN OF THE PRECONDITION TEST (x -> 2x on Z/n, n = 2^v):")
print(f"  {'v':>3}{'n':>7}{'max steps to fixed point':>26}{'= v?':>7}")
for v in range(2, 12):
    n = 2 ** v
    worst = 0
    for x in range(n):
        y, s = x, 0
        while y != 0:
            y = (2 * y) % n
            s += 1
        worst = max(worst, s)
    print(f"  {v:>3}{n:>7}{worst:>26}{str(worst == v):>7}")
print("  EVERY ORBIT DIES IN AT MOST v STEPS.  THERE IS NO CHAOS AT ANY")
print("  ADMISSIBLE INSTANCE, and 'chaos is depth becoming visible' asserts a")
print("  property OF an object the corpus banked as ABSENT.  THE SENTENCE MUST")
print("  BE RE-TYPED: what banks is the TWO-FACES SPLIT, and 'chaos' is")
print("  RENDERING-LEVEL LANGUAGE (R174's own fence) for a v = infinity limit.")
print()
print("  THE TWO-FACES SPLIT ITSELF, which DOES bank -- v2(2x) = v2(x) + 1:")
ok = all(v2((2 * x) % (2 ** v)) == v2(x) + 1
         for v in (4, 6, 8) for x in range(1, 2 ** v) if v2(x) < v - 1)
print(f"    verified at v = 4, 6, 8 for every x with v2(x) < v-1: {ok}")
print("    -> archimedeanly expansive (leading bit promoted), 2-adically")
print("       contractive.  ONE MAP, TWO METRICS.  That is the banked content.")

print()
print("  -- AND A CORRECTION TO THIS REASONER'S OWN R248, FOUND BY THIS")
print("     CONSULT.  R174 banks, verbatim: 'the fourth candidate, the")
print("     per-CONFIGURATION ledger production, is measured at 1.88-3.70 bits")
print("     and is NOT ln 2'.  R248 measured the ledger increments and")
print("     reported them as a fresh finding WITHOUT CITING R174.  The ranges:")


def fold_vec(v_):
    m = len(v_)
    h = m // 2
    return tuple(v_[x] + v_[x + h] for x in range(h))


def level_sizes(n, t):
    cur = {tuple(1 if i in set(c) else 0 for i in range(n))
           for c in combinations(range(n), t)}
    out, m = [len(cur)], n
    while m > 1 and m % 2 == 0:
        cur = {fold_vec(v_) for v_ in cur}
        m //= 2
        out.append(len(cur))
    return out


allinc = []
for (n, t) in [(8, 4), (16, 4), (16, 6), (16, 8)]:
    ls = level_sizes(n, t)
    tot = log2(ls[0])
    led = [tot - log2(s) for s in ls]
    inc = [led[i + 1] - led[i] for i in range(len(led) - 1)]
    allinc += inc
    print(f"      ({n},{t}) increments {[round(x,3) for x in inc]}")
print(f"    OVERALL RANGE {min(allinc):.2f} - {max(allinc):.2f} BITS")
print(f"    R174 BANKED '1.88-3.70'.  MATCH = "
      f"{abs(min(allinc)-1.88) < 0.01 and abs(max(allinc)-3.70) < 0.01}")
print("    SO R248's INCREMENT MEASUREMENT WAS A REDISCOVERY.  What R248 added")
print("    and R174 did not is the TWO-BOOKS diagnosis (R157's ledger versus")
print("    R228g's dimension schedule) and the 'rate from the wrong book'")
print("    sentence; the NUMBERS and the 'not ln 2' conclusion were R174's.")
print("    R248 SHOULD HAVE CITED R174 AND DID NOT.  Logged here rather than")
print("    left for a later audit to find.")


# ============================================================== SECTION B
rule("B. THE FORWARD-TRIVIAL / BACKWARD-MAXIMAL ONE-LINER, under R214")

print("  CANDIDATE: 'the fold manufactures no complexity forward and maximal")
print("  complexity backward -- the same asymmetry as the ray/tree causal")
print("  structure, in complexity clothing.'")
print()
print("  R214 TEST 1 -- RESTATEMENT?  The forward half is the statement that")
print("  the fold is a FUNCTION (deterministic, single-valued); the backward")
print("  half is that it is MANY-TO-ONE with 2^B preimages (R152's banked")
print("  branching).  BOTH ARE THE SAME SENTENCE ABOUT THE SAME MAP, and the")
print("  corpus already banks the pair as the ray/tree asymmetry.  R157 banks")
print("  it in the time signature: 'determined future, ambiguous past'.")
print()
print("  R214 TEST 2 -- SCOPE?  The candidate does not widen the object set,")
print("  does not add a cell, and does not quantify anything new.  It renames")
print("  a banked asymmetry in the vocabulary of complexity.")
print()
print("  VERDICT: A NAMING, and it banks as one -- NOT as a result.  It is")
print("  worth having because it answers the user's question in one line, and")
print("  it must never be cited as a complexity-theoretic finding.")
print()
print("  AND ONE WORD IN IT IS WRONG AND MUST BE FIXED BEFORE IT IS QUOTED:")
print("  'MAXIMAL' IS UNEARNED.  The backward branching is 2^B with B the")
print("  broken-pair count, and R245 measured the fibre as a torsor under")
print("  (Z/2)^B with B <= t.  Measured spread of B at one cell:")
n, t = 16, 6
h = n // 2
Bs = sorted({sum(1 for x in range(h)
                 if (x in set(c)) != ((x + h) in set(c)))
             for c in combinations(range(n), t)})
print(f"    (16,6): B takes values {Bs}, so the fibre is 2^B in "
      f"{[2**b for b in Bs]}")
print("  THE BRANCHING IS NOT MAXIMAL, IT IS B-DEPENDENT AND OFTEN 1 (the")
print("  dark configurations are fold-class SINGLETONS, R225).  'MAXIMAL")
print("  COMPLEXITY BACKWARD' IS FALSE AS STATED; the honest form is")
print("  'ALL of the complexity is backward', which is about LOCATION and")
print("  not about amount.")


# ============================================================== SECTION C
rule("C. SECTION 2's COMPOSITION AGAINST R176's AUDIT VERDICTS")

print("  THE BRIEF CORRECTLY WARNS 'consult the audit's actual verdicts, not")
print("  the slogan' -- AND THEN USES THE SLOGAN in its own bolded")
print("  composition: 'computation is a layer phenomenon on the angular")
print("  sector, WHOSE PROGRAM (THE ODD CONTENT) the execution consumes'.")
print()
print("  R176 IS AN AUDIT THAT DEFLATED THE CAPSTONE, verbatim:")
print("    'the collapse-count deflates from SIXTEEN TO TWO, and three of the")
print("     sixteen have the WRONG SIGN: eight instances are ONE theorem in")
print("     different coordinates ..., three are compositions of it, and three")
print("     are REFUSALS COUNTED AS CONVERGENCES'.")
print()
print("  AND ITEM d IS DECISIVE AGAINST THE COMPOSITION, verbatim:")
print("    'TWO RE-ATTACHMENTS IN THIS WINDOW ROUTED THROUGH THE ODD SECTOR")
print("     AND BOTH FAILED -- R168b (matter/antimatter ...) and R172")
print("     (gravitational waves, failed on direction).  SO ROUTING THROUGH")
print("     THE ODD SECTOR IS NEITHER NECESSARY NOR SUFFICIENT, AND THE")
print("     PROPOSED EXPECTATION IS NOT A PREDICTION -- IT IS A DESCRIPTION")
print("     OF WHERE ATTEMPTS HAVE BEEN AIMED.'")
print()
print("  SO 'THE ODD SECTOR IS THE PROGRAM' MAY BE USED AS A LENS AND NEVER")
print("  AS A ROUTING PRINCIPLE.  A composition that says the execution")
print("  CONSUMES the odd content as its PROGRAM is a routing claim, and R176")
print("  banked that routing through the odd sector is neither necessary nor")
print("  sufficient.  THE COMPOSITION MUST BE WEAKENED TO THE TWO SURVIVING")
print("  INSTANCES (R15.3's odd-row binding constraint; R159's level-0")
print("  valuation null), BOTH OF WHICH ARE MEASUREMENTS RATHER THAN")
print("  PLACEMENTS -- which R176 says is exactly what makes them count.")
print()
print("  WHAT DOES SURVIVE OF SECTION 2, AND IT IS WORTH BANKING: the")
print("  EXECUTES-versus-COMPUTES distinction, and the two-clocks separation.")
print("  The fold is the tick of the dynamics; the machine index is an INDEX")
print("  AND NOT A TIME (R181 as corrected by R231).  'WHERE IS THE")
print("  COMPUTATION' ANSWERS: IN THE PARTS AN OBSERVER RUNS, NEVER IN THE")
print("  DYNAMICS -- and that sentence needs no odd-sector routing at all.")
print("  R176's own counting-law fence (LENS on family B, BIT-GAIN 0) is")
print("  upheld by the audit and travels with any use of the capstone.")


# ============================================================== SECTION D
rule("D. REDSHIFT -- R153 e1's home verified, and the z-form typed")

print("  THE CITE IS CORRECT AS THE BRIEF STATES IT, and R240's earlier")
print("  correction is confirmed: the redshift ladder lives at R153 ITEM e1,")
print("  NOT at R154 (which is about early massive structure and contains no")
print("  redshift ladder).  R153 e1 VERBATIM:")
print("    'DIRECTION-INDEPENDENCE BANKS ... The redshift ladder is B7-exact")
print("     -- DFT(fold c)(r) = c_hat(2r) -- so frequencies scale by 2")
print("     downward and by 1/2 upward: ONE RELATION BETWEEN TWO LAYERS, READ")
print("     EITHER WAY.  Checked at v = 4, 8, 16 ... SO EXPANSION-REDSHIFT AND")
print("     INFALL-REDSHIFT ARE THE SAME DATA.'")
print()
print("  RE-VERIFIED HERE, the B7 intertwining that carries the ladder:")
for v in (3, 4, 5):
    n = 2 ** v
    okall = True
    for c in list(combinations(range(n), 2))[:40]:
        vec = [1 if i in set(c) else 0 for i in range(n)]
        f = fold_vec(tuple(vec))
        for r in range(n // 2):
            a = sum(f[x] * cmath.exp(-2j * cmath.pi * r * x / (n // 2))
                    for x in range(n // 2))
            b = sum(vec[x] * cmath.exp(-2j * cmath.pi * (2 * r) * x / n)
                    for x in range(n))
            if abs(a - b) > 1e-9:
                okall = False
    print(f"    n = {n}: DFT(fold c)(r) == c_hat(2r) for all tested: {okall}")
print("  SO THE LADDER IS A RELATION BETWEEN TWO ADJACENT LAYERS.  IT NAMES")
print("  NO ABSOLUTE LEVEL ANYWHERE -- which is the whole of section 3's point")
print("  and is already the content of the banked sentence.")

print()
print("  IS z = 2^dk - 1 BANKED?  NO.  Its two legs:")
print("    LEG 1, BANKED: R153 ITEM a, 'each step doubles the domain, so")
print("      a(k) = 2^k', measured with max drift 0.0e+00 at v = 4, 6, 10, 20.")
print("    LEG 2, AN IMPORT [OK]: 1 + z = a_obs / a_emit is the GR DEFINITION")
print("      of redshift, own-knowledge, and NOT an in-model row.")
print("  COMPOSING THEM GIVES 1 + z = 2^dk, i.e. z = 2^dk - 1.  SO THE FORM IS")
print("  DERIVABLE BUT ITS SECOND LEG IS AN IMPORT WITH NO RENDERING MAP --")
print("  the map from the in-model domain-doubling to an observational")
print("  redshift is EXACTLY the missing map R228 and R240 keep hitting.")
print("  VERDICT: CANDIDATE-GRADE, as the brief expected.  RENDERING MAP:")
print("  MISSING, DECLINED.")

print()
print("  THE ROUND'S PRODUCT SENTENCE, TYPED.  'z reads dk while absolute k is")
print("  sealed, which is why expansion is measurable while age is not.'")
print("  R214 TEST 1 -- RESTATEMENT?  BOTH HALVES ARE BANKED SEPARATELY, and")
print("  more than that: THE GENERAL LAW IS ALREADY BANKED AT R205, verbatim:")
print("    'every depth-sensitive quantity is an ABSOLUTE and every in-model")
print("     readable one is a RATIO, with the gap between them exactly the")
print("     total R126 banks as blind'.")
print("  AND dk IS THE LOG OF A RATIO: dk = log2(1 + z).  SO THE PRODUCT")
print("  SENTENCE IS AN INSTANCE OF R205's BANKED ABSOLUTE/RATIO LAW, NOT A")
print("  NEW LAW.  That is a stronger typing than the brief's, because it")
print("  identifies the principle the sentence instantiates.")
print("  R214 TEST 2 -- SCOPE?  It applies the law to a NEW OBSERVABLE (z) and")
print("  draws the asymmetry the corpus has hit three times without naming")
print("  (R230's two walls, R240's dead mapping, R248's sealed odometer).")
print("  VERDICT: BANKS AS AN INSTANCE-AND-EXPLANATION, cite-grade on R205 and")
print("  R153 e1, minting no new object.")

print()
print("  WHAT dk-FROM-z DOES NOT LICENSE -- stated explicitly, as instructed:")
print("   (1) NO ABSOLUTE AGE.  k is sealed (R205's theorem, R231, R230), and")
print("       a difference of absolutes does not recover an absolute.")
print("   (2) NO STEP DURATION.  dk is dimensionless.  Converting it to")
print("       seconds needs the per-step duration, which is R240's mapping")
print("       (ii) and COULD NOT BE POSED.")
print("   (3) NO RESURRECTION OF THE DEAD CALIBRATION.  R240's naive")
print("       fold-per-Hubble-time mapping failed its cross-check by ~142x.")
print("       A readable dk does NOT supply a rate, so it does not revive it;")
print("       anyone composing dk with a Hubble time is redoing R240's")
print("       refuted step.")
print("   (4) NO EVASION OF R153 e3's OWN CAUTION, which is banked and")
print("       falsifiable: 'A CRYSTAL-UNIVERSE READING REQUIRES EXACTLY-")
print("       CONSTANT ACCELERATION -- H = ln 2 per step, q = -1, w = -1, no")
print("       evolution at any epoch -- AND ANY MEASURED EVOLUTION OF w(z)")
print("       BREAKS THE READING.'  The relative reading inherits that.")
print()
print("  AND THE DIRECTION-INDEPENDENCE MUST TRAVEL WITH IT: R153 e1 banks")
print("  that EXPANSION-REDSHIFT AND INFALL-REDSHIFT ARE THE SAME DATA, so a")
print("  measured z does NOT distinguish the two cosmologies; the model breaks")
print("  the tie by its own arrow, not by the observation.  A round that said")
print("  'z measures expansion' without that clause would be over-reading a")
print("  banked indistinguishability.")
print()
print("  COUNTING LAW: nothing here touches the fibre-vs-block gap.")
print("  BIT-GAIN 0.0000.  RENDERING MAP: MISSING and DECLINED on every")
print("  contact with a measured z.")
