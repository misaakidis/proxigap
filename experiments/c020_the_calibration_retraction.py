#!/usr/bin/env python3
"""C020 -- THE CALIBRATION RETRACTION.

R228 already adjudicated the chain this session built its headline on, and graded
it CALIBRATION.  The verdict was banked on 2026-08-04 and no round of C001-C019
cites it.  This round applies it: what falls, what survives, and the consult
failure stated as an integer rather than an apology.

  A. THE CITE, AND THE CONSULT GAP -- measured, not confessed.
  B. THE RESIDUAL, RECOMPUTED FROM SCRATCH, and arrow two reproduced.
  C. WHAT C012 ACTUALLY MEASURED -- three statements it fused, separated.
  D. THE RETRACTION SCHEDULE.
  E. WHAT SURVIVES -- including one independent reproduction we did not know was one.

Reproduce:  python3 experiments/c020_the_calibration_retraction.py
"""
import glob
import math
import os
import re

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

HERE = os.path.dirname(os.path.abspath(__file__))


def isp(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if n % q == 0: return n == q
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True


# =============================================================== A
def cell_A():
    head("A. THE CITE, AND THE CONSULT GAP")
    print("""  R228 (ROUTES.md 44176), verbatim, dated 2026-08-04:

    'the verdict is CALIBRATION, and the provenance is not merely plausible but
     WRITTEN DOWN IN TWO BANKED ARROWS: S_dS ~ 10^122 -> (log2, one significant
     digit, nats-read-as-bits) -> v = 405 -> (the least prime at that depth
     overshoots) -> v = 408.  The constants map already carries the row
     "de Sitter entropy S_dS ~ 2^405 | boundary dimension n | RECIPE" and R54
     already priced it "an INPUT. 0 bits", so the "match across 122 orders" is a
     ROUND TRIP THROUGH THE MODEL'S OWN INPUT, not a prediction.'

  R54's price, verified independently at ROUTES.md:11675:

    'de Sitter entropy S_dS <-> n       RECIPE           an INPUT. 0 bits'

  R228 item a2, which is the mandatory part:

    'v = 408 IS TWO BANKED STEPS DOWNSTREAM OF THE HOLOGRAPHIC NUMBER ... this is
     not even a fit with free parameters, because THE PARAMETER WAS SET FROM THE
     COMPARAND.  THE CALIBRATION ROW IS BANKED SO THAT NO FUTURE ROUND QUOTES THE
     MATCH AS EVIDENCE.'

  C012, C017 and C019 are that future round.  Three of them.
""")
    # measure the consult gap
    adjud = ["R224", "R227", "R228", "R229", "R230", "R55", "R72"]
    files = sorted(glob.glob(os.path.join(HERE, "c0[01][0-9]_*.py")))
    files = [f for f in files if "c020_" not in f]
    cited = set()
    for f in files:
        cited |= set(re.findall(r"R\d+", open(f).read()))
    missed = [r for r in adjud if r not in cited]
    print(f"  C-rounds scanned (C001-C019): {len(files)}")
    print(f"  distinct R-numbers cited across them: {len(cited)}")
    print(f"\n  {'adjudication round':22s} {'cited by any C-round?':>24s}")
    for r in adjud:
        print(f"  {r:22s} {str(r in cited):>24s}")
    print(f"\n  MISSED: {len(missed)} of {len(adjud)}  -> {missed}")
    # the sharper one: does C012 mention the calibration at all?
    c012 = open(os.path.join(HERE, "c012_the_prime_from_SI.py")).read()
    print()
    for probe in ("calibrat", "R53", "R54", "RECIPE", "INPUT. 0 bits"):
        print(f"    C012 mentions {probe!r:15s}: {probe.lower() in c012.lower()}")
    # 405 needs care: it DOES occur, but only as one candidate in an integer sweep,
    # never as the recipe's search depth.  Report that precisely rather than as True.
    hits405 = [l.strip() for l in c012.splitlines() if "405" in l]
    print(f"    C012 mentions '405' on {len(hits405)} line(s), and they are:")
    for l in hits405:
        print(f"        {l}")
    print("      -- i.e. as a sweep candidate only, never as the calibration's")
    print("         search depth.  The recipe's 405 is a DIFFERENT 405.")
    print()
    print("  SO THE FAILURE IS NOT A JUDGEMENT DISAGREEMENT.  The corpus's own")
    print("  discipline is 'a citation is not an audit' (R108); here there was not")
    print("  even a citation.  C012 rebuilt the calibration chain at higher")
    print("  precision without meeting the row that prices it at zero.")
    led("A", f"{len(missed)} of {len(adjud)} adjudication rounds cited by NO C-round "
             f"({missed}); C012 never mentions calibration, R53, R54 or the RECIPE "
             f"row, and its only '405' is a sweep candidate, not the recipe's depth")


# =============================================================== B
def cell_B():
    head("B. THE RESIDUAL, RECOMPUTED -- and arrow two reproduced")
    print("  R228 item b decomposes the headline '~1.6 across 122 orders' into four")
    print("  terms.  Recomputed here from the raw figures, not quoted:\n")
    S_nats = 2.9e122                 # modern de Sitter entropy, in nats
    S_bits = S_nats / math.log(2)
    true_v = math.log2(S_bits)
    recipe_start = math.log2(1e122)  # the recipe's one-significant-digit input
    t1 = math.log2(1e122) - math.log2(S_nats)          # truncation
    t2 = math.log2(S_nats) - math.log2(S_bits)         # nats read as bits
    t3 = math.floor(recipe_start) - recipe_start       # floor
    t4 = 3.0                                           # 405 -> 408 overshoot
    total = t1 + t2 + t3 + t4
    print(f"    S_dS  = {S_nats:.2e} nats  = {S_bits:.2e} bits")
    print(f"    true implied v = log2(S_bits)            = {true_v:.3f}")
    print(f"    banked v                                 = 408\n")
    print(f"    {'term':38s} {'value':>9s}")
    print(f"    {'order-of-magnitude truncation (1e122)':38s} {t1:+9.3f}")
    print(f"    {'nats-read-as-bits slip':38s} {t2:+9.3f}")
    print(f"    {'floor 405.28 -> 405':38s} {t3:+9.3f}")
    print(f"    {'least-prime overshoot 405 -> 408':38s} {t4:+9.3f}")
    print(f"    {'':38s} {'-'*9}")
    print(f"    {'SUM':38s} {total:+9.3f}")
    print(f"    {'residual 408 - true v':38s} {408 - true_v:+9.3f}")
    print(f"    match: {abs(total - (408 - true_v)) < 0.005}")
    print(f"\n    2^{total:.3f} = {2**total:.3f}  <-- 'the ~1.6 headline factor'")
    print()
    print("  THREE BOOKKEEPING ERRORS AND ONE NUMBER-THEORETIC ACCIDENT THAT NEARLY")
    print("  CANCEL.  No physical content whatever.\n")
    print("  R228 item b2 forbids quoting it as one number.  The range, recomputed:\n")
    print(f"    {'S_dS (nats)':>12s} {'factor':>8s} {'residual in v':>14s}")
    for S in (2.6e122, 2.9e122, 3.1e122):
        tv = math.log2(S / math.log(2))
        print(f"    {S:12.1e} {2**(408-tv):8.3f} {408-tv:14.3f}")
    print("\n    HONEST FORM: a factor 1.48-1.76, a residual 0.56-0.82 in v.")

    print("\n  ARROW TWO, REPRODUCED INDEPENDENTLY.  R228 says the search depth was")
    print("  405 (set from S_dS) and v was READ OFF the prime the search returned.")
    print("  Running that search here:\n")
    c = 1
    while not isp(c * (1 << 405) + 1):
        c += 1
    p = c * (1 << 405) + 1
    m, v2 = p - 1, 0
    while m % 2 == 0:
        m //= 2; v2 += 1
    print(f"    least prime = 1 mod 2^405 : c = {c}, p = {c}*2^405 + 1")
    print(f"    its 2-adic valuation      : v_2(p-1) = {v2}")
    print(f"    equals 3*2^408 + 1        : {p == 3 * (1 << 408) + 1}")
    print(f"\n    ARROW TWO REPRODUCED: the search at depth 405 returns a prime whose")
    print(f"    2-part is {v2}.  THE OVERSHOOT IS ARITHMETIC, NOT PHYSICAL.")
    print()
    print("  AND R228 item b3, which cuts against the banked comparand: the surface-")
    print("  mode count n/2 = 2^407 sits CLOSER to S_dS than n = 2^408 does.")
    for lbl, vv in (("n   = 2^408", 408), ("n/2 = 2^407", 407)):
        f = 2 ** (vv - true_v)
        print(f"    {lbl}: factor {f:.3f}, |log2| = {abs(vv-true_v):.3f}")
    print("    THE BETTER MATCH IS A DIFFERENT COMPARAND.")
    led("B", f"residual recomputed from scratch: {t1:+.3f}{t2:+.3f}{t3:+.3f}{t4:+.3f} "
             f"= {total:+.3f}, matching 408 - {true_v:.3f}; arrow two reproduced (search "
             f"at 405 returns 3*2^408+1, v_2 = {v2}); and 2^407 is the closer comparand")
    return true_v


# =============================================================== C
def cell_C(true_v):
    head("C. WHAT C012 ACTUALLY MEASURED -- three statements, separated")
    print("""  C012's arithmetic is fine.  Its error is that it fused three claims of very
  different standing into one headline.  Separated:

   (i)   408 is CONSISTENT with S_dS at 0.86 sigma.
         STANDS.  This is a true statement about two numbers.

   (ii)  the measurement SELECTS 408 among integers, neighbours at 46 sigma.
         STANDS, but only as a CONSISTENCY INTERVAL.  It says no other integer
         is compatible; it does not say the datum chose this one.

   (iii) the measurement is an INDEPENDENT DETERMINATION of v.
         DIES.  v is two banked steps downstream of the same datum (R228 a2).
         The parameter was set from the comparand.

  AND THE SHARP POINT, which is worse for C012 than a simple restatement: C012
  differs from the 2026 recipe in three ways -- it divides by ln 2 (fixing the
  units slip), it uses modern Lambda rather than one significant digit, and it
  adds the k = 1 offset.  Every one of those is an IMPROVEMENT to the recipe.

  So C012 is not a second channel that happens to agree.  It is a HIGHER-PRECISION
  RE-DERIVATION OF THE CALIBRATION INPUT, and its honest name is a consistency
  check of a calibration.""")
    print(f"\n  Numerically: the recipe's own corrected value is v = {true_v:.3f};")
    print(f"  C012 reported v = 407.98 +- 0.02.  The two differ by "
          f"{abs(407.98 - true_v):.3f} in v --")
    print(f"  which is the k = 1 offset ({abs(407.98 - true_v):.2f} ~ 1 minus the residual), not new information.")
    led("C", "C012's (i) consistency and (ii) interval STAND; (iii) independent "
             "determination DIES -- C012 is a higher-precision re-derivation of the "
             "calibration input, not a second channel")


# =============================================================== D
def cell_D():
    head("D. THE RETRACTION SCHEDULE")
    rows = [
        ("C012", "'the measurements select the integer depth 408 UNIQUELY'",
         "DOWNGRADED to: the measurements are CONSISTENT with 408 and exclude "
         "other integers; they do not select it, because v was set from this datum."),
        ("C012", "'validated from established SI measurements'",
         "DOWNGRADED: the SI chain is a re-derivation of a banked INPUT. R54's "
         "price on that row is 0 bits and it governs."),
        ("C017", "'the identification closes on v = 408'",
         "RESTATED: it closes on the depth already set from S_dS. Uniqueness "
         "removes the landscape; it does not remove the round trip."),
        ("C019", "the T-1 audit's '-2.9 bits' price",
         "MAY NOT BE QUOTED. R228 item d2: pricing a calibrated quantity as "
         "though it were a coincidence 'REPORTS A SIGNIFICANCE THAT DOES NOT "
         "EXIST'. The actual price is R54's: AN INPUT, 0 BITS."),
        ("C013", "'every count is a horizon-scale quantity'",
         "WRONG REASON. H2's Landauer invoice, S_obs ~ 10^104 and the CMB "
         "extinct-mode count are all independent of the Hubble scale; they are "
         "blocked by R132/R166's (n,t) freedom and by missing rendering maps. "
         "C013's CONCLUSION may survive; its stated reason does not."),
        ("C014", "the falsification schedule",
         "SURVIVES AS WRITTEN but changes meaning: R1-R4 now test a calibration's "
         "self-consistency, not a prediction's truth."),
    ]
    for r, claim, verdict in rows:
        print(f"\n  {r}  {claim}")
        print(f"      -> {verdict}")
    print()
    print("  NOTE WHAT IS NOT RETRACTED: no arithmetic. Every number C012, C017 and")
    print("  C019 computed is correct. What was wrong was their TYPE.")
    led("D", "6 retractions: C012 x2 downgraded, C017 restated, C019's -2.9 bits "
             "may not be quoted (R228 d2), C013's reason wrong, C014 survives with "
             "changed meaning; NO arithmetic retracted -- only types")


# =============================================================== E
def cell_E():
    head("E. WHAT SURVIVES")
    print("""  UNTOUCHED, because it is pure algebra and never depended on 408:
    C005  the deficit theorem: |ker phi| = 2, deficit exactly one bit, three
          coincident routes (fold image = antipodal quotient = even sector),
          verified v = 1..12 exhaustively and at v = 408 by orders.
    C006  the adjoint theorem: T* is pullback along z -> z^2, so S*S = P_even and
          SS* = I; P_even idempotent, so the deficit saturates.
    C007  parity forced; c = 1 fails unless v is a 2-power; covering congruences;
          and the KoalaBear kill-test that withdrew minimality's engineering
          grounding.
    C017 B the time-independence argument disqualifying the apparent and particle
          horizons BY TYPE.

  UNTOUCHED, because they are NEGATIVE results that never needed 408 to be a
  prediction:
    C013's obstruction (conclusion), C015's mapping table, C018's contract and
    its seven acceptance tests.

  AND ONE THING THIS SESSION DID WITHOUT KNOWING IT WAS DOING IT.  R228 item a4
  cites R134's null model on 408's numeral properties, verbatim:

    'R134's null model priced the idoneal/Pell/octagonal conjunction as AN
     ORDINARY EVENT (408 scores 3 of 29 lists, 60 numbers score >= 3, 408 ranks
     52nd of 1000)'

  C008 ran that null independently, without citing R134, on a different family
  list and a different range -- and got the same verdict:

    C008: 408 scores 3 of 39 families, ranks 127th of 4096, 196 integers score
          at least as high.  'THE COLLECT-BY-NUMERAL LAW BITES.'

  Two independent constructions, same conclusion.  That is the one place in this
  session where not having read the corpus produced a genuine replication instead
  of a duplication -- and it is worth banking as such.

  THE STANDING AFTER THIS ROUND:
    p* = 3*2^408 + 1   a banked, certified arithmetic object.  Unchanged.
    c = 3              DERIVED (R131), up to the minimality tie-break (C007).
    v = 408            UNDERIVED (R131/R122) and CALIBRATED (R228) -- and per
                       R228 a3 those are 'the same joint seen from two sides'.
                       The datum it was calibrated against is now named: S_dS.""")
    led("E", "C005/C006/C007 and C017's type argument survive (pure algebra); the "
             "negative results survive; C008 independently REPLICATED R134's null on "
             "408's numerals; standing: p* banked, c derived, v underived AND calibrated")


def main():
    print(__doc__)
    cell_A()
    tv = cell_B()
    cell_C(tv)
    cell_D()
    cell_E()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
