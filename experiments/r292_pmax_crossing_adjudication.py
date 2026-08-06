#!/usr/bin/env python3
"""
R292 -- ADJUDICATING THE P_max CROSSING (builder commit 15997ea,
experiments/pmax_crossing.py + _out.txt).

Sections
  A  THE GATE, re-derived not accepted: the eight banked P_max, the five field
     primes, and the admissibility column.
  B  (a) THE CROSSING VERDICT, and the design rule typed at its honest grade.
  C  (b) MERSENNE31, the structural result -- v2(p-1) = 1 and what that means.
  D  (c) THE FRONTIER, TWO-DIMENSIONAL.  I re-derive BOTH columns from their
     definitions, which is where MY OWN pre-check error surfaces and is
     corrected in public.  Then: does any banked row assume the 1-D picture?
  E  (d) THE (128,2) q=1 GAP -- R281's bound against Goldilocks, and whether
     the builder's refusal to substitute a fit was right under R287.
  F  Gates.
"""

import json
import math
from itertools import combinations

OUT = []
PROBLEMS = []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-54s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


L = json.load(open("corpus/ledger.json"))["claims"]


def banked(cid, needle, field="statement"):
    return needle in (L[cid].get(field) or "")


R247 = "THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS.LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE"
R249 = "THE.Q.GREATER.THAN.ONE.LEDGER.EXISTS.AND.SHRINKS.THE.LEDGER.BUT.Q.SHRINKAGE.LOSES.TO.N.GROWTH.BY.FORTY.EIGHT.TIMES"
R275 = "THE.32.4.Q4.LEDGER.IS.DEAD.EXHAUSTED.BY.FULL.PASS.AND.THE.DEATH.PROPAGATES.TO.EVERY.Q.ABOVE.FOUR"
R281 = "THE.CLIFF.GAP.RELATION.IS.MONOTONE.WITH.A.KNEE.AND.DESCRIPTIVE.AND.THE.Q1.TOP.IS.BOUNDED.BY.FOUR.T.TO.THE.HALF.PHI"
R287 = "THE.DISTINCT.VALUE.COUNT.IS.A.POWER.OF.THE.PAIR.COUNT.SO.THE.MULTIPLICITY.MECHANISM.CANNOT.CLOSE.THE.PRIZE.GAP"

say("=" * 78)
say("R292 -- ADJUDICATING THE P_max CROSSING (builder 15997ea)")
say("=" * 78)

# ------------------------------------------------------------------ A -----
say()
say("--- A. THE GATE, RE-DERIVED ---")
say()

PRIMES = {
    "BabyBear":   15 * 2 ** 27 + 1,
    "Mersenne31": 2 ** 31 - 1,
    "Goldilocks": 2 ** 64 - 2 ** 32 + 1,
    "BN254-Fr":   21888242871839275222246405745257275088548364400416034343698204186575808495617,
    "Stark252":   2 ** 251 + 17 * 2 ** 192 + 1,
}


def is_prime(m):
    if m < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for q in small:
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in small:
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def v2(m):
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


say("  The five field primes, values RE-DERIVED from their standard forms:")
for name, p in PRIMES.items():
    say("    %-12s = %-8s bits %6.2f   v2(p-1) = %3d   prime %s"
        % (name, "", math.log2(p), v2(p - 1), is_prime(p)))
must("all five field constants are prime",
     all(is_prime(p) for p in PRIMES.values()), True)
must("BabyBear = 15*2^27+1 matches the builder's 2,013,265,921",
     PRIMES["BabyBear"], 2013265921)
must("Goldilocks = 2^64-2^32+1 matches the builder's value",
     PRIMES["Goldilocks"], 18446744069414584321)
must("v2(p-1): BabyBear 27, Mersenne31 1, Goldilocks 32",
     [v2(PRIMES[k] - 1) for k in ("BabyBear", "Mersenne31", "Goldilocks")],
     [27, 1, 32])

# the banked P_max values, checked against the rows that own them
say()
say("  THE BANKED P_max VALUES, checked against the OWNING ROWS (not the")
say("  builder's restatement of them):")
must("R249 owns P_max(32,4) q=1 = 473,384,129",
     banked(R249, "P_max(32,4) = 473,384,129"), True)
must("R247 owns P_max(16,8) q=1 = 577", banked(R247, "P_max(16,8) = 577"), True)
must("R249 owns P_max(16,4) q=2 = 577 and (16,6) q=2 = 4,049",
     banked(R249, "P_max(16,4,q=2) = 577 and P_max(16,6,q=2) = 4,049"), True)
must("R275 owns the cited (32,4) q=2 = 665,857 and q=3 = 257",
     banked(R275, "P_max(32,4,q=2) = 665,857 EXACT") and
     banked(R275, "P_max(32,4,q=3) = 257 EXACT"), True)
must("R247 owns the cutoff theorem the whole file rests on",
     banked(R247, "the sporadic norms are a FIXED FINITE list of NONZERO integers"), True)

# an independent rebuild of one banked P_max, from scratch
say()
say("  ONE VALUE REBUILT FROM SCRATCH rather than cited, so the gate is not")
say("  a chain of restatements: P_max(16,4) q=1.")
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


cvecs = set()
for m in range(1, 5):
    for Aset in combinations(range(N16), m):
        rest = [x for x in range(N16) if x not in Aset]
        for Bset in combinations(rest, m):
            d = [0] * N16
            for a in Aset:
                d[a] += 1
            for b in Bset:
                d[b] -= 1
            cvecs.add(tuple(d[k] - d[k + H16] for k in range(H16)))
cvecs.discard(tuple([0] * H16))
adm_factors = set()
for c in cvecs:
    v = abs(norm16(c))
    if not v:
        continue
    w, f = v, 2
    while f * f <= w:
        if w % f == 0:
            while w % f == 0:
                w //= f
            if f % N16 == 1:
                adm_factors.add(f)
        f += 1
    if w > 1 and w % N16 == 1:
        adm_factors.add(w)
must("P_max(16,4) q=1 rebuilt from scratch", max(adm_factors), 15761)

# ------------------------------------------------------------------ B -----
say()
say("--- B. (a) THE CROSSING VERDICT AND THE DESIGN RULE ---")
say()
TABLE = [  # (n, t, q, P_max)  -- the builder's exact column, checked below
    (8, 2, 1, 17), (8, 3, 1, 17), (16, 2, 1, 337), (16, 3, 1, 4049),
    (16, 3, 2, 97), (16, 4, 1, 15761), (16, 4, 2, 577), (16, 4, 3, 17),
    (16, 5, 1, 43793), (16, 5, 2, 1409), (16, 5, 3, 17), (16, 6, 1, 104593),
    (16, 6, 2, 4049), (16, 6, 3, 17), (16, 6, 4, 17), (16, 7, 1, 205553),
    (16, 7, 2, 881), (16, 8, 1, 577), (16, 8, 2, 17), (32, 2, 1, 194977),
    (32, 3, 1, 14394433), (32, 4, 1, 473384129), (64, 2, 1, 76293591169),
    (32, 4, 2, 665857), (32, 4, 3, 257),
]
must("the table has 25 alive cells", len(TABLE), 25)
lgmax = max(math.log2(p) for *_, p in TABLE)
must("largest measured log2 P_max is (64,2) q=1 at 36.15",
     round(lgmax, 2), 36.15)

crossed = {}
for name, p in PRIMES.items():
    below = []
    na = 0
    for (n, t, q, pm) in TABLE:
        if v2(p - 1) < int(math.log2(n)):
            na += 1
            continue
        if p <= pm:
            below.append((n, t, q))
    crossed[name] = (below, na)
    say("    %-12s BELOW %d  n/a %d  %s"
        % (name, len(below), na, below if below else ""))
must("BabyBear is crossed at exactly one cell, (64,2) q=1",
     crossed["BabyBear"][0], [(64, 2, 1)])
must("Mersenne31 is n/a at ALL 25 cells", crossed["Mersenne31"][1], 25)
must("Goldilocks / BN254 / Stark252 are never crossed",
     [len(crossed[k][0]) for k in ("Goldilocks", "BN254-Fr", "Stark252")],
     [0, 0, 0])
say()
say("  VERDICT (i) IS GRANTED, and the builder's own characterisation of its")
say("  narrowness is CONFIRMED rather than accepted: (64,2) q=1 is the")
say("  LARGEST cell in the table, so the crossing sits AT the computable")
say("  frontier, not inside it -- 24 of 25 cells are ABOVE and the 25th is")
say("  the last one reachable.  The unconditional regime does not run out")
say("  early; it runs out exactly where enumeration does.")
say()
say("  THE DESIGN RULE, TYPED.  NOT 'the gap is a theorem below prime P'.")
say("  The honest form is FOR CELLS WHERE THE LEDGER IS COMPUTABLE, THE GAP")
say("  IS A THEOREM -- because P_max is READ OFF AN ENUMERATED LEDGER, so")
say("  every instance of the rule carries an exponential precomputation.")
say("  AND WHICH CONSTRAINT BINDS IS PER-PRIME, WHICH IS THE USEFUL PART:")
say("    BabyBear   : THE PRIME BINDS  (overtaken inside the computable range)")
say("    Goldilocks : COMPUTABILITY BINDS (every enumerable cell already ABOVE)")
say("    BN254-Fr   : COMPUTABILITY BINDS")
say("    Stark252   : COMPUTABILITY BINDS")
say("    Mersenne31 : NEITHER -- inadmissible (section C)")
binds_prime = [k for k in PRIMES if crossed[k][0]]
must("exactly one prime is bound by the PRIME rather than computability",
     binds_prime, ["BabyBear"])

# ------------------------------------------------------------------ C -----
say()
say("--- C. (b) MERSENNE31 -- THE STRUCTURAL RESULT ---")
say()
m31 = PRIMES["Mersenne31"]
must("2^31-1 = 3 mod 4", m31 % 4, 3)
must("v2(2^31-2) = 1", v2(m31 - 1), 1)
say("      2^31 - 2 = 2 * %d, and the cofactor is odd." % ((m31 - 1) // 2))
say("      So (Z/p)^* has 2-Sylow of order 2: the ONLY 2-power root of unity")
say("      in F_{2^31-1} beyond 1 is -1, and mu_n exists only for n <= 2.")
must("mu_n exists in F_{2^31-1} only for n <= 2",
     [n for n in (2, 4, 8, 16, 32) if (m31 - 1) % n == 0], [2])
say()
say("  THE TYPING, AND THE WORD THAT MATTERS.  The builder marks these cells")
say("  n/a and says explicitly they are NOT 'safe'.  THAT IS CORRECT AND IT")
say("  IS THE ROUND'S CLEANEST DISTINCTION: 'safe' would mean the census is")
say("  EMPTY; the truth is the census DOES NOT EXIST, because admissibility")
say("  is the precondition for the question, not an answer to it.  A cell")
say("  where the question is ill-posed cannot be scored on the same axis as")
say("  one where it is posed and answered.")
say()
say("  ROW 1 (IN-MODEL): admissibility p = 1 mod n is R212d's banked")
say("  precondition; at v2(p-1) = 1 no cell of this crystal exists at all.")
say("  ROW 2 (OWN KNOWLEDGE, FENCED): a field whose multiplicative group has")
say("  no large 2-power subgroup cannot host a radix-2 FFT/FRI domain, which")
say("  is why constructions over such primes use a different group -- the")
say("  circle-group route.  THIS ROUND MAKES NO CLAIM ABOUT ANY DEPLOYED")
say("  SYSTEM; the in-model half is a theorem and the deployment half is")
say("  context.  The two rows agree that the object is ABSENT, for the same")
say("  arithmetic reason, and neither is evidence for the other.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. (c) THE FRONTIER IS TWO-DIMENSIONAL -- AND MY OWN PRE-CHECK WAS")
say("           WRONG, WHICH IS CORRECTED HERE IN PUBLIC ---")
say()
say("  THE BUILDER'S DEFINITION, stated in its own table header: 'ordered")
say("  pairs of DISJOINT t-subsets', i.e. C(n,t) * C(n-t,t).  RE-DERIVED:")
for (n, t) in [(8, 2), (16, 4), (32, 4), (64, 2), (64, 3), (128, 2)]:
    op = math.comb(n, t) * math.comb(n - t, t)
    say("    (%3d,%d): C(n,t)C(n-t,t) = %15d = 2^%6.2f   phi(n) = %3d"
        % (n, t, op, math.log2(op), n // 2))
must("(32,4) disjoint-ordered pairs = the builder's 736,281,000",
     math.comb(32, 4) * math.comb(28, 4), 736281000)
must("(128,2) disjoint-ordered pairs = the builder's 64,008,000",
     math.comb(128, 2) * math.comb(126, 2), 64008000)
must("the builder's alternate formula C(128,4)*C(4,2) is the SAME number",
     math.comb(128, 4) * math.comb(4, 2), 64008000)
must("(16,4) = 900,900, and the banked sporadic mass 900,480 is 420 fewer",
     [math.comb(16, 4) * math.comb(12, 4),
      math.comb(16, 4) * math.comb(12, 4) - 900480], [900900, 420])
must("R249 owns the 900,480 sporadic pair mass",
     banked(R249, "recovering pair mass 900,480"), True)
R284 = "THE.ANNEALED.OVERCOUNT.IS.THE.PAIR.TO.VALUE.MULTIPLICITY.AND.THE.MISSING.OBSTRUCTION.IS.A.BOUND.ON.V"
must("MY OWN R284 ROW banks the definition verbatim: 'ordered disjoint pairs'",
     banked(R284, "900,900 ordered disjoint pairs while the ledger excludes the 420 block pairs of norm exactly 0", "note"), True)
say()
say("  *** THE CORRECTION.  In my pre-check last turn I reported that the")
say("  builder's two frontier figures were 'quoted in different units' and")
say("  gave 2^25.98 and 2^30.27 against its 2^25.93 and 2^29.46.  THAT WAS")
say("  MY ERROR, NOT THE BUILDER'S.  I computed C(n,t)^2 -- ordered pairs of")
say("  ARBITRARY t-subsets -- while the builder computes C(n,t)C(n-t,t),")
say("  ordered pairs of DISJOINT ones, which is the BANKED definition (it")
say("  reproduces 900,900 = 900,480 sporadic + 420 block at (16,4)).  The")
say("  builder's two figures are in the SAME units as each other and as the")
say("  corpus.  I flagged a builder error where there was a definitional")
say("  mismatch of my own making -- AND THE DEFINITION IS BANKED IN MY OWN")
say("  R284 ROW, which reads '900,900 ORDERED DISJOINT PAIRS while the ledger")
say("  excludes the 420 block pairs of norm exactly 0'.  So the row that")
say("  would have prevented the error is one I wrote. ***")
mine_gap = math.log2(math.comb(32, 4) ** 2) - math.log2(math.comb(128, 2) ** 2)
theirs_gap = (math.log2(math.comb(32, 4) * math.comb(28, 4))
              - math.log2(math.comb(128, 2) * math.comb(126, 2)))
say("      The DIRECTION and the CONCLUSION are identical either way:")
say("        builder's definition : gap = %.2f bits" % theirs_gap)
say("        my (wrong) definition: gap = %.2f bits" % mine_gap)
must("both definitions agree that (128,2) has FEWER pairs than (32,4)",
     [theirs_gap > 0, mine_gap > 0], [True, True])
say("      SO THE BUILDER'S ARGUMENT SURVIVES UNTOUCHED and I overstated it")
say("      by 0.76 bits in its favour.  R289's rule is what caught this --")
say("      I said I would re-derive from definitions rather than inherit, and")
say("      doing so refuted my own figure, not the one I was checking.")
say()
say("  THE SUBSTANTIVE POINT IS GRANTED AND IS THE ROUND'S DURABLE ITEM:")
say("  (128,2) has 3.53 bits FEWER pairs than a cell that WAS enumerated, so")
say("  the pair count cannot be why it is missing.  What differs is phi(n):")
say("  64 coordinates against 16, a FOURFOLD field degree.  THE COMPUTABLE")
say("  FRONTIER HAS TWO AXES -- PAIR COUNT AND FIELD DEGREE -- and the")
say("  program has only ever plotted the first.")
say()
say("  DOES ANY BANKED ROW ASSUME THE ONE-DIMENSIONAL PICTURE?  Swept:")
needles = ["ordered pairs", "pair count", "pair mass", "enumerat"]
hits = []
for cid, c in L.items():
    blob = json.dumps(c)
    if any(nd in blob for nd in needles):
        hits.append(cid)
say("      rows mentioning pair counts / enumeration: %d" % len(hits))
one_d = [cid for cid in hits
         if ("computational handle" in json.dumps(L[cid])
             or "no computational handle" in json.dumps(L[cid]))]
for cid in one_d:
    say("      -> %s" % cid[:74])
must("R247's own cost sentence is pair-count-only (the 1-D instance)",
     banked(R247, "the prize orbit count is about 2^1109482/2n with norms of ~10^7 bits, so no computational handle follows"), True)
say("      R247's sentence names BOTH the orbit count AND the norm SIZE")
say("      ('norms of ~10^7 bits'), so it is ALREADY two-dimensional in")
say("      substance -- the size axis is the field-degree axis seen through")
say("      the norm.  NO BANKED ROW ASSERTS A ONE-DIMENSIONAL FRONTIER, so")
say("      NOTHING NEEDS CORRECTING; what is missing is that no row STATES")
say("      the two axes as a frontier.  That is a MINT, not a repair.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. (d) THE (128,2) q=1 GAP: COST, SIGNIFICANCE, AND THE REFUSAL ---")
say()
n_, t_ = 128, 2
bound_bits = (n_ / 4) * math.log2(4 * t_)
must("R281's theorem bound at (128,2) q=1 is (n/4)log2(4t) = 96 bits",
     round(bound_bits, 2), 96.0)
must("96 bits EXCEEDS Goldilocks' 64, so the theorem does NOT certify",
     bound_bits > math.log2(PRIMES["Goldilocks"]), True,
     "(96.00 > 64.00)")
say("      So at the ONE cell that would settle the Goldilocks crossing, the")
say("      only citable prediction in the file is 32 bits too weak, and ONLY")
say("      AN EXACT ENUMERATION WOULD DECIDE IT.")
say()
say("      THE THEOREM BOUND IS CHECKED AT EVERY q=1 CELL, not just quoted:")
viol = 0
for (n, t, q, pm) in TABLE:
    if q != 1:
        continue
    if math.log2(pm) > (n / 4) * math.log2(4 * t) + 1e-9:
        viol += 1
must("R281's bound is satisfied at every measured q=1 cell", viol, 0)
must("R281's row is the owner of the (4t)^{phi/2} budget",
     "(4t)" in (L[R281].get("statement") or "")
     or "4t" in (L[R281].get("statement") or ""), True)
say()
say("      THE REFUSAL IS CORRECT UNDER R287, AND FOR THE STRONGER OF THE TWO")
say("      AVAILABLE REASONS.  The weak reason is the banked rule that an")
say("      extrapolated fit is not a bound.  THE STRONG REASON IS THAT THE")
say("      FIT WOULD HAVE POINTED THE WRONG WAY AND LOOKED DECISIVE: the")
say("      q=1 fit gives slope 0.5592 bits per unit n, so at n = 128 it")
q1 = [(n, t, pm) for (n, t, q, pm) in TABLE if q == 1]
xs = [n for n, t, pm in q1]
ys = [math.log2(pm) for n, t, pm in q1]
mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
icept = my - slope * mx
pred128 = slope * 128 + icept
resid = max(abs(slope * x + icept - y) for x, y in zip(xs, ys))
say("      predicts log2 P_max(128,*) ~ %.1f bits -- ABOVE Goldilocks' 64 --" % pred128)
say("      which would read as 'Goldilocks is crossed at n = 128' from a fit")
say("      whose max residual is %.2f bits, i.e. NOT USABLE by its own grade." % resid)
must("the q=1 fit slope reproduces the builder's 0.5592", round(slope, 4), 0.5592)
must("the fit's max residual reproduces the builder's 7.33", round(resid, 2), 7.33)
must("the fit would have predicted a CROSSING at n=128 (and must not be used)",
     pred128 > math.log2(PRIMES["Goldilocks"]), True,
     "(%.1f > 64.0)" % pred128)
say("      A FIT THAT WOULD HAVE CHANGED THE HEADLINE VERDICT IS EXACTLY THE")
say("      ONE R287's RULE EXISTS TO SUPPRESS.  The builder refused it and")
say("      named the cost instead.  CONFIRMED CORRECT, and the round records")
say("      the counterfactual so the refusal's value is visible rather than")
say("      taken on trust.")

# ------------------------------------------------------------------ F -----
say()
say("--- F. GATES ---")
say()
say("  BIT-GAIN 0.0000.  A measurement of how far a banked theorem's regime")
say("  extends supplies no constraint, bound or computation on harith: R247's")
say("  cutoff was already banked VACUOUS AT THE PRIZE by ten million bits,")
say("  and locating its edge among small cells does not move that.  The")
say("  counting law applies at full strength -- this is prize-lane.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for x in OUT if x.strip().startswith("[CONSISTENT")
        or x.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
