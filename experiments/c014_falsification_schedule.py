#!/usr/bin/env python3
"""C014 -- WAYS TO VALIDATE OR REFUTE v = 408, with quantitative thresholds.

C013 showed no SECOND determination can exist.  But refutation does not need a
second observable -- it only needs the FIRST one to sharpen.  This round lays out
every route, with the number at which each fires.

  A. THE DEGENERACY C012 UNDERSTATED.  What the measurement selects is a
     FRACTIONAL PART; the offset k picks which integer.  Stated plainly, because
     it is where two of the four refutation routes live.
  B. REFUTATION ROUTES, each with its firing threshold.
  C. VALIDATION ROUTES, and why they are weaker than the refutation ones.
  D. THE SCHEDULE -- what is already coming, and what it will show.

Reproduce:  python3 experiments/c014_falsification_schedule.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

c    = 299792458.0
h    = 6.62607015e-34
hbar = h / (2 * math.pi)
G,   G_u   = 6.67430e-11, 0.00015e-11
H0,  H0_u  = 67.66, 0.42
OL,  OL_u  = 0.6889, 0.0056
H0S, H0S_u = 73.04, 1.04
Mpc  = 3.0856775814913673e22


def log2S(H0_kms, Omega_L, Gval=G):
    lP2 = hbar * Gval / c ** 3
    H_inf = H0_kms * 1000.0 / Mpc * math.sqrt(Omega_L)
    return math.log2(math.pi * (c / H_inf) ** 2 / lP2)


def sigma_bits(rH, rO, rG=G_u / G):
    return math.hypot(2 * rH, math.hypot(rO, rG)) / math.log(2)


L0 = log2S(H0, OL)
SIG0 = sigma_bits(H0_u / H0, OL_u / OL)
FRAC = L0 - math.floor(L0)          # 0.9815
MISS = 1.0 - FRAC                   # 0.0185 -- distance up to the next integer


# =============================================================== A
def cell_A():
    head("A. THE DEGENERACY -- the measurement gives a fractional part, not an integer")
    print(f"  measured   log2 S_dS = {L0:.4f} +- {SIG0:.4f}")
    print(f"  fractional part      = {FRAC:.4f}, i.e. {MISS:.4f} bits below the next integer\n")
    print("  The depth is v = log2 S_dS + k, with k the observer's fold-offset.  So:\n")
    print(f"  {'offset k':>9s} {'v':>12s} {'nearest integer':>16s} {'fit':>8s}")
    for k in (0, 1, 2, 3):
        v = L0 + k
        print(f"  {k:9d} {v:12.4f} {round(v):16d} {abs(round(v)-v)/SIG0:7.2f}s")
    print()
    print("  EVERY OFFSET FITS EQUALLY WELL -- 0.86 sigma, all of them -- because")
    print("  they share the fractional part.  What the measurement actually says is")
    print("  'the depth is 0.0185 bits below an integer'.  WHICH integer is chosen")
    print("  by k, and k = 1 comes from C005/C006's theorem, not from the sky.")
    print()
    print("  C012 cell C said 'the measurement selects v = 408 uniquely'.  That is")
    print("  true GIVEN k = 1 and should have been written that way.  The honest")
    print("  form: the measurement excludes every v whose fractional part differs,")
    print("  and the theorem picks 408 out of {407, 408, 409, ...}.  Two of the four")
    print("  refutation routes below attack k rather than the measurement.")
    led("A", f"all offsets fit at 0.86 sigma; the measurement fixes the FRACTIONAL "
             f"PART ({MISS:.4f} below an integer), the theorem's k = 1 picks 408 -- "
             f"C012's 'selects uniquely' was conditional on k and should have said so")


# =============================================================== B
def cell_B():
    head("B. REFUTATION ROUTES, with firing thresholds")

    print("  R1. SHARPEN THE MEASUREMENT.  The sharpest route, and it fires by")
    print("      itself whether we act or not.\n")
    print(f"      The central value sits {MISS:.4f} bits from the integer.  Shrinking")
    print("      the error bar can only make that offset MORE significant, unless")
    print("      the central value drifts toward 408.  So the test is one-sided:\n")
    print(f"      {'improvement':>12s} {'sigma (bits)':>13s} {'offset in sigma':>16s}  verdict")
    for f in (1, 2, 3, 3.47, 5, 5.8, 10):
        s = SIG0 / f
        n = MISS / s
        v = "fine" if n < 2 else ("fading" if n < 3 else ("STRAINED" if n < 5 else "REFUTED"))
        print(f"      {f:11.2f}x {s:13.4f} {n:16.2f}  {v}")
    need3 = MISS / 3
    need5 = MISS / 5
    print()
    print(f"      3 sigma at sigma = {need3:.4f} bits = relative "
          f"{need3*math.log(2):.2e} on S_dS  ({SIG0/need3:.2f}x better)")
    print(f"      5 sigma at sigma = {need5:.4f} bits = relative "
          f"{need5*math.log(2):.2e} on S_dS  ({SIG0/need5:.2f}x better)")
    print()
    print("      WHAT DRIVES IT.  The budget is dominated by H_0, entering squared:")
    print(f"        2*sigma_H/H = {2*H0_u/H0:.2e}   sigma_Om/Om = {OL_u/OL:.2e}"
          f"   sigma_G/G = {G_u/G:.2e}")
    print("      H_0 alone cannot get there -- at 5 sigma the required total is")
    print("      already below Omega_L's present contribution, so BOTH must improve.")
    print("      Taking a common improvement factor f on both:")
    for tgt, lbl in ((need3, "3 sigma"), (need5, "5 sigma")):
        fac = SIG0 / tgt
        print(f"        {lbl}: f = {fac:.2f}x  ->  sigma_H0 ~ {H0_u/fac:.3f} km/s/Mpc"
              f"  and sigma_Omega_L ~ {OL_u/fac:.4f}")
    print(f"      (Planck today: sigma_H0 = {H0_u}, sigma_Omega_L = {OL_u})")
    print()

    print("  R2. THE HUBBLE TENSION RESOLVING TOWARD SH0ES.\n")
    ls = log2S(H0S, OL)
    ss = sigma_bits(H0S_u / H0S, OL_u / OL)
    print(f"      SH0ES H_0 = {H0S} gives log2 S_dS = {ls:.4f}, offset "
          f"{abs(round(ls+1)-(ls+1)):.4f} bits = {abs(round(ls+1)-(ls+1))/ss:.1f} sigma")
    print("      Already a poor fit.  If the ladder value is right AND its bar")
    print("      tightens by 2x, this alone refutes at >10 sigma.  Note this route")
    print("      and R1 are the SAME experiment seen twice: better distance-ladder")
    print("      and CMB data both sharpen and adjudicate.")
    print()

    print("  R3. THE HORIZON CHOICE -- attacks the O(1) factor, hence the integer.\n")
    print("      The chain uses the ASYMPTOTIC de Sitter horizon, r = sqrt(3/Lambda)")
    print("      with S = A/4l_P^2 = 3pi/(Lambda l_P^2).  Alternatives shift log2 S")
    print("      by O(1) and therefore change which integer is picked:\n")
    Lam = 3.0 * (H0 * 1000 / Mpc * math.sqrt(OL) / c) ** 2
    lP2 = hbar * G / c ** 3
    alts = [
        ("asymptotic de Sitter (used)", 3 * math.pi / (Lam * lP2)),
        ("apparent horizon today, r = c/H_0", math.pi * (c / (H0 * 1000 / Mpc)) ** 2 / lP2),
        ("particle horizon, r ~ 3.2 c/H_0", math.pi * (3.2 * c / (H0 * 1000 / Mpc)) ** 2 / lP2),
    ]
    for nm, S in alts:
        v = math.log2(S) + 1
        print(f"      {nm:36s} v = {v:9.4f} -> {round(v)}")
    print()
    print("      A DIFFERENT HORIZON GIVES A DIFFERENT INTEGER.  So 'which horizon")
    print("      is the crystal's' is a live refutation axis, and it is a question")
    print("      about the theory, answerable without new data.")
    print()

    print("  R4. THE OFFSET k.  Per cell A, k = 0 gives 407 and k = 2 gives 409,")
    print("      each at the same 0.86 sigma.  C005's deficit theorem is proved;")
    print("      what is assumed is that an interior observer sees the fold's IMAGE")
    print("      (one fold) rather than the full torsion (none).  Overturning that")
    print("      identification moves the answer by exactly one shell per fold.")
    led("B", f"R1 sharpening reaches 3 sigma only at 3.5x (sigma_H0 ~ 0.12) "
             f"and is one-sided; R2 SH0ES already 5.6 sigma; R3 a different horizon "
             f"gives a different integer; R4 k=0/2 give 407/409 at identical fit")


# =============================================================== C
def cell_C():
    head("C. VALIDATION ROUTES -- and why they are weaker")
    print(f"""  V1. THE CENTRAL VALUE DRIFTS TOWARD 408.  The only route that can
      validate through the existing chain.  It requires the measured
      log2 S_dS to move UP by {MISS:.4f} bits, i.e. S_dS up by {100*(2**MISS-1):.2f}%,
      which needs H_0 DOWN by about {100*(1-2**(-MISS/2)):.2f}% to ~{H0*2**(-MISS/2):.2f} km/s/Mpc
      (or Omega_L down by {100*(1-2**-MISS):.2f}%).  That is a real possibility -- it is
      within Planck's own 1.0 sigma -- but note the asymmetry: the value must
      move in ONE specific direction, and the Hubble tension is pulling the
      other way.  Probability that improved data helps rather than hurts:
      call it under a half.

  V2. BREAK C013's OBSTRUCTION.  Find an observable that is both SPEAKABLE and
      INDEPENDENT.  This is the only route to a genuine second determination and
      the only one that could turn the reading into a measurement.  C013's
      argument rests on R54's 'fixes structure, never values'; breaking it means
      exhibiting a substrate mechanism that outputs a VALUE.  Hard, and four
      rounds looked without success -- but it is the highest-value target here
      because success would be decisive rather than incremental.

  V3. STRENGTHEN k = 1.  Turn C005/C006's 'measurement is one fold' from a
      banked reading into a theorem about the crystal.  This does not validate
      408 against data -- it removes R4 from the refutation list, which is worth
      doing because R4 currently costs the whole result.

  V4. CROSS-PROBE CONSISTENCY ON Lambda.  DESI BAO, supernovae, weak lensing and
      cosmic chronometers all constrain the same Hubble scale with different
      systematics.  Convergence tightens the input without needing a new
      observable -- but per R1 that tightening is more likely to refute than to
      confirm, so V4 is really R1 wearing an optimistic hat.

  THE ASYMMETRY WORTH NAMING.  Three of four refutation routes fire on their own
  as data improves or as the theory is examined.  Two of four validation routes
  (V1, V4) are the same events hoping to land favourably, and the two that would
  really help (V2, V3) are our work, not the sky's.  A programme in that position
  should say so plainly rather than wait.""")
    led("C", "V1 needs H_0 to fall ~0.6% (inside Planck's 1 sigma, but the tension "
             "pulls the other way); V2 breaking the obstruction is the only decisive "
             "route; V3 removes R4; V4 is R1 optimistically framed")


# =============================================================== D
def cell_D():
    head("D. THE SCHEDULE -- what is already coming")
    print(f"""  {'probe':28s} {'improves':22s} {'effect on the test'}
  {'-'*28} {'-'*22} {'-'*26}
  {'DESI (BAO, full survey)':28s} {'H_0, Omega_L':22s} {'~2x -> offset at ~1.7s'}
  {'Euclid (lensing + BAO)':28s} {'Omega_L, w':22s} {'~2x -> combines with DESI'}
  {'CMB-S4':28s} {'H_0 (CMB side)':22s} {'~2x, and adjudicates R2'}
  {'JWST Cepheid recalibration':28s} {'H_0 (ladder side)':22s} {'adjudicates R2 directly'}
  {'combined, this decade':28s} {'all of the above':22s} {'2-3x realistic -> ~1.7-2.6s'}

  BE ACCURATE ABOUT WHAT THIS BUYS.  CMB-S4 forecasts put sigma(H_0) near
  0.2-0.3 km/s/Mpc in LambdaCDM, and DESI+CMB combined near 0.2 -- so a 2x
  improvement is likely and 3x is optimistic.  That moves the offset to roughly
  1.7-2.6 sigma: FADING, NOT REFUTED.  The 3.5x needed for 3 sigma
  (sigma_H0 ~ 0.12) is at the edge of the decade's reach, and the 5.8x needed for
  5 sigma (sigma_H0 ~ 0.07) is beyond it.

  SO THE HONEST FORECAST IS NOT 'THE TEST FIRES'.  It is: the reading will be
  under visible strain by about 2030 and will probably still not be settled.
  What WILL be settled in that window is R2 -- the Hubble tension -- and R2 is
  the sharper discriminator anyway, since the SH0ES value already sits at 5.6
  sigma.

  WHAT I WOULD DO WITH THAT, concretely:
   1. PRE-REGISTER the threshold now, in the paper, before the data lands:
      'this reading is refuted if log2 S_dS is measured at 3 sigma or more from
      an integer minus one'.  Naming the number in advance is what separates a
      prediction from a fit, and it costs nothing to state.
   2. SETTLE R3 AND R4 FROM THE THEORY SIDE, since both are answerable now and
      both currently cost the entire result.  Which horizon is the crystal's,
      and does an interior observer see one fold or none?  Neither needs data.
   3. TREAT V2 AS THE REAL RESEARCH TARGET.  Everything else is either waiting
      or bookkeeping.""")
    led("D", "realistic 2-3x this decade leaves the offset at 1.7-2.6 sigma -- "
             "FADING, NOT REFUTED; R2 (the Hubble tension) is the sharper discriminator "
             "and will settle first; pre-register the 3-sigma threshold, settle R3/R4 "
             "from theory, treat V2 as the research target")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
