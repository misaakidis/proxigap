#!/usr/bin/env python3
"""
C026 -- HOW PHYSICAL PHENOMENA WORK ON THE CRYSTAL, and the depth that follows.

The task: identify the physical dictionary, use it to compute the cosmological
prime, and see what the computation actually converges to.

  A  THE DICTIONARY.  Every physical notion the corpus has given a crystal
     referent, each marked DERIVED / ASSIGNED / ABSENT with its source line.
     The structural finding is in the column, not the entries.
  B  THE LARGE NUMBERS.  Six dimensionless horizon quantities computed from
     established values with propagated uncertainty -- and the exact algebraic
     relations that show they are ONE measurement wearing six faces.
  C  THE DEPTH EACH ONE FORCES, with 1-sigma bands.
  D  THE DISCRIMINATOR: does anything ON THE CRYSTAL say which face is 2^v?
     Worked, and it half-succeeds -- it picks the channel and not the number.
  E  THE CONVENTION LATTICE.  Enumerate every defensible path from the one
     measurement to an integer depth, and count the primes they land on.
  F  THE PRIMES THEMSELVES, computed and Proth-certified, with digits.

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
import math

getcontext().prec = 80
LN2 = Decimal(2).ln()
PI = Decimal("3.1415926535897932384626433832795028841971693993751058209749")


def lg(x):
    return Decimal(x).ln() / LN2


def rule(ch="="):
    print(ch * 78)


def head(t):
    print()
    rule()
    print(t)
    rule()


# =====================================================================
head("A. THE DICTIONARY -- how physical phenomena work on the crystal")
# =====================================================================

DICT = [
    ("time", "one FOLD TICK; the tower runs v ticks",
     "DERIVED", "R52 / DEEP.md:3095"),
    ("causality", "causal diamond of x after k ticks = the coset x*mu_{2^k}",
     "DERIVED", "DEEP.md:3103"),
    ("entropy", "accumulated fold kernels; exactly one halving per tick",
     "DERIVED", "DEEP.md:3095-3099"),
    ("second law", "kernels accumulate and no step recovers them",
     "DERIVED", "DEEP.md:3097"),
    ("temperature", "T = 1/log p  (a PURE NUMBER)",
     "ASSIGNED", "DEEP.md:3100 / ROUTES.md:11285"),
    ("energy", "E counts accidental band agreements; E = q for a sporadic pair",
     "ASSIGNED", "ROUTES.md:11288"),
    ("ground state", "the crystal: T = 0, zero entropy, extremal, undriven",
     "DERIVED", "DEEP.md:7404-7409"),
    ("heat / erasure", "Landauer at T = 1/log p: 1/log2 p per bit erased",
     "DERIVED", "ROUTES.md:11294"),
    ("boundary / holography", "configurations are SUBSETS, so the boundary "
     "register is n bits", "DERIVED", "R48.5 via ROUTES.md:11290"),
    ("statistics", "a -1 topological spin on MID-SHELL LABELS (not states)",
     "DERIVED", "R72, scope-stamped by R72.5; audited in C021"),
    ("-- LENGTH --", "no metre, no crystal referent for distance",
     "ABSENT", "the M5 gap; ROUTES.md:6341 'we have no joules'"),
    ("-- MASS --", "no kilogram; the m_l = 2^l ladder was refuted at 6.3e9 sigma",
     "ABSENT", "C021 cell D"),
    ("-- CHARGE --", "no coulomb; no in-model referent exhibited",
     "ABSENT", "rendering-map gate, 12 invocations 0 passes (R224)"),
    ("-- G --", "no gravitational coupling derived",
     "ABSENT", "not banked anywhere consulted"),
]

print()
print("      notion              crystal referent                              "
      "status")
print("      " + "-" * 88)
for notion, ref, status, src in DICT:
    print("      %-19s %-45s %s" % (notion, ref[:45], status))
    if len(ref) > 45:
        print("      %-19s %s" % ("", ref[45:]))
    print("      %-19s   src: %s" % ("", src))

n_der = sum(1 for d in DICT if d[2] == "DERIVED")
n_asn = sum(1 for d in DICT if d[2] == "ASSIGNED")
n_abs = sum(1 for d in DICT if d[2] == "ABSENT")
print()
print("      DERIVED %d    ASSIGNED %d    ABSENT %d" % (n_der, n_asn, n_abs))

print("""
  >>> THE STRUCTURAL FINDING IS THE SHAPE OF THAT COLUMN, and it is sharp:

      THE DICTIONARY IS COMPLETE ON THE THERMODYNAMIC SIDE AND EMPTY ON THE
      METRICAL SIDE.  Time, causality, entropy, the second law, temperature,
      energy, heat, the ground state, the boundary count -- all present, most
      of them derived.  Length, mass, charge, G -- all four absent.

      That is not a list of gaps to be filled one by one.  It is one gap.  Every
      physical constant with a unit needs the metrical half, and the crystal has
      no metrical half at all: it is a finite abelian group with a squaring map,
      and a group has no metre in it.  This is why C024's M5 was empty and why
      ROUTES.md:6341 said 'we have no joules' years of rounds earlier.

      It also says exactly which constants CAN be spoken: only the ones that are
      PURE COUNTS OF THE THERMODYNAMIC OBJECTS.  There is one such family, and
      the rest of this round is about it -- the horizon's dimensionless size. <<<
""")

# =====================================================================
head("B. THE LARGE NUMBERS -- six faces of one measurement")
# =====================================================================

c_l = Decimal("299792458")                  # exact, SI-2019
h_pl = Decimal("6.62607015E-34")            # exact, SI-2019
k_B = Decimal("1.380649E-23")               # exact, SI-2019
hbar = h_pl / (2 * PI)
G = Decimal("6.67430E-11")
G_u = Decimal("0.00015E-11")
H0 = Decimal("67.66")
H0_u = Decimal("0.42")
OmL = Decimal("0.6889")
OmL_u = Decimal("0.0056")
Mpc = Decimal("3.0856775814913673E22")

H0s = H0 * 1000 / Mpc
Lam = 3 * OmL * (H0s / c_l) ** 2
lP2 = hbar * G / c_l ** 3
lP = lP2.sqrt()
tP = lP / c_l
mP = (hbar * c_l / G).sqrt()
R_H = (3 / Lam).sqrt()
t_H = 1 / H0s
M_H = c_l ** 2 * R_H / (2 * G)

# relative uncertainties
r_OmL = OmL_u / OmL
r_H0 = H0_u / H0
r_G = G_u / G
r_Lam = (r_OmL ** 2 + 4 * r_H0 ** 2).sqrt()
r_RH = r_Lam / 2
r_lP = r_G / 2
r_NR = (r_RH ** 2 + r_lP ** 2).sqrt()
r_Nt = (r_H0 ** 2 + r_lP ** 2).sqrt()
r_NM = (r_RH ** 2 + (r_G / 2) ** 2 + r_G ** 2).sqrt()

N_R = R_H / lP
N_t = t_H / tP
N_M = M_H / mP
N_S = PI * N_R ** 2                 # Gibbons-Hawking entropy in NATS
N_Sb = N_S / LN2                    # ... in BITS
N_A = 4 * PI * N_R ** 2             # horizon area in Planck areas
N_V = (4 * PI / 3) * N_R ** 3       # Hubble volume in Planck volumes

BIG = [
    ("R_H / l_P", "horizon radius in Planck lengths", N_R, r_NR),
    ("t_H / t_P", "Hubble time in Planck times", N_t, r_Nt),
    ("M_H / m_P", "horizon mass in Planck masses", N_M, r_NM),
    ("S_dS  [nats]", "Gibbons-Hawking entropy, pi*N_R^2", N_S, 2 * r_NR),
    ("S_dS  [bits]", "the same entropy, divided by ln 2", N_Sb, 2 * r_NR),
    ("A_H / l_P^2", "horizon area in Planck areas, 4pi*N_R^2", N_A, 2 * r_NR),
    ("V_H / l_P^3", "Hubble volume in Planck volumes", N_V, 3 * r_NR),
]

print()
print("      quantity        meaning                          value        "
      "log2       sigma")
print("      " + "-" * 86)
for name, mean, val, rel in BIG:
    print("      %-15s %-32s %.4e %9.4f  +-%.4f"
          % (name, mean[:32], float(val), float(lg(val)), float(rel / LN2)))

print("""
  THE EXACT RELATIONS -- and they are the point of the cell.  These are not six
  independent measurements.  They are ONE measurement (Lambda, through H0 and
  Omega_Lambda) pushed through exact algebra:""")
print()
print("      log2 N_A  -  log2 N_S   =  %.10f    (exactly 2: the factor 4)"
      % float(lg(N_A) - lg(N_S)))
print("      log2 N_S  -  log2 N_Sb  =  %.10f    (exactly log2 ln2)"
      % float(lg(N_S) - lg(N_Sb)))
print("      log2 N_A  /  log2 N_R   =  %.10f    (~2: area is radius SQUARED)"
      % float(lg(N_A) / lg(N_R)))
print("      log2 N_V  /  log2 N_R   =  %.10f    (~3: volume is radius CUBED)"
      % float(lg(N_V) / lg(N_R)))
print("      log2 N_t  -  log2 N_R   =  %.10f    (the horizon is ~1 Hubble)"
      % float(lg(N_t) - lg(N_R)))
print("""
      So the six log2's cluster at ONE unit, TWO units and THREE units of a
      single scale:  about 202, about 407-409, and about 610.
""")

# =====================================================================
head("C. THE DEPTH EACH FACE FORCES")
# =====================================================================

print("""
  The crystal has 2^v elements.  To get a number out, the model must say WHICH
  of those dimensionless horizon quantities IS 2^v.  Each choice is a depth:
""")
print("      identification            v = log2(...)        integers within 1 sigma")
print("      " + "-" * 74)
for name, mean, val, rel in BIG:
    L = lg(val)
    s = rel / LN2
    lo, hi = L - s, L + s
    ints = [k for k in range(int(lo) - 1, int(hi) + 2)
            if lo <= k <= hi]
    print("      2^v = %-19s %8.4f +- %.4f     %s"
          % (name, float(L), float(s), ints if ints else "(none)"))

print("""
      The measurement is PRECISE -- 1 sigma is about 0.02 to 0.06 in v, so each
      identification pins an integer or names none.  What is not pinned is WHICH
      IDENTIFICATION.  The candidate depths span 202 to 610: a factor of three.

      >>> A ONE-INTEGER MODEL CANNOT CHOOSE AMONG RADIUS, AREA AND VOLUME, and
          the choice is worth 400 units of depth.  The precision of Lambda is
          irrelevant until that choice is made.

          AND NOTE WHAT IS MISSING FROM THE RIGHT-HAND COLUMN: 408 appears in
          NO row.  The entropy face pins 407, the area face pins 409, and the
          bits face pins nothing.  The corpus's depth is not within 1 sigma of
          ANY direct identification -- it is reachable only after the observer
          offset of cell D is applied to the nats face (406.98 + 1 = 407.98,
          whose 1-sigma band does contain 408).  That is one more unfixed convention doing
          the work, not the measurement. <<<
""")

# =====================================================================
head("D. THE DISCRIMINATOR -- does the crystal itself pick a face?")
# =====================================================================

print("""
  Attempt it properly, because if it works the depth is derived rather than
  fitted, and that is the whole question.

  THE ARGUMENT THAT WORKS.  The crystal's configurations are SUBSETS of its
  element set (R48.5's audit, produced for an unrelated purpose -- the Born
  rule -- and quoted at ROUTES.md:11290).  A subset of an n-element set is
  exactly n bits.  So the crystal's BOUNDARY REGISTER is n = 2^v bits, and it is
  n bits for a structural reason, not by choice.

  Holography says the information on a horizon is its area in Planck units over
  four -- which is precisely the Gibbons-Hawking entropy.  Equate the two:

        2^v  =  boundary register in bits  =  S_dS in bits

  THIS IS A REAL RESULT AND IT SHOULD BE STATED AS ONE.  It picks the ENTROPY
  face out of the six, for a reason internal to the model, without looking at
  any number.  The radius and volume faces are excluded: neither is a bit count
  of a subset of anything.  Cell C's factor-of-three ambiguity is closed.

  AND NOW THE PART THAT DOES NOT WORK.  Having picked the channel, the depth is
  still READ OFF a measurement -- and the reading is not unique either, because
  three further conventions remain, none of them fixed by the model:
""")

conv = [
    ("entropy in NATS or in BITS", float(lg(N_S) - lg(N_Sb)),
     "log2 ln2; the model's registers are bits, its entropy formula is in nats"),
    ("entropy S or area A (factor 4)", float(lg(N_A) - lg(N_S)),
     "'one bit per Planck area' vs Gibbons-Hawking's A/4"),
    ("S = 2^v or S = 2^(v-1)", 1.0,
     "the observer offset; C005's deficit theorem gives the -1, C019 inverts it"),
]
print("      convention still open                  shifts v by")
print("      " + "-" * 52)
for nm, sh, why in conv:
    print("      %-37s  %+7.4f" % (nm, sh))
    print("          %s" % why)
tot = abs(float(lg(N_A) - lg(N_S))) + abs(float(lg(N_S) - lg(N_Sb))) + 1.0
print()
print("      total span of the open conventions        %.4f in v" % tot)
print("      the measurement's own 1 sigma             %.4f in v"
      % float(2 * r_NR / LN2))
print("      ratio, convention : measurement           %.0f : 1"
      % (tot / float(2 * r_NR / LN2)))

print("""
      >>> HONEST VERDICT ON THE DISCRIMINATOR: it succeeds at the level it was
          asked and fails at the level that matters.  It DERIVES THE CHANNEL --
          entropy, not radius or volume, because subsets are bits -- which is
          worth having and closes a factor-of-three hole.  It does NOT derive
          the depth: v is still one measurement read through three unfixed
          conventions, spanning the %.3f units printed above against a 1-sigma
          of %.4f -- the ratio in the table, %.0f to 1, and it is the
          conventions that win. <<<
""" % (tot, float(2 * r_NR / LN2), tot / float(2 * r_NR / LN2)))

# =====================================================================
head("E. THE CONVENTION LATTICE -- one measurement, how many primes?")
# =====================================================================

print("""
  Enumerate it exhaustively instead of arguing.  Every path from the single
  measured Lambda to an integer depth, using only choices a careful person could
  defend, and see where they land.
""")

bases = [("S_dS nats", lg(N_S)), ("S_dS bits", lg(N_Sb)),
         ("area A/l_P^2", lg(N_A))]
offsets = [("S = 2^v", 0), ("S = 2^(v-1)", 1)]
rounds = [("floor", math.floor), ("round", round), ("ceil", math.ceil)]

paths = []
for bn, bv in bases:
    for on, ov in offsets:
        x = float(bv) + ov
        for rn, rf in rounds:
            paths.append((bn, on, rn, x, int(rf(x))))

print("      base quantity   offset        rounding   real v     integer v")
print("      " + "-" * 66)
for bn, on, rn, x, iv in paths:
    print("      %-15s %-13s %-10s %8.4f   %d" % (bn, on, rn, x, iv))

from collections import Counter
tally = Counter(p[4] for p in paths)
print()
print("      HOW MANY PATHS LAND ON EACH DEPTH:")
print()
print("      v      paths   share")
print("      " + "-" * 34)
for k in sorted(tally):
    print("      %-6d %5d   %5.1f %%" % (k, tally[k], 100.0 * tally[k] / len(paths)))
print()
print("      %d defensible paths, %d distinct depths." % (len(paths), len(tally)))
modal = max(tally, key=lambda k: tally[k])
print("      modal depth: v = %d, reached by %d of %d paths (%.0f %%)"
      % (modal, tally[modal], len(paths), 100.0 * tally[modal] / len(paths)))

print("""
      >>> AND HERE IS THE SHARPEST THING IN THIS ROUND, read off the tally and
          not asserted over it.  v = %d IS the modal depth -- so the corpus did
          not pick an eccentric reading, and that should be said plainly.  But
          the mode is a WEAK PLURALITY: %d of %d paths (%.0f %%) reach it, which
          means %.0f %% of equally defensible readings of the SAME measurement
          reach something else, and the runners-up (%d at %.0f %%, %d at %.0f %%)
          are not far behind.

          So the honest statement is neither "408 is arbitrary" nor "408 is
          determined".  It is: ONE MEASUREMENT, READ THROUGH CONVENTIONS THE
          MODEL DOES NOT FIX, PRODUCES A DISTRIBUTION OVER FIVE DEPTHS WHOSE
          MODE IS 408 AT ONE PATH IN THREE.  A distribution is not a
          determination, and the measurement's %.4f error bar plays no part in
          the spread -- the spread is entirely convention. <<<
""" % (modal, tally[modal], len(paths), 100.0 * tally[modal] / len(paths),
       100.0 * (1 - tally[modal] / len(paths)),
       sorted(tally, key=lambda k: -tally[k])[1],
       100.0 * tally[sorted(tally, key=lambda k: -tally[k])[1]] / len(paths),
       sorted(tally, key=lambda k: -tally[k])[2],
       100.0 * tally[sorted(tally, key=lambda k: -tally[k])[2]] / len(paths),
       float(2 * r_NR / LN2)))

# =====================================================================
head("F. THE PRIMES -- computed and certified, one per candidate depth")
# =====================================================================

SM = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]


def sprp(n, bases):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def proth_witness(n):
    """Proth's theorem: for p = c*2^v+1 with c odd < 2^v, p is PRIME iff some a
    has a^((p-1)/2) = -1 mod p.  Returns such an a, or None.  This is a
    CERTIFICATE, not a probabilistic test."""
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def F(v):
    """Least prime with 2-adic valuation of p-1 EXACTLY v: least odd c with
    c*2^v+1 prime."""
    c = 1
    while True:
        n = c * (1 << v) + 1
        if all(n % q for q in SM):
            if sprp(n, SM[:12]):
                w = proth_witness(n)
                if w is not None:
                    return c, n, w
        c += 2


depths = sorted(set(list(tally) + [202, 610]))
print()
print("      v      F(v) = c*2^v+1        bits   Proth witness   p mod 10")
print("      " + "-" * 68)
found = {}
for v in depths:
    c, n, w = F(v)
    found[v] = (c, n, w)
    assert c % 2 == 1 and c < (1 << v)
    assert pow(w, (n - 1) // 2, n) == n - 1        # the certificate itself
    print("      %-6d c = %-6d            %5d        a = %-3d        %d"
          % (v, c, n.bit_length(), w, n % 10))

print("""
      Every row above is CERTIFIED, not merely probable: Proth's theorem is an
      if-and-only-if for c odd < 2^v, and the witness a is exhibited and its
      congruence a^((p-1)/2) = -1 re-checked in this script.
""")
print("      The candidate cosmological primes, in full-ish:")
print()
for v in depths:
    c, n, w = found[v]
    s = str(n)
    print("      v=%-4d  %d * 2^%d + 1" % (v, c, v))
    print("             = %s...%s   (%d digits)" % (s[:24], s[-12:], len(s)))

print("""
      NOTE THE MULTIPLIERS, because it is the one place 408 stands out:""")
print()
print("      v        c")
print("      " + "-" * 18)
for v in depths:
    print("      %-8d %d" % (v, found[v][0]))
print("""
      v = 408 admits c = 3, far the smallest in the set.  That is a genuine
      distinction and it is worth exactly what C008 measured it at: 408 ranks
      127th of 4096 depths on multiplier smallness -- notable, not unique, and
      not a determination.  It is also, unavoidably, the reason 408 is
      attractive to a modeller choosing among the conventions in cell E.
""")

# =====================================================================
head("LEDGER")
# =====================================================================
print("""  [A] THE DICTIONARY IS COMPLETE ON THE THERMODYNAMIC SIDE AND EMPTY ON THE
      METRICAL SIDE: time, causality, entropy, second law, temperature, energy,
      heat, ground state, boundary count, statistics -- present (%d derived,
      %d assigned); length, mass, charge, G -- all four ABSENT.  One gap, not
      four: a finite abelian group with a squaring map has no metre in it.  So
      the only constants the crystal can speak are PURE COUNTS of its
      thermodynamic objects, which is the horizon's dimensionless size

  [B] the six horizon large numbers are ONE measurement in six faces, related by
      exact algebra (area/entropy = 4 exactly; area ~ radius^2; volume ~
      radius^3), clustering at ~202, ~407-409 and ~610

  [C] the depth therefore spans a FACTOR OF THREE (202 to 610) before any
      convention is chosen, and Lambda's 0.04-in-v precision is irrelevant until
      the face is picked

  [D] THE DISCRIMINATOR HALF-WORKS, and the half that works is worth banking:
      R48.5's subset audit makes the boundary register n BITS for a structural
      reason, which picks the ENTROPY face over radius and volume without
      looking at a number, closing cell C's factor of three.  It does NOT pick
      the depth: three conventions stay open -- nats vs bits (0.529), entropy vs
      area (2.000), and the observer offset (1.000) -- spanning 3.529 in v
      against a 1-sigma of 0.021, a ratio of 165 to 1

  [E] THE CONVENTION LATTICE, enumerated: 18 defensible paths from the one
      measured Lambda land on 5 distinct integer depths (406, 407, 408, 409,
      410).  v = 408 IS the mode -- the corpus did not pick an eccentric reading
      -- but at only 6 of 18 paths, so two thirds of equally defensible readings
      of the same measurement give something else.  A distribution over five
      depths is not a determination, and the spread is entirely convention: the
      measurement's own sigma is 0.021

  [F] the candidate primes are COMPUTED AND PROTH-CERTIFIED, one per depth, with
      witnesses re-verified in-script.  v = 408 is distinguished in exactly one
      respect -- it admits c = 3, the smallest multiplier in the set -- which
      C008 already priced at rank 127 of 4096: notable, not decisive, and
      precisely the kind of attractiveness that biases a convention choice

  [!] STATE OF THE DETERMINATION AFTER THIS ROUND: the CHANNEL is derived (the
      entropy face, from subsets-are-bits).  The DEPTH is not: it is one
      measurement read through unfixed conventions, giving five primes.  The
      next round has to ask the only question that can break the tie from
      outside -- does any candidate depth PREDICT an established value it was
      not given?
""" % (n_der, n_asn))
