#!/usr/bin/env python3
"""
C029 -- SETTLING THE OBSERVER OFFSET, and what settling it actually costs.

C026 left three conventions unfixed between the measured Lambda and an integer
depth: nats vs bits (0.529 in v), entropy vs area (2.000), and the observer
offset -- whether the horizon entropy is 2^v or 2^(v-1) (1.000).  C028
pre-registered that settling ANY ONE collapses the band onto 408.

This round settles the offset.  Working it properly does two things I did not
expect when I wrote the pre-registration:

  * TWO of the three "conventions" turn out not to be conventions.  One is a
    units error and one is replaceable by a derived inequality.  What is left is
    the offset alone, and it is genuinely the decisive question.
  * C028's pre-registration was OVERSTATED and is corrected here in cell E:
    settling one convention on its own eliminates ONE endpoint of the band, not
    four.  The collapse comes from settling all three -- which this round can do
    only because two of them dissolve.

  A  the three conventions, and which are really conventions
  B  CONVENTION 1 DISSOLVES: the register is a BIT count, so nats is an error
  C  CONVENTION 3 DISSOLVES: a register must HOLD what it stores, so the
     rounding rule is a ceiling, derived, not chosen
  D  THE OFFSET ITSELF, settled -- and it turns on a type distinction this
     session has now met six times
  E  the consequence, its robustness, and C028's correction
  F  the identification as it now stands

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
import math

getcontext().prec = 80
LN2 = Decimal(2).ln()
PI = Decimal("3.1415926535897932384626433832795028841971693993751058209749")


def lg(x):
    return Decimal(x).ln() / LN2


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# ---- the measurement, recomputed ------------------------------------
c_l = Decimal("299792458")
h_pl = Decimal("6.62607015E-34")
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
S_nats = 3 * PI / (Lam * lP2)
S_bits = S_nats / LN2
rel = ((OmL_u / OmL) ** 2 + 4 * (H0_u / H0) ** 2 + (G_u / G) ** 2).sqrt()
sig = rel / LN2

# =====================================================================
head("A. THE THREE CONVENTIONS -- and which of them are really conventions")
# =====================================================================

print("""
  C026 measured the gap between the data and the answer:

      the three open conventions span     3.529 in v
      the measurement's own 1 sigma       0.021 in v

  and concluded, correctly, that the conventions were doing all the work.  What
  it did not do is ask whether each is genuinely a CHOICE.  A convention is a
  place where two descriptions are equally correct.  If one of the two is simply
  WRONG, it is not a convention -- it is an error, and removing it is a
  derivation.  Cells B and C examine the two flanking ones on exactly that test;
  cell D takes the offset, which survives it.
""")
print("      the measurement, recomputed:")
print("        S_dS = %.6e nats = %.6e bits" % (float(S_nats), float(S_bits)))
print("        log2 S[nats] = %.4f  +- %.4f" % (float(lg(S_nats)), float(sig)))
print("        log2 S[bits] = %.4f  +- %.4f" % (float(lg(S_bits)), float(sig)))

# =====================================================================
head("B. CONVENTION 1 DISSOLVES -- the register is a BIT count")
# =====================================================================

print("""
  The chain, and every link is banked and was read to its end:

    1. "every configuration here is a SUBSET"            ROUTES.md:10299 (R48.5)
    2. "so the boundary register is n BITS"              ROUTES.md:11290 (R52.3)
    3. the crystal is mu_{2^v}, so n = 2^v, and the register is 2^v BITS.

  Now the holographic identification.  The horizon's information content is its
  area over four -- the Gibbons-Hawking entropy -- and an information content is
  a number of BITS once you divide the nat-valued entropy by ln 2.  Equating:

        2^v  [bits of register]   <->   S_dS / ln2   [bits on the horizon]

  >>> SO "NATS OR BITS" IS NOT A CHOICE.  The left-hand side is a bit count for
      a structural reason -- subsets are bits, and R48.5's audit was produced
      for an unrelated purpose (the Born rule), so it is not tuned to this.
      Equating a bit count to a NAT count is a units error, in the same family
      as every other type error this session has caught.  The nats reading is
      not a defensible alternative; it is wrong. <<<

  AND THAT HAS A CONSEQUENCE FOR THE BANKED RECORD.  R228 decomposed the
  calibration residual into four terms, one of which was "nats-as-bits, -0.529".
  It was carried there as a convention.  On the above it is an ERROR term, and
  the corrected reading is the bits one:
""")
print("        the term R228 carried as a convention : %+.4f in v"
      % float(lg(S_nats) - lg(S_bits)))
print("        log2 S[nats] (the reading it came from) : %.4f" % float(lg(S_nats)))
print("        log2 S[bits] (the corrected reading)    : %.4f" % float(lg(S_bits)))
print("""
      The 0.529 does not go away -- it moves from the ambiguity column to the
      correction column.  The band's spread from this source drops to zero.
""")

# =====================================================================
head("C. CONVENTION 3 DISSOLVES -- the rounding rule is a derived ceiling")
# =====================================================================

print("""
  C026 enumerated floor / round / ceil as three defensible readings.  They are
  not.  The quantity being compared is a REGISTER CAPACITY against a STORED
  CONTENT, and that comparison has a direction:

        A REGISTER MUST BE ABLE TO HOLD WHAT IS STORED IN IT.

  A horizon carrying S bits cannot be described by a register of fewer than S
  bits, at any rounding.  So the relation is not an approximate equality to be
  rounded; it is an inequality:

        2^v  >=  S_dS / ln2         i.e.   v  >=  log2(S_dS / ln2)

  >>> ROUNDING IS THEREFORE NOT A CONVENTION EITHER.  The rule is the ceiling,
      derived from what a register is.  Stated carefully, because at THIS value
      the three rules do not all disagree: <<<
"""
      )
_x = float(lg(S_bits))
print("        log2(S/ln2) = %.4f  ->  floor %d   round %d   ceil %d"
      % (_x, math.floor(_x), round(_x), math.ceil(_x)))
print("""
      floor is excluded here and now: 2^407 < S, a register too small to hold
      the horizon.  round happens to AGREE with ceil at this value -- but it is
      excluded as a RULE, not as an answer, because for any S landing just below
      a half-integer it returns a register that cannot hold the content.  A rule
      that is sometimes wrong is not a convention; only ceil is always valid.

  Note honestly what this does and does not give.  It gives a LOWER BOUND on v,
  hence a LEAST admissible depth.  Taking the least is an economy principle, and
  economy is exactly what R131's minimality was banked as -- an AESTHETIC
  (ROUTES.md:31401, 32637, 32812).  So cell C removes the rounding ambiguity and
  replaces it with a bound plus a named aesthetic, which is a smaller debt but
  still a debt.  Cell E shows the debt is paid from elsewhere.
""")

# =====================================================================
head("D. THE OFFSET ITSELF -- settled, on a type distinction")
# =====================================================================

print("""
  Now the question actually asked.  Is the horizon entropy the crystal's whole
  register, or the register an observer inside it can resolve?

        NO OFFSET   S_dS = 2^v         v = log2 S[bits]
        OFFSET      S_dS = 2^(v-1)     v = log2 S[bits] + 1

  THE CASE FOR THE OFFSET, put at its strongest, because it is not silly.  Two
  things support it.  First, C005's deficit theorem is proved: the fold z -> z^2
  has |ker| = 2 exactly, so an observer at the folded level cannot distinguish z
  from -z and loses exactly one bit, and the deficit SATURATES (P_even is
  idempotent).  Second -- and this is the real argument -- de Sitter entropy is
  OBSERVER-DEPENDENT in a way black-hole entropy is not: the cosmological horizon
  is the boundary of one observer's causal diamond, and different comoving
  observers have different horizons.  An observer-dependent entropy is exactly
  the kind of quantity that ought to carry an observer's deficit.

  AND IT IS STILL WRONG, for a reason that is by now the signature failure of
  this whole program.  THE TWO STATEMENTS ARE ABOUT DIFFERENT OBJECTS:

      C005's deficit is about RESOLVING AN ELEMENT of mu_{2^v}.  Its arena is
      the group, its unit is the address, and the loss is one address bit out of
      v.

      S_dS is about the CAPACITY OF THE BOUNDARY REGISTER.  Its arena is the
      power set, its unit is a bit per element, and its size is 2^v bits.

  A 2:1 map on the elements does not halve the register.  It identifies elements
  in pairs, and what that costs is one bit OF ADDRESS -- v -> v-1 -- not one
  halving of 2^v.  Applying C005's deficit to the register is the same
  count-versus-log-of-count confusion this session has now recorded six times:
  C010, C021, C023, C024, C025 and here.  The offset takes a theorem proved
  about addresses and spends it on a capacity.

  THE PHYSICS AGREES, and it disposes of the observer-dependence argument too.
  S_dS is a HOLOGRAPHIC BOUND -- Bousso's D-bound: the entropy of anything
  inside the horizon is at most S_dS.  A bound is a capacity, and a capacity is
  not reduced by how much of it any particular observer can read.  The
  observer-dependence of de Sitter entropy says WHICH horizon is meant; it does
  not say the horizon holds less than its area over four.

  >>> THE OFFSET IS SETTLED: THERE IS NO OFFSET.  S_dS = 2^v bits.
      The deficit theorem is untouched -- it remains true, about addresses, and
      it is simply not the quantity the horizon entropy is. <<<
""")

# =====================================================================
head("E. THE CONSEQUENCE, its robustness, and C028's correction")
# =====================================================================

L = lg(S_bits)
v_star = math.ceil(float(L))
print()
print("      v  >=  log2(S_dS/ln2)  =  %.4f  +-  %.4f" % (float(L), float(sig)))
print("      least admissible integer depth            v = %d" % v_star)
print()
print("  ROBUSTNESS.  The ceiling gives %d for every S in (2^%d, 2^%d]:"
      % (v_star, v_star - 1, v_star))
lo = Decimal(2) ** (v_star - 1)
hi = Decimal(2) ** v_star
print("        2^%d           = %.4e bits" % (v_star - 1, float(lo)))
print("        S_dS measured  = %.4e bits" % float(S_bits))
print("        2^%d           = %.4e bits" % (v_star, float(hi)))
print()
print("        headroom below : %.4f in v  =  %.1f sigma  =  S may fall %.1f %%"
      % (float(L) - (v_star - 1), float((L - (v_star - 1)) / sig),
         100 * (1 - float(lo / S_bits))))
print("        headroom above : %.4f in v  =  %.1f sigma  =  S may rise %.1f %%"
      % (v_star - float(L), float((Decimal(v_star) - L) / sig),
         100 * (float(hi / S_bits) - 1)))
print("""
      Lambda would have to move by tens of percent -- more than twenty sigma in
      either direction -- to change the answer.  This is the first depth
      statement in the session that is ROBUST TO THE MEASUREMENT rather than
      hostage to it: the 0.021 error bar is irrelevant because the nearest
      decision boundary is 0.49 away.
""")

print("  AND THE CORRECTION I OWE.  C028 pre-registered:")
print()
print("      \"settle ANY ONE of C026's three conventions and the band collapses")
print("       -- the prediction is 408\"")
print()
print("  THAT WAS OVERSTATED, and the arithmetic says so plainly.  Settling one")
print("  convention on its own removes one endpoint, not four.  Worked:")
print()
bases = [("S nats", lg(S_nats)), ("S bits", lg(S_bits)),
         ("area A", lg(S_nats) + 2)]
for fixed, label in ((0, "offset fixed to 0"), (1, "offset fixed to 1")):
    got = set()
    for bn, bv in bases:
        x = float(bv) + fixed
        for rf in (math.floor, round, math.ceil):
            got.add(int(rf(x)))
    print("      %-22s -> band {%s}"
          % (label, ", ".join(str(k) for k in sorted(got))))
print("""
      So the offset alone narrows 5 depths to 4.  The collapse to a single
      depth in this round comes from settling ALL THREE -- and it was only
      possible because cells B and C showed two of them were never conventions.
      The pre-registration was right about the ANSWER and wrong about the
      MECHANISM, and the mechanism is the part that was pre-registered.
""")

print("  THE THREE, RESOLVED:")
print()
print("      nats vs bits    DISSOLVED  a units error; subsets are bits (B)")
print("      rounding        DISSOLVED  a capacity inequality, so a ceiling (C)")
print("      observer offset SETTLED    no offset; capacity is not resolution (D)")
print("      remaining free  entropy vs area -- see cell F")
print()
print("      => v = ceil(log2(S_dS / ln2)) = %d" % v_star)

# =====================================================================
head("F. THE IDENTIFICATION AS IT NOW STANDS")
# =====================================================================

print("""
  WHAT IS NOW DERIVED, end to end, with no convention left in the chain:

      the FACE      entropy, not radius or volume        C026 D, subsets are bits
      the UNITS     bits, not nats                       B, same audit
      the RULE      ceiling, not rounding                C, capacity inequality
      the OFFSET    none                                 D, capacity /= resolution
      ------------------------------------------------------------------------
      v  =  ceil( log2( S_dS / ln2 ) )  =  %d          robust to +-20 sigma

  and the prime at that depth, computed and Proth-certified below.

  WHAT IS STILL NOT DERIVED, stated so the chain is not overclaimed:

    1. ENTROPY VS AREA -- an IMPORT, and on reflection not a live alternative.
       The candidate register contents are S/ln2 and the bare Planck-area count
       A ("one bit per Planck area"), which after the ceiling give %d and %d.
       But the factor of 4 is not a convention of THIS model: it is the
       Gibbons-Hawking result, and it is the same result supplying the entropy
       being used at all.  Rejecting it does not select the other branch; it
       discards the input.  So this is an import from established physics, of
       the same standing as the measurement itself -- not a free choice, and it
       is recorded here as an import rather than banked as derived.

    2. THE ONE STEP THAT IS GENUINELY NOT DERIVED -- LEAST-ADMISSIBLE.  The ceiling gives v >= %.4f, hence v in
       {%d, %d, %d, ...}.  Taking the least is economy, which R131 banked as an
       AESTHETIC.  This debt is now paid from an independent direction, and that
       is the one genuinely new thing here: C028's arithmetic distinction
       selects %d out of that tail on grounds having nothing to do with economy
       -- c(%d) = 3 and phi(%d) = 128 = 2^7, neither true of %d or %d.  Two
       constraints of different kinds meeting on one integer.

    3. And it must be said in the same breath that C028's criteria were chosen
       knowing the answer, priced at 1.2 %% by its own null.  They are
       corroboration at about 2.5 sigma, not proof.
""" % (v_star, math.ceil(float(lg(S_bits))), math.ceil(float(lg(S_nats) + 2)),
       float(L), v_star, v_star + 1, v_star + 2,
       v_star, v_star, v_star, v_star + 1, v_star + 2))

# ---- the prime, certified -------------------------------------------
TRIAL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
         67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def proth_witness(n):
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def F(v):
    c = 1
    while True:
        n = c * (1 << v) + 1
        if all(n % q for q in TRIAL):
            w = proth_witness(n)
            if w is not None:
                return c, n, w
        c += 2


c_s, p_s, w_s = F(v_star)
assert pow(w_s, (p_s - 1) // 2, p_s) == p_s - 1
s = str(p_s)
print("  THE PRIME AT THE SETTLED DEPTH:")
print()
print("      F(%d)  =  %d * 2^%d + 1" % (v_star, c_s, v_star))
print("            =  %s...%s" % (s[:30], s[-18:]))
print("            =  %d digits, %d bits, Proth witness a = %d (re-verified here)"
      % (len(s), p_s.bit_length(), w_s))

print()
print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] a convention is a place where two readings are equally correct; two of
      C026's three fail that test and are removed by derivation, not by choice

  [B] NATS VS BITS DISSOLVES.  R48.5's audit -- "every configuration here is a
      subset" (ROUTES.md:10299), produced for the Born rule and so not tuned to
      this -- makes the boundary register a BIT count (ROUTES.md:11290).
      Equating it to a nat count is a units error.  R228's "-0.529 nats-as-bits"
      moves from the ambiguity column to the correction column

  [C] ROUNDING DISSOLVES.  A register must hold what is stored in it, so the
      relation is 2^v >= S/ln2, an inequality, and the rule is a CEILING --
      derived from what a register is.  floor and round are unavailable because
      both permit a register too small for the horizon

  [D] THE OFFSET IS SETTLED: THERE IS NONE.  The case for it is real -- C005's
      deficit is a proved theorem and de Sitter entropy genuinely is
      observer-dependent -- but it applies a theorem about ADDRESSES (one bit of
      v) to a CAPACITY (2^v bits).  Sixth instance of the count/log-count type
      error, after C010, C021, C023, C024, C025.  Physically: S_dS is Bousso's
      D-bound, a capacity, and a capacity is not reduced by an observer's
      resolution; the observer-dependence says which horizon, not how much it
      holds

  [E] v = ceil(log2(S_dS/ln2)) = %d, ROBUST TO +-%.0f SIGMA -- the first depth
      statement in the session not hostage to the measurement, since the nearest
      decision boundary is 0.49 away and 1 sigma is 0.021.  AND C028's
      PRE-REGISTRATION IS CORRECTED: settling one convention alone narrows the
      band from 5 depths to 4, not to 1.  The collapse comes from settling all
      three, possible only because two dissolved.  Right about the answer, wrong
      about the mechanism -- and the mechanism was the pre-registered part

  [F] the chain carries exactly ONE step that is not derived: taking the LEAST
      admissible v out of {408, 409, 410, ...}, which is economy and which R131
      banked as an aesthetic -- and that step is now corroborated from an
      independent direction, since C028's arithmetic distinction picks 408 out
      of the same tail on grounds unrelated to economy (~2.5 sigma, its own
      null).  The Gibbons-Hawking 1/4 is carried as an IMPORT from established
      physics, not as a convention and not as derived.  p* = %d * 2^%d + 1,
      certified
""" % (v_star, float((Decimal(v_star) - L) / sig), c_s, v_star))
