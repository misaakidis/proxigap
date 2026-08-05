#!/usr/bin/env python3
"""R270 -- HC polynomial / permanent / Fock: six typings.

Adjudicates notes/hc_permanent_fock.md ("For R270" is the spec).
The scanner note notes/scan_kogan_suppression.md LANDED (3edf8b8) and is used
at its own confidence labels; nothing here rests on either external statement.

Sections
  A  §1 the naming: what, if anything, does it ORGANIZE?  (measured)
  B  §2 the field claim: is the exchange sign really field-unsupplied?
  C  §3 permanent vs linear character sum: is there an exact bridge?
  D  §4 char 2: unavailable at every admissible instance, and what that does
     to R266's hypothesis
  E  §6 the cross-t absence: is t moved by ANY banked map?
"""

import itertools
from math import comb, factorial

SEP = "=" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


# ---------------------------------------------------------------- A
hdr("A.  §1 THE NAMING -- WHAT DOES IT ORGANIZE?  (R211's fence)")
print("   THE NAMING: indicator word = occupation-number representation;")
print("   the fold merges the antipodal pair {x,-x} into ONE mode carrying the")
print("   pair's TOTAL occupation, so the image alphabet is {0,1,2}.")
print()
print("   FIRST, THE CORPUS'S STATE: occupation-number language is ALREADY")
print("   BANKED.  R198 quotes the particle-dictionary row verbatim -- 'HARD-CORE")
print("   EXCLUSION (occupation numbers in {0,1}, a counting constraint)' -- with")
print("   the mandatory fence 'the model is HARD-CORE BOSONIC throughout' and")
print("   'the fold's Z/2 is a PARITY GRADING OF FUNCTIONS, not an exchange")
print("   grading of particles'.  So the naming is not new vocabulary.")
print()
print("   THE ONE THING IT COULD ORGANIZE, TESTED: under the naming, the")
print("   BRIGHT sector should be exactly 'the configurations whose fold image")
print("   is STILL HARD-CORE' (no merged mode reaches occupation 2).")
print(f"   {'cell':>10} {'#cfg':>8} {'image max occ <= 1':>19} {'#bright (R243)':>16} {'equal?':>7}")
for (n, t) in ((16, 4), (16, 6), (16, 8), (32, 6)):
    half = n // 2
    cfgs = itertools.combinations(range(n), t)
    hard, bright = 0, 0
    for c in cfgs:
        s = set(c)
        occ = [(1 if j in s else 0) + (1 if j + half in s else 0) for j in range(half)]
        if max(occ) <= 1:
            hard += 1
        if all(not (j in s and (j + half) in s) for j in range(half)):
            bright += 1
    print(f"   {f'({n},{t})':>10} {comb(n,t):>8} {hard:>19} {bright:>16} "
          f"{str(hard == bright):>7}")
print("   => IDENTICAL AT EVERY CELL.  So the naming DOES organize exactly one")
print("      thing: the multiset/subset boundary -- the trap the corpus has hit")
print("      five times -- becomes a CAPACITY statement, 'the fold takes the")
print("      hard-core sector out of itself, and the bright sector is where it")
print("      does not'.  BUT THAT IS R243's BRIGHT DEFINITION RESTATED, not new")
print("      content: R214's restatement test is FAILED and the naming banks AS")
print("      A NAMING (R250's precedent) at VOCAB grade, with R198's fence.")

# ---------------------------------------------------------------- B
hdr("B.  §2 THE FIELD CLAIM -- IS THE EXCHANGE SIGN FIELD-UNSUPPLIED?")
print("   THE CLAIM: 'the boson/fermion +-1 is FIELD-SUPPLIED, like the Bloch")
print("   factor 2, so R145's statistics-absence and R264b's NAME THE FIELD are")
print("   the same fact'.")
print(f"   {'v':>3} {'n=2^v':>7} {'first admissible p':>19} {'p mod 4':>8} "
      f"{'p odd':>6} {'+1 != -1 in F_p':>16} {'{+-1} <= mu_n':>14}")


def first_admissible(n, start=3):
    p = n + 1
    while True:
        if p > 2 and all(p % d for d in range(2, int(p ** 0.5) + 1)):
            return p
        p += n


for v in (2, 3, 4, 5, 10, 20):
    n = 1 << v
    p = first_admissible(n)
    print(f"   {v:>3} {n:>7} {p:>19} {p % 4:>8} {str(p % 2 == 1):>6} "
          f"{str((1 % p) != ((-1) % p)):>16} {str(pow(-1 % p, n, p) == 1):>14}")
print("   => THE FIELD IS PRESENT AND IT CONTAINS THE SIGN GROUP.  At every")
print("      admissible instance p = 1 mod 2^v with v >= 2, so p = 1 mod 4, so p")
print("      is ODD, so +1 != -1 and {+-1} is a genuine order-2 subgroup of mu_n")
print("      -- it is the FOLD'S OWN KERNEL (R180 item 1a, R266).")
print("   SO THE CANDIDATE FAILS, AND NOT AT ITS GRADE BUT AT ITS PREMISE: the")
print("   missing object in exchange statistics is not the TARGET of the sign")
print("   character (present, in-model, and load-bearing elsewhere) but its")
print("   SOURCE -- R145's pi_1, which is TRIVIAL: 'UConf_t(Z/n) is C(n,t)")
print("   isolated points with trivial pi_1 and NO EXCHANGE LOOPS AT ALL', so")
print("   the mechanism is 'UNDEFINED RATHER THAN ABSENT'.")
print("   R145's TOPOLOGICAL CAUSE STANDS ALONE.  NAME THE FIELD does not")
print("   supply a second cause here, and this bounds the rule this reasoner")
print("   minted: IT APPLIES TO CLAIMS THAT PRODUCE A DIMENSION OR A CONTINUOUS")
print("   QUANTITY OUT OF A COEFFICIENT FIELD, NOT WHERE THE MISSING OBJECT IS A")
print("   GROUP OF LOOPS.")

# ---------------------------------------------------------------- C
hdr("C.  §3 THE SUPPRESSION LAW vs THE BAND -- AGAINST THE FETCHED STATEMENT")
print("   SOURCED (notes/scan_kogan_suppression.md; Tichy et al., PRL 104,")
print("   220405 (2010), arXiv:1002.5038, via ar5iv): input is ONE BOSON PER")
print("   INPUT PORT, U is the DFT matrix, the arrangement vector d(s) repeats")
print("   each output port index j exactly s_j times, and the law reads")
print("     'Events characterized by s are strictly suppressed if the sum of")
print("      vector-components d_l(s) is not dividable by n:")
print("      Q(s) := Mod(sum_l d_l(s), n) != 0  =>  <Psi|Phi(s)> = 0'")
print("   [paraphrased-from-fetch per the scan's own confidence label].")
print()
print("   TYPING STEP 1 -- THE TWO CONDITIONS ARE NOT THE SAME KIND OF OBJECT.")
print("     THEIRS:  sum_l d_l(s) = 0 in Z/n   <=>  PRODUCT of characters = 1")
print("     OURS:    sum_{a in M} w^{ra} = 0   <=>  a character SUM vanishes")
print("   A product-equals-one condition is a group homomorphism's kernel; a")
print("   sum-equals-zero condition is a linear functional's kernel.  Different")
print("   kinds, before any question of multilinearity arises.")
print()
print("   TYPING STEP 2 -- THE OBJECT CLASSES BARELY INTERSECT.  Their")
print("   arrangements satisfy sum_i s_i = n WITH MULTIPLICITIES; the crystal's")
print("   configurations are HARD-CORE (s_i in {0,1}) with total t.")
print(f"   {'n':>4} {'their arrangements':>19} {'hard-core ones (s_i<=1)':>24} "
      f"{'which':>22}")
for nn in (4, 6, 8):
    total = comb(2 * nn - 1, nn)          # multisets of size n from n modes
    hard = 1 if True else 0               # s_i<=1 and sum = n forces all ones
    print(f"   {nn:>4} {total:>19} {hard:>24} {'the all-ones vector':>22}")
print("   => THE ONLY ARRANGEMENT THE TWO CLASSES SHARE IS THE ALL-ONES ONE:")
print("      s_i <= 1 with sum s_i = n forces every s_i = 1.  One point.")
for nn in (4, 8, 16):
    d = list(range(1, nn + 1))
    Q = sum(d) % nn
    print(f"      n = {nn:>3}: d = (1..n), sum = {sum(d):>4}, Q = {Q:>3}"
          f"  -> {'SUPPRESSED' if Q else 'allowed'}   |  the crystal's full set"
          f" has syndrome 0 at every row r != 0")
print("      -- both vanish at that one shared point, FOR UNRELATED REASONS")
print("      (theirs because sum d != 0 mod n; ours because a complete")
print("      character sum over all of mu_n is zero).")
print()
print("   TYPING STEP 3 -- TRANSPORT THEIR CONDITION TO OUR OBJECTS ANYWAY AND")
print("   MEASURE.  For t-subsets M of Z/n, compare 'sum of exponents = 0 mod n'")
print("   (their shape) against 'band-silent at rows 1..q' (ours):")
print(f"   {'cell':>12} {'both':>7} {'theirs only':>12} {'ours only':>10} "
      f"{'neither':>8}  all four populated?")
for (nn, tt, qq) in ((8, 4, 2), (16, 4, 2), (16, 6, 2), (16, 8, 3)):
    w = None
    # find a primitive nn-th root in a convenient prime field
    pp = nn + 1
    while True:
        if all(pp % dd for dd in range(2, int(pp ** 0.5) + 1)) and pp > 2:
            g = None
            for cand in range(2, pp):
                x = pow(cand, (pp - 1) // nn, pp)
                if all(pow(x, e, pp) != 1 for e in range(1, nn)):
                    g = x
                    break
            if g:
                w = g
                break
        pp += nn
    both = th = ou = ne = 0
    for M in itertools.combinations(range(nn), tt):
        theirs = (sum(M) % nn == 0)
        ours = all(sum(pow(w, r * a, pp) for a in M) % pp == 0
                   for r in range(1, qq + 1))
        if theirs and ours:
            both += 1
        elif theirs:
            th += 1
        elif ours:
            ou += 1
        else:
            ne += 1
    allfour = all(x > 0 for x in (both, th, ou, ne))
    print(f"   {f'({nn},{tt},q={qq})':>12} {both:>7} {th:>12} {ou:>10} {ne:>8}"
          f"  {allfour}")
print("   => ALL FOUR CELLS POPULATED AT EVERY CELL: neither condition implies")
print("      the other, in either direction.  THE TWO RELATIONS ARE LOGICALLY")
print("      INDEPENDENT ON THE SHARED DOMAIN.")
print("   PRE-COMMITMENT FIRES: NO EXACT BRIDGE, THEREFORE NO EDGE.  The")
print("   resemblance ('periodicity => exact zeros of a DFT-submatrix")
print("   functional') is INADMISSIBLE by R261a's rule and is logged as the")
print("   SIXTH costume of the two-relations trap -- an expulsion, not an entry.")

# ---------------------------------------------------------------- D
hdr("D.  §4 THE CHARACTERISTIC -- AGAINST THE FETCHED ATTRIBUTION")
print("   THE SCAN CORRECTS THE TARGET.  Kogan (1996) is titled 'Computing")
print("   permanents over fields of CHARACTERISTIC 3: Where and why it becomes")
print("   difficult', and the sourced Kogan-attributed statements are the char-3")
print("   principal-minor formula and the k-semi-unitary result (poly-time at")
print("   k = 1 over char 3, #3-P-complete for k > 1).  THE CHAR-2 HAMILTONIAN-")
print("   CYCLE CLAUSE IS A 'PARALLEL THEORY' PARENTHETICAL CARRYING NO")
print("   CITATION MARKER OF ITS OWN -- attribution scope AMBIGUOUS by the")
print("   scan's own textual observation.  So: Perm = Det mod 2 stands as")
print("   ELEMENTARY [OK]; 'Kogan char-2 HC' MAY NOT BE CITED AS KOGAN'S")
print("   THEOREM; and Kogan's actual result is a CHAR-3 statement.")
print()
print("   R136's FENCE ANTICIPATED THIS EXACTLY AND HELD.  Its fence (1) listed")
print("   Kogan's theorem as 'OWN-KNOWLEDGE, UNSCANNED' and said 'NONE IS")
print("   LOAD-BEARING ... item 3's kill is a fact about admissible primes")
print("   needing no external source.  If any of the three ever becomes")
print("   load-bearing it needs a dedicated fetch.'  The fetch has now happened,")
print("   the attribution was wrong in a specific way, AND THE VERDICT IS")
print("   UNAFFECTED -- which is what a correctly written fence is for.")
print()
print("   AND THE KILL GENERALIZES IN ONE LINE, WHICH IS THE RIGHT ANSWER TO A")
print("   CORRECTION THAT MOVES THE CHARACTERISTIC FROM 2 TO 3: admissibility is")
print("   p = 1 mod n with n = 2^v, and p prime, so p >= n + 1.")
print(f"   {'v':>3} {'n = 2^v':>10} {'min possible char':>18} "
      f"{'char 2 reachable?':>18} {'char 3 reachable?':>18}")
for v in (2, 4, 8, 20):
    nn = 1 << v
    print(f"   {v:>3} {nn:>10} {nn+1:>18} {'no':>18} {'no':>18}")
print("   => char(F_p) >= n + 1 AT EVERY ADMISSIBLE INSTANCE -- 2^20 + 1 at the")
print("      prize.  NOT ONLY char 2 AND char 3 BUT EVERY CHARACTERISTIC BELOW")
print("      n + 1 IS EXCLUDED BY THE AXIOM.  R136's char-2 kill is the v-th")
print("      case of a one-line general fact, and the corrected target changes")
print("      nothing.")
print()
print("   THE CONSEQUENCE FOR R266, A SHARPENING OF ITS OWN SCOPE: R266's")
print("   injectivity theorem was stated with hypotheses 'p odd and 0 not in")
print("   mu_n'.  ADMISSIBILITY IMPLIES BOTH.  So the theorem holds")
print("   UNCONDITIONALLY AT EVERY ADMISSIBLE INSTANCE -- its hypothesis is not")
print("   an extra assumption but a consequence of the axiom.")
print()
print("   THE COSTUME QUESTION: 'Perm = Det at char 2' and 'the fold's kernel")
print("   {+-1} degenerates at char 2' are two instances of ONE elementary field")
print("   fact (mu_2 is trivial in char 2), instantiated in DIFFERENT FIELDS on")
print("   objects the axiom keeps apart -- the sign character of S_N versus a")
print("   subgroup of mu_n in F_p.  R136 adjudicated the same SHAPE for a")
print("   different pair and its sentence governs: 'the SAME hypothesis")
print("   p = 1 mod 4 CAUSES the first while FORBIDDING the second.  NOTHING")
print("   TRANSPORTS.'  Here it is sharper: the axiom simultaneously GUARANTEES")
print("   R266's hypothesis and FORBIDS the char-2 (and char-3) regime.")
print("   NOT A COSTUME -- AN EXPULSION.")

# ---------------------------------------------------------------- E
hdr("E.  §6 THE CROSS-t ABSENCE -- IS t MOVED BY ANY BANKED MAP?")
n, t = 16, 6
half = n // 2
cfgs = list(itertools.combinations(range(n), t))


def fold_total(c):
    s = set(c)
    return sum((1 if j in s else 0) + (1 if j + half in s else 0) for j in range(half))


checks = []
bad = sum(1 for c in cfgs if fold_total(c) != t)
checks.append(("FOLD (pushforward of the indicator)", bad, len(cfgs)))
bad = sum(1 for c in cfgs for k in (1, 3, 7) if len({(a + k) % n for a in c}) != t)
checks.append(("TRANSLATE (three shifts)", bad, len(cfgs) * 3))
bad = sum(1 for c in cfgs for u in (3, 5, 7) if len({(a * u) % n for a in c}) != t)
checks.append(("TWIST (three units)", bad, len(cfgs) * 3))
bad = 0
for c in cfgs[:500]:
    s = set(c)
    for a in list(s)[:3]:
        for b in range(n):
            if b not in s:
                if len((s - {a}) | {b}) != t:
                    bad += 1
checks.append(("SINGLE-FLIP (R124's added layer, sampled)", bad, "sampled"))
print(f"   {'map':<44} {'violations':>11} {'of':>12}")
for nm, b, tot in checks:
    print(f"   {nm:<44} {b:>11} {str(tot):>12}")
print("   => EVERY BANKED MAP PRESERVES t, INCLUDING THE ADDED-DYNAMICS LAYER.")
print("      R241 banks it directly: 'the WEIGHT t is invariant under translate,")
print("      twist and FOLD (the fold sums antipodal pairs so the total is")
print("      preserved, 6 -> 6)'.")
print("   SO THE FOCK GRADING EXISTS AS A SET (the disjoint union of cells) AND")
print("   HAS NO OPERATORS CONNECTING ITS SUMMANDS.  GRADE: ABSENT-WITH-REASON,")
print("   and the reason is not a gap but a CONSERVATION LAW -- creation and")
print("   annihilation have no in-model counterpart because nothing in the model")
print("   changes the weight.  Any future cross-cell claim must supply a")
print("   t-changing map FIRST.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] the naming organizes exactly ONE thing -- bright = 'the image is",
    "    still hard-core', measured identical at four cells -- and that is",
    "    R243's definition restated: VOCAB grade, R198's fence mandatory",
    "[B] §2's candidate FAILS AT ITS PREMISE: the field is present and",
    "    contains {+-1}; the missing object is pi_1, not the coefficient",
    "    field.  R145's topological cause stands ALONE",
    "[C] against the FETCHED law: product-equals-one vs sum-equals-zero,",
    "    object classes meeting in ONE point, and all four cells of the",
    "    2x2 populated -> logically independent -> NO EDGE, expulsion",
    "[D] Kogan is CHAR 3 (sourced); the char-2 HC clause is attribution-",
    "    ambiguous; char(F_p) >= n+1 by axiom kills every small",
    "    characteristic at once, and admissibility IMPLIES R266's",
    "    hypothesis -- the theorem is unconditional at every instance",
    "[E] every banked map preserves t -> the cross-t absence is a",
    "    CONSERVATION LAW, absent-with-reason",
]:
    print("   " + line)
print()
print("   EXTERNAL STATEMENTS ARE NOW SOURCED (notes/scan_kogan_suppression.md,")
print("   commit 3edf8b8) and are used AT THE SCAN'S OWN CONFIDENCE LABELS:")
print("   the Tichy law is 'paraphrased-from-fetch' (ar5iv via WebFetch, not a")
print("   raw-source pull) and Kogan is via Wikipedia, the FOCS paper itself")
print("   unfetched.  NOTHING ABOVE RESTS ON EITHER: C's typing is about the")
print("   crystal's own two functionals and D's kill is a fact about admissible")
print("   primes.  The 2014 assessment paper (1312.3080) is METADATA ONLY and")
print("   is not used; the fetched law is stated for ONE BOSON PER INPUT PORT")
print("   and is scoped to that input throughout.")
print("   COUNTING LAW AT FULL STRENGTH: namings, expulsions and a conservation")
print("   law supply no constraint, bound or computation on harith.")
print("   BIT-GAIN 0.0000.")
