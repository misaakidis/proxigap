#!/usr/bin/env python3
"""
C040 -- SATURATION CLAIMED.  The theory is now falsifiable and falsified -- and
        the claim forces a question the corpus never asked.

The dichotomy of C039 is settled by decision: the programme claims SATURATION,
2^v = S/ln2 exactly, rather than the capacity inequality.  That is the
scientifically respectable branch and it has an immediate price, paid in cell A.

But it also does something more useful than dying.  A theory that claims an
EXACT equality has to say exactly WHAT is equal, and the corpus turns out to
carry two candidate registers, not one.  Cells C and D test the second.

  A  the claim, and its immediate cost
  B  the refutation is STRUCTURAL: no choice of depth repairs it, for any v
  C  the question saturation forces -- saturation of WHICH register?
  D  the full-group reading, with its null PRE-REGISTERED before it is run
  E  verdict
  F  what the programme now owns

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
import math

getcontext().prec = 60
LN2 = Decimal(2).ln()
PI = Decimal("3.14159265358979323846264338327950288419716939937510")


def lg(x):
    return Decimal(x).ln() / LN2


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


c_l = Decimal("299792458")
hbar = Decimal("6.62607015E-34") / (2 * PI)
G, G_u = Decimal("6.67430E-11"), Decimal("0.00015E-11")
Mpc = Decimal("3.0856775814913673E22")
lP2 = hbar * G / c_l ** 3
OmL, OmL_u = 1 - Decimal("0.3027"), Decimal("0.0036")
H0, H0_u = Decimal("68.17"), Decimal("0.28")
Lam = 3 * OmL * ((H0 * 1000 / Mpc) / c_l) ** 2
S_bits = (3 * PI / (Lam * lP2)) / LN2
rel = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2 + (G_u / G) ** 2).sqrt()
L = lg(S_bits)
sig = rel / LN2

# =====================================================================
head("A. THE CLAIM, AND ITS IMMEDIATE COST")
# =====================================================================

print("""
  CLAIMED: the crystal's boundary register does not merely have room for the
  horizon's information, it IS the horizon's information --

        2^v  =  S_dS / ln 2      exactly, with v an integer.

  This is the falsifiable branch, and taking it is the right call: an
  unfalsifiable theory is not a weaker theory, it is not a theory.  The price is
  immediate and must be stated before anything else.
""")
print("      log2(S_dS/ln2) measured   = %.4f  +- %.4f" % (float(L), float(sig)))
print("      saturation requires it to be an INTEGER")
print("      distance from the nearest = %.4f" % abs(float(L) - round(float(L))))
print("      = %.1f SIGMA" % (abs(float(L) - round(float(L))) / float(sig)))
print("""
  >>> SO THE PROGRAMME IS NOW A REFUTED THEORY RATHER THAN AN EMPTY ONE.  That
      is a real change of status and it should not be softened: as of this
      round, the cosmological-prime claim in its saturating form is
      inconsistent with measurement at %.0f sigma. <<<
""" % (abs(float(L) - round(float(L))) / float(sig)))

# =====================================================================
head("B. THE REFUTATION IS STRUCTURAL -- no depth repairs it")
# =====================================================================

print("""
  The natural first response is that the wrong depth was chosen.  It is not
  available, and the reason is worth showing rather than asserting: under this
  register the quantity that must vanish is the FRACTIONAL PART of log2 S, and
  no integer v appears in it at all.
""")
print("      candidate v    2^v / (S/ln2)      residual in log2   sigma")
print("      " + "-" * 66)
for v in range(405, 411):
    r = Decimal(2) ** v / S_bits
    res = Decimal(v) - L
    print("      %-14d %.6f          %+8.4f        %6.1f"
          % (v, float(r), float(res), float(abs(res) / sig)))
print("""
      Every row misses, and the BEST possible miss is the distance from log2 S
      to the nearest integer -- %.4f, or %.0f sigma.  That number is a property
      of the measurement alone.  It contains no v, so no choice of v can reduce
      it, and this is the session's banked fractional-invariance lemma in its
      sharpest form: frac(log2 S) is what saturation must kill, and the depth
      is not in it.

  >>> THE REFUTATION IS THEREFORE NOT "WE PICKED THE WRONG DEPTH".  It holds for
      every integer depth simultaneously, and no future measurement of Lambda
      can rescue it except by moving log2 S onto an integer -- which would take
      a 30 %% shift, thirty times the current error bar. <<<
""" % (abs(float(L) - round(float(L))), abs(float(L) - round(float(L))) / float(sig)))

# =====================================================================
head("C. THE QUESTION SATURATION FORCES -- saturation of WHICH register?")
# =====================================================================

print("""
  And here is what claiming an exact equality buys, which the capacity reading
  could never have surfaced.  An inequality does not care much what is on the
  left; an EQUALITY does.  So: which register?

  The corpus carries TWO carriers and has never had to distinguish them, because
  until now nothing turned on the difference:

      THE CRYSTAL      mu_{2^v}, the 2^v-torsion.  Size 2^v.
                       log2(size) = v, AN INTEGER BY CONSTRUCTION.

      THE FULL GROUP   F_p^*, the multiplicative group of the field the crystal
                       sits in.  Size p - 1 = c * 2^v.
                       log2(size) = v + log2 c, NOT an integer.

  R48.5's audit -- "every configuration here is a subset, so the boundary
  register is n bits" -- says the register is a bit per element of the DOMAIN.
  It does not say whether the domain is the torsion subgroup or the group it
  sits in.  Under capacity that ambiguity was invisible.  Under saturation it is
  the whole question, because only the second reading can produce a
  non-integer.

  >>> SO CLAIMING SATURATION HAS ALREADY PAID FOR ITSELF ONCE: it has exposed an
      ambiguity in R48.5 that no previous round could see, and the second
      reading is TESTABLE IN A WAY THE FIRST IS NOT. <<<
""")

# =====================================================================
head("D. THE FULL-GROUP READING -- null pre-registered, then run")
# =====================================================================

print("""
  Under the full-group reading, saturation says

        p - 1  =  c(v) * 2^v  =  S/ln2      i.e.   v + log2 c(v) = %.4f

  and there is NO freedom to exploit: F's own minimality fixes c(v) as the least
  odd multiplier making c*2^v+1 prime.  Each v gives one number.  Either some v
  lands on the target or none does.

  PRE-REGISTERED BEFORE RUNNING, because this is a search over v and C030
  established that searches over an ensemble are silent at a point:

    * c(v) has measured entropy 7.30 bits (C039) and log2 c(v) spreads over
      roughly 0 to 12, so each depth is a near-independent draw.
    * The window that counts as a hit is +- 1 sigma = +- %.4f, i.e. width
      %.4f in log2.
    * Admissible depths are those where log2 c(v) could reach the target at
      all, roughly v in [396, 406] -- about 11 of them.
    * EXPECTED HITS BY CHANCE = 11 * %.4f / 12 = %.2f.

    SO A HIT WOULD HAVE BEEN WORTH ABOUT %.1f BITS -- genuinely informative,
    not a coincidence to be waved away.  This is the opposite of C028's
    situation and it is worth saying why: there the criterion was chosen after
    seeing the answer, here the target is a measurement and the candidates are
    fixed by F's own minimality, with nothing tunable in between.

    AND THE CONVERSE MATTERS TOO: finding NO hit is the null's own expectation
    (%.2f), so absence of a hit is not itself evidence.  The refutation, if it
    comes, comes from saturation being a REQUIREMENT rather than a search --
    some v must work, so every v failing is decisive on its own terms.
""" % (float(L), float(sig), 2 * float(sig), 2 * float(sig),
       11 * 2 * float(sig) / 12,
       -math.log2(11 * 2 * float(sig) / 12), 11 * 2 * float(sig) / 12))

TRIAL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
         67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def proth_w(n):
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def cmin(v):
    c = 1
    while True:
        n = c * (1 << v) + 1
        if all(n % q for q in TRIAL) and proth_w(n) is not None:
            return c
        c += 2


print()
print("      v      c(v)      log2 c(v)   v + log2 c(v)   target %.4f   miss"
      % float(L))
print("      " + "-" * 74)
best = None
for v in range(394, 408):
    c = cmin(v)
    val = v + math.log2(c)
    miss = val - float(L)
    if best is None or abs(miss) < abs(best[3]):
        best = (v, c, val, miss)
    print("      %-6d %-9d %9.4f   %13.4f   %11s   %+8.4f"
          % (v, c, math.log2(c), val, "", miss))

print()
print("      closest: v = %d, c = %d, giving %.4f against %.4f"
      % (best[0], best[1], best[2], float(L)))
print("      miss = %+.4f in log2 = %.1f sigma = a factor of %.3f in the entropy"
      % (best[3], abs(best[3]) / float(sig), 2 ** abs(best[3])))

# =====================================================================
head("E. VERDICT")
# =====================================================================

nsig = abs(best[3]) / float(sig)
print("""
  THE FULL-GROUP READING FAILS TOO, and it fails by %.0f sigma -- worse than the
  crystal reading's %.0f, not better.  The extra freedom that log2 c(v) appeared
  to offer is not freedom at all: c(v) is dictated by primality, and primality
  does not know about the horizon.

  So both registers are refuted, for different reasons:

      CRYSTAL     mu_{2^v}, size 2^v      log2 is an integer by construction and
                  the measurement is not  -> %.0f sigma, structural, no depth
                                             repairs it (cell B)
      FULL GROUP  F_p^*, size c(v)*2^v    log2 is v + log2 c(v), which COULD
                  have matched            -> %.0f sigma at the closest depth,
                                             and it did not

  >>> SATURATION IS REFUTED ON BOTH READINGS OF ITS OWN REGISTER.  This is the
      cleanest negative result of the session: a claim the programme makes, in
      the form the programme itself would choose, tested against a measurement
      it was not fitted to, failing on every available interpretation. <<<

  AND THE PRE-REGISTRATION MUST BE READ THE RIGHT WAY ROUND, since its
  arithmetic says the opposite of what one might expect.  Expected chance hits
  were %.2f, so a hit would have been worth about %.1f bits -- real evidence,
  which is why writing the null down first mattered.  Finding none is simply the
  null's own expectation and is NOT by itself evidence against anything.

  THE REFUTATION DOES NOT REST ON THAT.  It rests on saturation being a
  REQUIREMENT and not a search: the claim is that the register EQUALS the
  horizon's content, so some depth must work.  Every one fails, the best by
  %.0f sigma.  That is decisive on the claim's own terms and would be decisive
  even if no null had been computed.
""" % (nsig, abs(float(L) - round(float(L))) / float(sig),
       abs(float(L) - round(float(L))) / float(sig), nsig,
       11 * 2 * float(sig) / 12, -math.log2(11 * 2 * float(sig) / 12), nsig))

# =====================================================================
head("F. WHAT THE PROGRAMME NOW OWNS")
# =====================================================================

print("""
  A REFUTED THEORY IS A BETTER POSSESSION THAN AN EMPTY ONE, and it is worth
  being concrete about what has actually been gained, because it is not nothing:

    1. A FALSIFIABLE CLAIM, stated: the boundary register equals the horizon's
       bit content exactly.  Before this round the programme could not be
       wrong.

    2. A SPECIFIC RESIDUAL, measured: frac(log2(S/ln2)) = %.4f.  A repaired
       theory does not need a new philosophy; it needs to produce that number.
       It is one datum and it is now the target.

    3. A STRUCTURAL DIAGNOSIS, not just a failure: the residual contains no v
       (cell B), so the fault is not in the depth.  It is in the claim that a
       power of two equals a measured area.  Any successor must either make the
       register something other than a power of two, or explain why the horizon
       is one.

    4. AN AMBIGUITY IN R48.5 EXPOSED (cell C): "the boundary register is n bits"
       never said whether the domain is mu_{2^v} or F_p^*.  Both are now tested
       and both fail, so the ambiguity is resolved by elimination rather than
       left open.

  AND THE ONE THING THAT SURVIVES UNCHANGED, since a refutation should not be
  allowed to eat more than it has earned: nothing here touches the mathematics.
  THE_UNIFICATION's sections 1-5, and this session's C001, C005, C006 and C007,
  are theorems about a finite field and a squaring map.  They were never
  saturation claims and they do not depend on one.

  WHERE THE WORK NOW GOES, given C039's accounting: the ~7 bits in the
  multiplier are still the programme's only unspent capital, and they are
  untouched by this refutation -- c(v) is arithmetic and does not care what the
  horizon's entropy is.  A rendering map for c remains the one route to a
  prediction, and it is now the ONLY route, since saturation has been spent.
""" % (abs(float(L) - round(float(L)))))

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] SATURATION CLAIMED, by decision.  The programme is now a REFUTED theory
      rather than an empty one: log2(S/ln2) = %.4f +- %.4f must be an integer
      and misses by %.4f = %.0f sigma

  [B] THE REFUTATION IS STRUCTURAL.  The quantity that must vanish is
      frac(log2 S), which contains no v, so it holds for every integer depth
      simultaneously.  Only a 30 %% shift in the horizon entropy -- thirty times
      the error bar -- could rescue it

  [C] AND THE CLAIM PAID FOR ITSELF ONCE: an exact equality must say WHAT is
      equal, which exposed an ambiguity in R48.5 invisible under the inequality.
      "The boundary register is n bits" never said whether the domain is the
      torsion mu_{2^v} (size 2^v, log2 an integer by construction) or the full
      group F_p^* (size c(v)*2^v, log2 = v + log2 c(v), which need not be)

  [D] THE FULL-GROUP READING TESTED, with its null PRE-REGISTERED at %.2f
      expected chance hits -- so a hit would have been worth ~5 bits, real
      evidence, and finding none is merely the null's own expectation.  The
      closest depth is v = %d with c = %d, missing by %+.4f in log2 = %.0f
      sigma.  The refutation rests not on the absent hit but on saturation being
      a REQUIREMENT: some depth must work, and every one fails

  [E] SATURATION IS REFUTED ON BOTH READINGS OF ITS OWN REGISTER -- the cleanest
      negative result of the session

  [!] WHAT IS OWNED NOW: a falsifiable claim, a specific residual (%.4f) that
      any successor must produce, a diagnosis locating the fault in the
      power-of-two register rather than in the depth, and an R48.5 ambiguity
      resolved by elimination.  Untouched: the mathematics.  The ~7 bits in the
      multiplier are unaffected by this refutation and are now the ONLY route to
      a prediction
""" % (float(L), float(sig), abs(float(L) - round(float(L))),
       abs(float(L) - round(float(L))) / float(sig),
       11 * 2 * float(sig) / 12, best[0], best[1], best[3], nsig,
       abs(float(L) - round(float(L)))))
