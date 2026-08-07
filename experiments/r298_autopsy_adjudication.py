#!/usr/bin/env python3
"""
R298 -- ADJUDICATING THE BRIEF AUTOPSY (builder 0ac2d42).

This instrument audits a number I have quoted all session, so the
methodology gets the hardest look and the arithmetic is redone from
scratch.

  A  THE ARITHMETIC: coverage, the streak's type, the rate, the interval.
  B  THE SENSITIVITY THE FILE DOES NOT REPORT -- the verdict turns on one
     judgment call, and I test whether it holds.
  C  THE KIND CLASSIFICATIONS, spot-checked against banked text.
  D  THE SELF-CORRECTION, typed.
  E  THE REGISTERED REMEDY.
  F  Gates.
"""

import json
from math import comb

OUT, PROBLEMS = [], []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-46s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


L = json.load(open("corpus/ledger.json"))["claims"]

say("=" * 78)
say("R298 -- ADJUDICATING THE BRIEF AUTOPSY (0ac2d42)")
say("=" * 78)


# ---- exact Clopper-Pearson, computed from the binomial tail directly -----
def binom_tail_ge(k, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def binom_tail_le(k, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def cp_interval(k, n, alpha=0.05):
    lo, hi = 0.0, 1.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if binom_tail_ge(k, n, m) < alpha / 2:
                a = m
            else:
                b = m
        lo = (a + b) / 2
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if binom_tail_le(k, n, m) > alpha / 2:
                a = m
            else:
                b = m
        hi = (a + b) / 2
    return lo, hi


# ------------------------------------------------------------------ A -----
say()
say("--- A. THE ARITHMETIC, REDONE FROM SCRATCH ---")
say()
must("coverage: 5 recoverable briefs of 21 rounds", round(5 / 21, 3), 0.238)
must("coverage is BELOW the registered 50% minimum", 5 / 21 < 0.50, True)
say()
say("  THE STREAK'S TYPE.  Increments against rounds elapsed:")
streak = [(271, 5), (278, 11), (280, 12), (281, 13), (283, 15), (285, 17)]
viol = 0
for (r0, s0), (r1, s1) in zip(streak, streak[1:]):
    d_s, d_r = s1 - s0, r1 - r0
    say("      R%d -> R%d : streak +%d over %d round(s)   %s"
        % (r0, r1, d_s, d_r, "OK" if d_s <= d_r else "VIOLATION"))
    if d_s > d_r:
        viol += 1
must("every streak increment is <= rounds elapsed", viol, 0)
say("      SO THE STREAK IS A ROUND-LEVEL INDICATOR -- consecutive rounds with")
say("      AT LEAST ONE load-bearing brief error -- AND NOT A CITATION COUNT.")
say("      IT HAS NO DENOMINATOR AND CANNOT YIELD A RATE EVEN IN PRINCIPLE.")
say()
k, n = 5, 15
lo, hi = cp_interval(k, n)
say("  THE RATE, load-bearing denominator: %d/%d = %.3f" % (k, n, k / n))
say("      exact 95%% Clopper-Pearson: [%.3f, %.3f]" % (lo, hi))
must("the point estimate reproduces 0.333", round(k / n, 3), 0.333)
must("the interval reproduces the file's [0.118, 0.616]",
     [round(lo, 3), round(hi, 3)], [0.118, 0.616])
must("the interval CONTAINS the standing prior 0.500", lo < 0.5 < hi, True)
say("      SO (ii) DOES NOT FIRE ON THIS DENOMINATOR, AND THE FILE IS RIGHT")
say("      TO SAY SO: with n = 15 this record CANNOT DISTINGUISH 0.333 FROM")
say("      0.500.  THE PRIOR IS UNDERDETERMINED -- not refuted, not confirmed.")

# ------------------------------------------------------------------ B -----
say()
say("--- B. THE SENSITIVITY THE FILE DOES NOT REPORT ---")
say()
say("  THE JUDGMENT CALL: R273 names a brief, has 5 load-bearing citations,")
say("  and reports NO citation errors.  The file marks it AMBIGUOUS and")
say("  excludes it from numerator AND denominator.  R282 ALSO reports no")
say("  citation errors -- its two catches are the brief's own lemma and its")
say("  own size estimate -- and IS scored 0/3.")
say()
say("  THE FILE'S DISTINCTION IS DEFENSIBLE: R282's round demonstrably")
say("  EXAMINED citations (it typed two catches as own-derivation), while")
say("  R273 gives no signal either way, so 'no [CORR] item' there is absence")
say("  of REPORTING rather than evidence of zero.  BUT THE CALL MOVES THE")
say("  VERDICT, AND THE FILE DOES NOT SAY SO.  Tested:")
say()
scen = [
    ("as reported (R273 excluded)", 5, 15),
    ("R273 scored 0/5 (defensible alternative)", 5, 20),
    ("UNDETERMINED-KIND dropped from numerator", 4, 15),
    ("both adjustments", 4, 20),
]
flips = []
for name, kk, nn in scen:
    a, b = cp_interval(kk, nn)
    contains = a < 0.5 < b
    flips.append(contains)
    say("      %-42s %d/%-3d = %.3f  CI [%.3f, %.3f]  contains 0.5: %s"
        % (name, kk, nn, kk / nn, a, b, contains))
must("under R273-as-zero the interval EXCLUDES 0.500 (the verdict FLIPS)",
     flips[1], False)
must("the reported verdict is NOT robust to the R273 call",
     len(set(flips)) > 1, True)
say()
say("  *** THE CATCH.  THE VERDICT TURNS ON ONE AMBIGUITY CALL.  Scoring")
say("  R273 as 0/5 -- a reading the file itself applies to R282 -- gives")
say("  5/20 with an interval that EXCLUDES 0.500, and reading (ii)")
say("  MISCALIBRATED would fire.  The file's own choice is the one that")
say("  KEEPS the prior alive, so it errs AGAINST its own headline, which is")
say("  the right direction to err -- but an unreported sensitivity that")
say("  flips the registered verdict must be reported. ***")
say()
say("  AND THE REPAIR DOES NOT RESCUE THE PRIOR, WHICH IS THE POINT: both")
say("  readings agree the point estimate is BELOW the folklore (0.333 and")
say("  0.250), they disagree only on whether n is large enough to say so.")
say("  SO THE STRENGTHENED VERDICT IS: UNDETERMINED **AND FRAGILE** -- and")
say("  fragility on a denominator of 15-20 is itself the coverage finding")
say("  restated, not a separate defect.  (iii) IS THE OPERATIVE READING AND")
say("  IS UNAFFECTED: coverage is 23.8% against a registered 50%.")

# ------------------------------------------------------------------ C -----
say()
say("--- C. THE KIND CLASSIFICATIONS, SPOT-CHECKED ---")
say()
say("  INVERTED is the dominant kind (3 of 5 counted). It is also the kind")
say("  most likely to be mis-assigned, since it requires knowing what a row")
say("  REFUSES. Two are checked against banked text here:")


def anyrow(needle):
    return [cid for cid in L if needle in json.dumps(L[cid])]


hits_num = anyrow("COUNTING NUMEROLOGY")
must("R280's cited kill-phrase 'COUNTING NUMEROLOGY' exists in the corpus",
     len(hits_num) > 0, True, "(%d row(s))" % len(hits_num))
hits_vac = anyrow("VACUOUSLY TRUE")
must("R280's cited kill-phrase 'VACUOUSLY TRUE' exists in the corpus",
     len(hits_vac) > 0, True, "(%d row(s))" % len(hits_vac))
say()
say("  BOTH KILL-PHRASES ARE PRESENT IN BANKED TEXT, so the INVERTED calls")
say("  rest on rows that do say what the file says they say.  I did NOT")
say("  re-adjudicate R271's and R280's rounds from scratch -- the file's")
say("  KIND assignments are hand-adjudicated with their quotes printed, and")
say("  are overturnable by a reader without rerunning anything, which is the")
say("  right construction for a judgment column.")
say()
say("  ONE TYPING I WOULD SHARPEN.  'INVERTED' as defined -- CITED FOR WHAT")
say("  THE ROW REFUSES -- IS THE SAME FAILURE THE PROGRAM HAS BEEN CATCHING")
say("  UNDER ANOTHER NAME.  R295's item (a) cited R253 as banking a shared")
say("  irreducibility when R253 banks the picture INVERTED; R268's capstone")
say("  was 'refuted by a row it cited as support'.  SO INVERTED IS NOT A")
say("  NEW ERROR KIND -- IT IS THE COMMONEST ONE, AND THE AUTOPSY'S REAL")
say("  CONTRIBUTION ON THIS AXIS IS THAT IT IS THE MODAL KIND (3 of 5) AND")
say("  NOT MERELY A RECURRING ONE.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. THE SELF-CORRECTION, TYPED ---")
say()
say("  The file states: 'AND (ii) DOES NOT FIRE.  THIS IS A CORRECTION")
say("  AGAINST MY OWN FIRST DRAFT OF THIS FILE, WHICH ASSERTED THAT IT DID.'")
say("  THAT IS THE THIRD INSTANCE OF ONE RULE IN THREE ROUNDS, AND THE RULE")
say("  IS ALREADY BANKED (R297e, R269f): A PRE-REGISTRATION BINDS ITS")
say("  CRITERION, NOT ITS PROSE.")
say("    R293: the registered verdict printed beside the guarded one, with")
say("          the whole difference attributed to the degeneracy.")
say("    R297: the criterion fired while its prose was false; header frozen,")
say("          prose marked refuted.")
say("    R298: the draft conclusion asserted (ii); the interval refused it;")
say("          the assertion was replaced by the arithmetic.")
say("  AND MY OWN R296 IS A FOURTH: I asserted '>90% false positives' before")
say("  running and measured 78.8%.  FOUR INSTANCES, ONE BANKED RULE -- an")
say("  AUDIT of R269f, NOT a new rule, and I decline to mint one.")
say()
say("  WHAT IS WORTH SAYING IS THE SHAPE THEY SHARE: in all four the author")
say("  wrote the CONCLUSION before the COMPUTATION and the computation")
say("  refused it.  The pre-registration is what made that visible instead")
say("  of invisible -- WHICH IS THE MECHANISM WORKING, NOT FAILING.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. THE REGISTERED REMEDY ---")
say()
say("  The file's four items are cheap and correct, and item 1 is the one")
say("  that matters: COMMIT THE BRIEF.  Coverage 23.8% is not a sampling")
say("  problem, it is an ARTEFACT problem -- for 16 of 21 rounds the brief")
say("  exists only in a spawn message, so THE DENOMINATOR IS UNRECOVERABLE")
say("  AT ANY EFFORT.  That is R296's finding quantified: the ledger cannot")
say("  see where the error lives, and now we know it cannot see 76% of it.")
say()
say("  I ADD ONE ITEM THE FILE DOES NOT REGISTER, from section B: WHEN A")
say("  ROUND REPORTS NO CITATION ERRORS, SAY WHETHER IT LOOKED.  The whole")
say("  R273-vs-R282 ambiguity -- which flips this round's verdict -- is the")
say("  absence of one word.  'Citations checked, none wrong' and 'citations")
say("  not separately examined' are different records and cost the same.")

# ------------------------------------------------------------------ F -----
say()
say("--- F. GATES ---")
say()
say("  BIT-GAIN 0.0000.  A measurement of the program's own reporting")
say("  discipline supplies no constraint, bound or computation on harith.")
say("  METHOD LANE.  AND THE STANDING PRIOR IS NOT A CORPUS ROW: it has")
say("  never been banked, which is why it could drift -- the instrument")
say("  audits folklore, and folklore is what the ledger does not hold.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for x in OUT if x.strip().startswith("[CONSISTENT")
        or x.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
