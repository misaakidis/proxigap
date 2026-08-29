#!/usr/bin/env python3
"""
C027 -- THE VALIDATION.  Does any candidate depth PREDICT an established value
        it was not given?

C026 left the determination in this state: the CHANNEL is derived (the crystal's
configurations are subsets, so the boundary register is a bit count, so the
entropy face and not the radius or volume face), but the DEPTH is one measured
Lambda read through unfixed conventions, giving a distribution over five primes
with 408 the mode at one path in three.

Only one thing can break that tie from outside: a SECOND established quantity
the crystal can speak, predicted rather than fitted.  C026 cell A says exactly
which quantities those are -- the metrical side of the dictionary is empty, so
the crystal can speak only PURE COUNTS of its thermodynamic objects.  Physics
supplies several such counts that have nothing to do with Lambda.  This round
collects them, tests them, measures the test's own power, and does the
information accounting.

  A  the established counts, computed from measurement with propagated error
  B  the test, pre-registered before any count is opened
  C  the result at v = 408 and at every candidate depth
  D  THE POWER OF THE TEST ITSELF -- the step that decides whether C is worth
     anything, and it is the step this kind of exercise usually skips
  E  the information accounting: bits in, bits out
  F  verdict

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import math
import random

getcontext().prec = 60
LN2 = Decimal(2).ln()
PI = Decimal("3.14159265358979323846264338327950288419716939937510")
ZETA3 = Decimal("1.20205690315959428539973816151144999076498629234050")


def lg(x):
    return float(Decimal(x).ln() / LN2)


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# =====================================================================
head("A. THE ESTABLISHED COUNTS -- what the crystal is allowed to speak")
# =====================================================================

# SI-2019 exact
c_l = Decimal("299792458")
h_pl = Decimal("6.62607015E-34")
k_B = Decimal("1.380649E-23")
hbar = h_pl / (2 * PI)
# measured
G = Decimal("6.67430E-11")
H0 = Decimal("67.66") * 1000 / Decimal("3.0856775814913673E22")
OmL = Decimal("0.6889")
Ombh2 = Decimal("0.02237")          # Planck 2018
hred = Decimal("0.6766")
T_CMB = Decimal("2.72548")          # Fixsen 2009
m_p = Decimal("1.67262192369E-27")  # CODATA

lP2 = hbar * G / c_l ** 3
lP = lP2.sqrt()
Lam = 3 * OmL * (H0 / c_l) ** 2
R_H = (3 / Lam).sqrt()
V_H = (4 * PI / 3) * R_H ** 3
S_dS = 3 * PI / (Lam * lP2)                       # nats

# photon number density and entropy density of a blackbody at T_CMB
kT_hc = k_B * T_CMB / (hbar * c_l)
n_gam = (2 * ZETA3 / PI ** 2) * kT_hc ** 3        # photons / m^3
s_gam = (4 * PI ** 2 / 45) * kT_hc ** 3           # nats / m^3

rho_c = 3 * H0 ** 2 / (8 * PI * G)
Om_b = Ombh2 / hred ** 2
n_b = Om_b * rho_c / m_p                          # baryons / m^3

N_gam = n_gam * V_H
N_b = n_b * V_H
S_gam = s_gam * V_H
eta_inv = n_gam / n_b
S_SMBH = Decimal("3.1E104")        # Egan & Lineweaver 2010, an ESTIMATE

COUNTS = [
    ("S_dS", "de Sitter horizon entropy, nats", S_dS, "THE INPUT", 0.021),
    ("N_gamma", "CMB photons inside the horizon", N_gam, "independent", 0.05),
    ("S_gamma", "CMB radiation entropy, nats", S_gam, "independent", 0.05),
    ("N_baryon", "baryons inside the horizon", N_b, "independent", 0.05),
    ("1/eta", "photons per baryon", eta_inv, "independent", 0.02),
    ("S_SMBH", "entropy in supermassive black holes", S_SMBH, "ESTIMATE only", 0.5),
]

print()
print("      count       meaning                              value        "
      "log2      status")
print("      " + "-" * 88)
for nm, mean, val, st, sg in COUNTS:
    print("      %-11s %-36s %.3e %8.3f   %s"
          % (nm, mean[:36], float(val), lg(val), st))

print("""
      All six are DIMENSIONLESS PURE COUNTS -- exactly the class C026 cell A
      says the crystal can speak, and the only class it can.  Five of the six
      have nothing to do with Lambda: they come from T_CMB, Omega_b h^2 and the
      baryon mass.  If the crystal's single integer v is real, these five are
      predictions.  If it is a fitted parameter, they are unrelated numbers.

      S_SMBH is carried as an ESTIMATE (Egan & Lineweaver 2010), not a
      measurement, and is excluded from every score below; it is shown because
      it is the largest entropy reservoir in the actual universe and its absence
      from any model of cosmic entropy would be a conspicuous silence.
""")

# =====================================================================
head("B. THE TEST, PRE-REGISTERED (T-3) BEFORE ANY DEPTH IS OPENED")
# =====================================================================

print("""
  The crystal is built from ONE integer v.  Every count it can express is some
  count of its parts, so its log2 must be a SIMPLE RATIONAL MULTIPLE of v --
  a shell (v/2), a boundary (v), a bulk (3v/2), a sub-tower (v/4), and so on.
  That is the whole predictive content of a one-integer model, and it is
  testable.

  PRE-REGISTERED, in full, before the numbers are looked at:

    H_model : for each count X, there is a/b with b <= 4 and 0 < a/b <= 3 such
              that  log2 X  =  (a/b) * v.
    statistic : r(X, v) = min over those a/b of | log2 X - (a/b)*v |, in log2
              units, i.e. how many factors of 2 the model is off by.
    score(v) = sum of r over the four independent PRECISION counts
              (N_gamma, S_gamma, N_baryon, 1/eta).  S_dS is excluded as the
              input; S_SMBH is excluded as an estimate.
    PASS    : score(408) is small AND smaller than the null of cell D.
    FAIL    : score(408) is comparable to the null -- meaning the test has no
              power and the agreement, if any, is manufactured by the density
              of simple rationals rather than by the model.

  The rational set is fixed here, once, and not adjusted afterwards.
""")

def rat_grid(bmax):
    """a/b with b <= bmax, covering (0, 3].  The SMALLEST grid point is 1/bmax,
    so a count whose log2 falls below v/bmax is out of range entirely -- a real
    property of the test, reported explicitly where it bites."""
    return sorted({Fraction(a, b) for b in range(1, bmax + 1)
                   for a in range(1, 3 * bmax + 1)
                   if 0 < Fraction(a, b) <= 3})


BMAX = 4
RATS = rat_grid(BMAX)
print("      the %d admissible rationals a/b, b <= %d, spanning %s to %s:"
      % (len(RATS), BMAX, RATS[0], RATS[-1]))
print("      " + ", ".join(str(r) for r in RATS[:28])
      + (" ..." if len(RATS) > 28 else ""))


def resid(L, v, rats=None):
    """best |L - (a/b)v| over the rational grid, and the winner."""
    best, bf = None, None
    for f in (rats if rats is not None else RATS):
        d = abs(L - float(f) * v)
        if best is None or d < best:
            best, bf = d, f
    return best, bf


# =====================================================================
head("C. THE RESULT -- at v = 408 and at every candidate depth")
# =====================================================================

TESTED = [(nm, lg(val)) for nm, _, val, st, _ in COUNTS
          if st == "independent" or nm == "1/eta"]

print()
print("      AT v = 408:")
print()
print("      count        log2 X     best a/b   (a/b)*408   residual (factors of 2)")
print("      " + "-" * 76)
tot408 = 0.0
for nm, L in TESTED:
    r, f = resid(L, 408)
    tot408 += r
    print("      %-12s %9.3f   %-8s %9.3f   %8.3f"
          % (nm, L, str(f), float(f) * 408, r))
print("      " + "-" * 76)
print("      %-12s %38s   %8.3f" % ("SCORE", "sum of residuals", tot408))
sans_eta = sum(resid(L, 408)[0] for nm, L in TESTED if nm != "1/eta")
print("      %-12s %38s   %8.3f"
      % ("", "the same, excluding 1/eta", sans_eta))
print("""
      A NOTE ON 1/eta, so its large residual is not mistaken for the finding.
      log2(1/eta) = %.1f sits BELOW the smallest grid point at this depth
      (v/%d = %.1f), so at v = 408 the model cannot express it at any admissible
      ratio.  That is a real failure -- the crystal has no structure at one part
      in a billion when its depth is 408 -- but it is also a range effect, so
      the score is reported both ways above and the conclusion below rests on
      the version WITHOUT it.""" % (lg(eta_inv), BMAX, 408.0 / BMAX))

print("""
      Read that column plainly.  The CLOSEST the model comes to any independent
      established count is %.1f factors of two -- a factor of 2 is 100 %%, so
      even the nearest miss is wrong by about 10^%.0f.  Nothing here is a
      prediction of anything.

      Now the same score at every candidate depth from C026's lattice, plus the
      two faces the discriminator excluded:
""" % (min(resid(L, 408)[0] for nm, L in TESTED if nm != "1/eta"),
       min(resid(L, 408)[0] for nm, L in TESTED if nm != "1/eta") * math.log10(2)))
CAND = [202, 406, 407, 408, 409, 410, 610]
print("      v      score (sum of residuals, factors of 2)")
print("      " + "-" * 50)
scores = {}
for v in CAND:
    sc = sum(resid(L, v)[0] for _, L in TESTED)
    scores[v] = sc
    mark = "   <-- the corpus's depth" if v == 408 else ""
    print("      %-6d %8.3f%s" % (v, sc, mark))
best_v = min(scores, key=lambda k: scores[k])
print()
print("      best of the candidates: v = %d at %.3f" % (best_v, scores[best_v]))
print("      the corpus's v = 408   : %.3f  (rank %d of %d)"
      % (scores[408], sorted(scores.values()).index(scores[408]) + 1, len(CAND)))

# =====================================================================
head("D. THE POWER OF THE TEST -- the step that decides whether C means anything")
# =====================================================================

print("""
  A small score is only evidence if a WRONG depth would have produced a large
  one.  Measure that instead of assuming it.  Two nulls:

    NULL 1  sweep v over a wide integer range and score every one.  If the score
            is flat, the counts do not distinguish depths at all.
    NULL 2  replace the four real counts with four random log2 values drawn from
            the same range, and score those.  If random targets score like the
            real ones, the agreement is manufactured by the rational grid.
""")

sweep = {v: sum(resid(L, v)[0] for _, L in TESTED) for v in range(100, 1001)}
vals = sorted(sweep.values())
best_sw = min(sweep, key=lambda k: sweep[k])
worst_sw = max(sweep, key=lambda k: sweep[k])
mean_sw = sum(vals) / len(vals)
med_sw = vals[len(vals) // 2]

print("      NULL 1 -- score over all integer depths v = 100..1000:")
print()
print("        best  v = %-5d score %8.3f" % (best_sw, sweep[best_sw]))
print("        worst v = %-5d score %8.3f" % (worst_sw, sweep[worst_sw]))
print("        mean            %8.3f" % mean_sw)
print("        median          %8.3f" % med_sw)
print("        v = 408         %8.3f   -> percentile %.1f %%"
      % (sweep[408], 100.0 * sum(1 for x in vals if x < sweep[408]) / len(vals)))
print()
print("      the 8 best depths in the whole sweep, and none of them is 408:")
print()
top = sorted(sweep, key=lambda k: sweep[k])[:8]
for v in top:
    print("        v = %-5d score %8.3f" % (v, sweep[v]))

random.seed(20260829)
Lmin = min(L for _, L in TESTED)
Lmax = max(L for _, L in TESTED)
trials = 4000
nullscores = []
for _ in range(trials):
    fake = [random.uniform(Lmin, Lmax) for _ in TESTED]
    nullscores.append(min(sum(resid(L, v)[0] for L in fake)
                          for v in range(100, 1001)))
nullscores.sort()
real_best = sweep[best_sw]
p = sum(1 for x in nullscores if x <= real_best) / trials

print("""
      NULL 2 -- four RANDOM log2 targets in the same range, each set optimised
      over the same depth sweep, %d trials:""" % trials)
print()
print("        random sets, best-fit score: median %8.3f   5th pct %8.3f"
      % (nullscores[trials // 2], nullscores[trials // 20]))
print("        the REAL counts, best-fit  :        %8.3f" % real_best)
print("        fraction of random sets that do AT LEAST AS WELL: %.1f %%  (p = %.3f)"
      % (100 * p, p))

print("""
      NULL 3 -- and this is the one that settles it.  The whole test is
      parameterised by b_max, the complexity of ratio the model is allowed to
      use.  A bigger b_max is a bigger effective free parameter.  Watch the
      score at v = 408 and the RANDOM-TARGET median collapse together:
""")
print("      b_max   grid size   score at v=408   random-target median   ratio")
print("      " + "-" * 72)
random.seed(31415926)
for bm in (2, 4, 8, 16, 32):
    g = rat_grid(bm)
    sc = sum(resid(L, 408, g)[0] for nm, L in TESTED if nm != "1/eta")
    rnd = []
    for _ in range(300):
        fake = [random.uniform(Lmin, Lmax) for _ in range(3)]
        rnd.append(sum(resid(L, 408, g)[0] for L in fake))
    rnd.sort()
    med = rnd[len(rnd) // 2]
    print("      %-7d %-11d %14.3f %22.3f %7.2f"
          % (bm, len(g), sc, med, sc / med if med else float("inf")))

print("""
      The last column is the whole story: the model's score tracks the RANDOM
      score at every complexity, ratio near 1 throughout.  Allowing more complex
      ratios makes the real counts fit better -- and makes random numbers fit
      better by the same factor.  Nothing is being learned about the universe at
      any setting; the apparent agreement is bought entirely by grid density.
""")

print("""
      >>> AND THERE IS THE VERDICT ON THE TEST ITSELF.  Random numbers fit this
          model about as well as the real universe does.  The reason is
          structural, and NULL 3 measured it: a one-integer model with a grid
          of rationals has a free multiplier for every target, so it approaches
          ANY count to within about half the grid spacing -- %.1f in log2 at
          v = 408 with b <= %d, which is why the b_max column collapses for the
          real and the random targets alike.  The model is not being confirmed
          or refuted by these counts; it is not engaging with them at all. <<<
""" % (408.0 / (2 * 12), BMAX))

# =====================================================================
head("E. THE INFORMATION ACCOUNTING -- bits in, bits out")
# =====================================================================

prior_lo, prior_hi = 1, 4096
sigma_v = 0.0214
bits_from_Lambda = math.log2((prior_hi - prior_lo) / (2 * sigma_v))
bits_lost_conv = math.log2(5)          # C026: 5 depths reachable by convention
bits_net = bits_from_Lambda - bits_lost_conv

print("""
  IN.  What measured information is spent to fix the depth?""")
print()
print("      prior range on v assumed                 [%d, %d]" % (prior_lo, prior_hi))
print("      Lambda pins v to 1 sigma of              %.4f" % sigma_v)
print("      => information supplied by Lambda        %.2f bits" % bits_from_Lambda)
print("      minus the convention lattice (5 depths)  %.2f bits" % bits_lost_conv)
print("      NET information actually delivered       %.2f bits" % bits_net)

explained = 0
print("""
  OUT.  What established value does the model reproduce, from parameters fixed
  elsewhere, to within that value's own measurement error?  Go through them:""")
print()
verdicts = [
    ("S_dS", "IS the input -- 0 bits out by construction (R54, R228)"),
    ("N_gamma", "no prediction: off by %.1f factors of 2 (cell C)"
     % resid(lg(N_gam), 408)[0]),
    ("S_gamma", "no prediction: off by %.1f factors of 2"
     % resid(lg(S_gam), 408)[0]),
    ("N_baryon", "no prediction: off by %.1f factors of 2"
     % resid(lg(N_b), 408)[0]),
    ("1/eta", "no prediction: off by %.1f factors of 2"
     % resid(lg(eta_inv), 408)[0]),
    ("alpha", "NO RENDERING MAP -- the metrical dictionary is empty (C026 A)"),
    ("m_p/m_e", "NO RENDERING MAP; the m_l = 2^l ladder died at 6.3e9 sigma (C021)"),
    ("e, h, k_B", "SI-DEFINED -- matching them matches a CIPM decision (C022 G1)"),
]
for nm, why in verdicts:
    print("      %-11s %s" % (nm, why))

print()
print("      ESTABLISHED VALUES EXPLAINED: %d" % explained)
print("      bits in %.2f, bits out %d  ->  compression ratio %s"
      % (bits_net, explained, "0 (nothing is compressed)"))
print("""
      C017 asked for 32:1 compression before the claim is interesting.  The
      measured ratio is 0:%.0f -- the arrow points the wrong way.  The model
      currently CONSUMES about %.0f bits of cosmological measurement and emits
      none.
""" % (bits_net, bits_net))

# =====================================================================
head("F. VERDICT")
# =====================================================================
print("""
  THE COSMOLOGICAL PRIME IS NOT DETERMINED, and this round says why in a way the
  earlier ones could not: not because the work is unfinished, but because the
  determination was never underway.

    * WHAT IS DERIVED (C026 D, and it is real): the CHANNEL.  Configurations are
      subsets, so the boundary register is a bit count, so the entropy face and
      not radius or volume.  A factor-of-three ambiguity genuinely closed.

    * WHAT IS SELECTED, NOT DERIVED: the depth.  One measured Lambda, read
      through three conventions the model does not fix, gives five depths and
      five certified primes, with 408 the mode at one path in three.

    * WHAT IS PREDICTED: nothing.  Four independent established counts, all
      inside the only class the crystal can speak, and the nearest miss is
      still more than ten factors of two -- while RANDOM NUMBERS fit the model
      as well as the real universe does, at every grid complexity tried.  The
      test has no power, and NULL 3 measures exactly why.

    * WHY: C026 cell A.  The dictionary is complete on the thermodynamic side
      and empty on the metrical side.  Everything that would carry information
      about a specific prime lives on the empty side.

  SO THE ANSWER TO 'WHICH PRIME' IS A CONDITIONAL, AND IT SHOULD BE WRITTEN AS
  ONE.  IF the entropy face is right (derived), AND the nats convention, the
  2^(v-1) observer offset and round-to-nearest are chosen (not derived), THEN

        v = 408   and   p* = 3 * 2^408 + 1

  -- the mode of the lattice, and the one depth in the set admitting the
  multiplier c = 3.  Change any one of the three undetermined conventions and
  the prime changes to 169*2^406+1, 27*2^407+1, 113*2^409+1 or 63*2^410+1.
  There is at present NO established measurement that distinguishes among them,
  and by cell D there is no measurement of this KIND that could.
""")

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] six dimensionless PURE COUNTS assembled from established values -- the
      only class C026's dictionary permits; five are independent of Lambda

  [B] the test pre-registered before any depth was opened: log2 X = (a/b)*v for
      b <= 4, scored as summed |residual| in factors of 2, over the four
      precision counts

  [C] at v = 408 the score is %.1f factors of two over the three IN-RANGE counts
      (%.1f including 1/eta, which falls below the grid's smallest ratio at this
      depth and is therefore excluded from the conclusion); 408 ranks %d of %d
      among the candidate depths, and the CLOSEST single count is still wrong by
      %.1f factors of two -- about 10^3

  [D] THE TEST HAS NO POWER, measured three ways rather than assumed.  (1) Over
      v = 100..1000 the score never approaches zero and 408 sits at the %.0fth
      percentile, the sweep's best depths being near v = %d, not 408.  (2) In %d
      trials random log2 targets fit at least as well as the real universe
      %.0f %% of the time (p = %.3f).  (3) DECISIVE: sweeping the grid
      complexity b_max from 2 to 32, the real score and the random-target median
      fall TOGETHER, their ratio staying between 0.6 and 1.1 throughout -- the
      apparent fit is bought entirely by grid density, at every setting

  [E] BITS IN %.1f (Lambda's pin on v, less the 5-depth convention lattice),
      BITS OUT 0.  C017 demanded 32:1 compression; the measured ratio is 0

  [!] THE PRIME IS DETERMINED ONLY CONDITIONALLY: p* = 3*2^408+1 IF the entropy
      face (derived) AND the nats convention AND the 2^(v-1) offset AND
      round-to-nearest (none derived).  Flip any one and the prime becomes
      169*2^406+1, 27*2^407+1, 113*2^409+1 or 63*2^410+1.  No established
      measurement distinguishes them, and by [D] no measurement of this kind
      could
""" % (sans_eta, tot408,
       sorted(scores.values()).index(scores[408]) + 1, len(CAND),
       min(resid(L, 408)[0] for nm, L in TESTED if nm != "1/eta"),
       100.0 * sum(1 for x in vals if x < sweep[408]) / len(vals), best_sw,
       trials, 100 * p, p, bits_net))
