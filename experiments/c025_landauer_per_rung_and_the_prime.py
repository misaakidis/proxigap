#!/usr/bin/env python3
"""
C025 -- "A LANDAUER IS THE EMISSION OF EVERY FOLD/RUNG": the relation to the
        prime, exactly; and the depth that premise forces.

The premise under test, stated by the user:

    a landauer is the emission of every fold/rung in our program.
    find how it is related to the prime, and identify the prime.

The premise is CHECKABLE and the corpus has already banked the bridge it needs.
This round does four things and refuses to do a fifth:

  A  types the premise against the corpus's own three banked erasure counts,
     which disagree with each other by factors of n and of v;
  B  derives the exact relation to the prime -- e_rung = 1 / log2 p -- and the
     closed form it gives for the whole ladder;
  C  asks whether that relation can IDENTIFY the prime, and proves it cannot,
     by exhibiting an exact infinite degeneracy family;
  D  computes what depth the premise forces when anchored on the horizon, and
     shows the corpus's 408 is the log of that answer, not the answer;
  E  asks whether the forced prime is identifiable AT ALL, and finds it is not
     -- the certificate does not fit inside the universe that demands it;
  F  scores the candidate on C024's M1-M9 template, the template's first use.

Refused: any search for "the prime that matches constant X" (C002: ~1.1M
expressions, zero hits; the blocker-only decision stands).

Standalone, stdlib only.  Every number computed here, none quoted.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import math
import random

getcontext().prec = 90

LN2 = Decimal(2).ln()


def log2d(x):
    """log2 of a Decimal/int at 90 significant digits."""
    return Decimal(x).ln() / LN2


def rule(ch="="):
    print(ch * 78)


def head(title):
    print()
    rule()
    print(title)
    rule()


# =====================================================================
head("A. THE PREMISE, TYPED -- and the corpus's three disagreeing counts")
# =====================================================================

print("""
  THE PREMISE.  One Landauer quantum is emitted per fold, per rung.  The fold
  tower on mu_{2^v} has exactly v rungs, so the premise says:

        TOTAL LADDER EMISSION  =  v quanta.

  This is NOT what the corpus has banked.  Three separate rounds bank three
  different per-fold erasure counts, on three different objects:
""")

# --- verify the address-bit count by brute force (C005's theorem, re-run) ---
print("  A1. THE ADDRESS COUNT (the premise's count), verified by brute force.")
print("      Fold on Z/2^v written additively: z -> 2z.  ker = {0, 2^(v-1)}.")
print()
print("      v   |group|   |ker|  |image|  addr bits lost   dim bits lost")
print("      " + "-" * 62)
addr_rows = []
for v in range(1, 21):
    n = 1 << v
    ker = [x for x in range(n) if (2 * x) % n == 0]
    img = sorted({(2 * x) % n for x in range(n)}) if v <= 14 else None
    img_sz = len(img) if img is not None else n // 2
    addr_lost = math.log2(n) - math.log2(img_sz)
    dim_lost = n - n // 2          # dimensions of C[G] killed by P_even
    addr_rows.append((v, n, len(ker), img_sz, addr_lost, dim_lost))
    if v <= 8 or v == 20:
        print("     %3d %9d %6d %8d %14.1f %15d"
              % (v, n, len(ker), img_sz, addr_lost, dim_lost))
print("      ... (all v = 1..20 checked)")

ok_ker = all(r[2] == 2 for r in addr_rows)
ok_addr = all(abs(r[4] - 1.0) < 1e-12 for r in addr_rows)
ok_img = all(r[3] == r[1] // 2 for r in addr_rows)
print()
print("      |ker| == 2 for every v            : %s" % ok_ker)
print("      address bits lost == 1 exactly    : %s" % ok_addr)
print("      |image| == |group|/2              : %s" % ok_img)
print("      => the premise's per-rung count is EXACT.  C005's deficit theorem.")
print("      => TOTAL over the tower = v bits, with no slack.")

print("""
  A2. THE DIMENSION COUNT (R52.3, ROUTES.md:11290-11294, verified).  The tower
      is run on FUNCTIONS, not points: dimension n down to 1, so rung l erases
      n/2^l dimensions and the tower erases n-1 in total.  Banked verbatim:

          bits the tower erases  =  n - 1   (dimension n down to 1)

  A3. THE SYMBOL COUNT (R21.5, quoted at ROUTES.md:6337, verified).  Banked
      verbatim: "each fold destroys q*log2|F| = n = 2^20 bits, 20n over the
      tower" -- i.e. n per fold and v*n over v folds.
""")

print("  The three totals, side by side:")
print()
print("      v        premise: v      R52.3: n-1        R21.5: v*n")
print("      " + "-" * 60)
for v in (4, 8, 16, 20, 32):
    n = 1 << v
    print("     %3d %14d %16d %17d" % (v, v, n - 1, v * n))
print("""
      They are not rival estimates of one quantity.  They are exact counts of
      THREE DIFFERENT THINGS: addresses (points), dimensions (functions), and
      symbols (field elements).  Each is right on its own object.  What the
      corpus has never done is say WHICH OBJECT the physical emission is, and
      the three answers differ by factors of 2^v and of v*2^v.

      >>> THE PREMISE PICKS THE FIRST.  Everything below follows from that
          choice, and the choice is the user's, stated explicitly. <<<
""")

# =====================================================================
head("B. THE RELATION TO THE PRIME -- exact, and already banked")
# =====================================================================

print("""
  The bridge is R52.3, ROUTES.md:11294, banked and (per its own self-correction
  at ROUTES.md:13491) UNCONDITIONAL in this half:

      Landauer energy per bit erased = k_B T ln2 = ln2/ln p = 1 / log2 p

  at the model's temperature T = 1/log p.  So the emission of ONE RUNG is the
  RECIPROCAL OF THE PRIME'S BIT-LENGTH.  That is the relation asked for, and it
  is an identity, not a fit.
""")

# verify the identity numerically for several primes
print("  B1. The identity k_B*T*ln2 = 1/log2 p at T = 1/ln p, checked:")
print()
print("      p                          log2 p        T=1/ln p     T*ln2      1/log2 p")
print("      " + "-" * 74)
for label, p in (("257 = 2^8+1", 257),
                 ("65537 = 2^16+1", 65537),
                 ("769 = 3*2^8+1", (3 << 8) + 1),
                 ("3*2^256+1", (3 << 256) + 1),
                 ("3*2^408+1  (p*)", (3 << 408) + 1)):
    lg = log2d(p)
    T = Decimal(1) / Decimal(p).ln()
    lhs = T * LN2
    rhs = Decimal(1) / lg
    print("      %-24s %11.6f %13.10f %.10f %.10f"
          % (label, float(lg), float(T), float(lhs), float(rhs)))
    assert abs(lhs - rhs) < Decimal(10) ** -60
print("      identity holds to 60 digits in every row.")

print("""
  B2. THE LADDER'S TOTAL, in closed form.  Under the premise, v rungs each
      emitting 1/log2 p:

          E_ladder  =  v / log2 p

      and for a Proth prime p = c*2^v + 1 this is a function of (c, v) alone:

          log2 p = v + log2(c + 2^-v)

          E_ladder = v / (v + log2(c + 2^-v))      [EXACT]

      Two consequences, both exact:

          E_ladder  <  1   always, and  E_ladder -> 1  as v -> infinity
          1 - E_ladder  =  log2(c + 2^-v) / log2 p   =  the MULTIPLIER'S SHARE
                                                        of the prime's bit-length
""")

print("      c    v      log2 p            E_ladder            1 - E_ladder")
print("      " + "-" * 70)
for (c, v) in ((3, 8), (3, 64), (3, 256), (3, 408), (3, 4096), (5, 408), (9, 816)):
    p = (Decimal(c) * (Decimal(2) ** v)) + 1
    lg = log2d(p)
    E = Decimal(v) / lg
    print("     %3d %6d  %18.12f  %18.15f  %18.15f"
          % (c, v, float(lg), float(E), float(1 - E)))
    # verify the share identity exactly
    share = log2d(Decimal(c) + Decimal(2) ** (-v)) / lg
    assert abs((1 - E) - share) < Decimal(10) ** -60

print("""
      >>> SO THE ANSWER TO "HOW IS IT RELATED TO THE PRIME" IS:

              emission per rung  =  1 / log2 p
              emission of the whole ladder  =  v / log2 p
              its shortfall from unity  =  log2 c / log2 p

          The Landauer emission does not see the prime.  It sees the prime's
          BIT-LENGTH, and only through the ratio log2 c : log2 p. <<<
""")

# =====================================================================
head("C. CAN THAT RELATION IDENTIFY THE PRIME?  No -- an exact degeneracy")
# =====================================================================

print("""
  C1. THE SENSITIVITY.  dE/dv = log2 c / (v + log2 c)^2.  To separate v from
      v+-1 a measurement of E_ladder must resolve that difference:
""")
print("      c    v      dE/dv          precision needed to split v from v+-1")
print("      " + "-" * 68)
for (c, v) in ((3, 64), (3, 256), (3, 408), (3, 4096)):
    a = float(log2d(c))
    d = a / (v + a) ** 2
    print("     %3d %6d  %.6e   %.2e relative  (%.2f ppm)"
          % (c, v, d, d, d * 1e6))
print("""
      At v = 408 the whole depth is carried by a 9.4-part-per-million feature
      of a dimensionless number.  And the feature SHRINKS as 1/v^2: the deeper
      the ladder, the blinder the observable.  A quantity that converges to 1
      is a bad estimator of what it converges from.
""")

print("""
  C2. THE DEGENERACY, and it is EXACT, not numerical.  In the v -> infinity
      form E = v/(v + log2 c), the pair (c, v) and (c^k, k*v) give the SAME
      E_ladder, because log2(c^k) = k*log2(c) and (k*v)/(k*v + k*log2 c)
      = v/(v + log2 c).  c^k is odd whenever c is, so the alternative is a
      legal Proth multiplier.  An infinite family the observable cannot split:
""")
print("      k     c=3^k        v=408k      E_ladder (exact, with the +1)      "
      "|E - E(k=1)|")
print("      " + "-" * 78)
E1 = None
for k in range(1, 7):
    c = 3 ** k
    v = 408 * k
    p = Decimal(c) * (Decimal(2) ** v) + 1
    E = Decimal(v) / log2d(p)
    if E1 is None:
        E1 = E
        diff = Decimal(0)
    else:
        diff = abs(E - E1)
    print("     %2d  %-12s %8d   %.40f   %.3e"
          % (k, ("3^%d" % k), v, float(E), float(diff)))

print("""
      The exact difference between rows is the 2^-v correction alone, of order
      2^-408 ~ 1e-123; at the 90-digit working precision above it shows as 0 or
      as last-digit noise.  No measurement of any kind separates these.

  C3. THE PRACTICAL QUESTION: HOW MANY PROTH PRIMES ARE INDISTINGUISHABLE?
      The exact family (3^k, 408k) above is the only one with E identical to
      every digit -- and none of its members beyond k = 1 turns out to be prime,
      so on its own it is a theorem without a competitor.  The question that
      actually decides identifiability is the practical one: at a measurement
      precision eps, how many GENUINE Proth primes share E_ladder with p* to
      within eps?  Searched over odd c <= 999 and v in 100..1000, with a strong-
      probable-prime test (trial division to 5*10^4, a base-2 strong test,
      then Miller-Rabin with 20 bases) on every survivor.
""")


SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
                59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def _sieve_reject(n, limit=50000):
    """Cheap trial division; True means definitely composite."""
    if n < 2:
        return True
    for q in range(3, limit, 2):
        if n % q == 0:
            return True
    return False


def is_probable_prime(n, rounds=20):
    """Strong-probable-prime test, `rounds` fixed bases, after trial division."""
    if n < 2:
        return False
    for q in SMALL_PRIMES:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in SMALL_PRIMES[:rounds]:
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


E_STAR = Decimal(408) / log2d(Decimal(3) * Decimal(2) ** 408 + 1)


def E_of(c, v):
    """Exact E_ladder = v / log2(c*2^v + 1) at 90 digits."""
    return Decimal(v) / log2d(Decimal(c) * Decimal(2) ** v + 1)


print("      p* = 3*2^408+1 has E_ladder = %.15f" % float(E_STAR))
print()
print("      eps            Proth (c,v) within eps    of those, PRIME   "
      "depth spread")
print("      " + "-" * 72)
# Scan in float (eps >= 1e-6 is ten orders above float resolution, and for
# v >= 100 the 2^-v term is far below it); every survivor is then re-checked
# in 90-digit Decimal, and only then primality-tested.
E_star_f = float(E_STAR)


def census(c_hi, v_hi, eps):
    """Proth (c,v) with E_ladder within eps of p*'s, and which of them are prime.

    Scanned in float -- eps >= 1e-6 is ten orders above float resolution and for
    v >= 100 the 2^-v term is far below it -- then every hit is re-checked in
    90-digit Decimal before the primality test.
    """
    tol = float(eps)
    hits = [(c, v) for v in range(100, v_hi + 1) for c in range(1, c_hi + 1, 2)
            if abs(v / (v + math.log2(c)) - E_star_f) < tol]
    hits = [(c, v) for (c, v) in hits if abs(E_of(c, v) - E_STAR) < Decimal(eps)]
    primes = []
    for (c, v) in hits:
        n = c * (1 << v) + 1
        if (not _sieve_reject(n)) and is_probable_prime(n, rounds=1) \
                and is_probable_prime(n, rounds=20):
            primes.append((c, v))
    return hits, primes


print("      p* = 3*2^408+1 has E_ladder = %.15f" % float(E_STAR))
print()
print("      BOX 1 -- odd c <= 999, v in 100..1000")
print()
print("      eps       (c,v) within eps   of those, PRIME   depths surviving")
print("      " + "-" * 70)
for eps in ("1e-3", "1e-4", "1e-5", "1e-6"):
    hits, primes = census(999, 1000, eps)
    vs = sorted({v for (_, v) in primes})
    shown = ", ".join(str(x) for x in vs[:6]) + (" ..." if len(vs) > 6 else "")
    print("      %-9s %-18d %-17d %s" % (eps, len(hits), len(primes), shown or "--"))

print("""
      Read on its own, Box 1 says something surprising: at 1e-4 and finer only
      ONE Proth prime survives, and it is p* itself.  That would be an
      identification -- conditional on a measurement, but an identification.

      IT IS AN ARTIFACT OF THE BOX.  Widen the box and it dies:
""")
print("      BOX 2 -- odd c <= 9999, v in 100..2000")
print()
print("      eps       (c,v) within eps   of those, PRIME   depths surviving")
print("      " + "-" * 70)
box2 = {}
for eps in ("1e-4", "1e-5", "1e-6"):
    hits, primes = census(9999, 2000, eps)
    box2[eps] = primes
    vs = sorted({v for (_, v) in primes})
    shown = ", ".join(str(x) for x in vs[:6]) + (" ..." if len(vs) > 6 else "")
    print("      %-9s %-18d %-17d %s" % (eps, len(hits), len(primes), shown or "--"))

print()
print("      The competitors that survive at 1 part in 100,000:")
print()
for (c, v) in box2["1e-5"]:
    print("          %5d * 2^%-5d + 1     E = %.14f    (%d bits)"
          % (c, v, float(E_of(c, v)), (c * (1 << v) + 1).bit_length()))
print("""
      So a genuine Proth prime -- and not a contrived one -- shares p*'s ladder
      emission to one part in a hundred thousand at a completely different
      depth.  Box 2 is still bounded; the count can only grow as it widens.

      >>> IN-ROUND SELF-CORRECTION.  Box 1 alone would have licensed the
          sentence "the emission channel identifies the prime uniquely."  It
          would have been false, and false in the ordinary way: a search window
          drawn around the answer already believed.  The wider box is the one
          that reports. <<<
""")
print("""
      And the structural reason is prior to every number above: E_ladder is a
      ONE-EQUATION constraint on TWO unknowns, c and v.  It cannot pin either.
      This is R132/R166's (n,t)-freedom wall reappearing in Landauer clothing --
      the fourth costume the same wall has worn in this session.

      There is also a prior objection that no precision fixes: NO MEASUREMENT OF
      E_ladder EXISTS AT ANY PRECISION.  It is a dimensionless model-internal
      number with no observable on either half of its map (cell F, M3/M4).  The
      eps column above is a hypothetical, not an error bar.

      >>> VERDICT ON THE PREMISE'S OWN CHANNEL: the ladder emission relates to
          the prime EXACTLY, and IDENTIFIES it NOT AT ALL -- degenerate even at
          1e-5, and unmeasured at every precision. <<<
""")



# =====================================================================
head("D. WHAT DEPTH DOES THE PREMISE FORCE?  -- and where 408 actually comes from")
# =====================================================================

print("""
  To turn the premise into a number it needs one anchor: something physical the
  total emission is.  The only candidate the corpus offers is the horizon: the
  de Sitter entropy is the count of bits the universe has erased.  So set

      TOTAL LADDER EMISSION  =  S_dS  in bits.

  Under the premise (v quanta) that reads  v = S_dS[bits].
  Under R52.3's accounting (n-1 quanta) it reads  n = S_dS[bits], v = log2 n.

  Both computed below from measurement, with propagated uncertainty.
""")

# --- constants: SI-2019 exact where defined, CODATA/Planck otherwise --------
c_light = Decimal("299792458")                       # exact, SI
h_planck = Decimal("6.62607015E-34")                 # exact, SI
PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
hbar = h_planck / (2 * PI)
k_B = Decimal("1.380649E-23")                        # exact, SI
G_new = Decimal("6.67430E-11")
G_unc = Decimal("0.00015E-11")
H0 = Decimal("67.66")            # Planck 2018 TT,TE,EE+lowE+lensing+BAO, km/s/Mpc
H0_unc = Decimal("0.42")
Om_L = Decimal("0.6889")
Om_L_unc = Decimal("0.0056")
Mpc = Decimal("3.0856775814913673E22")               # exact by definition of pc

H0_si = H0 * Decimal(1000) / Mpc
Lambda = 3 * Om_L * (H0_si / c_light) ** 2           # m^-2
lP2 = hbar * G_new / c_light ** 3                    # m^2
S_nats = 3 * PI / (Lambda * lP2)
S_bits = S_nats / LN2

rel_L = (Om_L_unc / Om_L) ** 2 + 4 * (H0_unc / H0) ** 2 + (G_unc / G_new) ** 2
rel_S = rel_L.sqrt()
sig_log2S = rel_S / LN2

print("  D1. THE MEASURED HORIZON ENTROPY (recomputed, nothing quoted).")
print("      H0            = %s +- %s km/s/Mpc   (Planck 2018)" % (H0, H0_unc))
print("      Omega_Lambda  = %s +- %s" % (Om_L, Om_L_unc))
print("      G             = %s +- %s m^3/kg/s^2 (CODATA)" % (G_new, G_unc))
print("      c, h, k_B     : EXACT by SI-2019 definition -- contribute no error")
print()
print("      Lambda        = %.6e m^-2" % float(Lambda))
print("      l_P^2         = %.6e m^2" % float(lP2))
print("      S_dS          = 3*pi/(Lambda l_P^2) = %.6e nats" % float(S_nats))
print("                    = %.6e bits" % float(S_bits))
print("      relative unc  = %.4f %%   =>  sigma(log2 S) = %.4f" %
      (float(rel_S * 100), float(sig_log2S)))
print()
print("      log2 S[nats]  = %.4f  +- %.4f" % (float(log2d(S_nats)), float(sig_log2S)))
print("      log2 S[bits]  = %.4f  +- %.4f" % (float(log2d(S_bits)), float(sig_log2S)))

v_premise = S_bits
v_r523 = log2d(S_bits)
v_signed = log2d(S_nats) + 1     # the corpus's signed clause S_dS = 2^(v-1), nats

print("""
  D2. THE TWO DEPTHS.""")
print("      under the PREMISE   (v quanta) :  v = %.6e        [%.0f digits]"
      % (float(v_premise), math.floor(math.log10(float(v_premise))) + 1))
print("      under R52.3         (n-1 quanta):  v = log2 S = %.4f +- %.4f"
      % (float(v_r523), float(sig_log2S)))
print("      the corpus's signed clause S_dS = 2^(v-1), in nats:")
print("                                         v = %.4f +- %.4f"
      % (float(v_signed), float(sig_log2S)))
print()
print("      ratio  v_premise / v_R52.3      =  %.4e" % float(v_premise / v_r523))
print()
print("""      >>> AND THERE IS THE CONFLATION, IN ONE LINE:

              log2( v_premise )  =  %.4f  =  v_R52.3

          The corpus's depth is the LOGARITHM of the premise's depth.  408 is
          not the number of Landauer emissions; it is the BIT-WIDTH of that
          number.  This is the fifth appearance in this session of one type
          error -- count vs log-of-count -- after C010, C021, C023 and C024.

          The equality itself is an IDENTITY, not a coincidence: v_R52.3 is
          DEFINED as log2 of the same S.  What is not an identity, and is the
          finding, is that the two readings of ONE premise sit a logarithm
          apart, and that the corpus took the second while speaking the first. <<<
""" % float(log2d(v_premise)))

print("""  D3. FORENSICS ON THE CALIBRATION INPUT.  R228 records the recipe's input
      row as "de Sitter entropy log2 S = 405", then an overshoot to 408.  The
      recomputation above gives 406.98 (nats) / 407.51 (bits), NOT 405.  Where
      does 405 come from?  One candidate reproduces it on the nose:""")
print()
print("      log2(10^122)  =  %.4f      <-- the ROUND ORDER OF MAGNITUDE"
      % float(log2d(Decimal(10) ** 122)))
print("      log2(S_nats)  =  %.4f      <-- the MEASURED value" % float(log2d(S_nats)))
print("      log2(S_bits)  =  %.4f      <-- measured, in bits" % float(log2d(S_bits)))
print("""
      Stated with its status: the 405 row is REPRODUCED EXACTLY by log2(10^122),
      and is 2.0-2.5 units below every propagated measurement.  I have NOT
      confirmed that provenance in the recipe's text, so this is an INFERENCE
      that reproduces the number, not a verified citation.  If it holds, the
      calibration input was an order-of-magnitude placeholder, and the "+3
      overshoot" that R228 decomposes carried the result across a 2-unit
      shortfall in the input.  That makes the agreement at 408 weaker, not
      stronger, than R228 already priced it.

  D4. THE CONVENTION DOMINATES THE MEASUREMENT.  Whether the horizon entropy is
      read in nats or in bits shifts the depth by:""")
print()
print("      log2 S[bits] - log2 S[nats]  =  log2(1/ln2)  =  %.4f"
      % float(log2d(1 / LN2)))
print("      measurement's own 1-sigma                    =  %.4f"
      % float(sig_log2S))
print("      ratio  convention : measurement              =  %.1f : 1"
      % float(log2d(1 / LN2) / sig_log2S))
print("""
      An unforced choice of units moves the answer 25 times further than the
      data's error bar.  Any depth quoted to +-0.02 from this channel is quoting
      a convention to two decimal places.  (This reproduces, independently, the
      -0.529 term in R228's residual decomposition.)
""")

# =====================================================================
head("E. IS THE PREMISE'S PRIME IDENTIFIABLE AT ALL?")
# =====================================================================

v_p = float(v_premise)
bits_needed = v_p                      # p = c*2^v+1 has ~v bits
bytes_needed = bits_needed / 8
atoms_universe = 1e80
lloyd_ops = 1e120                      # Lloyd 2002, ops the universe can have done
lloyd_bits = 1e90                      # Lloyd 2002, bits it can have registered
ops_proth = v_p * v_p * math.log2(v_p)  # v squarings, each ~v log v bit ops

print("""
  The premise names a specific prime: F(v) with v = S_dS in bits.  Ask whether
  that object can be identified -- written, or certified -- at all.
""")
print("      required depth v                 = %.4e" % v_p)
print("      => the prime has about             %.4e bits" % bits_needed)
print("      =                                  %.4e bytes" % bytes_needed)
print("      atoms in the observable universe = %.0e" % atoms_universe)
print("      bits at 1 bit per atom           = %.0e" % atoms_universe)
print("      shortfall (storage)              = %.2e x" % (bits_needed / atoms_universe))
print("      Lloyd's bound on registered bits = %.0e  -> shortfall %.2e x"
      % (lloyd_bits, bits_needed / lloyd_bits))
print()
print("      Proth certificate cost ~ v squarings of v-bit numbers")
print("      => bit operations                = %.2e" % ops_proth)
print("      Lloyd's bound on total ops       = %.0e" % lloyd_ops)
print("      shortfall (computation)          = %.2e x" % (ops_proth / lloyd_ops))

print("""
  AND ONE EXACT REMARK, which is a tautology and must be labelled as one.  The
  prime's bit-length is v, and v was SET EQUAL to the horizon's bit budget.  So""")
print("      prime bit-length / horizon bit budget = %.6f" % (bits_needed / float(S_bits)))
print("""
  -- exactly 1, by construction.  Writing the prime down would consume the
  entire de Sitter horizon and leave nothing over.  That is a restatement of the
  anchor, NOT evidence for it, and it is recorded here only so that nobody later
  quotes it as a coincidence.  (R228 item d2: pricing a calibrated quantity as a
  coincidence reports a significance that does not exist.)

  >>> VERDICT: under its own premise the cosmological prime is NOT IDENTIFIABLE.
      Not "hard" -- the certificate needs ~9e127 times more operations than the
      universe has performed, and the number needs ~5e32 times more bits than
      the universe can register.  The premise names an object and simultaneously
      forbids anyone inside the universe from exhibiting it. <<<
""")

# =====================================================================
head("F. THE CANDIDATE SCORED ON C024's M1-M9 TEMPLATE (its first use)")
# =====================================================================

rows = [
    ("M1", "SUBSTRATE QUANTITY",
     "FILLED", "E_ladder = v/log2 p, exact closed form (cell B), banked bridge R52.3"),
    ("M2", "SUBSTRATE PARAMETER",
     "FILLED", "v, the fold depth; range v >= 1"),
    ("M3", "HALF ONE (observable = M1)",
     "EMPTY", "no measured dimensionless 'total ladder emission' exists; the horizon"),
    ("", "",
     "", "anchor is not an independent observable but the model's own input (R228)"),
    ("M4", "HALF TWO (observable = M2)",
     "EMPTY", "v is not measurable; it is what we are trying to determine"),
    ("M5", "UNIT BRIDGE",
     "FILLED", "*** THE PREMISE REPAIRS C024's FAILURE ***  entropy-Landauer is"),
    ("", "",
     "", "TEMPERATURE-FREE: erasing one bit raises entropy by k_B ln2 with no"),
    ("", "",
     "", "kelvin anywhere; in bits the bridge is the IDENTITY on pure numbers."),
    ("", "",
     "", "This is the first candidate this session to fill M5."),
    ("M6", "FUNCTIONAL FORM",
     "FILLED", "E = v/(v + log2(c + 2^-v)); no free parameters once (c,v) fixed"),
    ("M7", "PRE-REGISTRATION",
     "N/A", "nothing to pre-register while M3 is empty"),
    ("M8", "FALSIFIER + DISCRIMINATION",
     "EMPTY", "E -> 1 monotonically; the v-dependence is a 9.4 ppm feature that"),
    ("", "",
     "", "shrinks as 1/v^2, and the census (cell C) finds a real competitor,"),
    ("", "",
     "", "133*2^1812+1, matching p* to 1e-5, with 16 primes matching at 1e-4."),
    ("M9", "SELF-AUDIT",
     "FILLED", "this cell"),
]
print()
print("      ID   component                     status   note")
print("      " + "-" * 72)
for tag, name, status, note in rows:
    print("      %-4s %-29s %-8s %s" % (tag, name, status, note))

filled = sum(1 for r in rows if r[2] == "FILLED")
empty = sum(1 for r in rows if r[2] == "EMPTY")
print()
print("      FILLED: %d    EMPTY: %d    N/A: 1" % (filled, empty))

print("""
  WHAT THE SCORE SAYS, and it is not the same failure as C024's.

    * C024's H2 map died at M5 -- no joules.  The premise FIXES that, and fixes
      it for a reason worth keeping: Landauer's ENTROPY form has no temperature
      in it.  One erased bit is one erased bit in any laboratory.  So the unit
      bridge that killed the previous candidate is genuinely gone.

    * The blocker MIGRATED, to M3/M4/M8.  Filling M5 exposed that the ladder
      emission has no observable on either half and no discriminating outcome.
      That is a HARDER place to be blocked, not an easier one: a missing unit
      bridge is a gap in the map, but a missing falsifier is a gap in the claim.

    * NOTE ON PRIORITY, owed under R108.  ROUTES.md:6341 banked exactly C024's
      finding long before this session: "[VOCAB] as physics -- Landauer converts
      bits to joules and WE HAVE NO JOULES -- [exact] as bookkeeping."  C024
      rediscovered a banked result without citing it.  That is a consult gap of
      the same kind C020 measured, and it is recorded here rather than quietly
      fixed.
""")

# =====================================================================
head("LEDGER")
# =====================================================================
print("""  [A] the premise's per-rung count is EXACT (|ker phi| = 2, 1 address bit per
      fold, brute-forced v = 1..20) and gives TOTAL = v -- but the corpus banks
      two OTHER totals on other objects, n-1 (R52.3, dimensions) and v*n (R21.5,
      symbols); the three differ by 2^v and v*2^v and the corpus never types
      which object the physical emission is

  [B] THE RELATION ASKED FOR, exact and already banked (R52.3, ROUTES.md:11294,
      unconditional half): emission per rung = 1/log2 p; whole ladder =
      v/log2 p; shortfall from unity = log2 c / log2 p.  The Landauer emission
      does not see the prime -- it sees the prime's BIT-LENGTH, and only through
      the ratio log2 c : log2 p

  [C] that channel CANNOT identify the prime.  One equation, two unknowns; an
      EXACT degeneracy (c,v) ~ (c^k, k*v) whose members happen not to be prime;
      a v-sensitivity of 9.4 ppm at v = 408 that shrinks as 1/v^2; and, from the
      census, REAL competitors -- 16 Proth primes match p*'s ladder emission to
      one part in 10,000 and 133*2^1812+1 matches it to one part in 100,000.
      SELF-CORRECTION INSIDE THIS ROUND: the first search
      box (c <= 999, v <= 1000) returned p* as the UNIQUE survivor at 1e-4 and
      would have licensed "the channel identifies the prime"; widening the box
      to c <= 9999, v <= 2000 produced 16 primes at 1e-4 and 2 at 1e-5.  The
      uniqueness was a window drawn around the answer already believed.  Prior
      to all of it: no measurement of E_ladder exists at ANY precision

  [D] anchored on the horizon the premise forces v = S_dS[bits] = 4.7e122, and
      log2 of THAT is 407.5 -- so the corpus's 408 is the LOG of the premise's
      answer, the fifth instance of the count/log-count type error this session;
      separately, the recipe's "405" input row is reproduced exactly by
      log2(10^122) [INFERENCE, provenance unverified], i.e. an order-of-magnitude
      placeholder 2 units below measurement; and the unforced nats-vs-bits
      convention moves the depth 25x further than the 1-sigma error bar

  [E] the premise's own prime is NOT IDENTIFIABLE: ~4.7e122 bits (4.7e32x
      Lloyd's registered-bit bound) and ~9e247 bit-ops to certify (9e127x
      Lloyd's op bound); its bit-length equals the horizon budget EXACTLY, which is a
      tautology of the anchor and is flagged so it is never quoted as a
      coincidence

  [F] first use of C024's M1-M9 template: the premise REPAIRS M5 -- entropy-
      Landauer is temperature-free, so the unit bridge that killed H2 is gone,
      the first candidate this session to fill M5 -- and the blocker MIGRATES to
      M3/M4/M8, which is worse: no observable on either half and no
      discriminating outcome.  Priority note owed: ROUTES.md:6341 banked C024's
      "no joules" finding first

  [!] THE PRIME IS NOT IDENTIFIED, on either branch, for two DIFFERENT reasons:
      the premise's branch names an unwritable object; the corpus's branch names
      3*2^408+1, whose 408 is a calibrated input (R228) and is the log of the
      premise's answer.  The premise is nonetheless the most type-correct
      proposal this session has seen -- it is the only one that fills M5 -- and
      what it buys is a sharper refutation of 408, not a replacement for it
""")
