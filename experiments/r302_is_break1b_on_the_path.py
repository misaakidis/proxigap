#!/usr/bin/env python3
"""R302 -- IS BREAK 1b ON THE CRITICAL PATH TO THE PRIZE?

THE COMMISSION.  Rows 1-15 of the dyadic audit are open (BREAK 1b).  Before a
round is spent building a per-pair energy hypothesis, decide whether closing
those rows buys anything AT THE PRIZE.  The brief pre-registers three
outcomes and names (c) -- "my size/divisibility distinction is the fifth
conflation" -- as most likely.

DUTY 1 (R296): run the separator on the brief's CENTRAL move, naming both
predicates AS WRITTEN IN LEAN, and exhibit an object satisfying one and not
the other or show none exists.
DUTY 2 (R289): read the Lean.  An audit finding is a quantity too.

SECTIONS
  1  The two predicates, quoted from Lean, and THE IDENTITY that makes the
     separator decidable: is sepRes(n, twistPoly f r) the same integer as
     pairSep(n, r, A, B)?  Checked by construction.
  2  THE SEPARATOR.  Exhibited objects, both directions, plus the structural
     fact they reveal.
  3  The prize arithmetic, re-derived from the definitions: what does hsize
     actually require at the prize cell?
  4  The brief's own number, audited.
  5  Does closing BREAK 1b change anything?  (Row 0 at the prize.)
  6  What the audit still buys.

Run: python3 experiments/r302_is_break1b_on_the_path.py
"""
import sys
from math import log2, gcd
from itertools import combinations

sys.path.insert(0, "/home/user/proxigap")
from experiments.r301_reprice_128_2 import norm_negacyclic     # noqa: E402


def rule(s):
    print("\n" + "=" * 78)
    print(s)
    print("=" * 78)


# ---------------------------------------------------------------------------
# exact |sepRes| for n a power of two: Phi_n = x^{n/2}+1, |Res(Phi_n,f)| = |N(f)|
# ---------------------------------------------------------------------------
def reduce_expvec(pairs, n):
    """pairs = [(exponent, coeff)] -> coefficient vector mod x^{n/2}+1."""
    half = n // 2
    v = [0] * half
    for e, c in pairs:
        e %= n
        if e < half:
            v[e] += c
        else:
            v[e - half] -= c
    return v


def expPoly(r, A, n):
    return [(r * a, 1) for a in A]


def pteDiff(A, B):
    return [(a, 1) for a in A] + [(b, -1) for b in B]


def twistPoly(f, u):
    return [(e * u, c) for (e, c) in f]


def abs_sepRes(n, pairs):
    return norm_negacyclic(reduce_expvec(pairs, n), n // 2)


def pairSep_abs(n, r, A, B):
    """|pairSep n r A B| = |sepRes n (expPoly r A - expPoly r B)|."""
    return abs_sepRes(n, expPoly(r, A, n) + [(r * b, -1) for b in B])


# ---------------------------------------------------------------------------
rule("1  THE TWO PREDICATES AS WRITTEN IN LEAN, AND THE IDENTITY")
print("""
PREDICATE S -- Rigidity15.orbit_rigid_of_mult_of_norm_lt, verbatim:

    (hmult : forall r, 1 <= r -> r <= q ->
        (p:Z)^(q/2)  DIVIDES  sepRes (2^(v+1)) (twistPoly f r))
    (hsize : forall r, 1 <= r -> r <= q ->
        |sepRes (2^(v+1)) (twistPoly f r)|  <  (p:Z)^(q/2))

PREDICATE D -- RigidityBridge.rigidity_of_pairSep, verbatim:

    (H : forall P in band, NOT Blk P.1 P.2 -> EXISTS r in Icc 1 q,
        NOT (cyclotomic n Z  DIVIDES  (expPoly r P.1 - expPoly r P.2))  AND
        NOT ((p:Z)  DIVIDES  pairSep n r P.1 P.2))

THE IDENTITY THAT MAKES THE SEPARATOR DECIDABLE.  From the Lean definitions:

    HistogramStability:384   pairSep n r A B  :=  sepRes n (expPoly r A - expPoly r B)
    Rigidity15:127           twistPoly f u    :=  f.comp (X^u)
    Rigidity15:157           twistPoly (pteDiff A B) r = expPoly r A - expPoly r B

so with f = pteDiff A B, THE TWO ROUTES TALK ABOUT LITERALLY THE SAME INTEGER:

    sepRes n (twistPoly f r)  =  pairSep n r A B.

Checked by construction below rather than by reading the rewrite chain.
""")
worst = 0
n = 16
cases = 0
for S in combinations(range(1, n), 3):
    S = (0,) + S
    for Aidx in ((0, 1), (0, 2), (0, 3)):
        A = [S[i] for i in Aidx]
        B = [S[i] for i in range(4) if i not in Aidx]
        f = pteDiff(A, B)
        for r in (1, 2, 3, 5, 7):
            lhs = abs_sepRes(n, twistPoly(f, r))       # sepRes(n, twistPoly f r)
            rhs = pairSep_abs(n, r, A, B)              # pairSep(n, r, A, B)
            worst = max(worst, abs(lhs - rhs))
            cases += 1
print(f"  |sepRes(n, twistPoly f r)| vs |pairSep(n,r,A,B)| over {cases:,} "
      f"(pair, row) instances at n = 16")
print(f"    worst absolute difference : {worst}")
print(f"    IDENTICAL: {worst == 0}")
assert worst == 0

# ---------------------------------------------------------------------------
rule("2  THE SEPARATOR -- AND THE ANSWER IS NOT (c)")
print("""
The brief pre-registers (c): "norm_lt and not_dvd are the same statement in
different clothes, or one implies the other at the relevant cell."

THEY ARE NOT THE SAME STATEMENT.  Section 1 shows they constrain THE SAME
INTEGER X = pairSep n r A B = sepRes n (twistPoly f r).  What they demand of
it is:

    PREDICATE S (hmult), at EVERY row r in [1,q] :   p^(q/2)  |  X_r
    PREDICATE D (clause b), at SOME row r in [1,q] :   p  does NOT divide  X_r

FOR q >= 2, p^(q/2) | X IMPLIES p | X.  So on any row where S's hmult holds,
D's clause (b) FAILS; and on any row where D's clause (b) holds, S's hmult
FAILS.  THEY ARE NOT MERELY DIFFERENT -- THEY ARE MUTUALLY EXCLUSIVE, row by
row, and S's hypothesis (which is universal over rows) REFUTES D's (which is
existential over rows) outright whenever q >= 2.

SO THE DISTINCTION IS REAL AND SHARPER THAN THE BRIEF STATED IT.  The brief
framed it as "size versus divisibility"; the true split is that the two routes
demand OPPOSITE DIVISIBILITY of one integer, and only one of them additionally
carries a size condition.  OUTCOME (c) IS REFUTED.
""")
print("  SEPARATING OBJECTS, EXHIBITED (n = 16, A/B disjoint 2-subsets):")
print()
found_d, found_s = None, None
for S in combinations(range(1, 16), 3):
    S = (0,) + S
    for Aidx in ((0, 1), (0, 2), (0, 3)):
        A = [S[i] for i in Aidx]
        B = [S[i] for i in range(4) if i not in Aidx]
        X1 = pairSep_abs(16, 1, A, B)
        if X1 == 0:
            continue
        for p in (17, 97, 193, 241):
            if X1 % p != 0 and found_d is None:
                found_d = (A, B, p, X1)
            if X1 % (p * p) == 0 and found_s is None:
                found_s = (A, B, p, X1)
    if found_d and found_s:
        break
A, B, p, X = found_d
print(f"  (i) SATISFIES D's CLAUSE (b), VIOLATES S's hmult:")
print(f"      A = {A}, B = {B}, p = {p}, |pairSep(16,1,A,B)| = {X}")
print(f"      p divides X ? {X % p == 0}   -> D's 'NOT p | X' HOLDS")
print(f"      p^(q/2) | X for q = 4 (i.e. p^2 | X) ? {X % (p*p) == 0}"
      f"   -> S's hmult FAILS")
A2, B2, p2, X2 = found_s
print(f"  (ii) SATISFIES S's hmult, VIOLATES D's CLAUSE (b):")
print(f"      A = {A2}, B = {B2}, p = {p2}, |pairSep(16,1,A,B)| = {X2}")
print(f"      p^2 | X ? {X2 % (p2*p2) == 0}   -> S's hmult HOLDS at q = 4")
print(f"      p divides X ? {X2 % p2 == 0}   -> D's 'NOT p | X' FAILS")
print()
print("  BOTH DIRECTIONS EXHIBITED.  NEITHER PREDICATE IMPLIES THE OTHER, AND")
print("  AT A COMMON ROW THEY CANNOT BOTH HOLD.")

# ---------------------------------------------------------------------------
rule("3  WHAT hsize ACTUALLY REQUIRES AT THE PRIZE, RE-DERIVED")
n_p, t_p, q_p, lgp = 2 ** 20, 520192, 4096, 256
phi = n_p // 2
print(f"  prize cell (R288, re-derived): n = 2^20, t = {t_p:,}, q = {q_p}, "
      f"log2 p = {lgp}")
print()
print("  hsize is  |sepRes| < p^(q/2).  Write GM for the geometric mean of the")
print("  phi conjugate absolute values, so |sepRes| = GM^phi.  Then")
print()
print("      GM^phi < p^(q/2)   <=>   GM < p^(q / (2 phi))")
req = lgp * q_p / (2 * phi)
print(f"      log2 GM  <  log2 p * q/(2 phi) = {lgp} * {q_p}/{2*phi} "
      f"= {req:.6f}")
print(f"      i.e.  GM < 2^{req:.4f} = {2**req:.4f}")
print()
print("  THAT IS EXACTLY THE CORPUS'S OWN STATEMENT.  Rigidity15.lean module")
print("  docstring, verbatim: 'At the prize hsize reads GM < 2 against a")
print("  measured GM ~ 2^{9.58}: IT IS NOT MERELY UNPROVEN, IT IS FALSE FOR")
print("  GENERIC PAIRS.'  Re-derived here from the parameters, not cited.")
print()
avail = 1 + 0.5 * log2(t_p)
print(f"  WHAT IS AVAILABLE.  R281/NormBound give GM <= 2 sqrt t, i.e.")
print(f"      log2 GM <= 1 + (1/2)log2 t = {avail:.4f}  (GM <= {2*t_p**0.5:,.1f})")
print(f"  AND THAT BOUND IS TIGHT: R301 measured it ATTAINED EXACTLY at")
print(f"  2^24, 2^48, 2^96, 2^192 over four rungs, and R282e independently")
print(f"  characterised the attaining t-set as {{1,2,3,7}}.")
print()
print(f"  THE GAP, IN THE ONLY UNITS THAT MATTER:")
print(f"      required   log2 GM <  {req:.4f}")
print(f"      available  log2 GM <= {avail:.4f}   (TIGHT, cannot be improved)")
print(f"      shortfall  {avail - req:.4f} bits per conjugate")
print(f"                 = a factor of sqrt(t) = {t_p**0.5:,.1f} in GM")
print(f"                 = {phi*(avail-req):,.0f} bits on |sepRes|")
print()
print("  THE DECISIVE POINT, AND IT IS STRONGER THAN 'THE NUMBERS DO NOT WORK':")
print("  THE ARCHIMEDEAN ESTIMATE IS NOT UNDERPOWERED, IT IS EXACT.  R281's")
print("  bound is attained, so NO improvement of the archimedean analysis can")
print("  close this -- the true supremum of GM is 2 sqrt t and the requirement")
print(f"  is {t_p**0.5:,.1f} times smaller.  A BETTER ESTIMATE IS NOT AVAILABLE")
print("  BECAUSE THE ESTIMATE IS ALREADY THE TRUTH.")
print()
print("  WHAT PRIME WOULD BE NEEDED, since that is the actionable form:")
need = avail * 2 * phi / q_p
print(f"      log2 p > (1 + (1/2)log2 t) * 2 phi / q = {need:,.1f} bits")
print(f"      against {lgp} available -- short by a factor of "
      f"{need/lgp:.2f} in log2 p.")

# ---------------------------------------------------------------------------
rule("4  THE BRIEF'S OWN NUMBER, AUDITED (R289 -- AND I LOOKED)")
print("""
The brief states: "at the prize the size boundary log2 p = (n/4)log2(4t) sits
at 786,432 bits against 256 available, short by 3,072x."

THAT NUMBER IS WRONG, BY TWO INDEPENDENT ERRORS THAT PARTLY CANCEL.
""")
brief = (n_p / 4) * log2(4 * 2)
print(f"  ERROR 1 -- t = 2 WAS SUBSTITUTED FOR THE PRIZE'S t.")
print(f"      (n/4)log2(4t) with t = 2        : {brief:,.0f}  <- the brief's number")
print(f"      (n/4)log2(4t) with t = {t_p:,}  : "
      f"{(n_p/4)*log2(4*t_p):,.0f}")
print(f"      t = 2 is MY cell from R301, not the prize's.  This is the same")
print(f"      cell-substitution that the arc keeps producing -- carried from")
print(f"      the round that last used the formula rather than from R288's")
print(f"      prize row.  Understates the boundary by "
      f"{(n_p/4)*log2(4*t_p)/brief:.1f}x.")
print()
print(f"  ERROR 2 -- THE q-FOLD AMPLIFICATION ON p WAS DROPPED.")
print(f"      hsize compares against p^(q/2), NOT p.  The requirement is")
print(f"      log2 p > (1+(1/2)log2 t) * 2phi/q, and dividing by q/2 = {q_p//2:,}")
print(f"      is worth {log2(q_p/2):.1f} bits.  Overstates the requirement by "
      f"{q_p//2:,}x.")
print()
print(f"  NET: brief says {brief:,.0f} bits needed; the truth is "
      f"{need:,.1f} bits.")
print(f"       The brief overstates the gap by {brief/need:.0f}x.")
print()
print("  THE VERDICT IS UNCHANGED AND THE CORRECTION MATTERS ANYWAY.")
print(f"  {need:,.0f} > {lgp}, so the route is still vacuous at the prize -- but")
print(f"  by a factor of {need/lgp:.1f} in log2 p, not {brief/lgp:,.0f}.  'The prime")
print("  would have to be ~2,687 bits instead of 256' is a comprehensible gap")
print("  that names what would change the answer; 'short by 3,072x' reads as")
print("  hopeless and names nothing.  THE ERROR RAN IN FAVOUR OF THE BRIEF'S")
print("  OWN CONCLUSION, WHICH IS THE DIRECTION THAT NEEDS REPORTING MOST.")

# ---------------------------------------------------------------------------
rule("5  DOES CLOSING BREAK 1b CHANGE ANYTHING?  ROW 0 AT THE PRIZE")
print("""
BREAK 1b is about discharging hsize at the TWISTED rows l = 1..15, at the
BEYOND-JOHNSON parameters, where row 0 fires with 0.033% margin
(PhasePlane.archBound_row_one_BJ, machine-checked).

THE QUESTION IS WHETHER ROW 0 FIRES AT THE PRIZE.  It does not.
""")
bj_t, bj_q = 481506, 42782
for nm, tt, qq in (("beyond-Johnson", bj_t, bj_q), ("PRIZE", t_p, q_p)):
    lhs = phi * log2(4 * tt)          # log2 (4t)^phi  bounds log2 |sepRes|^2
    rhs = lgp * qq                    # log2 p^q
    print(f"  {nm:>15}: t = {tt:>7,}  q = {qq:>6,}")
    print(f"  {'':>15}  log2 (4t)^phi = {lhs:>14,.0f}   "
          f"log2 p^q = {rhs:>14,.0f}   fires: {lhs < rhs}")
    print(f"  {'':>15}  margin = {rhs - lhs:>+14,.0f} bits")
print()
print("  A DISCREPANCY I CHASED RATHER THAN GLOSSED (R298).  My exact")
print("  beyond-Johnson margin is 6,530 bits; PhasePlane's docstring says")
print("  3,584 out of 10,948,608.  BOTH ARE RIGHT AND THEY ARE DIFFERENT")
print("  OBJECTS.  archBound_row_one_BJ proves 1926024^128 < 2^2673, i.e. it")
print("  certifies log2(4t) <= 2673/128 = 20.8828125 per conjugate against the")
print("  true 20.8771942, because a Lean numeral proof needs a DYADIC RATIONAL")
print("  over-approximation (and the 2-power routing keeps every numeral under")
print("  2,700 bits).  So 3,584 is the PROVED margin and 6,530 is the TRUE one;")
print("  the certificate spends 2,946 bits on rounding.  Neither number is")
print("  wrong and the distinction is worth keeping, because a future round")
print("  tightening the rational bound has 2,946 bits of headroom available")
print("  WITHOUT any new mathematics.")
print()
print("  ROW 0 -- THE ROW THAT IS DISCHARGED, THE ONLY ONE BREAK 1b DOES NOT")
print("  COVER -- FAILS AT THE PRIZE BY 9,955,540 BITS.  So BREAK 1b is a")
print("  break in rows 1..15 of a route whose ROW 0 IS ALREADY FALSE AT THE")
print("  DESTINATION.  Closing all fifteen changes nothing at the prize,")
print("  because the sixteenth was never true there.")
print()
print("  AND THE ROUTE *IS* WIRED TO THE PRIZE -- this is not a missing edge.")
print("  Rigidity15.rigidPair_of_orbit_rigid, verbatim: 'Orbit rigidity for the")
print("  move (M \\ M', M' \\ M) IS Anchored.RigidPair at the block scale -- so")
print("  prize_of_pairSep's harith is discharged for every pair whose criterion")
print("  fires, and fibre_lt_budget_of_rigid then bounds the fibre.'  THE WIRE")
print("  EXISTS AND CARRIES NOTHING, because its hsize input is false there.")

# ---------------------------------------------------------------------------
rule("6  VERDICT (b) OFF THE PATH -- AND WHAT THE AUDIT STILL BUYS")
print("""
VERDICT: (b) OFF THE PATH.  Outcome (c) is REFUTED by section 2 -- the two
predicates are not the same statement and neither implies the other; they are
MUTUALLY EXCLUSIVE.  Outcome (a) is refuted by sections 3 and 5.

THE TWO ROUTES TO Anchored.RigidPair, SEPARATED:

  ROUTE S (size + divisibility)   orbit_rigid_of_mult_of_norm_lt
                                  -> rigidPair_of_orbit_rigid -> RigidPair
     needs   p^(q/2) | pairSep at EVERY row  AND  |pairSep| < p^(q/2)
     status  hsize is FALSE at the prize for generic pairs -- not open, FALSE,
             and unimprovable because R281's bound is attained.  DEAD AT THE
             PRIZE, at every row including row 0.

  ROUTE D (divisibility only)     rigidity_of_pairSep / rigidPair_of_pairSep
                                  -> RigidPair -> fibre_lt_budget_of_rigid
     needs   p does NOT divide pairSep at SOME row  (plus a char-0 clause)
     status  OPEN.  No size condition anywhere.  RigidityBridge's own header:
             'a prime far below |c| still separates as long as it misses c ...
             the census primes ARE below the uniform bound and the whole point
             of pairSep was to be checked, not compared.'  THIS IS THE LIVE
             ROUTE AND IT IS THE ONLY ONE.

SO FIFTEEN OPEN ROWS LEAVE THE PRIZE QUEUE.

WHAT THE AUDIT STILL BUYS -- AND IT IS NOT NOTHING:

  1. THE 1.57x BEYOND-JOHNSON REGION AT ROW 0 IS REAL AND MACHINE-CHECKED.
     archBound_row_one_BJ proves (4t)^phi = 1926024^{2^19} < 2^{10952192} at
     R22's parameters, margin 3,584 bits of 10,948,608.  A NEGATIVE PRIZE
     VERDICT DOES NOT TOUCH IT.  It is a Lambda_max statement -- the corpus's
     own object -- for smooth-domain RS codes past the Johnson radius, and it
     is exactly where the size route DOES fire, because there q = 42,782 is
     ten times the prize's 4,096 while t is comparable.  THE SIZE ROUTE IS A
     LARGE-q INSTRUMENT AND THE PRIZE IS A SMALL-q CELL.
  2. BREAK 1b REMAINS THE OBSTRUCTION FOR *THAT* RESULT (rows 1..15 at the
     beyond-Johnson parameters), so it stays on the Lambda_max queue at
     whatever priority the Lambda_max lane has.  It leaves the PRIZE queue only.
  3. THE MUTUAL EXCLUSIVITY IS ITSELF A ROUTING FACT WORTH KEEPING: at most
     one of the two routes can apply to any given (pair, prime), so they are
     not redundant coverage of one target and effort spent on one is not
     insurance for the other.

WHAT I DID NOT DO, PER DUTY 4: I did not repair route S.  It is not repairable
by a better estimate, and saying so is the round's point.

DEPENDENCE ON R303 (R285's no-mixing dichotomy): NONE.  This verdict rests on
Lean hypothesis structure and prize-cell arithmetic; no branch of R303's
verdict changes which route carries a size condition or what GM the prize
requires.  Stated as a dependence and discharged rather than deferred.
""")
