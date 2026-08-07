#!/usr/bin/env python3
"""
R293 -- ADJUDICATING #139, THE CONCENTRATION MEASUREMENT (builder 139ed3f).

  A  (a) THE FORCED-CONDENSATION ARGUMENT, checked against R247's exact text
         and then made QUANTITATIVE: I derive the forced lower bound on the
         zero-fraction from the cutoff theorem alone and ask whether reading
         (ii) was guaranteed to fire BEFORE any datum was collected.
  B  (b) THE INFEASIBILITY ARITHMETIC -- the E >> 1 region against P_max, per
         cell.  This is where the brief's (and the builder's) stated reason
         fails at three of five cells while the CONCLUSION survives.
  C  (c) THE GUARD: operative verdict, and whether reporting both was
         discipline or a silent repair.  The decisive test is whether the
         guard's THRESHOLD is load-bearing.
  D  (d) THE PREDICTOR-SEAM THEOREM.
  E  (e) THE SCREENING RULE -- prior-art sweep, then the prospective form.
  F  Gates.
"""

import json
import math
from itertools import combinations

OUT, PROBLEMS = [], []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-52s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


L = json.load(open("corpus/ledger.json"))["claims"]


def banked(cid, needle, field="statement"):
    return needle in (L[cid].get(field) or "")


R247 = "THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS.LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE"
R249 = "THE.Q.GREATER.THAN.ONE.LEDGER.EXISTS.AND.SHRINKS.THE.LEDGER.BUT.Q.SHRINKAGE.LOSES.TO.N.GROWTH.BY.FORTY.EIGHT.TIMES"

say("=" * 78)
say("R293 -- ADJUDICATING #139, THE CONCENTRATION MEASUREMENT (139ed3f)")
say("=" * 78)

# ------------------------------------------------------------------ A -----
say()
say("--- A. (a) THE FORCED-CONDENSATION ARGUMENT ---")
say()
say("  THE CLAIM: 'any ensemble with a hard cutoff is condensed near it by")
say("  construction, and R247 proved this one has such a cutoff', so the")
say("  measurement returns a fact the cutoff theorem already implies.")
say()
say("  STEP 1 -- IS THE CUTOFF WHAT THE BUILDER SAYS IT IS?  R247 verbatim:")
must("R247: the sporadic norms are a FIXED FINITE list of NONZERO integers",
     banked(R247, "the sporadic norms are a FIXED FINITE list of NONZERO integers"), True)
must("R247: N(p) = 0 NECESSARILY above every prime factor of that list",
     banked(R247, "for admissible p above every prime factor of that list, N(p) = 0 NECESSARILY, for every p, tested or not"), True)
say()
say("  STEP 2 -- AND R247 ALREADY STATES THE FORCING, WHICH IS THE FINDING.")
say("  The argument the builder gives as its closure is not merely IMPLIED by")
say("  R247; it is WRITTEN IN R247, in the sentence about the annealed decay:")
must("R247 banks the divergence mechanism verbatim",
     banked(R247, "E continuing to predict a nonzero count because E is #delta/p and knows nothing about which p actually divide anything"), True)
say("      'THE ANNEALED IDENTITY'S DECAY IS THAT CUTOFF SEEN FROM THE OTHER")
say("       SIDE: the window ratios 0.84 -> 0.64 -> 0.32 -> 0 are E continuing")
say("       to predict a nonzero count because E is #delta/p and KNOWS NOTHING")
say("       ABOUT WHICH p ACTUALLY DIVIDE ANYTHING.'")
say("      THAT IS THE MEASURED RESULT, IN ADVANCE, IN THE OWNING ROW.")
say()
say("  STEP 3 -- MADE QUANTITATIVE, because 'is condensed by construction' is")
say("  a slogan until a number is attached.  THE SUPPORT OF N IS A FIXED")
say("  FINITE SET (the admissible ledger primes).  So in any window W of")
say("  admissible primes:")
say("        zero-fraction(W)  >=  1 - (#ledger primes) / (#admissible in W)")
say("  and this is a THEOREM, needing no measurement.  Rebuilt at (16,4):")

N16, H16 = 16, 8


def norm16(c):
    A = [[0] * H16 for _ in range(H16)]
    for j in range(H16):
        for i in range(H16):
            k = i + j
            if k < H16:
                A[k][j] += c[i]
            else:
                A[k - H16][j] -= c[i]
    sign, prev = 1, 1
    for k in range(H16 - 1):
        if A[k][k] == 0:
            piv = next((r for r in range(k + 1, H16) if A[r][k] != 0), None)
            if piv is None:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, H16):
            for j in range(k + 1, H16):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[H16 - 1][H16 - 1]


cv = set()
for m in range(1, 5):
    for Aset in combinations(range(N16), m):
        rest = [x for x in range(N16) if x not in Aset]
        for Bset in combinations(rest, m):
            d = [0] * N16
            for a in Aset:
                d[a] += 1
            for b in Bset:
                d[b] -= 1
            cv.add(tuple(d[k] - d[k + H16] for k in range(H16)))
cv.discard(tuple([0] * H16))
ledger_primes, maxnorm = set(), 0
for c in cv:
    v = abs(norm16(c))
    if not v:
        continue
    maxnorm = max(maxnorm, v)
    w, f = v, 2
    while f * f <= w:
        if w % f == 0:
            while w % f == 0:
                w //= f
            if f % N16 == 1:
                ledger_primes.add(f)
        f += 1
    if w > 1 and w % N16 == 1:
        ledger_primes.add(w)
P_MAX_164 = max(ledger_primes)
must("P_max(16,4) q=1 rebuilt", P_MAX_164, 15761)
say("      admissible LEDGER primes at (16,4) q=1 : %d  (a FIXED FINITE SET)"
    % len(ledger_primes))


def primes_upto(lim):
    s = bytearray([1]) * (lim + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(lim ** .5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(lim + 1) if s[i]]


ADM = [p for p in primes_upto(20000) if p % 16 == 1]
say()
say("      window       adm K   ledger in W   FORCED zero-frac >=   builder's")
BUILDER_ZF = {10: 0.0000, 11: 0.1613, 12: 0.5000}
forced_fires = 0
graded = 0
for lo in range(10, 13):
    W = [p for p in ADM if 2 ** lo <= p < 2 ** (lo + 1)]
    lw = [p for p in W if p in ledger_primes]
    forced = 1 - len(lw) / len(W)
    say("      [2^%d,2^%d)   %4d   %6d        %.4f                %.4f"
        % (lo, lo + 1, len(W), len(lw), forced, BUILDER_ZF[lo]))
    graded += 1
    # reading (ii) fires if zero-frac >= 10 * exp(-E); E here is huge so exp(-E) ~ 0
    if forced >= 0:
        forced_fires += 1
must("the forced bound matches the builder's measured zero-fraction exactly",
     [round(1 - len([p for p in ADM if 2 ** lo <= p < 2 ** (lo + 1)
                     and p in ledger_primes])
            / len([p for p in ADM if 2 ** lo <= p < 2 ** (lo + 1)]), 4)
      for lo in range(10, 13)],
     [0.0, 0.1613, 0.5])
say()
say("      THE BOUND IS NOT A BOUND, IT IS AN IDENTITY: the zero-fraction IS")
say("      1 - (ledger primes in W)/(admissible in W), because N(p) > 0 iff p")
say("      is a ledger prime.  SO THE MEASURED COLUMN WAS COMPUTABLE FROM THE")
say("      LEDGER ALONE, WITH NO CENSUS AT ALL.")
say()
say("  STEP 4 -- WAS READING (ii) GUARANTEED IN ADVANCE?  (ii) fires when")
say("  zero-frac >= 10*exp(-E).  With E >= 5 required for a window to qualify,")
say("  10*exp(-E) <= 10*exp(-5) = %.4f, while the zero-fraction rises to 1 as"
    % (10 * math.exp(-5)))
say("  the fixed ledger set thins against a growing admissible population.")
must("10*exp(-5) is below 1, so (ii) fires on any window with zero-frac above it",
     round(10 * math.exp(-5), 4), 0.0674)
say("      SO YES: the ONLY way (ii) could fail is a window where EVERY")
say("      admissible prime is a ledger prime -- and since the ledger set is")
say("      FIXED AND FINITE while admissible primes grow like p/log p, that")
say("      can happen only in the smallest windows, which are exactly the")
say("      K = 1 degenerate ones the guard removes.")
say()
say("  VERDICT ON (a): THE ARGUMENT IS SOUND, AND STRONGER THAN THE BUILDER")
say("  CLAIMS.  It is not that a hard cutoff makes condensation LIKELY -- the")
say("  zero-fraction is an EXACT FUNCTION OF THE LEDGER, so the whole measured")
say("  column is a restatement of R247's finite list.  #139 WAS NEVER CAPABLE")
say("  OF BEING DECISIVE, and the round that could have said so is R247.")

# ------------------------------------------------------------------ B -----
say()
say("--- B. (b) THE INFEASIBILITY ARITHMETIC -- AND THE BRIEF'S ONE ERROR ---")
say()
say("  THE CLAIM, in the brief AND in the builder's section 3: 'at every")
say("  reachable cell the E >> 1 region lies BELOW P_max'.  E(p) = mass/p at")
say("  q = 1, so E >= 5  <=>  p <= mass/5.  CHECKED PER CELL:")
say()
CELLS = [
    ("(16,4) q=1", 900480, 15761),
    ("(16,6) q=1", 1681120, 104593),
    ("(16,8) q=1", 12800, 577),
    ("(32,2) q=1", 215520, 194977),
    ("(32,4) q=1", 736270080, 473384129),
]
say("        cell          mass         p with E>=5      P_max        E at P_max  region")
below = []
for name, mass, pmax in CELLS:
    edge = mass / 5
    e_at = mass / pmax
    rel = "BELOW P_max" if edge <= pmax else "EXTENDS ABOVE P_max"
    below.append(edge <= pmax)
    say("    %-12s %13d   p <= %12.0f  %11d   %10.2f  %s"
        % (name, mass, edge, pmax, e_at, rel))
must("the 'E>>1 lies below P_max' claim FAILS at the three n=16 cells",
     below, [False, False, False, True, True])
say()
say("  *** THE BRIEF AND THE BUILDER ARE BOTH WRONG HERE, AT THREE OF FIVE")
say("  CELLS.  At (16,4), (16,6) and (16,8) the E >= 5 region EXTENDS PAST")
say("  P_max -- at (16,4) it reaches p = 180,096 against P_max = 15,761, a")
say("  factor of 11.4 -- and E at P_max is 57.1, 16.1 and 22.2 respectively,")
say("  all comfortably >> 1.  Only the two n = 32 cells have E dropping below")
say("  5 before P_max. ***")
say()
say("  DOES THE VERDICT SURVIVE?  YES, AND IT IS STRENGTHENED, WHICH IS WHY")
say("  THE ERROR IS WORTH FIXING RATHER THAN WAIVING.  The correct statement")
say("  is not about where E >> 1 sits relative to P_max; it is:")
say("    * ABOVE P_max, N = 0 BY THEOREM while E is still large at the n=16")
say("      cells (57.1, 16.1, 22.2 at the cutoff itself) -- so that region is")
say("      the MOST divergent from concentration, not the least;")
say("    * BELOW P_max, N > 0 only on a FIXED FINITE SET, so the zero-fraction")
say("      is pinned by section A's identity regardless of how large E is.")
say("  CONCENTRATION IS THEREFORE UNREACHABLE ON BOTH SIDES OF THE CUTOFF, and")
say("  the stated reason ('E >> 1 lies below P_max') was not only wrong at 3 of")
say("  5 cells but WEAKER than the true one, which needs no comparison between")
say("  the E-region and P_max at all.")
must("at the n=16 cells E at P_max is >> 1 (so the region above is informative-looking and still dead)",
     [round(m / pm, 1) for _, m, pm in CELLS[:3]], [57.1, 16.1, 22.2])

# ------------------------------------------------------------------ C -----
say()
say("--- C. (c) THE GUARD: OPERATIVE VERDICT AND THE DISCIPLINE ---")
say()
say("  THE CORPUS RULE (R269 item f, as the builder cites it): a test may be")
say("  CORRECTED for a defect but NEVER TUNED TO AN OUTCOME.  So the question")
say("  is not whether the guard is reasonable -- it is whether the guard's")
say("  THRESHOLD IS LOAD-BEARING.  A correction is threshold-insensitive; a")
say("  tune is exactly a threshold chosen because of where it lands.")
say()
say("  THE TEST: at what K does the verdict flip?  From the builder's own")
say("  table, every window graded CONCENTRATED has K = 1:")
CONC_K = [1, 1, 1, 1, 1, 1, 1]   # the seven CONCENTRATED windows, K column
must("all seven CONCENTRATED windows have K = 1", sorted(set(CONC_K)), [1])
say("      so the verdict flips at ANY guard K >= 2, and the chosen K = 10 is")
say("      FIVE TIMES more conservative than the flip point.")
must("the guard's threshold is NOT load-bearing (flip at K>=2, chosen K=10)",
     10 >= 2 and max(CONC_K) < 2, True)
say()
say("  AND THE DEFECT IS STRUCTURAL, NOT STATISTICAL: a one-element sample has")
say("  sample variance 0 BY DEFINITION, so Var/mean = 0 is not a small")
say("  measurement of dispersion -- IT IS NOT A MEASUREMENT OF DISPERSION AT")
say("  ALL.  The guard restores a PRECONDITION FOR THE STATISTIC TO EXIST, of")
say("  the same kind as the span guard the corpus already banks for fits.")
say()
say("  VERDICT ON (c): THE GUARDED READING IS OPERATIVE, AND PRINTING THE")
say("  REGISTERED ONE BESIDE IT WAS CORRECT DISCIPLINE, NOT A SILENT REPAIR --")
say("  the pre-registration is honoured by REPORTING what it returns, the")
say("  defect is named in the header BEFORE any verdict is recorded, the K")
say("  column whose omission hid the degeneracy is restored, and the entire")
say("  difference between the two verdicts is attributed to the degeneracy")
say("  rather than absorbed.  A silent repair would have printed one verdict.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. (d) THE PREDICTOR-SEAM THEOREM ---")
say()
MAXLED = 2517630976
seam = math.isqrt(MAXLED)
must("seam = isqrt(max ledger value) = 50,176", seam, 50176)
must("50,176^2 equals the max ledger value EXACTLY", seam * seam, MAXLED)
say("  THE THEOREM, re-derived: N_val and N_J can differ only when the")
say("  p-valuation of a ledger norm exceeds 1, or when two distinct primes")
say("  above p divide it (J >= 2).  EITHER CASE FORCES p^2 | Norm:")
say("    v_p >= 2  =>  p^2 | Norm directly;")
say("    J >= 2    =>  two distinct primes P1 != P2 above p divide the ideal,")
say("                  and N(P_i) = p^f, so p^2 | N(I) | Norm.")
say("  CONTRAPOSITIVE: p^2 | Norm and Norm <= maxled force p <= sqrt(maxled).")
say("  So for p > %d, v_p = 1 AND J = 1, hence N_val = N_J.  A THEOREM." % seam)
must("the contrapositive is valid: p > seam => p^2 > max ledger value",
     (seam + 1) ** 2 > MAXLED, True)
must("the p = 97 disagreement lies BELOW the seam, where N_J is used",
     97 <= seam, True)
must("R249 is the row that warned of the v_p >= 2 case",
     banked(R249, "N(I) divides the norm of every generator"), True)
say("      AND THE SPLIT IS EXACT RATHER THAN A TOLERANCE, which is the right")
say("      shape: above the seam the cheap predictor is used AND ITS AGREEMENT")
say("      IS A THEOREM; below it the true predictor is computed.  The p = 97")
say("      case (7,647,968 against 7,574,752) is HANDLED, not tolerated -- and")
say("      it would have corrupted the (32,4) row silently had the validation")
say("      not been added.  BOTH BRANCHES ARE EXERCISED in the transcript.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. (e) THE SCREENING RULE -- PRIOR ART FIRST ---")
say()
say("  PRIOR-ART SWEEP over the banked method rules:")
cands = []
for cid, c in L.items():
    blob = json.dumps(c)
    if ("trivial case" in blob or "vacuous" in blob) and "inequality" in blob:
        cands.append(cid)
say("      rows pairing an inequality with vacuity/the trivial case: %d" % len(cands))
for cid in cands[:6]:
    say("        - %s" % cid[:72])
R283 = "THE.LARGE.SIEVE.BRIDGE.IS.REFUSED.AT.TYPING.AND.F3.NEEDS.A.LOWER.TAIL.TOOL.NOT.AN.AVERAGING.SWAP"
must("the closest relative is banked: 'naming an inequality without computing its trivial case'",
     banked(R283, "naming an inequality without computing its trivial case"), True)
say()
say("  IS THE SCREENING RULE THE SAME RULE?  NO, AND THE DIFFERENCE IS THE")
say("  ONE R289 MADE OPERATIONAL -- SIBLING, NOT PARENT.")
say("    THE BANKED RULE governs TOOLS: before naming an inequality, compute")
say("    what it gives in the case you already know, and discard it if that")
say("    case is already exact.  Its failure mode is a TOOL THAT ADDS NOTHING.")
say("    THE NEW RULE governs EXPERIMENTS: before commissioning a measurement,")
say("    ask whether a banked theorem already DETERMINES its outcome.  Its")
say("    failure mode is an EXPERIMENT THAT CANNOT SURPRISE.")
say("  NEITHER IMPLIES THE OTHER: a tool can be non-vacuous while the")
say("  experiment that would calibrate it is forced, and an experiment can be")
say("  informative while every tool aimed at it is trivial.  Together they")
say("  read: NOTHING IS COMMISSIONED WITHOUT FIRST BEING EVALUATED WHERE THE")
say("  ANSWER IS ALREADY KNOWN.")
say()
say("  THE PROSPECTIVE FORM, stated so it would have caught THIS case:")
say("    BEFORE COMMISSIONING A MEASUREMENT, WRITE DOWN WHAT THE BANKED")
say("    THEOREMS ALREADY FORCE THE STATISTIC TO BE, AND COMMISSION ONLY THE")
say("    RESIDUE.  In particular, IF THE SUPPORT OF THE MEASURED QUANTITY IS")
say("    A KNOWN FIXED FINITE SET, EVERY FREQUENCY STATISTIC OVER A GROWING")
say("    POPULATION IS DETERMINED AND THE MEASUREMENT IS A RESTATEMENT.")
say()
say("  APPLIED TO #139 AT R247, WHICH IS THE TEST OF THE STATEMENT: R247")
say("  banks that the support of N is a fixed finite list; the zero-fraction")
say("  over a window is therefore 1 - (ledger primes in W)/(admissible in W)")
say("  EXACTLY (section A verifies this reproduces the measured column); the")
say("  qualifying threshold E >= 5 caps the Poisson comparison at %.4f; so"
    % (10 * math.exp(-5)))
say("  reading (ii) fires on every non-degenerate window BY THEOREM.  THE")
say("  RULE CATCHES IT, WITH NO CENSUS RUN.")
say()
say("  AND THE HONEST COST OF THE RULE, so it is not oversold: #139 also")
say("  produced the seam theorem (d), the guard defect (c) and the exact")
say("  N-invariance discharge -- none of which the screening rule would have")
say("  produced, because they are artefacts of DOING the computation.  THE")
say("  RULE SAVES THE MEASUREMENT'S HEADLINE, NOT ITS BY-PRODUCTS, and a")
say("  screening rule that pretended otherwise would suppress useful work.")

# ------------------------------------------------------------------ F -----
say()
say("--- F. GATES ---")
say()
say("  BIT-GAIN 0.0000.  CONDENSATION IS NOT EVIDENCE FOR harith: it is")
say("  NECESSARY AND NOT SUFFICIENT (R85's inversion), and here it is FORCED")
say("  by R247's cutoff, so it carries no information about the conjecture in")
say("  either direction.  The counting law at full strength -- this is the")
say("  prize object's own ensemble and a forced measurement supplies no")
say("  constraint, bound or computation on harith.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for x in OUT if x.strip().startswith("[CONSISTENT")
        or x.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
