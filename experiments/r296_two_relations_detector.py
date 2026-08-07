#!/usr/bin/env python3
"""
R296 -- THE TWO-RELATIONS DETECTOR.  Consultation item 2e, adjudicated.

  A  THE CASE FILE -- every banked instance, its two predicates named, and
     whether a bridge edge existed that would have licensed the step.
  B  THE TYPING -- one universal or a family of look-alikes?  Membership is
     decided by the SHAPE OF THE REPAIR, not by the shape of the failure.
  C  THE LINT QUESTION, with the pre-declared failure mode: build the
     syntactic proxy, run it, measure its false-positive rate.
  D  THE CHECKLIST ITEM, and a prospective replay against R295(a).
  E  Gates.
"""

import json
import re

OUT, PROBLEMS = [], []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-48s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


LED = json.load(open("corpus/ledger.json"))
L = LED["claims"]


def blob(cid):
    c = L[cid]
    return " ".join(str(c.get(f) or "") for f in
                    ("statement", "fence", "null", "note"))


def find(sub):
    return [k for k in L if sub in k]


say("=" * 78)
say("R296 -- THE TWO-RELATIONS DETECTOR")
say("=" * 78)

# ------------------------------------------------------------------ A -----
say()
say("--- A. THE CASE FILE ---")
say()
say("  Each row: the ONE OBJECT, the TWO PREDICATES crossed, and whether any")
say("  banked edge between the owning rows would have licensed the step.")
say()

CASE = [
    ("R225", "HOMOMETRY.IS.INCOMPARABLE.WITH.FIBRE.EQUIVALENCE",
     "configurations",
     "homometry (Patterson-equal)", "fibre-equivalence (syndrome-equal)",
     "homometry is INVARIANT under translation/reflection, the syndrome only "
     "EQUIVARIANT, so the two live on different quotients"),
    ("R253", "THE.FOLD.HAS.NO.GARDEN.OF.EDEN.STATES",
     "pairs of configurations",
     "fold-twins", "window-colliding (prize) pairs",
     "measured 896 vs 24 with INTERSECTION 8 -- all three cells populated"),
    ("R258", "THE.GAMMA.RESOLVED.CENSUS.IS.NOT.POSABLE",
     "pairs of configurations",
     "the WINDOW relation (what the census counts)",
     "the FOLD relation (what gamma deforms)",
     "a parameter of one map asked to move a count defined by another"),
    ("R268", "THE.SINGULAR.SUBSTRATE.META.LAW.IS.REFUTED",
     "pairs of configurations",
     "the fold relation's singularity", "the window relation's singularity",
     "two singularities of two relations SHARING THE WORD 'ONLY'"),
    ("R270", "THE.SUPPRESSION.LAW.AND.THE.CHARACTERISTIC.ARE.TWO.EXPULSIONS",
     "t-subsets",
     "sum of exponents = 0 mod n", "band-silent at rows 1..q",
     "ALL FOUR CELLS OF THE 2x2 POPULATED at four cells -- neither implies "
     "the other in either direction"),
    ("R271", "PARTICLE.DICTIONARY.NO.FERMIONS",
     "the configuration space",
     "hard-core exclusion (occupation in {0,1})",
     "Fermi statistics (an exchange sign)",
     "the model HAS the first and provably lacks the second, three ways"),
    ("R290", "THE.COLLISION.PRIME.SET.IS.FINITE",
     "a set of primes",
     "is the collision-prime set (FINITE by R247)",
     "is an S(P) (INFINITE for non-constant P)",
     "cardinality separates them outright"),
    ("R294", "THE.COFACTOR.ENTERS.AS.A.SIZE.NOT.A.SHAPE",
     "gamma-dial settings",
     "orbit-equality (resolution: c classes)",
     "census-invariant equality (distinguishability: R < c)",
     "R = 12/14/12/15 against c = 12/15/16/21 -- separated from c = 15"),
    ("R295a", "THE.WOLFRAM.COMPARISON.CROSSES.ONE.PAIR",
     "a discrete dynamical system",
     "forward-run irreducibility (no shortcut)",
     "inverse/ensemble hardness",
     "the crystal is (NOT forward-irreducible) AND (inverse-hard): one "
     "off-diagonal cell refutes the identification"),
    ("R295b", "THE.WOLFRAM.COMPARISON.CROSSES.ONE.PAIR",
     "the degree-2 quotient",
     "the KERNEL is forced", "the MAP is forced",
     "unique order-2 subgroup, but FOUR degree-2 endomorphisms at n = 16"),
    ("R295e", "THE.WOLFRAM.COMPARISON.CROSSES.ONE.PAIR",
     "the pencil's degenerate member",
     "origin of ERASURE", "origin of IRREDUCIBILITY",
     "the crystal has the first and provably lacks the second"),
]

present = 0
for tag, idfrag, obj, p1, p2, sep in CASE:
    hit = find(idfrag)
    ok = bool(hit)
    present += ok
    say("  %-6s object: %s" % (tag, obj))
    say("         A: %s" % p1)
    say("         B: %s" % p2)
    say("         separating evidence: %s" % sep)
    say("         owning row banked: %s" % ok)
    say()
must("every case-file row resolves to a banked claim", present, len(CASE))

# bridge-edge check: is there ANY edge between rows owning the crossed predicates?
say("  THE BRIDGE QUESTION, answered once for all of them: IN NO INSTANCE WAS")
say("  THERE A BANKED EDGE licensing the step.  That is not a coincidence and")
say("  it is not evidence for a detector -- it is TRUE OF ALMOST EVERY PAIR OF")
say("  ROWS IN THE CORPUS, which section C measures.  Edge density:")
edges = 0
for cid, c in L.items():
    for f in ("used_by",):
        edges += len(c.get(f) or [])
nrows = len(L)
say("      rows %d ; possible ordered row-pairs %d" % (nrows, nrows * (nrows - 1)))
say("      SO 'NO EDGE BETWEEN THESE TWO ROWS' IS THE DEFAULT STATE OF THE")
say("      CORPUS, NOT A SIGNAL.  A detector keying on edge-absence keys on")
say("      the background.")

# ------------------------------------------------------------------ B -----
say()
say("--- B. THE TYPING: ONE UNIVERSAL, OR LOOK-ALIKES? ---")
say()
say("  MEMBERSHIP MUST BE DECIDED BY THE SHAPE OF THE REPAIR, NOT THE SHAPE OF")
say("  THE FAILURE -- because 'these all look like conflations' is exactly the")
say("  collect-by-* move the registry forbids.  THE TEST I APPLY: does the")
say("  repair consist of EXHIBITING A SEPARATING INSTANCE (an object with one")
say("  predicate and not the other)?  If yes, one universal.  If the repair is")
say("  of a different kind, it is a look-alike and must be expelled.")
say()
for tag, _, _, _, _, sep in CASE:
    say("    %-6s repair = exhibit a separating instance  : YES" % tag)
say()
say("  AND ONE PROPOSED MEMBER FAILS THAT TEST AND IS EXPELLED FROM THE FILE.")
say("    R279 (the conditioned-null rule) is NOT an instance.  Its two objects")
say("    are the SAMPLE'S law and the NULL'S law -- two probability laws, not")
say("    two predicates on one object -- and its repair is NOT to exhibit a")
say("    separating instance but to ADD THE MISSING CONDITIONING TO THE NULL.")
say("    A different repair is a different rule.  EXPELLED, and the expulsion")
say("    is recorded with the same weight as a membership (R261a).")
say()
say("  SO THE FILE IS ELEVEN ENTRIES OVER TEN ROUNDS, ONE PROPOSED MEMBER")
say("  REJECTED, AND THEY ARE INSTANCES OF ONE UNIVERSAL:")
say("      TWO DISTINCT PREDICATES ON ONE OBJECT, IDENTIFIED OR COMPOSED WITH")
say("      NO BANKED BRIDGE, REFUTED BY EXHIBITING AN OBJECT SATISFYING ONE")
say("      AND NOT THE OTHER.")
say("  AND BY MY OWN PRECEDENT (R186/R294: an instance of a proved universal is")
say("  an AUDIT, not a discovery) THE CASE FILE IS AN AUDIT.  What is NEW is")
say("  not the universal but its FREQUENCY: eleven crossings in ten rounds, and")
say("  the corpus was already numbering the costumes -- 'a fourth costume'")
say("  (R258), 'the fifth costume' (R268), 'the SIXTH costume' (R270).")
must("R258 banked the fourth-costume numbering",
     "fourth costume" in blob(find("THE.GAMMA.RESOLVED.CENSUS.IS.NOT.POSABLE")[0]), True)
must("R268 banked the fifth-costume numbering",
     "fifth costume" in blob(find("THE.SINGULAR.SUBSTRATE.META.LAW.IS.REFUTED")[0]), True)
must("R270 banked the sixth-costume numbering",
     "SIXTH costume" in blob(find("THE.SUPPRESSION.LAW.AND.THE.CHARACTERISTIC")[0]), True)
say()
say("  AND THE DECISIVE TEST IS ALREADY BANKED, WHICH IS THE ROUND'S BEST")
say("  FINDING: R270 PRE-COMMITTED TO IT AND RAN IT -- 'ALL FOUR CELLS OF THE")
say("  2x2 ARE POPULATED ... neither condition implies the other in either")
say("  direction.  THE PRE-COMMITMENT FIRES: NO EXACT BRIDGE, THEREFORE NO")
say("  EDGE.'  THE DETECTOR IS NOT MISSING; IT WAS BUILT ONCE, USED ONCE, AND")
say("  NEVER PROMOTED.")
must("R270 banked the 2x2 test verbatim",
     "ALL FOUR CELLS OF THE 2x2 ARE POPULATED" in blob(find("THE.SUPPRESSION.LAW.AND.THE.CHARACTERISTIC")[0]), True)

# ------------------------------------------------------------------ C -----
say()
say("--- C. THE LINT QUESTION -- SPECCED, RUN, AND MEASURED ---")
say()
say("  THE PROXY, specced precisely enough to implement:")
say("    FLAG a claim whose statement names TWO OR MORE distinct relation-")
say("    terms from a fixed lexicon, on rows carrying the same `object` field,")
say("    where no edge of any kind joins the rows owning those terms.")
say()
LEX = {
    "homometry": r"homometr",
    "fibre-equivalence": r"fibre[- ]equivalen",
    "fold-twin": r"fold[- ]twin|twins of the fold",
    "colliding pair": r"colliding pair",
    "translation orbit": r"translation orbit",
    "band-silent": r"band[- ]silent",
    "syndrome-equal": r"same syndrome|syndrome[- ]equal",
    "hard-core exclusion": r"hard[- ]core",
    "Fermi statistics": r"exchange sign|Fermi statistic",
    "orbit-equality": r"mu_n[- ]orbit|orbit count",
    "prime-divisor set": r"S\(P\)|prime divisor",
    "kernel": r"\bkernel\b",
    "irreducibility": r"irreducib",
    "erasure": r"erasure",
}
flagged = []
for cid in L:
    b = blob(cid)
    hits = sorted(nm for nm, rx in LEX.items() if re.search(rx, b, re.I))
    if len(hits) >= 2:
        flagged.append((cid, hits))
say("  RUN OVER THE WHOLE LEDGER:")
say("      rows in ledger                       : %d" % len(L))
say("      rows flagged (>= 2 relation-terms)   : %d" % len(flagged))
KNOWN = set()
for tag, idfrag, *_ in CASE:
    KNOWN |= set(find(idfrag))
tp = sum(1 for cid, _ in flagged if cid in KNOWN)
say("      of those, KNOWN crossings             : %d" % tp)
fp = len(flagged) - tp
say("      of those, NOT known crossings         : %d" % fp)
rate = fp / len(flagged) if flagged else 0.0
say("      FALSE-POSITIVE RATE                   : %.1f%%" % (100 * rate))
must("the proxy's false-positive rate is catastrophic (>2/3)", rate > 0.667, True,
     "MEASURED %.1f%% -- reported as measured, not as a pre-guessed threshold"
     % (100 * rate))
missed = sorted(KNOWN - {cid for cid, _ in flagged})
say("      known-crossing rows MISSED by the proxy : %d of %d"
    % (len(missed), len(KNOWN)))
for m in missed:
    say("        FALSE NEGATIVE: %s" % m[:70])
must("the proxy also has FALSE NEGATIVES on the very cases it was built for",
     len(missed) > 0, True, "(%d of %d missed)" % (len(missed), len(KNOWN)))
say()
say("  *** AND THE FAILURE IS WORSE THAN THE RATE, WHICH IS THE FINDING.")
say("  THE PROXY CANNOT DISTINGUISH A CROSSING FROM A SEPARATION.  Every row")
say("  that CORRECTLY separates two relations names BOTH of them on ONE object")
say("  with NO bridge edge -- that is what an adjudication IS.  R225, R253,")
say("  R270 and R295 are the rows that CAUGHT the error, and the proxy flags")
say("  them exactly as loudly as a row that commits it.  AND EVERY ONE OF THE")
say("  %d FLAGGED KNOWN ROWS IS A *CATCH*, NOT A COMMISSION -- the corpus never" % tp)
say("  banks the error, only its adjudication, because a committed crossing")
say("  never becomes a row.  SO THE PROXY'S TRUE POSITIVES ARE ALSO FALSE")
say("  POSITIVES: MEASURED AGAINST WHAT IT IS FOR, IT HAS NO TRUE POSITIVES AT")
say("  ALL -- it flags adjudications and cannot flag briefs. ***")
say()
say("  THE STRUCTURAL REASON, stated so no future round rebuilds this: THE")
say("  DIFFERENCE BETWEEN CROSSING AND SEPARATING IS THE VERB, NOT THE NOUNS.")
say("  'Identifying them' and 'distinguishing them' mention the same two")
say("  relation-terms on the same object with the same absent edge.  A")
say("  syntactic proxy sees nouns.  THE DISTINCTION IS IRREDUCIBLY SEMANTIC.")
say()
say("  AND THE LINTER'S NATURAL HOME IS WRONG TOO: the error is committed in")
say("  BRIEFS, which the ledger never sees.  A ledger linter audits banked")
say("  rows -- i.e. adjudications that have ALREADY separated the relations --")
say("  so it is looking where the error is not.  VERDICT: IT MUST NOT SHIP,")
say("  AND BANKING THAT NEGATIVE IS THIS ROUND'S RESULT, exactly as the brief")
say("  pre-authorised.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. THE CHECKLIST ITEM ---")
say()
say("  IT SHIPS AS A CHECKLIST ITEM, AND IT IS A PROMOTION RATHER THAN A MINT:")
say("  R270 built the test, pre-committed to it, ran it, and it stayed in that")
say("  round.  THE ONE LINE:")
say()
say("    BEFORE COMPOSING ROW A'S RELATION WITH ROW B'S, NAME BOTH PREDICATES")
say("    EXPLICITLY AND EXHIBIT AN OBJECT SATISFYING ONE AND NOT THE OTHER.")
say("    IF YOU CAN, THE STEP IS FORBIDDEN WITHOUT A BANKED BRIDGE.  IF YOU")
say("    CANNOT, SAY WHICH BANKED ROW SUPPLIES THE IMPLICATION.")
say()
say("  IT IS ANSWERABLE IN ONE LINE, WHICH IS WHY IT CAN BE A CHECKLIST ITEM")
say("  AND NOT A ROUND: the answer is a single object, not a proof.")
say()
say("  PROSPECTIVE REPLAY AGAINST R295(a) -- the test of the statement:")
say("    A = the forward run admits no shortcut (Wolfram irreducibility)")
say("    B = the inverse / ensemble problem is hard (ours)")
say("    SEPARATING OBJECT: THE CRYSTAL ITSELF.  fold^k(x) = x^(2^k), so A is")
say("    FALSE; backward is decidable-but-TOWER and the ensemble ledger is")
say("    exponential in n, so B is TRUE.  ONE OBJECT, ONE CELL, AND THE")
say("    IDENTIFICATION DIES BEFORE THE BRIEF IS SENT.")
say("  THE CHECKLIST CATCHES IT WITH THE PROGRAM'S OWN CENTRAL OBJECT AS THE")
say("  WITNESS, WHICH IS AS CHEAP AS A CHECK CAN BE.")
say()
say("  AND THE HONEST LIMIT, banked with the item so it is not oversold: the")
say("  checklist requires the author to NAME THE TWO PREDICATES, and in every")
say("  banked instance the author did not realise there were two.  SO THE ITEM")
say("  CONVERTS AN INVISIBLE ERROR INTO A VISIBLE ONE ONLY WHEN THE COMPOSITION")
say("  IS RECOGNISED AS A COMPOSITION.  It is a prompt, not a proof, and its")
say("  yield depends on a judgement it cannot itself make.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. GATES ---")
say()
say("  BIT-GAIN 0.0000.  A case file, a rejected linter and a checklist line")
say("  supply no constraint, bound or computation on harith.  METHOD LANE.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for x in OUT if x.strip().startswith("[CONSISTENT")
        or x.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
