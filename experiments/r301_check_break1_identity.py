#!/usr/bin/env python3
"""R301-CHECK -- is BREAK 1's archimedean bound the same object as R281's?

THE QUESTION.  BEYOND.JOHNSON.TWO.LEMMAS.SHORT (THM, object Lambda_max, home
PhasePlane.lean) grades BREAK 1 FATAL and UPSTREAM:

  "the archimedean bound |N(x_1)| <= (2 sqrt t)^{phi(n)} (Parseval/AM-GM over
   C) exists NOWHERE in the formal corpus ... with the crude (2t)^{phi(n)}
   bound the constant is 1+log2 t ~ 19.9 not 1+(1/2)log2 t ~ 10.4 and the
   firing region is EMPTY (10.4e6 < 5.5e6 false)"

R281(d) (MEASURED, object the sporadic sector, home ROUTES.md) banks
N <= (4t)^{phi/2} from R89's Parseval + AM-GM.

  (2 sqrt t)^phi = 2^phi t^{phi/2} = (4)^{phi/2} t^{phi/2} = (4t)^{phi/2}

Algebraically one expression.  THAT IS NOT ENOUGH.  Four briefs in this arc
have been burned by two objects sharing a shape or a numeral across
different cells, so R296's SEPARATOR PROMPT is run BEFORE any conclusion:
NAME BOTH PREDICATES AND EXHIBIT AN OBJECT SATISFYING ONE AND NOT THE OTHER,
OR SHOW NONE EXISTS.

SECTIONS
  1  R89's Parseval identity, re-derived and machine-checked (the one link
     in R281's chain this reasoner had not personally re-derived).
  2  The separator: four coordinates on which the predicates could differ,
     each tested by CONSTRUCTION rather than by reading.
  3  The cell test -- do BREAK 1's own numbers land on the prize cell, and
     is the 5.5e6 the same integer as R288's 5,502,058, or a collision?
  4  The formal/mathematical split.
  5  BREAK 2, independent.

Run: python3 experiments/r301_check_break1_identity.py
"""
import cmath
from math import log2, comb
from itertools import combinations


def rule(s):
    print("\n" + "=" * 78)
    print(s)
    print("=" * 78)


# ---------------------------------------------------------------------------
rule("1  R89's PARSEVAL IDENTITY, RE-DERIVED AND CHECKED")
print("""
THE DERIVATION, written before the check.  Let v in {0,+-1}^n have t entries
+1 (the set A) and t entries -1 (the set B), A and B disjoint, and let
c^(m) = v(zeta_n^m) = sum_j v_j zeta_n^{jm}.

  Over ALL m mod n:   sum_{m=0}^{n-1} |c^(m)|^2 = n * sum_j |v_j|^2 = n * 2t,
  so the mean over all m is 2t.

  Restricting to m ODD is a coset average.  Write the FOLD c_fold for the
  even part, v_fold_j = v_j + v_{j + n/2} (indices mod n/2).  Then for m even,
  c^(m) depends on v only through c_fold, and

      mean_{m even} |c^(m)|^2 = ||c_fold||^2  (in the normalisation below),

  so the odd mean is forced by the total:

      (1/2) mean_{odd} + (1/2) mean_{even} = 2t
      =>  mean_{m odd} |c^(m)|^2 = 4t - ||c_fold||^2.

  THAT IS R89's IDENTITY, and the "4t" is 2 x 2t: the factor 2 is the coset
  index and the 2t is the number of nonzero +-1 coefficients.  BOTH FACTORS
  MATTER FOR THE SEPARATOR -- an object with t nonzero coefficients instead
  of 2t would give 2t here and a bound of (sqrt(2t))^phi, NOT (2 sqrt t)^phi.
""")
print(f"  {'n':>5} {'t':>4} {'#configs':>10} {'max |mean_odd - (4t - ||fold||^2)|':>36}")
worst_id = 0.0
for n in (8, 16, 32, 64):
    for t in (1, 2, 3, 4):
        if 2 * t > n:
            continue
        cnt = 0
        w = 0.0
        for S in combinations(range(1, n), 2 * t - 1):
            S = (0,) + S
            for Aidx in combinations(range(2 * t), t):
                if 0 not in Aidx:
                    continue
                A = [S[i] for i in Aidx]
                B = [S[i] for i in range(2 * t) if i not in Aidx]
                v = [0] * n
                for a in A:
                    v[a] += 1
                for b in B:
                    v[b] -= 1
                # mean over odd m of |v(zeta_n^m)|^2
                odd = [m for m in range(n) if m % 2 == 1]
                tot = 0.0
                for m in odd:
                    z = cmath.exp(2j * cmath.pi * m / n)
                    tot += abs(sum(v[j] * z ** j for j in range(n))) ** 2
                mean_odd = tot / len(odd)
                # fold: v_fold_j = v_j + v_{j+n/2}, j < n/2 ; ||c_fold||^2 as
                # the mean over EVEN m of |c^(m)|^2
                ev = [m for m in range(n) if m % 2 == 0]
                tote = 0.0
                for m in ev:
                    z = cmath.exp(2j * cmath.pi * m / n)
                    tote += abs(sum(v[j] * z ** j for j in range(n))) ** 2
                mean_even = tote / len(ev)
                w = max(w, abs(mean_odd - (4 * t - mean_even)))
                cnt += 1
                if cnt >= 400:
                    break
            if cnt >= 400:
                break
        worst_id = max(worst_id, w)
        print(f"  {n:>5} {t:>4} {cnt:>10} {w:>36.2e}")
print(f"\n  WORST DEVIATION OVER ALL CELLS: {worst_id:.3e}   "
      f"IDENTITY HOLDS: {worst_id < 1e-9}")
assert worst_id < 1e-9
print("  and mean_odd + mean_even = 2 * (2t) is the coset split, so the '4t'")
print("  is EXACTLY 2 x (number of nonzero +-1 coefficients).")

# ---------------------------------------------------------------------------
rule("2  THE SEPARATOR -- FOUR COORDINATES, TESTED BY CONSTRUCTION")
print("""
PREDICATE R281.  N = |N_{Q(zeta_n)/Q}(s_1)| where s_1 = sum_{a in A} zeta^a
  - sum_{b in B} zeta^b for disjoint t-subsets A, B of Z/n; the product runs
  over the phi(n) embeddings, indexed by m odd; t is the SUBSET SIZE; the
  bound is (4t)^{phi/2}.  Fence: q = 1, x_1 != 0.

PREDICATE BREAK 1.  |N(x_1)| <= (2 sqrt t)^{phi(n)}, "Parseval/AM-GM over C",
  with the crude fallback (2t)^{phi(n)}.

COORDINATE (i) -- THE EXPONENT.  phi(n) vs phi/2 is the trap flagged as
having burned four briefs.  Here it is NOT a mismatch, because THE BASES
DIFFER TOO and the product is one number:""")
for phi, t in ((8, 2), (64, 2), (2 ** 19, 520192)):
    a = phi * log2(2 * t ** 0.5) if t < 10 ** 6 else phi * (1 + 0.5 * log2(t))
    b = (phi / 2) * log2(4 * t)
    print(f"    phi={phi:>7} t={t:>7} : log2 (2 sqrt t)^phi = {a:>14.4f} ; "
          f"log2 (4t)^(phi/2) = {b:>14.4f} ; equal: {abs(a-b) < 1e-6}")
print("""    IDENTITY, not coincidence: (2 sqrt t)^phi = 2^phi t^{phi/2}
    = (2^2)^{phi/2} t^{phi/2} = (4t)^{phi/2}.  NO SEPARATOR HERE.

COORDINATE (ii) -- WHAT t COUNTS.  This is the coordinate that could
separate, and it is decidable from the CONSTANT ALONE.  Section 1 showed the
'4t' is 2 x (number of nonzero +-1 coefficients).  So:""")
print(f"    {'object':>44} {'nonzero coeffs':>15} {'odd mean':>10} "
      f"{'AM-GM bound':>18}")
print(f"    {'difference of TWO disjoint t-subsets':>44} {'2t':>15} "
      f"{'4t':>10} {'(4t)^(phi/2) = (2 sqrt t)^phi':>18}")
print(f"    {'a SINGLE t-subset power sum':>44} {'t':>15} "
      f"{'2t':>10} {'(2t)^(phi/2) = (sqrt(2t))^phi':>18}")
print("""    THE CONSTANT IDENTIFIES THE OBJECT.  '2 sqrt t' forces 2t nonzero
    +-1 coefficients, i.e. A DIFFERENCE OF TWO t-SUBSETS -- which is R281's
    object exactly.  Had BREAK 1 meant a single t-subset its constant would
    read sqrt(2t), not 2 sqrt t.  NO SEPARATOR HERE.

COORDINATE (iii) -- THE CRUDE FALLBACK, AND IT IS THE DECISIVE MATCH.
BREAK 1's fallback is (2t)^{phi(n)}: the triangle inequality |v(zeta^m)| <=
sum_j |v_j| = 2t, which again requires 2t nonzero +-1 coefficients.  AND
R281(d) DISCUSSES EXACTLY THIS SAME PAIR OF BOUNDS, verbatim:

    "The bound also explains why the archimedean (2t)^phi is never attained:
     (2t)^phi = (4t^2)^{phi/2} > (4t)^{phi/2} for t > 1."

BOTH ROWS CARRY THE SAME TWO BOUNDS, IN THE SAME PAIR, WITH THE SAME
COMPARISON AND THE SAME IMPROVEMENT DIRECTION.  A shape coincidence does not
reproduce an author's fallback estimate.  NO SEPARATOR HERE.""")
print()
print("  Checked numerically that R281's stated relation between the two"
      " bounds holds:")
for t in (2, 3, 7, 520192):
    for phi in (8, 64):
        crude = phi * log2(2 * t)
        good = (phi / 2) * log2(4 * t)
        assert crude > good or t == 1
    print(f"    t={t:>7}: log2(2t)^phi > log2(4t)^(phi/2) for phi=8,64 : True "
          f"(ratio of logs {phi*log2(2*t)/((phi/2)*log2(4*t)):.4f})")
print("""
COORDINATE (iv) -- THE CELL.  Tested in section 3.

VERDICT ON THE SEPARATOR: NO SEPARATING OBJECT EXISTS.  Every configuration
satisfying one predicate satisfies the other, because the two predicates are
the same inequality about the same functional, written in two normalisations.
The one coordinate that COULD have separated them -- what t counts -- is
pinned by the constant itself, in both the main bound and the fallback.""")

# ---------------------------------------------------------------------------
rule("3  THE CELL TEST -- IS BREAK 1's 5.5e6 R288's 5,502,058, OR A COLLISION?")
n_prize, t_prize = 2 ** 20, 520192
phi = n_prize // 2
good = (phi / 2) * log2(4 * t_prize)
crude = phi * log2(2 * t_prize)
print(f"  prize cell (R288, re-derived): n = 2^20, t = {t_prize:,}, "
      f"phi(n) = {phi:,}")
print(f"    constant with the GOOD bound  1 + (1/2)log2 t = "
      f"{1 + 0.5*log2(t_prize):.4f}   (BREAK 1 says ~10.4)")
print(f"    constant with the CRUDE bound 1 +      log2 t = "
      f"{1 + log2(t_prize):.4f}   (BREAK 1 says ~19.9)")
print(f"    total, GOOD  : phi * (1+(1/2)log2 t) = {phi*(1+0.5*log2(t_prize)):,.0f}"
      f" bits   (BREAK 1 says 5.5e6)")
print(f"    total, CRUDE : phi * (1+log2 t)      = {phi*(1+log2(t_prize)):,.0f}"
      f" bits   (BREAK 1 says 10.4e6)")
print(f"    R281's budget as R288 banks it: (phi/2)log2(4t) = {good:,.0f} bits"
      f"   (R288 says 5,502,058)")
print()
print(f"  IS IT THE SAME INTEGER OR A COLLISION?  (phi/2)log2(4t) and")
print(f"  phi*(1+(1/2)log2 t) differ by {abs(good - phi*(1+0.5*log2(t_prize))):.3e}")
print(f"  -- ZERO, and zero BY ALGEBRA (both are log2 of the same product),")
print(f"  not by numerical accident.  BREAK 1's 5.5e6 IS R281's BUDGET.")
print()
print("  SO COORDINATE (iv) ALSO FAILS TO SEPARATE: both rows are computing")
print("  at the SAME CELL (the prize, n = 2^20, t = 520192) and arriving at")
print("  the SAME NUMBER by the SAME ROUTE.  This is the opposite of the")
print("  (16,4)-vs-(32,8) pattern that burned the earlier briefs: there, two")
print("  rows shared a numeral at DIFFERENT cells; here two rows share a")
print("  derivation at the SAME cell.")

# ---------------------------------------------------------------------------
rule("4  THE FORMAL / MATHEMATICAL SPLIT")
print("""
(i) IS THE BOUND MATHEMATICALLY ESTABLISHED IN THIS CORPUS?  YES, and more
    strongly than BREAK 1's own phrase "certainly true (standard analysis)"
    suggests.  It is not merely a textbook fact the corpus could import; it
    is a BANKED COROLLARY WITH A TWO-LINE PROOF FROM A BANKED IDENTITY:

      R89   mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||^2 <= 4t
            [re-derived and machine-checked in section 1 of this file]
      AM-GM prod |c^(m)|^2 <= (mean)^phi
      hence N <= (4t)^{phi/2} = (2 sqrt t)^{phi}
            [R281(d), status MEASURED, "THE BOUND HALF IS A THEOREM"]

    AND THE CONSTANT IS TIGHT, WHICH BREAK 1 DOES NOT KNOW.  R301 measured
    the bound ATTAINED EXACTLY at four rungs -- max|N| = 2^24, 2^48, 2^96,
    2^192 at (32,2), (64,2), (128,2), (256,2) -- with zero violations over
    ~9.3M evaluations, and R282e independently characterised the attaining
    t-set as {1,2,3,7}.  SO (2 sqrt t)^phi CANNOT BE IMPROVED AS A UNIFORM
    BOUND, and a formalizer cannot be told to "just prove something weaker".

(ii) IS IT FORMALIZED?  YES -- AND THIS IS WHERE THE CHECK STOPPED AGREEING
    WITH ITS OWN PREMISE.  I had written "NO, and BREAK 1's audit appears
    correct" on the row's authority, then grepped Domain/ rather than
    trusting it.  THE ROW IS STALE.

    Proxigap/Domain/NormBound.lean (added at 5149292, AFTER the row) exists
    for exactly this purpose.  Its module docstring, verbatim:

      "PhasePlane's BREAK 1: every informal use of the constant 1 + (1/2)log2 t
       rests on the estimate |N(x_1)| <= (2 sqrt t)^{phi(n)}, WHICH WAS NOWHERE
       IN THE CORPUS.  This module builds the algebraic half ... The analytic
       half -- finite Parseval and AM-GM -- is now here too, so THE ESTIMATE
       ITSELF IS A THEOREM: natAbs_sepRes_expPoly_sq_le proves
       |sepRes n (sum_A X^a - sum_B X^b)|^2 <= (4t)^{phi(n)} UNCONDITIONALLY
       for a disjoint pair of t-sets."

    and its corpus footer names the row: "corpus: BEYOND.JOHNSON.TWO.LEMMAS.SHORT".
    Zero sorry (the single grep hit is the docstring line asserting zero).

    AND ITS OWN HOME FILE NOW CONTRADICTS THE ROW.  PhasePlane.lean, the row's
    `home`, reads at line 26 "BREAK 1 -- the archimedean norm bound: PROVED AT
    ROW 1, FALSE AT ROW 2" and at line 234 "BREAK 1, DISCHARGED AT ROW 1", with
    the firing arithmetic machine-checked (archBound_row_one_BJ):

        (4t)^{phi(n)} = 1926024^{2^19} < 2^{10952192} = 2^{256q}   [PROVED]

    margin 3,584 bits out of 10,948,608 -- 0.033%.  R22's region is real and
    it is that thin.

SO NEITHER HORN OF THE COORDINATOR'S QUESTION IS THE ANSWER.  BREAK 1 IS NOT
A MATHEMATICAL DEBT AND NOT A FORMALIZATION DEBT: IT IS DISCHARGED, AT ROW 1,
UNCONDITIONALLY, IN LEAN.  The ledger row still grades it FATAL and still says
the bound "exists NOWHERE in the formal corpus", and LINT DOES NOT SEE THIS
BECAUSE LINT CHECKS THAT THE ANCHOR STRING EXISTS, NOT THAT THE HOME FILE
STILL AGREES WITH THE ROW.

(iii) SO WHERE IS THE LIVE OBSTRUCTION?  IT MOVED, AND THE ROW PREDATES IT.
    PhasePlane.lean line 48 opens "BREAK 1b -- the twisted rows, and why they
    are a NEW break".  The (4t) energy is the hypothesis sum_j c_j^2 <= 2t on
    the coefficient vector reduced mod X^n - 1.  At a twisted row
    x_{2^k} = twistPoly f (2^k) that reduction is 2^k-to-one, so the worst-case
    energy is 2^k * 2t and the constant is 1 + (1/2)log2 t + k/2.  Machine-
    checked (archBound_row_two_fails_BJ):

        row 2:  (8t)^{phi(n)} = 3852048^{2^19} > 2^{256q}          [PROVED]

    failing by 516,608 bits against row 1's 3,584 bits of margin -- A FACTOR
    OF 144.  Rigidity15.dyadic_rows_of_orbit_rigid needs rows 2^l for l < L,
    and D = 2^16 forces L = 16.  SO BREAK 1 IS REPAIRED AT l = 0 AND OPEN FOR
    1 <= l <= 15.

    WHAT WOULD CLOSE IT, from the file: a per-pair energy hypothesis
    (sum_j c_j^2 <= 2t after reduction mod n/2^l) -- A GENUINE STRUCTURAL
    CONDITION ON THE PAIR, NOT AN ESTIMATE.  AND THE SELF-REFERENCE IS THE
    INTERESTING PART, flagged by the file itself: the extremal case of that
    hypothesis, A a union of full fibres, IS EXACTLY THE BLOCK-STRUCTURED
    CRYSTAL CASE THE CONCLUSION IS ABOUT.""")

# ---------------------------------------------------------------------------
rule("5  BREAK 2 IS INDEPENDENT AND SURVIVES BREAK 1's DISSOLUTION")
print("""
THE.BEYOND.JOHNSON.ACTION.ITEM.IS.BLOCKED (DERIV) does not depend on the
archimedean bound at any step.  Its content:

  - Dictionary.card_fibre_le_listSize is proved in the direction
    (fibre).card <= listSize -- THE FIBRE BOUNDS THE LIST FROM BELOW.
  - The reverse is not missing but REFUTED, with a witness: p = 97, n = 16,
    k = 2, w = 2, m = 4, an explicit received word admitting SEVEN codewords
    at agreement exactly four, carrying SEVEN DISTINCT E_w VALUES.
  - So one received word's list spreads across many syndrome fibres and no
    fibre ceiling, at any (delta, L), can bound it.

NOTHING IN THAT CHAIN TOUCHES |N(x_1)|.  BREAK 2 IS ORTHOGONAL TO BREAK 1
AND IS A REFUTATION WITH A WITNESS, NOT A GAP.

CONSEQUENCE, AND THE DISTINCTION MUST NOT BE BLURRED:

  THE 1.57x BEYOND-JOHNSON REGION SURVIVES AS A STATEMENT ABOUT Lambda_max
  (the fibre ceiling) -- the corpus's own object and the prize object --
  AND IS DEAD AS A LIST-DECODING STATEMENT.  That distinction must be stated,
  not blurred, and it is BREAK 2 alone that forces it.

  AND THE Lambda_max HALF IS NOT BLOCKED ON A FORMALIZER ROUND.  Section 4
  shows BREAK 1 is discharged at row 1 in Lean; the block is BREAK 1b, which
  is a STRUCTURAL condition (per-pair energy after reduction mod n/2^l) at
  rows 1..15, not a missing estimate.  A formalizer round would produce
  nothing, because the thing a formalizer would formalize is already there.

  NET, IN ONE LINE:
    R281's bound  -- mathematically banked AND formalized AND tight;
    row 1         -- DISCHARGED, margin 0.033%;
    rows 1..15    -- OPEN, and open for a STRUCTURAL reason (BREAK 1b);
    the LIST claim-- DEAD, by BREAK 2's witness, independent of all the above;
    the ledger row-- STALE, and lint cannot see it.
""")
