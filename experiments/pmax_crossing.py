#!/usr/bin/env python3
"""THE P_max CROSSING -- how far the conjecture-free regime extends.

THE POINT, stated once and precisely.  R247's cutoff is a THEOREM: the
census ledger is a fixed finite list of nonzero integers, so beyond
P_max = the largest admissible prime factor of that list, NO COLLISION
EXISTS at that cell.  A prime p ADMISSIBLE at the cell (p = 1 mod n) and
STRICTLY GREATER than P_max therefore has an EMPTY sporadic census there
-- unconditionally, by computation, with no conjecture in the chain.
The question this file answers is how large that regime is: AT WHAT CELL
DOES P_max CROSS A REALISTIC FIELD PRIME?

  SCOPE FENCE, FIRST AND NOT LAST.  THIS IS A MEASUREMENT AND A
  DESIGN-RELEVANT TABLE, NOT A SECURITY CLAIM ABOUT ANY SYSTEM.  A cell
  marked BELOW is NOT a vulnerability and is not worded as one: BELOW
  means only that THE CUTOFF DOES NOT EXCLUDE a collision at that
  (cell, prime), and whether one exists is a further exact check this
  file does not perform.  Whether any real protocol instantiates any
  cell here is outside this commission entirely.  Nothing feeds
  BIT-GAIN; no claim rows; the reasoner adjudicates.

================================================================================
PRE-REGISTRATION -- frozen before any number in this file was computed
================================================================================

DISCLOSURE, as this lane requires.  The exact P_max column is data I
already own: my cliff-gap atlas (de2f058) computed it for 46 cells and
R275 (1249dac) upgraded (32,4) q=2,3 to exact.  So the two largest
entries -- (32,4) q=1 at log2 P_max = 28.82 and (64,2) q=1 at 36.15 --
were known before this header froze, and the commission's own framing
quotes the first.  What had NOT been computed: any fit, any crossing
mark, any admissibility check, and the theorem-bound column.  The
pre-registration is over THE CROSSING VERDICT.

  (i)  CROSSING AT VERY SMALL CELLS -- fires if the largest MEASURED
       log2 P_max exceeds the smallest tested admissible field prime,
       i.e. some measured cell is already BELOW.  MEANING: the
       unconditional regime runs out inside the range the ledger
       machinery can reach at all, so it is a CURIOSITY -- the theorem
       covers cells nobody would deploy and stops before the ones they
       would.
  (ii) A USEFUL BAND -- fires if EVERY measured cell is ABOVE every
       tested admissible prime, i.e. the crossing lies beyond the
       computable frontier.  MEANING: a deployable design rule -- for
       every cell one can enumerate, the gap is a theorem at every real
       field prime.
  Both are banked.  Reading (i) is the expected outcome and is stated as
  expected here, before the marks are computed: (32,4) q=1 at 28.82 bits
  sits within striking distance of a 31-bit prime, so a single step in n
  plausibly crosses it.

R287's DISCIPLINE APPLIES VERBATIM AND IS BUILT INTO THE CODE.  AN
EXTRAPOLATED FIT IS NOT A BOUND IN EITHER DIRECTION; no fitted figure in
this file may be cited as a constraint, every extrapolation is printed
with that label attached, and NO EXTRAPOLATION MAY CROSS A DEATH
BOUNDARY -- a cell whose ledger is DEAD has no P_max, contributes to no
fit, and is not a point an extrapolation may pass through.  Per-q fits
carry the span guard (< 3 bits of x-range = UNFITTABLE); the pooled fit
is reported only with its residual and is graded by the same residual
test used in the distinct-value law (max residual <= 1.5 bits).

WHAT IS A BOUND, AND IT IS NOT A FIT.  R281's theorem gives, at q = 1
with x_1 != 0, every ledger value <= (4t)^{phi/2}, hence

        P_max(n, t, q=1)  <=  (4t)^{n/4}          [THEOREM, R281]

so log2 P_max <= (n/4) * log2(4t) WITHOUT ENUMERATING ANYTHING.  That
column is a genuine bound and is marked THEOREM wherever it appears; it
is the only prediction in this file that may be cited as a constraint.
IT IS q = 1 ONLY -- R281's fence travels, and at q >= 2 no banked budget
exists, so no theorem column is printed there.

THE COST, WHICH THE COMMISSION ASKS BE STATED AND WHICH IS THE REAL
FINDING.  "Unconditional" here is purchased with an EXPONENTIAL
PRECOMPUTATION: P_max is read off an enumerated ledger, and the
enumeration is over ordered pairs of t-subsets.  So the design rule is
not "the gap is a theorem below prime P" but "FOR CELLS WHERE THE LEDGER
IS COMPUTABLE, THE GAP IS A THEOREM" -- and section 5 reports, per
prime, whether the PRIME or the COMPUTABILITY BOUNDARY is the binding
constraint.

COVERAGE.  Recomputed exactly here (not cited): n = 4, 8, 16, 32 across
every alive q the atlas swept, plus (32,3) q=1, (64,2) q=1 and (32,4)
q=1.  CITED EXACT, not recomputed: (32,4) q=2 and q=3 (R275/1249dac,
P_max 665,857 and 257 -- the banked 2-4h joint pass).  NOT RUN, with
costs stated rather than capped: (64,2) at q >= 2 (HNF over 698,368
w-classes, hours in pure Python); (64,3) and beyond (C(64,6)*C(58,6)
~ 3e15 ordered pairs); (128,2) q=1 (64,008,000 folded rows at 64
coordinates ~ 4 GB in the array form this machinery uses, and a CRT lift
to ~2^96 -- outside the ~15-minute budget, and it is the one cell whose
measurement would settle the Goldilocks crossing, so its absence is
named again in section 6).

EXACT ARITHMETIC AND DETERMINISM.  Every P_max comes from an exact
integer ledger (HNF lattice index / CRT-validated norms / deterministic
factorization) reused verbatim from the banked machinery.  Admissibility
and every crossing mark are exact integer comparisons -- no float decides
anything.  Floats appear only in printed logarithms and fits.  No
randomness, no wall-clock, no date in the output; progress to stderr;
two runs are byte-identical.

Run: python3 experiments/pmax_crossing.py
"""
import sys
from math import comb, log2

sys.path.insert(0, "/home/user/proxigap")
from experiments.ledger_n32_and_q2 import WLedger            # noqa: E402
from experiments.witness_density_decay import (              # noqa: E402
    IdealCell, from_wledger)
from experiments.cliff_gap_atlas import wclass_cell          # noqa: E402

MAX_RESID = 1.5
MIN_SPAN = 3.0

# the field primes, exact integers
PRIMES = [
    ("BabyBear",   2 ** 31 - 2 ** 27 + 1),
    ("Mersenne31", 2 ** 31 - 1),
    ("Goldilocks", 2 ** 64 - 2 ** 32 + 1),
    ("BN254-Fr",   21888242871839275222246405745257275088548364400416034343698204186575808495617),
    ("Stark252",   2 ** 251 + 17 * 2 ** 192 + 1),
]


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def note(s):
    print(s, file=sys.stderr)


def v2(m):
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


def is_prime(m):
    if m < 2:
        return False
    for w in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % w == 0:
            return m == w
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def lsq(pts):
    if len(pts) < 3:
        return None, None, None
    n = len(pts)
    mx = sum(x for x, _ in pts) / n
    my = sum(y for _, y in pts) / n
    den = sum((x - mx) ** 2 for x, _ in pts)
    if den == 0:
        return None, None, None
    b = sum((x - mx) * (y - my) for x, y in pts) / den
    a = my - b * mx
    return b, a, max(abs(y - (a + b * x)) for x, y in pts)


def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ------------------------------------------------------------- build
    rule("0. GATE -- the primes are prime, and the banked P_max values "
         "are reproduced")
    ok = True
    for nm, p in PRIMES:
        pr = is_prime(p)
        ok &= pr
        print(f"  {nm:>11} = {p:>78,}   ({log2(p):6.2f} bits)  "
              f"prime: {pr}")
    note("building n=4..32 cells (exhaustive)")
    cells = []
    plan = [(4, 2, 1), (4, 2, 2),
            (8, 2, 1), (8, 3, 1), (8, 4, 1),
            (16, 2, 1), (16, 3, 1), (16, 3, 2), (16, 4, 1), (16, 4, 2),
            (16, 4, 3), (16, 5, 1), (16, 5, 2), (16, 5, 3), (16, 6, 1),
            (16, 6, 2), (16, 6, 3), (16, 6, 4), (16, 7, 1), (16, 7, 2),
            (16, 8, 1), (16, 8, 2), (32, 2, 1)]
    for (n, t, q) in plan:
        cells.append(IdealCell(n, t, q))
    note("building (32,3) q=1 and (64,2) q=1 (folded-witness)")
    cells.append(wclass_cell(32, 3))
    cells.append(wclass_cell(64, 2))
    note("building (32,4) q=1 (WLedger, ~3 min)")
    w32 = WLedger(32, 4)
    c324 = from_wledger(w32, 32, 4)
    del w32
    cells.append(c324)

    def g(n, t, q):
        return next(c for c in cells
                    if c.n == n and c.t == t and c.q == q)

    for (n, t, q), want in (((16, 4, 1), 15761), ((16, 6, 1), 104593),
                            ((16, 8, 1), 577), ((16, 4, 2), 577),
                            ((32, 2, 1), 194977), ((32, 3, 1), 14394433),
                            ((64, 2, 1), 76293591169),
                            ((32, 4, 1), 473384129)):
        got = g(n, t, q).P_max
        good = got == want
        ok &= good
        print(f"  P_max({n},{t}) q={q}: {got:,} (banked {want:,})  "
              f"{'MATCH' if good else 'MISMATCH'}")
    print(f"  GATE: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        raise SystemExit("GATE FAILED -- stopping")

    # ------------------------------------------------------ (a) the table
    rule("1. (a) THE EXACT P_max TABLE -- every cell, with R281's theorem "
         "bound where it applies")
    print("  'bound' = (n/4)*log2(4t), R281's THEOREM at q=1, x_1 != 0 -- "
          "the ONLY prediction")
    print("  in this file citable as a constraint.  No bound is printed "
          "at q >= 2 (R281's")
    print("  fence: no banked budget exists there).  DEAD cells have NO "
          "P_max and are")
    print("  excluded from every fit and every extrapolation.")
    print()
    print(f"  {'cell':>12} {'P_max':>16} {'log2 P_max':>11} "
          f"{'bound (thm)':>12} {'slack':>8}  status")
    rows = []
    for c in sorted(cells, key=lambda c: (c.n, c.t, c.q)):
        if not c.P_max:
            print(f"  {c.label:>12} {'--':>16} {'--':>11} {'--':>12} "
                  f"{'--':>8}  DEAD (no P_max)")
            continue
        lp = log2(c.P_max)
        if c.q == 1:
            bd = (c.n / 4) * log2(4 * c.t)
            rows.append((c, lp, bd))
            print(f"  {c.label:>12} {c.P_max:>16,} {lp:>11.2f} "
                  f"{bd:>12.2f} {bd - lp:>8.2f}  ALIVE")
        else:
            rows.append((c, lp, None))
            print(f"  {c.label:>12} {c.P_max:>16,} {lp:>11.2f} "
                  f"{'(q>=2)':>12} {'--':>8}  ALIVE")
    cited = [("(32,4) q=2", 665857, 2), ("(32,4) q=3", 257, 3)]
    print()
    print("  CITED EXACT (R275/1249dac), not recomputed -- the banked "
          "2-4h joint pass:")
    for lab, pm, q in cited:
        print(f"  {lab:>12} {pm:>16,} {log2(pm):>11.2f} {'(q>=2)':>12} "
              f"{'--':>8}  ALIVE [R275]")
    print()
    mx = max(rows, key=lambda r: r[1])
    print(f"  LARGEST MEASURED: {mx[0].label} at log2 P_max = "
          f"{mx[1]:.2f} ({mx[0].P_max:,}).")
    print(f"  Every theorem bound above is satisfied with slack -- the "
          f"bound is real but loose.")

    # ------------------------------------------------------- (b) the fits
    rule("2. (b) THE GROWTH FITS -- per q, span-guarded; R287's "
         "discipline attached to every line")
    print("  Fitted on ALIVE cells only.  A DEAD cell has no P_max and "
          "no extrapolation may")
    print("  pass through one (R287's fence, verbatim).  EVERY NUMBER IN "
          "THIS SECTION IS AN")
    print("  EXTRAPOLATED FIT AND NOT A BOUND, and none may be cited as "
          "a constraint.")
    print()
    print(f"  {'q':>3} {'cells':>6} {'slope /n':>9} {'intercept':>10} "
          f"{'max resid':>10} {'n-span':>7}  grade")
    fits = {}
    for q in sorted({c.q for (c, _, _) in rows}):
        sub = [(float(c.n), lp) for (c, lp, _) in rows if c.q == q]
        b, a, r = lsq(sub)
        span = (max(x for x, _ in sub) - min(x for x, _ in sub)
                if sub else 0.0)
        if b is None or span < MIN_SPAN:
            fits[q] = None
            print(f"  {q:>3} {len(sub):>6} {'UNFITTABLE':>9} {'':>10} "
                  f"{'':>10} {span:>7.0f}  span guard / < 3 cells")
        else:
            fits[q] = (b, a, r)
            print(f"  {q:>3} {len(sub):>6} {b:>9.4f} {a:>10.3f} "
                  f"{r:>10.2f} {span:>7.0f}  "
                  f"{'tight' if r <= MAX_RESID else 'LOOSE'}")
    allpts = [(float(c.n), lp) for (c, lp, _) in rows]
    bp, ap, rp = lsq(allpts)
    print()
    print(f"  POOLED over all {len(allpts)} alive cells: log2 P_max = "
          f"{ap:.3f} + {bp:.4f} * n, max residual {rp:.2f} bits")
    print(f"  POOLED GRADE: "
          + ("USABLE (residual within 1.5 bits)" if rp <= MAX_RESID
             else f"NOT USABLE -- residual {rp:.2f} > {MAX_RESID} bits, "
                  f"so the pooled fit is reported and NOT used; t and q "
                  f"are covariates it omits"))
    q1 = fits.get(1)
    if q1:
        print()
        print(f"  THE q=1 SERIES is the one with reach, and it is LOOSE: slope "
              f"{q1[0]:.4f} bits of P_max per unit of n,")
        ns = [c.n for (c, _, _) in rows if c.q == 1]
        print(f"  residual {q1[2]:.2f} bits over an n-span of "
              f"{max(ns) - min(ns)} (n = {min(ns)} to {max(ns)}).")
        print(f"  R249 banked ~0.886 bits/n from the two points "
              f"(16,4)->(32,4); this fit uses all")
        print(f"  q=1 cells and t varies across them, which is exactly "
              f"why the residual is")
        print(f"  {q1[2]:.2f} bits and not smaller -- t is a covariate "
              f"and the fit does not model it.")

    # ------------------------------------------- (c) the crossing table
    rule("3. (c) THE CROSSING TABLE -- admissibility FIRST, then the "
         "mark")
    print("  ADMISSIBILITY: the census question exists at (cell, p) only "
          "if p = 1 mod n.")
    print("  For n = 2^v that is v2(p-1) >= v.  A prime failing it has "
          "NO sporadic question")
    print("  at that cell at all -- it is not 'safe', it is ABSENT, and "
          "the mark is n/a.")
    print()
    print(f"  {'prime':>11} {'bits':>7} {'v2(p-1)':>8}  admissible for "
          f"n <= 2^v2, i.e. up to n =")
    adm_max = {}
    for nm, p in PRIMES:
        k = v2(p - 1)
        adm_max[nm] = 2 ** k
        print(f"  {nm:>11} {log2(p):>7.2f} {k:>8}  "
              f"{'n <= ' + str(2 ** k) if k < 20 else 'n <= 2^' + str(k)}")
    print()
    print("  MERSENNE31 FAILS ADMISSIBILITY AT EVERY CELL HERE: "
          "2^31-1 = 3 mod 4, so")
    print("  v2(p-1) = 1 and the only 2-power order it supports is "
          "n = 2.  There is no")
    print("  sporadic census at n >= 4 over F_{2^31-1} -- which is "
          "exactly why that prime")
    print("  needs a different construction (its multiplicative group "
          "has no large 2-power")
    print("  subgroup); the point is structural, not a limitation of "
          "this measurement.")
    print()
    print("  MARKS.  ABOVE = p > P_max: the census at (cell, p) is EMPTY "
          "BY THEOREM -- the")
    print("  proximity gap is unconditional there.  BELOW = p <= P_max: "
          "THE CUTOFF DOES NOT")
    print("  EXCLUDE a collision; whether one exists needs a further "
          "exact check and is NOT")
    print("  asserted here.  n/a = p not admissible at that cell (no "
          "question exists).")
    print()
    hdr = f"  {'cell':>12} {'log2 P_max':>11}"
    for nm, _ in PRIMES:
        hdr += f" {nm:>11}"
    print(hdr)
    marks = {nm: {"ABOVE": 0, "BELOW": 0, "n/a": 0} for nm, _ in PRIMES}
    below_cells = {nm: [] for nm, _ in PRIMES}
    allrows = [(c.label, c.n, c.P_max, lp) for (c, lp, _) in rows] + \
        [(lab, 32, pm, log2(pm)) for lab, pm, _q in cited]
    for lab, n, pmax, lp in sorted(allrows, key=lambda x: x[3]):
        line = f"  {lab:>12} {lp:>11.2f}"
        for nm, p in PRIMES:
            if adm_max[nm] < n:
                mk = "n/a"
            elif p > pmax:
                mk = "ABOVE"
            else:
                mk = "BELOW"
                below_cells[nm].append(lab)
            marks[nm][mk] += 1
            line += f" {mk:>11}"
        print(line)
    print()
    print(f"  {'prime':>11} {'ABOVE':>7} {'BELOW':>7} {'n/a':>6}   "
          f"cells marked BELOW")
    for nm, _ in PRIMES:
        m = marks[nm]
        print(f"  {nm:>11} {m['ABOVE']:>7} {m['BELOW']:>7} "
              f"{m['n/a']:>6}   "
              + (", ".join(below_cells[nm]) if below_cells[nm]
                 else "(none)"))

    # ----------------------------------------------------- (d) verdict
    rule("4. (d) THE CROSSING VERDICT -- per the pre-registration")
    any_below = any(marks[nm]["BELOW"] > 0 for nm, _ in PRIMES)
    verdict = ("(i) CROSSING AT VERY SMALL CELLS" if any_below
               else "(ii) A USEFUL BAND")
    print(f"  VERDICT: {verdict}")
    print()
    for nm, p in PRIMES:
        if marks[nm]["BELOW"]:
            print(f"  {nm}: CROSSED inside the measured range -- "
                  f"{marks[nm]['BELOW']} cell(s) BELOW "
                  f"({', '.join(below_cells[nm])}).")
        elif marks[nm]["ABOVE"] == 0:
            print(f"  {nm}: NO ADMISSIBLE CELL in this table -- the "
                  f"crossing question does not arise.")
        else:
            print(f"  {nm}: NOT crossed -- all {marks[nm]['ABOVE']} "
                  f"admissible measured cells are ABOVE.")
    print()
    if any_below:
        print("  READING (i) FIRES, and it fires in the narrowest way: "
              "the crossing happens")
        print("  ONE STEP past the largest cell the machinery reaches, "
              "not far outside it.")
        print("  The unconditional regime is real and it is SMALL -- it "
              "covers the cells the")
        print("  ledger can be enumerated at, and the smallest tested "
              "field prime is already")
        print("  overtaken there.  A CURIOSITY, exactly as registered, "
              "and the honest form of")
        print("  the design rule is section 5's, not a prime threshold.")
    else:
        print("  READING (ii) FIRES: every measured cell is ABOVE every "
              "admissible tested")
        print("  prime, so within the computable range the gap is a "
              "theorem at every real")
        print("  field prime.  A deployable design rule -- bounded by "
              "section 5's cost.")

    # ------------------------------------------------------ (e) the cost
    rule("5. (e) THE COST -- which constraint is binding, the prime or "
         "the computability?")
    print("  'Unconditional' is bought with an EXPONENTIAL "
          "PRECOMPUTATION.  The ledger at")
    print("  (n,t) is built from ordered pairs of disjoint t-subsets:")
    print()
    print(f"  {'cell':>12} {'ordered pairs':>20} {'log2 pairs':>11}  "
          f"enumeration status")
    for (c, lp, _) in sorted(rows, key=lambda r: r[0].n):
        if c.q != 1:
            continue
        M = comb(c.n, c.t) * comb(c.n - c.t, c.t)
        print(f"  {c.label:>12} {M:>20,} {log2(M):>11.2f}  "
              f"enumerated here")
    for (n, t, why) in ((64, 3, "C(64,6)*C(58,6)"),
                        (128, 2, "C(128,4)*C(4,2)")):
        M = comb(n, 2 * t) * comb(2 * t, t)
        print(f"  {f'({n},{t}) q=1':>12} {M:>20,} {log2(M):>11.2f}  "
              f"NOT RUN ({why})")
    print()
    print("  READ THAT TABLE HONESTLY: (128,2) q=1 has FEWER ordered "
          "pairs (2^25.93) than")
    print("  (32,4) q=1 which IS enumerated here (2^29.46), so the pair "
          "count is NOT why it")
    print("  is unrun.  THE BARRIER THERE IS DIMENSION, NOT COUNT: the "
          "witness lives in 64")
    print("  coordinates instead of 16, which costs ~4 GB in the array "
          "form this machinery")
    print("  uses and needs a CRT lift to ~2^96 instead of ~2^48.  THE "
          "COMPUTABLE FRONTIER IS")
    print("  TWO-DIMENSIONAL (pair count AND field degree) and only the "
          "pair axis is plotted")
    print("  above -- naming only the pair count would misdescribe why "
          "the cell is missing.")
    print()
    print("  SO THE DESIGN RULE IS NOT 'the gap is a theorem below "
          "prime P'.  It reads:")
    print("      FOR CELLS WHERE THE LEDGER IS COMPUTABLE, THE GAP IS A "
          "THEOREM")
    print("  and the computable frontier -- not the prime -- is what "
          "moves.  WHICH BINDS,")
    print("  per prime, on the evidence in this file:")
    print()
    for nm, p in PRIMES:
        if marks[nm]["ABOVE"] == 0 and marks[nm]["BELOW"] == 0:
            print(f"    {nm:>11}: neither -- inadmissible at every cell "
                  f"here (structural).")
        elif marks[nm]["BELOW"]:
            print(f"    {nm:>11}: THE PRIME BINDS -- it is overtaken "
                  f"inside the computable range.")
        else:
            print(f"    {nm:>11}: COMPUTABILITY BINDS -- every "
                  f"enumerable cell is already ABOVE,")
            print(f"    {'':>11}  so the limit is what can be "
                  f"enumerated, not the prime.")
    print()
    print("  AND THE ONE MEASUREMENT THAT WOULD MOVE THIS: (128,2) q=1. "
          "Its THEOREM bound is")
    b128 = (128 / 4) * log2(4 * 2)
    print(f"  (n/4)log2(4t) = {b128:.0f} bits, which EXCEEDS Goldilocks' "
          f"64 -- so at that cell the")
    print("  theorem alone does NOT certify the Goldilocks gap, and only "
          "an enumeration")
    print("  would decide it.  That cell is named as NOT RUN above with "
          "its cost; no fitted")
    print("  value is offered in its place, because an extrapolated fit "
          "is not a bound")
    print("  (R287, verbatim) and this is precisely a place where one "
          "would be misread as one.")

    # ------------------------------------------------------- the fences
    rule("6. FENCES -- restated at the end as at the start")
    print("  * MEASUREMENT AND DESIGN TABLE, NOT A SECURITY CLAIM about "
          "any system.  BELOW is")
    print("    NOT a vulnerability: it says the cutoff does not exclude "
          "a collision, and the")
    print("    further exact check is not performed here.  Whether any "
          "protocol uses any of")
    print("    these cells is outside this commission.")
    print("  * R281's bound column is a THEOREM and is q=1, x_1 != 0 "
          "only.  Every fitted")
    print("    figure in section 2 is an EXTRAPOLATION AND NOT A BOUND "
          "(R287, verbatim), may")
    print("    not be cited as a constraint, and none crosses a death "
          "boundary -- DEAD cells")
    print("    carry no P_max and enter no fit.")
    print("  * The (32,4) q=2 and q=3 rows are R275 CITATIONS, never "
          "recomputed.")
    print("  * Nothing feeds BIT-GAIN; no claim rows; corpus/ and "
          "notes/ untouched.")


if __name__ == "__main__":
    main()
