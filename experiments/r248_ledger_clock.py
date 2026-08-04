#!/usr/bin/env python3
"""
R248 -- THE LEDGER CLOCK.  Adjudicating notes/age_ledger_landauer.md.

The brief proposes  (age) = (missing entropy) / (erasure rate)  and asks
whether that is Landauer.  Three things need checking against the banked
text rather than against the proposal's shape:

  A. IS SECTION 1's IDENTITY NEW?  R170 ITEM b is the consult the brief
     names; read it and see what it already banks.
  B. IS THERE AN "ERASURE RATE" TO DIVIDE BY?  R228g banks a schedule.
  C. ARE THE TWO ERASURE ACCOUNTINGS THE SAME OBJECT?  R157's LEDGER(k)
     is a configuration entropy in bits; R228g's is a count of erased
     DIMENSIONS.  If they differ, the brief's division crosses them.
  D. WHAT THE CORRECT ODOMETER IS, and what its resolution does.
"""

from itertools import combinations
from math import comb, log2


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def fold_vec(v):
    m = len(v)
    h = m // 2
    return tuple(v[x] + v[x + h] for x in range(h))


def level_sizes(n, t):
    """Number of distinct objects at each fold depth (R157's tower).

    THE STOPPING CONDITION IS R170 ITEM c's CORRECTION AND IS NOT OPTIONAL.
    A first version of this function looped while m > 1, which at m = 3
    computes h = 1 and pairs y with y+1 while DROPPING the site y = 2 --
    R170 verbatim: "at size 3 the 'fold' pairs y with y+1 and drops the
    site y = 2 -- which R157's own prose says cannot happen ('Z/3 has no
    half-shift')".  That version reproduced R157's banked ERROR at (12,6),
    returning [924, 141, 19, 5] and a terminal 2.3219 bits instead of the
    corrected 19 objects and 4.2479 bits.  THE FOLD REQUIRES AN EVEN
    DOMAIN; the tower stops when one is not available."""
    cur = {tuple(1 if i in set(c) else 0 for i in range(n))
           for c in combinations(range(n), t)}
    out, m = [len(cur)], n
    while m > 1 and m % 2 == 0:
        cur = {fold_vec(v) for v in cur}
        m //= 2
        out.append(len(cur))
    return out


# ============================================================== SECTION A
rule("A. IS SECTION 1's IDENTITY NEW?  R170 ITEM b, read rather than cited")

print("  THE BRIEF's SECTION 1 CLAIM: 'the missing Hawking entropy IS the")
print("  ledger (the erased register = the radiation signature, R148; the")
print("  environment is the ledger, R235)', offered as a NAMING/STITCH.")
print()
print("  R170 ITEM b, BANKED, VERBATIM:")
print("    'THE THIRD READING IS WHAT R170 ADDS: read on the ENVIRONMENT part")
print("     (R142d's register, R144's layer 0), EVERY BIT THE LEDGER GAINS IS")
print("     A BIT THE RADIATION REGISTER RECEIVES, so the total radiated over")
print("     the tower IS the total ledger.  CHECKED AS AN IDENTITY: radiated")
print("     6.1293 / 10.8297 / 13.6517 bits against totals 6.1293 / 10.8297 /")
print("     13.6517 at the three 2-power cells, with 0.0000 bits still")
print("     accessible at the terminus.  SO CRUNCH = HEAT DEATH = COMPLETE")
print("     EVAPORATION, ONE EVENT ON THREE PARTS.'")
print()
print("  SO THE IDENTITY IS NOT A NEW STITCH -- IT IS R170's OWN BANKED")
print("  CONTENT, MEASURED, AT THREE CELLS.  What section 1 adds beyond R170")
print("  is a NAME ('the ledger clock') and the Landauer attribution.  The")
print("  brief cites R148 and R235 for it; THE ROW THAT BANKED IT IS R170,")
print("  and a future citation must say so.")
print()
print("  Re-verified here that R170's numbers are what the tower gives:")
for (n, t) in [(8, 4), (16, 4), (16, 8)]:
    ls = level_sizes(n, t)
    tot = log2(ls[0])
    print(f"    (n,t) = ({n},{t}): level sizes {ls}")
    print(f"      log2 C(n,t) = {tot:.4f}   R170 quotes "
          f"{[6.1293, 10.8297, 13.6517][[(8,4),(16,4),(16,8)].index((n,t))]}"
          f"   terminal accessible = {log2(ls[-1]):.4f}")

print()
print("  AND R170 ATTACHES TWO HYPOTHESES THE BRIEF DOES NOT CARRY, verbatim:")
print("    'HYPOTHESIS 1 ... THE FULLY-ERASED ENDPOINT REQUIRES n = 2^v -- at")
print("     (12,6) the radiated total is 5.6038 of 9.8517 bits and COMPLETE is")
print("     FALSE.  HYPOTHESIS 2, R139's stamp: at v = infinity the tower does")
print("     not close ... COMPLETE EVAPORATION IS A THEOREM WITH TWO")
print("     HYPOTHESES AND MUST NEVER BE QUOTED FLAT.'")
print("  THE BRIEF QUOTES IT FLAT.  Re-measured at the non-2-power cell:")
n, t = 12, 6
ls = level_sizes(n, t)
print(f"    (12,6): level sizes {ls}   log2 C = {log2(ls[0]):.4f}   "
      f"terminal accessible = {log2(ls[-1]):.4f}  -> NOT fully erased")
print(f"      radiated = {log2(ls[0]) - log2(ls[-1]):.4f} of "
      f"{log2(ls[0]):.4f}   R170 quotes 5.6038 of 9.8517   "
      f"MATCH = {abs((log2(ls[0])-log2(ls[-1])) - 5.6038) < 5e-4}")
print("      (this reproduces R170 ITEM c's CORRECTED tower, not R157's")
print("       banked one -- see the stopping condition's docstring: my own")
print("       first version reproduced the error R170 had already fixed.)")
print("  SO THE LEDGER CLOCK INHERITS BOTH HYPOTHESES AND MUST CARRY THEM.")


# ============================================================== SECTION B
rule("B. IS THERE AN 'ERASURE RATE' TO DIVIDE BY?")

print("  THE BRIEF's FORMULA: (age) = (missing entropy) / (erasure rate).")
print("  A division by a rate presupposes THE RATE IS CONSTANT.")
print()
print("  R228g, BANKED, VERBATIM:")
print("    'THE MISSING STAMP IS THE SCHEDULE: the fold halves the dimension")
print("     every tick, so tick k erases n/2^k bits and THE PER-TICK LANDAUER")
print("     COST HALVES EVERY TICK; the process TERMINATES at tick v; HALF THE")
print("     TOTAL IS SPENT ON THE FIRST TICK ALONE.'")
print("  and its fence: 'WHAT WAS MISSING IS THAT THE RATE IS NOT CONSTANT AND")
print("  THAT THE PROCESS STOPS.'")
print()
print("  SO THERE IS NO CONSTANT ERASURE RATE IN THE MODEL, AND THE BRIEF's")
print("  DIVISION IS NOT A WELL-FORMED OPERATION.  The schedule, re-verified:")
for v in (4, 6, 8, 20):
    n_ = 2 ** v
    per = [n_ // 2 ** k for k in range(1, v + 1)]
    print(f"    v={v:>2}  n={n_:>8}  per-tick {per[:5]}{'...' if v>5 else ''}"
          f"  sum={sum(per)} = n-1 ({sum(per) == n_-1})"
          f"  first tick = {100*per[0]/sum(per):.1f}% of total")
print()
print("  R228g ALSO PRE-EMPTS THE 'IS THIS LANDAUER?' QUESTION's TRAP, and the")
print("  brief walks into the neighbouring one.  Banked verbatim:")
print("    'THE CORPUS'S TWO ln 2's ARE THE SAME NUMERAL COUNTING DIFFERENT")
print("     THINGS.  Landauer's ln 2 is NATS PER BIT ERASED -- A UNIT, not a")
print("     rate.  R165b's H = ln 2 PER FOLD-STEP ... is A RATE.'")
print("  LANDAUER SUPPLIES A UNIT, NOT A RATE.  So even if a rate existed,")
print("  Landauer would not be it.  THE ANSWER TO 'IS THIS THE LANDAUER")
print("  PRINCIPLE?' IS YES FOR THE CONVERSION AND NO FOR THE CLOCK: Landauer")
print("  converts bits to energy; it does not supply the tick.")


# ============================================================== SECTION C
rule("C. ARE THE TWO ERASURE ACCOUNTINGS THE SAME OBJECT?  (They are not.)")

print("  THE BRIEF DIVIDES 'missing entropy' (R157's LEDGER, a CONFIGURATION")
print("  ENTROPY in bits, total log2 C(n,t)) BY a rate taken from R228g's")
print("  schedule (a count of ERASED DIMENSIONS, total n-1).  THOSE ARE TWO")
print("  DIFFERENT COUNTS WITH TWO DIFFERENT TOTALS.  Measured side by side:")
print()
print(f"  {'cell':<12}{'log2 C(n,t)':>14}{'n-1':>8}{'equal?':>9}")
for (n, t) in [(8, 4), (16, 4), (16, 6), (16, 8), (32, 6)]:
    a = log2(comb(n, t))
    print(f"  ({n},{t})".ljust(12) + f"{a:>14.4f}{n-1:>8}"
          f"{str(abs(a-(n-1)) < 1e-9):>9}")
print()
print("  AND THE CUMULATIVE SEQUENCES DIVERGE, WHICH IS THE PART THAT MATTERS")
print("  BECAUSE A CLOCK IS A CUMULATIVE READING:")
for (n, t) in [(8, 4), (16, 8)]:
    ls = level_sizes(n, t)
    tot = log2(ls[0])
    ledger = [tot - log2(s) for s in ls]
    dims, acc = [], 0
    for k in range(len(ls)):
        dims.append(acc)
        if k < len(ls) - 1:
            acc += n // 2 ** (k + 1)
    print(f"    ({n},{t})")
    print(f"      R157 LEDGER(k) / total  : "
          f"{[round(x/tot, 3) for x in ledger]}")
    print(f"      R228g dims erased / n-1 : "
          f"{[round(x/(n-1), 3) for x in dims]}")
print()
print("  THE TWO NORMALISED CLOCKS DISAGREE AT EVERY INTERIOR TICK.  SO THE")
print("  BRIEF's SECTION 1 COLLECTS TWO DIFFERENT ERASURE ACCOUNTINGS UNDER")
print("  ONE WORD ('erased information') AND THEN DIVIDES ONE BY THE OTHER.")
print("  THIS IS THE COLLECT-BY-* CATEGORY, and the corpus has the precedent:")
print("  a prior round banked 'is log2[C(n,t)C(n-t,t)] = n exactly at the")
print("  prize?  NO, and the confusion is a conflation of two objects.'")
print()
print("  NOTE THE NEAR-MISS THAT MAKES THE CONFLATION TEMPTING at the prize:")
np_, tp_ = 2 ** 20, 520192
print(f"    log2 C(2^20, {tp_}) = 1048519.51   n-1 = {np_-1}"
      f"   difference {np_-1-1048519.51:.1f}")
print("  THEY AGREE TO FIVE SIGNIFICANT FIGURES AND ARE NOT THE SAME NUMBER.")
print("  A clock built on the coincidence would be right to 5 digits and")
print("  wrong in kind.")


# ============================================================== SECTION D
rule("D. WHAT THE CORRECT ODOMETER IS -- and what happens to its resolution")

print("  THE ODOMETER SURVIVES THE CORRECTION, IN A SHARPER FORM.  R157's")
print("  LEDGER(k) = log2 C(n,t) - log2(level size at k) is STRICTLY")
print("  INCREASING in k because the tower's level sizes strictly decrease.")
print("  SO k IS RECOVERABLE FROM LEDGER(k) BY INVERSION -- NOT BY DIVISION.")
print("  No rate is needed and none exists.")
print()
print(f"  {'cell':<12}{'levels':>34}{'LEDGER strictly increasing?':>30}")
for (n, t) in [(8, 4), (16, 4), (16, 6), (16, 8)]:
    ls = level_sizes(n, t)
    tot = log2(ls[0])
    led = [tot - log2(s) for s in ls]
    mono = all(led[i] < led[i + 1] - 1e-12 for i in range(len(led) - 1))
    print(f"  ({n},{t})".ljust(12) + f"{str(ls):>34}{str(mono):>30}")
print()
print("  AND THE RESOLUTION IS NOT UNIFORM, which is a real property of the")
print("  clock and not a defect of the reading.  Per-tick ledger increment:")
print(f"  {'cell':<10}{'LEDGER increments (bits/tick)':<40}"
      f"{'max/min':>9}{'  vs Landauer first-tick share'}")
for (n, t) in [(8, 4), (16, 4), (16, 6), (16, 8), (32, 6)]:
    ls = level_sizes(n, t)
    tot = log2(ls[0])
    led = [tot - log2(s) for s in ls]
    inc = [led[i + 1] - led[i] for i in range(len(led) - 1)]
    v = len(inc)
    share = (n // 2) / (n - 1)
    print(f"  ({n},{t})".ljust(10)
          + str([round(x, 3) for x in inc]).ljust(40)
          + f"{max(inc)/min(inc):>9.2f}" + f"   {100*share:.1f}%")
print()
print("  A CORRECTION TO THIS ROUND'S OWN FIRST READING, RECORDED.  I wrote")
print("  that the ledger clock 'ticks hardest early and barely moves late --")
print("  the same shape R228g banked', i.e. a CONSONANCE.  MY OWN NUMBERS")
print("  REFUTE IT: the LEDGER increments are NEAR-UNIFORM (max/min about 1.2")
print("  at every cell, and at (16,8) the SECOND tick is LARGER than the")
print("  first), while the Landauer/dimension cost puts ~50% on tick one.")
print("  THE TWO SCHEDULES DIFFER NOT ONLY IN TOTAL BUT IN SHAPE -- one is")
print("  geometric and violently front-loaded, the other is nearly flat.")
print()
print("  AND THAT IS EXACTLY WHY THE BRIEF's DIVISION IS TEMPTING AND WRONG.")
print("  BECAUSE THE LEDGER INCREMENTS ARE NEAR-UNIFORM, A DIVISION BY *THE")
print("  LEDGER'S OWN* AVERAGE RATE WOULD BE APPROXIMATELY RIGHT.  The brief")
print("  divides instead by the LANDAUER rate, which belongs to the other")
print("  schedule and is front-loaded by a factor of 2^v across the tower.")
print("  THE ERROR IS NOT 'dividing when one should invert' -- IT IS TAKING")
print("  THE RATE FROM THE WRONG BOOK.  Inversion is still the exact answer;")
print("  division by the ledger's own mean rate is the honest approximation;")
print("  division by the Landauer rate is neither.")
print()
print("  SO SECTION 1 BANKS, WITH THREE CORRECTIONS:")
print("    (1) the identity is R170 ITEM b's, not a new stitch;")
print("    (2) it carries R170's TWO HYPOTHESES (n = 2^v, finite v);")
print("    (3) the clock is read by INVERTING a schedule, never by DIVIDING")
print("        by a rate -- there is no rate, and Landauer supplies a UNIT.")


# ============================================================== SECTION E
rule("E. SECTION 2's FENCE, AND SECTION 3's WALLS")

print("  SECTION 2 -- 'ESCAPE' CORRECTS TO 'TRANSFER'.  The correction is")
print("  right and its warrant is stronger than the brief states.  R157's")
print("  budget identity is the WHOLE book: ACCESSIBLE + LEDGER = log2 C(n,t),")
print("  a conserved total with no third column, re-verified above at four")
print("  cells.  There is nowhere for anything to go.  R243's single-stage")
print("  scope fence independently admits no exterior.  SO 'the missing")
print("  entropy is missing FROM the universe' IS FALSE IN-MODEL: it is the")
print("  transferred-to-ledger column of a conserved total.")
print()
print("  TWO-ROW ON THE GR SIDE [OK], as instructed:")
print("    ROW 1 (in-model, EXACT): the total is conserved and the ledger")
print("      column is the transfer; nothing escapes because there is no")
print("      exterior in the formalism.")
print("    ROW 2 (GR, OWN-KNOWLEDGE, NO RENDERING MAP): 'energy escaping the")
print("      universe' is not a defined operation in general relativity, and")
print("      de Sitter Gibbons-Hawking radiation is HORIZON-RELATIVE -- an")
print("      observer-dependent thermal reading, not a leak to an outside.")
print("    THE TWO ROWS AGREE THE ESCAPE FRAMING IS WRONG AND THEY AGREE FOR")
print("    DIFFERENT REASONS, so they are NOT evidence for one another and")
print("    must never be cited together as a single result.")
print()
print("  SECTION 3 -- BOTH WALLS STAND, RE-CITED AND NOT RE-DERIVED.")
print("    WALL 1 (sealed odometer): the ledger is exactly the traced-out")
print("      register; depth-unreadability is triple-banked -- R205 (the")
print("      meter is fold-invariant by theorem, so I(meter;k) = 0 exactly),")
print("      R231 (C(k) is depth-blind), R230.  THE ODOMETER EXISTS AND IS")
print("      SEALED, and that is a structural claim, not a lament.")
print("    WALL 2 (the mapping): reading the clock in seconds and joules needs")
print("      the universe's (n,t).  R240 established that THIS EXACT MAPPING")
print("      -- its mapping (ii), the ledger increment -- COULD NOT BE POSED,")
print("      while the posable naive alternative failed by ~142x.  The")
print("      external shortcut is R228's calibration: an input returning")
print("      itself.")
print()
print("  AND THE R247 SENTENCE TRANSFERS, WITH ATTRIBUTION: 'an identity")
print("  restates its subject rather than bounding it' (R247, on the norm")
print("  ledger).  HERE THE VERB CHANGES AND THE FORM DOES NOT -- an identity")
print("  restates its subject rather than MEASURING it.  Age-as-missing-")
print("  entropy is the model's own DEFINITION of age, so computing it")
print("  requires exactly the hidden quantities it was meant to bypass.")
print()
print("  COUNTING LAW: nothing here touches the fibre-vs-block gap.  A clock")
print("  built from a conserved budget supplies no constraint, bound or")
print("  computation on it.  BIT-GAIN 0.0000.  RENDERING MAP: MISSING and")
print("  DECLINED for every real-world number -- both calibrations are inputs.")
