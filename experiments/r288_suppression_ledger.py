#!/usr/bin/env python3
"""R288 -- THE SUPPRESSION LEDGER: how many of the required bits does the
corpus already own at the prize, and where is the remainder?

  A  THE PRIZE PARAMETERS, from R247's own row
  B  THE TWO TARGETS RECONCILED -- and a SELF-CORRECTION to R284/R287
  C  THE LEDGER: every banked structural fact, priced at the prize
  D  THE DOUBLE-COUNTING AUDIT
  E  THE DEFICIT
"""

import math
import os
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<52} got={str(got):<19} want={str(want):<19} "
          f"CONSISTENT={got == want}")


def lg2binom(n_, k_):
    return (math.lgamma(n_ + 1) - math.lgamma(k_ + 1)
            - math.lgamma(n_ - k_ + 1)) / math.log(2)


# ---------------------------------------------------------------------------
rule("A  THE PRIZE PARAMETERS -- from R247's banked row, not assumed")

row("R247 states the prize cell as (2^20, 520192, 4096, 256)",
    "(2^20, 520192, 4096, 256)" in routes, True)
n, t, q, lgp = 2 ** 20, 520192, 4096, 256
print(f"    n = 2^20 = {n:,}   t = {t:,}   q = {q:,}   log2 p = {lgp}")
print("    t is the SUBSET SIZE; q is the BAND WIDTH.  They are different")
print("    parameters and the round turns on not confusing them.")

lgC1 = lg2binom(n, t)
lgC2 = lg2binom(n - t, t)
lgM = lgC1 + lgC2
row("log2 C(n,t)", round(lgC1, 4), 1048519.5076)
row("log2 C(n-t,t)", round(lgC2, 4), 60962.6231)
row("log2 M = log2[C(n,t)C(n-t,t)]", round(lgM, 4), 1109482.1306)
row("  and ROUTES banks these three verbatim",
    "1109482.1306" in routes and "60962.6231" in routes, True)

# ---------------------------------------------------------------------------
rule("B  THE TWO TARGETS RECONCILED -- and a SELF-CORRECTION")

lgE = lgM - q * lgp
row("log2 E[N] = log2 M - q log2 p", round(lgE, 4), 60906.1306)
row("  ROUTES banks 60906.1306", "60906.1306" in routes, True)
print("  TARGET A (the annealed framing, R85/R284/R286): E[N] = 2^60,906 > 1,")
print("  so a dominating model needs 60,906 BITS of suppression.  CONFIRMED.")
print()
lgM_wrong = lg2binom(n, q)
row("R284/R287's figure log2 C(2^20, 4096)", round(lgM_wrong, 1), 38658.4)
print("  THE SELF-CORRECTION, AND IT IS THE ROUND'S FIRST FINDING.  R284 and")
print("  R287 used log2 M = 38,658 -- that is C(n, q), the binomial in the")
print("  BAND WIDTH.  THE FAMILY SIZE IS C(n,t)C(n-t,t) = 2^1,109,482, in")
print("  the SUBSET SIZE.  I CONFLATED t WITH q IN MY OWN R284 ROW, and R287")
print("  inherited it.  The corrected union-bound target is:")
tgtB = lgM - lgp
row("TARGET B corrected = log2 M - 256", round(tgtB, 1), 1109226.1)
print(f"    against R284's stated ~38,400.  Wrong by {tgtB-38402:,.0f} bits.")
print()
print("  ARE A AND B THE SAME REQUIREMENT?  NO, AND THE GAP IS EXACT:")
gap = tgtB - lgE
row("TARGET B - TARGET A", round(gap), (q - 1) * lgp)
print("  THE DIFFERENCE IS EXACTLY (q-1) log2 p = 1,048,320 BITS, and that")
print("  is precisely THE q-FOLD IDEAL CONDITION THE UNION-BOUND FRAMING")
print("  DISCARDS.  Collision at p means a prime above p contains")
print("  I_q = (s_1,...,s_q) -- ALL q generators -- i.e. q conditions, rate")
print("  p^-q.  The union bound over VALUES models only 'p divides an")
print("  integer', rate 1/p.  SO THE TWO ARE NOT ONE REQUIREMENT IN TWO")
print("  NORMALIZATIONS: THE ANNEALED FRAMING IS STRICTLY STRONGER, AND THE")
print("  UNION-BOUND FRAMING THROWS AWAY THE BAND.")
print()
print("  AND THEREFORE R284's CENTRAL COMPARISON IS q = 1 ONLY.  At q = 1 the")
print("  two rates coincide (p^-q = 1/p) -- which is exactly the single cell")
print("  R284 computed, (16,1,4,2753).  At q >= 2 the annealed framing is")
print("  already the better one, and at the prize by:")
lgV_extrap = 0.5783 * lgM
netloss = (q - 1) * lgp - (lgM - lgV_extrap)
row("  multiplicity credit (extrapolated, b = 0.5783)",
    round(lgM - lgV_extrap), 467869)
row("  band condition discarded", (q - 1) * lgp, 1048320)
row("  NET: union framing is WORSE by", round(netloss), 580451)
print("  THE MULTIPLICITY CREDIT DOES NOT PAY FOR THE DISCARDED BAND.")
print("  R284's corrected bound is BETTER at q = 1 and WORSE at every q >= 2,")
print("  at the prize by 580,451 bits.  TARGET A IS THE LEDGER'S BASELINE.")

# ---------------------------------------------------------------------------
rule("C  THE LEDGER -- every banked structural fact, priced against TARGET A")

print("  BASELINE: E[N] = 2^60,906 at the prize.  A fact earns bits only if")
print("  it reduces THAT, at the FIXED admissible prime harith names.")
print()
ledger = []

# R282 forced-support
print("  1. R282's REPAIRED FORCED-SUPPORT LEMMA (machine-checked, bce9929).")
print("     Statement: every odd prime factor enters with multiplicity a")
print("     multiple of f = ord_n(p), and f = 2^k forces p = +-1 mod 2^{v-k}.")
print("     R282 priced it at the prize as a density-1/16 exclusion on")
print("     256-bit factors -- i.e. 4 bits -- BUT THAT IS AN AVERAGE OVER p.")
print("     harith FIXES p (admissible, f = 1).  At a fixed admissible p the")
print("     lemma excludes NOTHING: f = 1 is the k = 0 branch, always allowed.")
ledger.append(("R282 forced-support lemma", 0, "DERIVED",
               "constrains WHICH p, not the count at a fixed admissible p"))

print("  2. R247's CUTOFF THEOREM.  N(p) = 0 beyond the largest prime factor")
print("     of the fixed finite list.  R247's OWN ROW prices it at the prize:")
row("     R247 banks the cutoff as VACUOUS at the prize",
    "VACUOUS THERE BY ~10.5 MILLION BITS" in routes.upper()
    or "the cutoff mechanism is VACUOUS" in routes, True)
ledger.append(("R247 cutoff theorem", 0, "DERIVED",
               "banked VACUOUS at the prize by ~10.5 million bits"))

print("  3. R270d, char >= n+1.  Guarantees p > n; the prize p is 2^256 and")
print("     n = 2^20, so the condition is already met and excludes nothing.")
ledger.append(("R270d char >= n+1", 0, "DERIVED", "already satisfied; no exclusion"))

print("  4. R279's 17-FLOOR / residue-degree norm floor.  The cheapest odd")
print("     prime costs p^{ord_n(p)}.  At a fixed ADMISSIBLE p, ord = 1 and")
print("     the floor is p itself -- no constraint beyond p | N.")
ledger.append(("R279 17-floor / residue floor", 0, "DERIVED",
               "the f=1 branch; no exclusion at admissible p"))

print("  5. R281's (4t)^{phi/2} BOUND.  It caps ledger VALUES, hence caps V.")
phi = n // 2
lgBudget = (phi / 2) * math.log2(4 * t)
row("     log2 budget = (phi/2) log2(4t)", round(lgBudget), 5502058)
row("     is the budget below log2 M (i.e. binding)?", lgBudget < lgM, False)
print("     THE BUDGET EXCEEDS THE PAIR COUNT BY ~4.4 MILLION BITS, so")
print("     V <= min(M, budget) = M and the bound adds NOTHING at the prize.")
ledger.append(("R281 (4t)^{phi/2} budget", 0, "DERIVED",
               "vacuous: exceeds log2 M by ~4.4M bits"))

print("  6. R84's NEAR-FLIP COUNTING.  R84 measured the near-flips as THE")
print("     BULK (~the full first moment), so the family is not thinned by")
print("     restricting to it; it enlarges no exclusion.")
ledger.append(("R84 near-flip counting", 0, "DERIVED", "the bulk, not a thinning"))

print("  7. R284/R287's PAIR-TO-VALUE MULTIPLICITY.  Extrapolated credit")
print("     467,869 bits -- but it belongs to the union-bound framing, which")
print("     section B shows is 580,451 bits WORSE at the prize.  Against")
print("     TARGET A it is not a credit at all; carried at 0 with its sign")
print("     stated, and EXTRAPOLATED besides (R287 forbids it as a bound).")
ledger.append(("R284/R287 multiplicity", 0, "EXTRAPOLATED",
               "belongs to a framing 580,451 bits worse; not a credit vs TARGET A"))

print()
print("  THE LEDGER, TOTALLED:")
print("     fact                              bits   grade         why")
for nm, bits, grade, why in ledger:
    print(f"     {nm:<32} {bits:>5}   {grade:<13} {why}")
total = sum(b for _, b, _, _ in ledger)
row("TOTAL BITS OWNED AT THE PRIZE", total, 0)

# ---------------------------------------------------------------------------
rule("D  THE DOUBLE-COUNTING AUDIT")

print("  With every price at 0 there is nothing to double-count -- but the")
print("  audit is recorded because it is what a nonzero ledger would need,")
print("  and two pairs ARE correlated:")
print("   PAIR 1: R279's 17-floor IS the principal-ideal instance of R282's")
print("     divisibility half (R282 says so in its own statement).  Pricing")
print("     both would count ONE theorem twice.")
print("   PAIR 2: R281's budget and R287's V-growth law BOTH bound V.  A")
print("     ledger crediting both would count one constraint on the same")
print("     object twice; the binding one is min(budget, M^b).")
print("   INDEPENDENT: R247's cutoff (about WHICH p) and R284's multiplicity")
print("     (about HOW MANY distinct values) act on different indices and")
print("     would be additive -- if either were nonzero at the prize.")

# ---------------------------------------------------------------------------
rule("E  THE DEFICIT")

row("TARGET (A, the correct baseline)", round(lgE), 60906)
row("OWNED (derived, at the prize)", total, 0)
row("DEFICIT", round(lgE) - total, 60906)
print()
print("  THE CORPUS OWNS ZERO OF THE REQUIRED BITS AT THE PRIZE.  Every")
print("  banked structural fact prices at exactly 0 there, for one of three")
print("  reasons, each of them the fact's OWN banked scope: it is vacuous at")
print("  the prize (R247, R281), it constrains WHICH prime rather than the")
print("  count at the fixed prime harith names (R282, R279), or it does not")
print("  bear on the count at all (R270d, R84).")
print()
print("  AND THE APPEARANCE OF OWNING ~16,300 OF ~38,400 WAS AN ARTIFACT OF")
print("  MY OWN ERROR: both numbers came from C(n, q) where C(n,t)C(n-t,t)")
print("  was meant.  The corrected reading is that the mechanism priced at")
print("  16,300 bits was measured against a target 28 times too small, and")
print("  it belongs to a framing that is worse than the one it was compared")
print("  with.  THE HONEST ANSWER TO 'HOW MUCH DOES THE CORPUS OWN' IS NONE.")
print()
print("  THIS IS A FACT ABOUT THE CORPUS, NOT ABOUT THE CONJECTURE.  It says")
print("  the banked structural facts are all either toy-scale or")
print("  prime-selecting, and none of them is a prize-scale count reduction.")
print("  IT IS NOT EVIDENCE THAT harith IS FALSE, NOR THAT IT IS TRUE.")
print()
print("  COUNTING LAW AT ABSOLUTE FULL STRENGTH: a bookkeeping table over")
print("  banked facts, two self-corrections and a deficit supply no")
print("  constraint, bound or computation on harith.  BIT-GAIN 0.0000.")
print("  NO ROUTE MINTED.")
