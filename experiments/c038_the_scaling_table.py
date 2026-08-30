#!/usr/bin/env python3
"""
C038 -- DOES THE LOG-VERSUS-POWER GAP KILL THE PROGRAMME?  The scaling table,
        built once, instead of eight piecemeal failures.

Eight times this session a claim died at the same seam.  That is enough
repetitions to stop treating them as separate mistakes and do the thing that
would have found the pattern in one pass: WRITE DOWN THE SCALING TABLE.  Every
model quantity by its exponent in the crystal size, every horizon quantity by
its exponent in the entropy, and compare the columns.

  A  the gap in its sharpest form -- an INTERNAL inconsistency, not eight
     external ones
  B  THE SCALING TABLE, both sides
  C  the systematic pass: what matches, what does not, what is absent
  D  THE REPAIR THAT EXISTS, and it is already in the corpus
  E  its price, computed: from refuted to vacuous
  F  the answer to the question

Standalone, stdlib only.  Every number computed here, none quoted.
"""

import math


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# =====================================================================
head("A. THE GAP IN ITS SHARPEST FORM")
# =====================================================================

print("""
  The eight sightings (C010, C021, C023, C024, C025, C029's offset, C035's
  Gauss sum, C037) are not eight mistakes.  They are one inconsistency, and it
  can be stated without reference to any measurement, any unit bridge, or any
  particular constant:

      IN THE MODEL     entropy is n = 2^v,  temperature is 1/log p ~ 1/v
                       so                   T ~ 1 / log S

      IN PHYSICS       entropy is S,        temperature is T ~ S^(-1/2)
                       for EVERY horizon -- black hole and de Sitter alike

  Those two RELATIONS between the same pair of quantities disagree.  No unit
  bridge repairs a relation; no choice of multiplier or convention turns a
  logarithm into a square root.  So the failure is internal to the
  identification and would have been visible before any data was consulted.

  >>> WHICH MEANS THE HONEST DIAGNOSIS IS NOT "THE PHYSICS REFUTES THE MODEL".
      It is that THE PROGRAMME NEVER WROTE DOWN ITS DIMENSIONAL ANALYSIS.  A
      dictionary between an information-theoretic object and a geometric one has
      to say which of its quantities scale as v, which as 2^v, and which as
      2^(v/2).  The corpus assigns quantities one at a time, in different
      rounds, and never checks the column.  This round checks it. <<<
""")

# =====================================================================
head("B. THE SCALING TABLE")
# =====================================================================

# exponent convention: a quantity scaling as n^a * (log n)^b is recorded (a, b)
MODEL = [
    ("crystal size n = 2^v", (1, 0), "R41.2: the domain, one circle"),
    ("boundary register (bits)", (1, 0), "R48.5 subsets, ROUTES.md:11290"),
    ("depth v", (0, 1), "the filtration index = log2 n"),
    ("temperature T = 1/log p", (0, -1), "ROUTES.md:11288, DEEP.md:3100"),
    ("Landauer per bit 1/log2 p", (0, -1), "ROUTES.md:11294"),
    ("total Landauer q = n/log2 p", (1, -1), "R52.3, self-corrected 13491"),
    ("Gaussian loop sqrt(pi n/4)", (0.5, 0), "THE_UNIFICATION section 3"),
]

PHYS = [
    ("entropy S", (1, 0), "Bekenstein-Hawking / Gibbons-Hawking"),
    ("area A = 4 l_P^2 S", (1, 0), "same"),
    ("radius L ~ sqrt(A)", (0.5, 0), "geometry"),
    ("mass M ~ L", (0.5, 0), "Schwarzschild"),
    ("energy E = M c^2", (0.5, 0), "same"),
    ("temperature T ~ 1/L", (-0.5, 0), "Hawking / Gibbons-Hawking"),
    ("evaporation time ~ M^3", (1.5, 0), "Page"),
]


def show(label, rows):
    print()
    print("      %s" % label)
    print("      %-30s %-16s %s" % ("quantity", "scales as", "source"))
    print("      " + "-" * 74)
    for nm, (a, b), src in rows:
        s = ""
        if a:
            s += ("n" if a == 1 else "n^%g" % a)
        if b:
            s += (" " if s else "") + ("/log n" if b == -1
                                       else "log n" if b == 1 else "(log n)^%g" % b)
        if not s:
            s = "1"
        print("      %-30s %-16s %s" % (nm, s, src[:34]))


show("THE MODEL, in the crystal size n = 2^v:", MODEL)
show("PHYSICS, in the horizon entropy S:", PHYS)

print("""
      The identification the whole chain rests on is the first row of each:
      n = S.  Granted that, every other row is FORCED -- there is nothing left
      to choose.  So the table can simply be read off.
""")

# =====================================================================
head("C. THE SYSTEMATIC PASS")
# =====================================================================

print("""
  Match each model quantity to the horizon quantity it is supposed to be, under
  the banked assignments, and compare exponents.
""")
PAIRS = [
    ("boundary register", (1, 0), "entropy S", (1, 0), "the identification itself"),
    ("temperature 1/log p", (0, -1), "temperature ~1/L", (-0.5, 0),
     "banked (BOLTZMANN.TEMPERATURE.IS.LOG.P)"),
    ("energy q = n/log2 p", (1, -1), "energy M c^2", (0.5, 0),
     "banked (R52.3: q = E)"),
    ("depth v", (0, 1), "radius L", (0.5, 0), "the tower as a length"),
    ("-- none --", None, "length / metre", (0.5, 0), "C026: metrical side EMPTY"),
]
print("      model quantity            physics quantity        exponents    verdict")
print("      " + "-" * 76)
ok = bad = absent = 0
for mn, me, pn, pe, note in PAIRS:
    if me is None:
        print("      %-25s %-23s %-12s %s" % (mn, pn, "--", "ABSENT"))
        absent += 1
        continue
    m = "(%g,%g)" % me
    p = "(%g,%g)" % pe
    good = (me == pe)
    ok += good
    bad += (not good)
    print("      %-25s %-23s %s vs %s  %s"
          % (mn, pn, m, p, "MATCH" if good else "MISMATCH"))
print()
print("      MATCH %d    MISMATCH %d    ABSENT %d" % (ok, bad, absent))

print("""
  >>> AND THERE IS THE WHOLE STORY IN ONE TABLE.  The identification itself
      matches -- it is a definition.  EVERY OTHER BANKED ASSIGNMENT MISMATCHES,
      and each mismatch is one of this session's eight sightings.  The
      temperature row is C037.  The energy row is C025's Landauer total.  The
      depth-as-length row is C026's radius-versus-area and C035's Gauss sum.
      The absent row is C026 cell A.

      They were never independent findings.  They are five readings of one
      table that nobody had written down. <<<
""")

# =====================================================================
head("D. THE REPAIR THAT EXISTS -- and it is already in the corpus")
# =====================================================================

print("""
  Now the question that decides whether this is fatal.  Does the model contain
  ANY quantity with exponent (1/2, 0) -- the one physics needs for a length, a
  mass and (inverted) a temperature?

  IT DOES, and it is banked, and no round of this session had used it for this:

      "the margin is one Gaussian loop, sqrt(pi n / 4) = 2^3.83"
                                          THE_UNIFICATION section 3

  Exponent (1/2, 0), exactly.  So the repaired assignment is:
""")
REPAIR = [
    ("Gaussian loop sqrt(pi n/4)", (0.5, 0), "radius L", (0.5, 0)),
    ("Gaussian loop sqrt(pi n/4)", (0.5, 0), "mass M", (0.5, 0)),
    ("Gaussian loop sqrt(pi n/4)", (0.5, 0), "energy M c^2", (0.5, 0)),
    ("1 / Gaussian loop", (-0.5, 0), "temperature ~1/L", (-0.5, 0)),
    ("boundary register n", (1, 0), "entropy S", (1, 0)),
]
print("      model quantity                physics quantity     exponents   verdict")
print("      " + "-" * 76)
for mn, me, pn, pe in REPAIR:
    print("      %-29s %-20s (%g,%g)=(%g,%g)  %s"
          % (mn, pn, me[0], me[1], pe[0], pe[1],
             "MATCH" if me == pe else "MISMATCH"))
print("""
      EVERY ROW MATCHES.  And it is honest to say immediately that this is ONE
      assignment, not four independent successes: once sqrt(n) is matched to
      sqrt(n), everything carrying that power follows automatically.

  AND IT IS PHYSICALLY MOTIVATED, not merely arithmetically available.  A
  horizon's temperature is set by its FLUCTUATION scale, not by its information
  content -- that is what T ~ S^(-1/2) means, since sqrt(S) is the size of
  fluctuations in a system of S bits.  The corpus's Gaussian loop is, in its own
  words, a MARGIN and a one-loop determinant: the model's fluctuation scale.
  The banked assignment picked the model's information scale (1/log p) where
  physics wanted its fluctuation scale, and that single substitution is the
  whole of the eight failures.
""")

# =====================================================================
head("E. THE PRICE -- from refuted to vacuous")
# =====================================================================

vs = [268, 300, 322, 328, 407]
print("""
  What does the repair buy, quantitatively?  C037 measured the old assignment's
  failure across five horizons.  Recompute both, normalised at v = 268:
""")
print("      v      T_old ~ 1/v    T_new ~ 2^(-v/2)   T_physical ~ 2^(-v/2)")
print("      " + "-" * 70)
for v in vs:
    t_old = vs[0] / v
    t_new = 2.0 ** (-(v - vs[0]) / 2)
    print("      %-6d %12.6f   %16.4e   %.4e" % (v, t_old, t_new, t_new))
print()
print("      old assignment, worst discrepancy : %.2e"
      % ((vs[0] / vs[-1]) / 2.0 ** (-(vs[-1] - vs[0]) / 2)))
print("      new assignment, worst discrepancy : %.1f  (exact, by construction)"
      % 1.0)
print("""
  >>> AND THAT LAST PHRASE IS THE PRICE.  The new assignment agrees EXACTLY,
      and it agrees exactly BECAUSE IT WAS CHOSEN TO HAVE THE RIGHT EXPONENT.
      Matching a power law by picking the model quantity with that power is
      calibration, not prediction -- the same move R228 caught when 408 was set
      from the entropy it was then said to explain.

      What remains after the repair is one free normalisation, fixed by one
      horizon, with the rest following from the shared exponent.  Bits of
      prediction: ZERO.

      So the repair converts a REFUTATION into a TAUTOLOGY.  That is a real
      improvement -- a theory that is vacuous is in better shape than one that
      is wrong by 10^20, because vacuity can be filled and a wrong exponent
      cannot be fixed -- but it is not evidence, and it must not be reported as
      any. <<<
""")

# =====================================================================
head("F. SO DOES IT KILL THE PROGRAMME?")
# =====================================================================

print("""
  NO -- and the reason is not consolation.  It is that the gap lies entirely
  inside a fence the corpus drew itself, before this session started.

  WHAT WAS NEVER AT RISK, and is the actual programme:
    THE_UNIFICATION sections 1-5 -- one object in six languages, the
    classification of nonnegative vanishing sums, the collapse to one fold, the
    prize's grid reference.  Every claim there is about a Reed-Solomon code over
    a finite field, cites its round, and makes no statement about the physical
    world.  A dimensional mismatch between the model and cosmology cannot touch
    a theorem about mu_256.  Likewise this session's pure algebra: C005's
    deficit theorem, C006's adjoint, C007's multiplier, C001's certification of
    the prime as an arithmetic object.

  WHAT IS KILLED:
    the BANKED PHYSICAL ASSIGNMENTS, one per mismatching row of cell C -- the
    temperature (T = 1/log p as a horizon temperature), the energy (q = E as a
    horizon energy), and the tower-as-a-length readings.  Not their internal
    use: 1/log2 p is still exactly the Landauer cost per bit INSIDE the model.
    What dies is their identification with horizon quantities.

  WHAT IS DAMAGED BUT ALIVE:
    the cosmological-prime programme itself.  It survives cell D's repair, at
    the cost of cell E: with the right exponents it is consistent and predicts
    nothing.  Its one surviving quantitative claim is the identification
    2^v = S, which is a definition, plus a depth read off one measurement.

  AND THE HONEST SUMMARY OF WHAT THIS SESSION FOUND, since it is the answer to
  the question as asked:

    THE LOG-VERSUS-POWER GAP IS NOT A REFUTATION OF THE PROGRAMME.  IT IS THE
    DISCOVERY THAT THE PROGRAMME'S PHYSICAL HALF WAS NEVER SPECIFIED.  Eight
    claims died because five table rows were filled in by hand, in different
    rounds, without anyone comparing the exponents.  The table takes one page.
    Written down, it says which assignments are possible at all -- and the ones
    that are possible turn out to carry no information, which is a far more
    useful thing to know than that some particular one was wrong.
""")

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] the eight sightings are ONE internal inconsistency, statable with no
      data: the model relates its own entropy and temperature by T ~ 1/log S,
      physics relates them by T ~ S^(-1/2), and no unit bridge repairs a
      relation.  The diagnosis is not that physics refutes the model but that
      THE PROGRAMME NEVER WROTE DOWN ITS DIMENSIONAL ANALYSIS

  [B] the scaling table, built once: seven model quantities and seven horizon
      quantities by their exponents in n = 2^v and in S

  [C] the systematic pass: %d MATCH (the identification itself, which is a
      definition), %d MISMATCH, %d ABSENT -- and each mismatch is one of this
      session's eight sightings.  They were never independent findings; they are
      readings of one table nobody had written

  [D] THE REPAIR EXISTS AND IS BANKED: the Gaussian loop sqrt(pi n/4), exponent
      (1/2, 0) exactly, which is what physics needs for a length, a mass and an
      inverted temperature.  Physically motivated too -- a horizon's temperature
      is set by its FLUCTUATION scale, and the loop is the model's.  The banked
      assignment used the model's INFORMATION scale where physics wanted its
      fluctuation scale, and that one substitution is the whole of the eight
      failures

  [E] THE PRICE, computed: the repair agrees exactly because it was chosen to
      have the right exponent, leaving one free normalisation fixed by one
      horizon.  It converts a 10^20 refutation into a ZERO-BIT TAUTOLOGY -- a
      real improvement, since vacuity can be filled and a wrong exponent cannot,
      but not evidence

  [!] IT DOES NOT KILL THE PROGRAMME.  Untouched: THE_UNIFICATION sections 1-5
      and this session's pure algebra, none of which are physical claims.
      Killed: the banked physical ASSIGNMENTS (temperature, energy,
      tower-as-length) -- though 1/log2 p remains exactly the Landauer cost per
      bit inside the model.  Damaged but alive: the cosmological-prime
      programme, consistent after the repair and predicting nothing.  The gap is
      the discovery that the physical half was never SPECIFIED
""" % (ok, bad, absent))
