#!/usr/bin/env python3
"""R301-ADDENDUM -- two corrections found while answering the coordinator's
"what next" question.  Both are derived here, neither was in the round.

CORRECTION 1 (against MY OWN R301 row).  I banked "past phi = 64 the binding
cost is integer factorisation of the ledger values" as a THIRD frontier axis.
The coordinator asked whether that axis is soft in the direction that carries
the payoff.  IT IS, and my row overstated it.  P_max enters the verdict only
through two comparisons, and they need OPPOSITE kinds of knowledge:

    BELOW(p)  fires when  p <= P_max   -- needs a LOWER bound on P_max
    ABOVE(p)  fires when  p >  P_max   -- needs an UPPER bound on P_max

A partial factorisation yields a LOWER bound (any admissible prime factor you
actually find). So BELOW is certifiable from partial factorisation and ABOVE
is not. BELOW is the direction carrying the applied payoff. THE THIRD AXIS IS
BINDING ONLY FOR THE ABOVE MARKS -- which is exactly the set I had already
flagged as the fragile ones. Quantified below.

CORRECTION 2, AND IT IS THE LARGER ONE (against R292, and against the whole
P_max-crossing lane).  R281's bound is a THEOREM and it is q=1-general:

    log2 P_max(n,t,q=1)  <=  (phi/2) log2(4t) = (n/4) log2(4t)

R292 read that column as a FAILURE ("at (128,2) the theorem is 32 bits too
weak").  THE INVERSE READING WAS NEVER TAKEN: wherever the bound is BELOW a
field prime, the theorem CERTIFIES ABOVE for free, with no ledger at all.
Applied to R292's own 25 alive cells this turns out to cover almost the whole
table -- computed below, not asserted.

Run: python3 experiments/r301_addendum_theorem_column.py
"""
from math import log2

PRIMES = [
    ("BabyBear",   2 ** 31 - 2 ** 27 + 1),
    ("Mersenne31", 2 ** 31 - 1),
    ("Goldilocks", 2 ** 64 - 2 ** 32 + 1),
    ("BN254-Fr",   21888242871839275222246405745257275088548364400416034343698204186575808495617),
    ("Stark252",   2 ** 251 + 17 * 2 ** 192 + 1),
]

# R292's alive cells at q = 1 (the ones its crossing table scores).
CELLS = [(4, 1), (4, 2), (8, 1), (8, 2), (8, 3), (8, 4),
         (16, 1), (16, 2), (16, 3), (16, 4), (16, 5), (16, 6), (16, 7), (16, 8),
         (32, 1), (32, 2), (32, 3), (32, 4), (32, 8), (32, 12), (32, 15),
         (64, 2)]


def rule(s):
    print("\n" + "=" * 78)
    print(s)
    print("=" * 78)


def bound_bits(n, t):
    return (n / 4) * log2(4 * t)


rule("1  HOW MANY OF R292's MARKS EVER NEEDED THE ENUMERATION?")
print("""  A cell/prime mark is FREE if R281's theorem alone decides it:
  bound_bits(n,t) < log2 p  =>  P_max < p  =>  ABOVE, no ledger required.
  Mersenne31 is excluded throughout: v2(p-1) = 1, the census does not exist
  (R292b), so it is not a mark at all.
""")
free = needed = 0
need_rows = []
for (n, t) in CELLS:
    b = bound_bits(n, t)
    for nm, p in PRIMES:
        if nm == "Mersenne31":
            continue
        if b < log2(p):
            free += 1
        else:
            needed += 1
            need_rows.append((n, t, nm, b, log2(p)))
tot = free + needed
print(f"  cell x prime marks in R292's table (4 admissible primes x "
      f"{len(CELLS)} cells) : {tot}")
print(f"    DECIDED BY R281's THEOREM ALONE, NO ENUMERATION : {free}  "
      f"({100*free/tot:.1f}%)")
print(f"    GENUINELY REQUIRED THE ENUMERATED LEDGER        : {needed}  "
      f"({100*needed/tot:.1f}%)")
print()
print("  THE MARKS THAT ACTUALLY NEEDED THE LEDGER, all of them:")
print(f"    {'cell':>10} {'prime':>11} {'R281 bound':>11} {'log2 p':>9}")
for (n, t, nm, b, lp) in need_rows:
    print(f"    {f'({n},{t})':>10} {nm:>11} {b:>11.2f} {lp:>9.2f}")
print()
print(f"  LARGEST R281 BOUND OVER ALL {len(CELLS)} ALIVE CELLS: "
      f"{max(bound_bits(n,t) for n,t in CELLS):.2f} bits.")
print("  R292's headline reads 'Goldilocks, BN254-Fr and Stark252: zero cells")
print("  below, 25 of 25 above'.  EVERY ONE OF THOSE MARKS IS A COROLLARY OF")
print("  R281 IN CLOSED FORM.  The exponential enumeration was not what")
print("  established them.  ONLY BabyBear's marks needed the ledger, and R292")
print("  measured BabyBear BELOW at exactly one of them -- (64,2).")

rule("2  THE CROSSING BOUNDARY IN CLOSED FORM, AND ITS RETRO-PREDICTIONS")
print("""  The theorem-free region is exactly (phi/2) log2(4t) < log2 p, i.e.

      n  <  4 log2(p) / log2(4t)                      [THEOREM, from R281]

  A HYPERBOLA IN (n, t), not a frontier in n alone.  Inside it the gap is
  unconditional AND FREE.  The first rung that can possibly cross is the
  first power of two at or past that boundary.  Checked against every
  measured first-BELOW in the corpus:
""")
print(f"  {'prime':>11} {'log2 p':>8} {'n* = 4b/log2(4t)':>18} "
      f"{'first rung >= n*':>17} {'MEASURED first BELOW':>21}")
observed = {"BabyBear": "(64,2)  [R292]", "Goldilocks": "(128,2) [R301]",
            "BN254-Fr": "not reached", "Stark252": "not reached"}
for nm, p in PRIMES:
    if nm == "Mersenne31":
        continue
    b = log2(p)
    nstar = 4 * b / log2(8)          # t = 2
    rung = 1
    while rung < nstar:
        rung *= 2
    print(f"  {nm:>11} {b:>8.2f} {nstar:>18.1f} {f'({rung},2)':>17} "
          f"{observed[nm]:>21}")
print()
print("  TWO FOR TWO ON THE TWO CELLS ANYONE HAS MEASURED, and the two")
print("  unmeasured predictions land on the SAME rung, (512,2).")
print()
print("  WHAT IS A THEOREM AND WHAT IS NOT, kept apart (R287):")
print("    THEOREM  : P_max <= 2^((phi/2)log2(4t)).  So NO crossing can occur")
print("               strictly inside the hyperbola.  This half is free and")
print("               unconditional and is what section 1 uses.")
print("    NOT A BOUND : that P_max actually LANDS at 0.71-0.77 of the bound")
print("               (four rungs: 0.7322, 0.7531, 0.7143, 0.7688) and so")
print("               crosses immediately outside it.  FOUR POINTS, A FIT,")
print("               AND AN EXTRAPOLATION IS NOT A BOUND.  It is why the")
print("               boundary PREDICTS well; it may not be cited as one.")

rule("3  CORRECTION 1 QUANTIFIED -- WHICH VERDICTS THE FACTORISATION AXIS BINDS")
print("""  At (256,2) 428 of 6,210 values resisted a declared rho cap, so P_max is
  known only as >= 2^147.6034.  Which marks does that actually cost?
""")
LB = 147.6034
BOUND256 = bound_bits(256, 2)
print(f"  known lower bound on log2 P_max(256,2) : {LB:.4f}")
print(f"  R281 upper bound at the same cell      : {BOUND256:.0f}")
print(f"  {'prime':>11} {'log2 p':>8}  verdict on partial factorisation")
for nm, p in PRIMES:
    if nm == "Mersenne31":
        continue
    b = log2(p)
    if b <= LB:
        v = "BELOW -- CERTIFIED (lower bound suffices)"
    elif b > BOUND256:
        v = "ABOVE -- CERTIFIED by R281's theorem, no factoring needed"
    else:
        v = "UNDECIDED -- needs the UPPER bound, i.e. full factorisation"
    print(f"  {nm:>11} {b:>8.2f}  {v}")
print()
print("  SO THE FACTORISATION AXIS BINDS EXACTLY THE BAND")
print("      2^147.60  <  p  <=  2^192")
print("  and nothing else at this cell.  BN254-Fr (2^253.60) and Stark252")
print("  (2^251) are ABOVE the R281 BOUND ITSELF at (256,2), so they need no")
print("  factorisation at all -- they are free.  MY ROW OVERSTATED THE AXIS:")
print("  it binds no verdict currently in the table.  It would bind at")
print("  (512,2), where R281's bound is 384 and both large primes fall")
print("  strictly inside the undecided band.")
print()
print("  AND THE PRACTICAL CONSEQUENCE THE COORDINATOR ASKED FOR: certifying")
print("  BELOW at (512,2) needs ONE admissible prime factor above 2^253.6 in")
print("  ONE ledger value -- not the factorisation of all of them.  At")
print("  (128,2) the witness was N = 2^2 * P_max, found by stripping powers")
print("  of two and testing the cofactor.  THE ENUMERATION (1.73 h) DOMINATES")
print("  AND THE FACTORING HALF IS A COFACTOR-PRIMALITY PASS, NOT A SIEVE.")

rule("4  WHAT THIS DOES TO THE LANE")
print("""  The design rule R292 banked is

      "FOR CELLS WHERE THE LEDGER IS COMPUTABLE, THE GAP IS A THEOREM"

  and section 1 shows that is not what carried its own table.  The rule the
  evidence supports is stronger, closed-form, and needs no ledger:

      FOR EVERY CELL WITH (phi/2) log2(4t) < log2 p, THE GAP IS A THEOREM
      -- UNCONDITIONALLY, AT NO COMPUTATIONAL COST, AT EVERY n.

  The enumerated ledger is needed ONLY in the band between that hyperbola
  and where P_max actually lands, which the four measured rungs put at
  roughly 0.4 bits of n -- ABOUT ONE RUNG.  The computable frontier and the
  crossing boundary are different curves, and the program has been spending
  exponential precomputation to reach the second while the first was free.
""")
