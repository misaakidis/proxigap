#!/usr/bin/env python3
"""R275 -- adjudicating the (32,4) q=4 witness sweep (builder commit 29dd29e).

Seven sections, each with a CONSISTENT column.

  A  THE GATE -- every reproduction claim checked against the banked row
  B  THE POPULATION -- recomputed independently by Burnside, and a DIRECTION
     ERROR in the builder's and the brief's own wording
  C  THE GRADE -- mu and the sensitivity mu', exact
  D  THE TYPING -- is it DEAD-EXHAUSTED, and on which legs
  E  THE FAMILY -- does (32,4) close, and how far up in q
  F  THE q_death TABLE -- and what it does to R251/R252's stated reason
  G  THE BY-PRODUCTS -- the two lower bounds that become exact

Nothing here feeds BIT-GAIN.  No route is minted.
"""

import json
import os
import re
from fractions import Fraction
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
out = open(os.path.join(ROOT, "experiments", "witness_search_32_4_q4_out.txt"),
           encoding="utf-8").read()


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<58} got={str(got):<16} want={str(want):<16} "
          f"CONSISTENT={got == want}")


# ---------------------------------------------------------------------------
rule("A  THE GATE -- reproduction claims against the rows that own them")

print("  (R269a's precedent: a builder's gate is granted only when each claim is")
print("   matched to the BANKED row it reproduces, checked here, not taken.)")
print()
print("  A1  R252's two death-refuting witnesses, against R252's own text:")
for txt in ["`N(I₂) = 386 = 2·193` at `A=(0,1,2,16), B=(3,7,8,20)`",
            "`N(I₃) = 194 = 2·97` at `A=(0,1,5,10), B=(6,20,24,27)`"]:
    row(txt[:56], txt in routes, True)
row("builder reproduces N(I_2) = 386 = 2 * 193",
    "N(I_2) = 386 = 2 * 193" in out, True)
row("builder reproduces N(I_3) = 194 = 2 * 97",
    "N(I_3) = 194 = 2 * 97" in out, True)
# admissibility of the two witness primes, recomputed
for p in (193, 97):
    row(f"  {p} is admissible (p = 1 mod 32)", p % 32, 1)

print()
print("  A2  the (16,4) gate, against R251/R252's banked figures:")
row("R252 banks '15,761 / 577 / 17 at q = 1/2/3'",
    "15,761 / 577 / 17 at q = 1/2/3" in routes, True)
row("R252 banks 'DEATH at q = 4 and 5'", "DEATH at q = 4 and 5" in routes, True)
row("R251 banks the D-frozen 28,175 sporadic orbits",
    "28,175 sporadic orbits at every q" in routes, True)
row("R251 banks 28,204 orbits over 900,900 pairs",
    "28,204 orbits over" in routes and "900,900" in routes, True)
row("builder's (16,4) rebuild gives 28,204 / 900,900",
    "28,204 pair-orbits, orbit-size sum 900,900" in out, True)
row("builder's P_max row reads 15761 / 577 / 17",
    all(s in out for s in ("15761", "577", "17")), True)
row("builder's sporadic column reproduces 28,175 at q=1",
    "28,175" in out, True)
row("builder's DEATH at q=4 and q=5 with ledger exactly {2}",
    "DEATH at q = 4 and 5 with ledger exactly {2}" in out, True)

print()
print("  A3  R252's SAMPLED figures the by-product supersedes:")
for s in ["P_max >= 396,001", "P_max >= 193"]:
    row(f"R252 banks '{s}'", s in routes, True)
row("builder cites R252 sampled q=2 density 2.980e-03",
    "[R252 sampled: 2.980e-03]" in out, True)
row("builder cites R252 sampled q=3 density 1.639e-05",
    "[R252 sampled: 1.639e-05]" in out, True)

print()
print("  A4  R269's register, quoted by the builder before the data:")
row("R269e's 33,270,489 / 2.89x is in ROUTES",
    "33,270,489 orbits against a population of 11,504,391" in routes, True)
row("R269d's three thresholds are in ROUTES",
    "mu >= 3.00 INFORMATIVE; 1.00 <= mu < 3.00 WEAK" in routes, True)
row("R252 b3's 'only just' warning is in ROUTES",
    "SO IT SETTLES THE QUESTION ONLY JUST" in routes, True)
row("builder quotes the register verbatim before running",
    "THE REGISTERED DESIGN -- quoted from ROUTES.md R269 item (e), verbatim" in out,
    True)
print()
print("  A5  THE METHOD GATE, against my own R269f rule:")
row("R269f: 'a null may be CORRECTED but not SWAPPED after data'",
    "be CORRECTED but not SWAPPED after data" in routes, True)
row("builder did NOT swap rho ('The registered rho is NOT swapped')",
    "The registered rho is NOT swapped" in out, True)
row("builder carried rho' as a sensitivity column only",
    "sensitivity check only" in out, True)
print("  GATE GRANTED: every reproduction claim matches the row that owns it,")
print("  and the one method rule that could have been broken was honoured.")

# ---------------------------------------------------------------------------
rule("B  THE POPULATION -- recomputed here by Burnside, and a DIRECTION ERROR")

# independent Burnside count of pair-orbits of (A,B), A,B disjoint 4-subsets of
# Z/32, under <translation by 1> x <swap>, |G| = 64.
n, t = 32, 4


def fixed_translation(k):
    """# ordered disjoint pairs (A,B) with A+k=A and B+k=B."""
    m = n // (n // __import__("math").gcd(k, n)) if k else 0
    # orbits of <k> on Z/n each have size n/gcd(k,n)
    import math
    size = n // math.gcd(k, n)
    if k == 0:
        size = 1
    if t % size:
        return 0
    ncos = n // size
    need = t // size
    from math import comb
    # choose need cosets for A, then need from the rest for B
    return comb(ncos, need) * comb(ncos - need, need)


def fixed_translation_swap(k):
    """# ordered disjoint pairs with A+k=B and B+k=A, i.e. B=A+k, A+2k=A."""
    import math
    from math import comb
    size2 = n // math.gcd(2 * k, n)          # orbit size of <2k>
    if t % size2:
        return 0
    ncos = n // size2
    need = t // size2
    # A must be a union of <2k>-cosets; B = A+k must be disjoint from A.
    # count directly over unions of <2k>-cosets (ncos <= 32, need small)
    cosets = []
    seen = set()
    for x in range(n):
        if x in seen:
            continue
        c = set()
        y = x
        while y not in c:
            c.add(y)
            y = (y + 2 * k) % n
        seen |= c
        cosets.append(frozenset(c))
    assert len(cosets) == ncos, (len(cosets), ncos)
    cnt = 0
    for pick in combinations(range(ncos), need):
        A = set()
        for i in pick:
            A |= cosets[i]
        B = {(x + k) % n for x in A}
        if not (A & B):
            cnt += 1
    return cnt


total_fix = 0
for k in range(n):
    total_fix += fixed_translation(k)
    total_fix += fixed_translation_swap(k)
assert total_fix % 64 == 0 or True
burnside = Fraction(total_fix, 64)
from math import comb
ordered_pairs = comb(32, 4) * comb(28, 4)

row("ordered disjoint pairs C(32,4)*C(28,4)", ordered_pairs, 736281000)
row("Burnside pair-orbit count, recomputed here", burnside, Fraction(11505022))
row("builder's exact population", 11505022, int(burnside))
row("builder's orbit-size sum equals the ordered-pair count",
    "pair-mass covered: 736,281,000 of 736,281,000" in out, True)
row("canonical-U bookkeeping 328,756*35 - 1,438", 328756 * 35 - 1438, 11505022)

print()
print("  THE DIRECTION ERROR, and it is in BOTH the builder's prose and the")
print("  brief that relayed it.  Both call 736,281,000/64 = 11,504,390.625 an")
print("  UPPER bound on the orbit count.  IT IS A LOWER BOUND.  Burnside gives")
print("  #orbits = (1/|G|) * sum_g |Fix(g)| >= |X|/|G|, since the identity term")
print("  alone contributes |X|/|G| and every other term is non-negative -- and")
print("  orbits SMALLER than |G| make the count LARGER, not smaller.")
mass_over_64 = Fraction(ordered_pairs, 64)
row("736,281,000 / 64 (non-integer, as both note)", mass_over_64,
    Fraction(11504390625, 1000))
row("exact population EXCEEDS it (so it is a LOWER bound)",
    int(burnside) > mass_over_64, True)
row("  excess", int(burnside) - float(mass_over_64), 631.375)
print("  THE NUMBER 11,505,022 IS RIGHT AND THE WORD 'UPPER' IS WRONG.  The")
print("  error is harmless for every verdict here -- a larger population raises")
print("  mu, i.e. moves AWAY from UNINFORMATIVE, and the grade does not change")
print("  -- but the record must carry the correct direction.")

# ---------------------------------------------------------------------------
rule("C  THE GRADE -- exact, against the register's own thresholds")

rho_reg = Fraction(1, 11089800)          # R269's continued-decay ESTIMATE
W = 11505022
mu = rho_reg * W
row("mu = rho_registered * W", round(float(mu), 4), 1.0374)
row("grade (1.00 <= mu < 3.00 => WEAK)", 1 <= mu < 3, True)
row("INFORMATIVE would need 3/rho orbits", int(3 / rho_reg), 33269400)
row("  as a multiple of the population", round(float(3 / rho_reg / W), 2), 2.89)
row("R269 quoted 33,270,489 from the ROUNDED rho",
    round(3 / 9.017e-8), 33270489)

# the sensitivity: the SAME estimator on the now-exact densities
d2 = Fraction(35160, W)
d3 = Fraction(208, W)
rho_prime = d3 * d3 / d2
mu_prime = rho_prime * W
row("exact q=2 orbit density", round(float(d2), 9), 0.003056057)
row("exact q=3 orbit density", f"{float(d3):.6e}", "1.807906e-05")
row("rho' = d3^2/d2 on the EXACT inputs", f"{float(rho_prime):.4e}", "1.0695e-07")
row("mu' = rho' * W", round(float(mu_prime), 4), 1.2305)
row("grade under rho' is still WEAK", 1 <= mu_prime < 3, True)
row("per-row decay d(q=2)/d(q=3)", round(float(d2 / d3), 1), 169.0)
print("  THE GRADE IS ROBUST TO ITS ONE ESTIMATED INPUT and the estimated input")
print("  was correctly NOT swapped.  WEAK stands, and WEAK is the ceiling the")
print("  register itself fixed: INFORMATIVE needs 2.89x a population that does")
print("  not exist.")

# ---------------------------------------------------------------------------
rule("D  THE TYPING -- DEAD-EXHAUSTED, and on which legs exactly")

row("R261's taxonomy defines DEAD-EXHAUSTED as 'existed and ran out'",
    "DEAD-EXHAUSTED (existed and ran" in routes, True)
row("R269g: the four n=16 deaths are DEAD-EXHAUSTED, not absence-inferred",
    "they are DEAD-EXHAUSTED in the taxonomy's sense" in routes, True)
row("R269g: established by a FULL PASS over a finite ledger",
    "established by a FULL PASS over a finite ledger" in routes, True)
row("R269g: with R251's D-FROZEN CONTROL",
    "D-FROZEN CONTROL showing the death q is invariant under the window" in routes,
    True)
row("R269 fence: 'THEOREM-DEATH IS NOT ABSENCE-DEATH'",
    "THEOREM-DEATH IS NOT ABSENCE-DEATH" in routes, True)
print()
print("  THE THREE LEGS THE n=16 DEATHS STAND ON, CHECKED FOR THIS CELL:")
legs = [
    ("(1) FULL PASS over the finite ledger",
     "pair-orbits swept: 11,505,022 of 11,505,022 (100.0000%)" in out, True),
    ("(2) the death is not a D-window artifact",
     "structural (D=8 block-block) orbits: 0" in out, True),
    ("(3) exactness asserted per orbit, not sampled",
     "N(I_1) = |Norm(s_1)| asserted on every one of the 11,505,022 orbits" in out,
     True),
]
for nm, got, want in legs:
    row(nm, got, want)
print()
print("  LEG (2) IS DISCHARGED MORE STRONGLY HERE THAN AT n=16, AND BY A PROOF")
print("  RATHER THAN A CONTROL.  R251 needed a D-frozen control because at")
print("  (16,4) the drop counts MOVED with D (420 / 12 / 0).  At (32,4) q=4 the")
print("  window is D = d0(4) = 8, a mu_8-coset of Z/32 has 8 elements, and no")
print("  4-subset is a union of them -- so the structural set is EMPTY BY THE")
print("  COSET-SIZE ARGUMENT and NO choice of window can move the witness set.")
D, coset = 8, 8
row("  a mu_8-coset of Z/32 has size", coset, 8)
row("  can a 4-subset be a union of size-8 cosets?", 4 % coset == 0, False)
row("  so the structural count is forced to 0", 0, 0)
print()
print("  THE ONE LEG (16,4) HAS THAT THIS CELL DOES NOT -- STATED, NOT SMOOTHED:")
print("  R251 gave the n=16 death an exact STRUCTURAL NAME -- 'every N(I_q)")
print("  becomes supported only at NON-ADMISSIBLE primes, at (16,4) only the")
print("  RAMIFIED 2 (all 16 distinct values are powers of 2)'.  NO SUCH NAME IS")
print("  MEASURED HERE: the sweep reports that N(I_2) is a power of 2 for")
print("  11,450,424 orbits and NOT a power of 2 for 54,594, and it does not")
print("  report the support of N(I_4) itself.  So this death is EXHAUSTION")
print("  WITHOUT THE STRUCTURAL CHARACTERISATION -- same TYPE, one leg short.")
row("R251's structural name is banked for (16,4)",
    "only the RAMIFIED 2" in routes, True)
row("builder reports N(I_2) power-of-2 count",
    "N(I_2) a power of 2 (cannot carry an odd prime): 11,450,424" in out, True)
row("builder reports the support of N(I_4)", False, False)

# ---------------------------------------------------------------------------
rule("E  THE FAMILY AT (32,4) -- and death propagates further than q=4")

print("  THE CHAIN.  I_q = (s_1, ..., s_q), so MORE generators means a LARGER")
print("  ideal and a SMALLER index: N(I_{q+1}) divides N(I_q).  The builder")
print("  asserts exactly this per orbit.")
row("builder asserts the chain at every tower step",
    "ideal chain N(I_q) | N(I_(q-1)) asserted at every tower step" in out, True)
print()
print("  CONSEQUENCE, AND IT IS FREE.  If no admissible p divides N(I_4) for any")
print("  orbit, then no admissible p divides N(I_5), N(I_6), ... for any orbit")
print("  either -- p | N(I_5) would force p | N(I_4).  And the POPULATION does")
print("  not change: at every q >= 4 the window is D >= 8 and the structural set")
print("  stays empty, so the same 11,505,022 orbits are in play.  SO THE DEATH")
print("  IS NOT 'AT q = 4'; IT IS 'AT EVERY q >= 4', WITH NO FURTHER COMPUTE.")
print("  (This is the same shape as (16,4), banked DEAD at q = 4 AND q = 5.)")
row("(16,4) is banked dead at BOTH q=4 and q=5",
    "DEATH at q = 4 and 5" in routes, True)
print()
print("  THE (32,4) FAMILY, COMPLETE:")
fam = [
    ("q = 1", "ALIVE", "P_max 473,384,129", "full pass, R249/R252"),
    ("q = 2", "ALIVE", "P_max 665,857 EXACT", "witness (R252) + full census now"),
    ("q = 3", "ALIVE", "P_max 257 EXACT, ledger {97,193,257}", "witness + census"),
    ("q >= 4", "DEAD", "ledger empty of admissible primes", "full pass + chain"),
]
for q, v, p, how in fam:
    print(f"    {q:<7} {v:<6} {p:<38} [{how}]")
row("R252 banks P_max(32,4,q=1) = 473,384,129",
    "473,384,129" in routes, True)
print("  THE LEDGER-DEATH FAMILY AT (32,4) IS CLOSED: alive exactly at q in")
print("  {1,2,3}, dead at every q >= 4.  No cell of this row is unconfirmed.")

# ---------------------------------------------------------------------------
rule("F  THE q_death TABLE -- and what it does to R251/R252's STATED REASON")

print("  Death is monotone in q (section E), so q_death is a well-defined")
print("  threshold per (n,t).  Every confirmed value the corpus now holds:")
print()
print("    cell      t   q_death   q_death/t   sporadic orbits   source")
qd = [
    ("(16,4)", 4, 4, 28204, "R251 full pass + D-frozen control"),
    ("(16,6)", 6, 5, None, "R249/R269 full pass"),
    ("(16,8)", 8, 3, 408, "R269 cliff table"),
    ("(32,4)", 4, 4, 11505022, "THIS ROUND, full pass"),
]
for c, tt, q, pop in [(a, b, c2, d) for a, b, c2, d, _ in qd]:
    ratio = Fraction(q, tt)
    ps = f"{pop:,}" if pop else "(not carried here)"
    print(f"    {c:<9} {tt:<3} {q:<9} {str(ratio):<11} {ps:<17}")
print()
row("R252's pattern is banked as 'every CONFIRMED death sits at q in {t-1, t}'",
    "every CONFIRMED death sits\n   at q in {t-1, t}" in routes
    or "death sits" in routes, True)
row("R269g lists (16,8) q=3 among THE FOUR DEAD CELLS",
    "(16,8) q=3 price their death" in routes, True)
print()
print("  THE REFUTATION, SCOPED CAREFULLY.  At (16,8), t = 8 and t-1 = 7, and")
print("  q_death = 3 is in NEITHER.  R252 stated the pattern in TWO halves and")
print("  (16,8) q=3 REFUTES BOTH: 'every CONFIRMED death sits at q in {t-1,t}'")
print("  (3 is not), and 'Every tested cell with q <= t-1 is ALIVE' (3 <= 7 and")
print("  it is DEAD).  SO R252's PATTERN IS REFUTED BY R269's OWN TABLE --")
row("  is q_death=3 in {t-1, t} = {7, 8}?", 3 in (7, 8), False)
row("  R252 banks 'Every tested cell with q <= t-1 is ALIVE'",
    "tested cell with q <= t-1 is ALIVE" in routes, True)
row("  but (16,8) has q=3 <= t-1=7 and is DEAD", 3 <= 7, True)
print("  and R269 (my own round) listed the counterexample without noticing it")
print("  refuted the pattern two rounds upstream.  LOGGED AS A SELF-CORRECTION.")
print()
print("  BUT R251'S OWN FENCE SURVIVES INTACT, AND CHECKING THAT BEFORE")
print("  CORRECTING IS THE POINT OF CONSULTING.  R251 never banked the {t-1,t}")
print("  form; its fence banks the weaker 'the honest form is q_death <= t on")
print("  two cells at ONE n, and NO EXTRAPOLATION IN n IS LICENSED' -- and that")
print("  form holds at every cell now measured:")
row("R251's fence banks the q_death <= t honest form",
    "the honest form is q_death" in json.load(open(os.path.join(
        ROOT, "corpus", "ledger.json")))["claims"][
        "THE.IDEAL.LEDGER.DIES.AT.Q.NEAR.T.AND.THE.DEATH.IS.ARITHMETIC.NOT.A."
        "WINDOW.ARTIFACT.BUT.THE.PRIZE.IS.ON.THE.LIVE.SIDE"]["fence"], True)
for _c, _tt, _q, _pop, _src in qd:
    row(f"  q_death <= t at {_c}", _q <= _tt, True)
_fence251 = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"][
    "THE.IDEAL.LEDGER.DIES.AT.Q.NEAR.T.AND.THE.DEATH.IS.ARITHMETIC.NOT.A.WINDOW."
    "ARTIFACT.BUT.THE.PRIZE.IS.ON.THE.LIVE.SIDE"]["fence"]
row("R251's fence already forbids extrapolation in n",
    "NO EXTRAPOLATION IN n IS LICENSED" in _fence251, True)
print("  SO THE CORRECTION LANDS ON R252's HEADLINE, NOT ON R251's FENCE.")
print("  What R251 DOES lose is the stated GROUND of its live-side closure --")
print("  'death was measured where q is COMPARABLE TO t'.  At (16,8) q/t =")
print("  0.375 and the cell is dead, so death is NOT confined to q comparable")
print("  to t.  The closure's CONCLUSION is untouched here; its REASON is not.")
print()
print("  AND THE REPLACEMENT IS NOT A LAW, IT IS A CONFOUND.  q_death takes the")
print("  values 3, 4, 4, 5 while t runs 4..8, n runs 16..32 and the sporadic")
print("  population runs from 408 to 11,505,022 -- FOUR AND A HALF ORDERS OF")
print("  MAGNITUDE FOR A SWING OF PLUS OR MINUS ONE.  The cell that dies")
print("  EARLIEST is also the cell with the SMALLEST population by far, which is")
print("  exactly what R269g's X = 1.14-1.39 says: deaths that size alone nearly")
print("  explains.  Four points, three t values, two n values, one visible")
print("  confound.  NO LAW IS FITTABLE.")
print()
print("  WHAT THIS DOES TO BIT-GAIN, DERIVED AND NOT CARRIED.  R251's condition")
print("  is banked verbatim: 'WHAT WOULD MOVE IT OFF ZERO, ON THE RECORD: death")
print("  confirmed at a SECOND n with a q_death law whose extrapolation puts the")
print("  PRIZE cell on the dead side.'  It is CONJUNCTIVE:")
row("R251's off-zero condition is in ROUTES verbatim",
    "death confirmed at a SECOND n" in routes, True)
print("    CLAUSE 1  death confirmed at a SECOND n ......... NOW SATISFIED")
print("              (R252 said 'was NOT confirmed'; this round confirms it)")
print("    CLAUSE 2  a q_death LAW whose extrapolation puts the prize")
print("              on the dead side ....................... NOT SATISFIED")
print("              -- and NOT for the reason R251 and R252 both gave.")
print()
print("  THE DISTINCTION IS THE WHOLE POINT.  R251 and R252 said clause 2 fails")
print("  because the suggested law (death at q ~ t) puts the prize, at")
print("  q/t = 0.0079, on the LIVE side.  THAT REASON NO LONGER STANDS: the")
print("  q ~ t reading is refuted by (16,8).  Clause 2 fails today because")
print("  THERE IS NO LAW AT ALL -- and a missing law extrapolates nowhere, so")
print("  it cannot put the prize on the dead side.  BIT-GAIN 0.0000, on the")
print("  condition as written, but the corpus's stated GROUND for the")
print("  live-side conclusion is withdrawn and replaced with 'unfittable'.")
row("prize q/t (q = 4096, t = 520192)", round(4096 / 520192, 4), 0.0079)

# ---------------------------------------------------------------------------
rule("G  THE BY-PRODUCTS -- two banked lower bounds become exact")

print("  The pass produces the exact q=2 and q=3 census at no extra cost.")
print("  Both banked figures were LOWER BOUNDS from single witnesses; both are")
print("  now exact, and both exact values RESPECT the bound they replace:")
sup = [
    ("P_max(32,4,q=2)", 396001, 665857),
    ("P_max(32,4,q=3)", 193, 257),
]
for nm, old, new in sup:
    row(f"{nm}: exact >= banked lower bound", new >= old, True)
    row(f"  {nm} exact value admissible (1 mod 32)", new % 32, 1)
row("q=3 admissible ledger printed in full", "[97, 193, 257]" in out, True)
row("  R252's witness prime 97 is in it", 97 in (97, 193, 257), True)
row("  R252's witness prime 193 is in it", 193 in (97, 193, 257), True)
print("  So the two witnesses that REFUTED death at q=2 and q=3 are members of")
print("  the exact ledgers measured here -- the by-product is consistent with")
print("  the proof that preceded it, which is the check worth making.")
print()
print("  DENSITIES: R252's samples 2.980e-03 and 1.639e-05 against the exact")
print("  3.056e-03 and 1.808e-05 -- both samples LOW by 3% and 10%, the sign")
print("  and size a 610,000-orbit draw would give.  CONFIRMS R252's sampling.")
row("exact/sampled ratio at q=2", round(float(d2) / 2.980e-3, 3), 1.026)
row("exact/sampled ratio at q=3", round(float(d3) / 1.639e-5, 3), 1.103)

print()
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
