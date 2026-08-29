#!/usr/bin/env python3
"""C024 -- THE WORKED RENDERING MAP HYPOTHETICAL.

R224's unactioned recommendation: the rendering-map gate stands at 12 invocations
and 0 supplied maps, so 'the corpus has NO CALIBRATION FOR WHAT PASSING LOOKS
LIKE -- and a gate that has never opened is operationally indistinguishable from
a wall.'  This round supplies the missing calibration: a template for what a map
must contain, and ONE worked instance filled in end to end.

  *** EVERYTHING IN CELL C IS HYPOTHETICAL. ***  No map is supplied here.  The
  deliverable is the FORM of a map plus a worked example of filling it, so that a
  future candidate can be recognised as passing or failing.  The worked example
  is then audited against its own template, and it FAILS -- which is the most
  useful thing it does.

  A. THE SPEC, from R165a3's membership rule.
  B. THE TEMPLATE: nine components a supplied map must contain.
  C. THE WORKED HYPOTHETICAL: H2's Landauer invoice, filled in.
  D. THE SELF-AUDIT, and what it reveals.
  E. WHAT THE EXERCISE ESTABLISHES.

Reproduce:  python3 experiments/c024_the_worked_rendering_map.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


def cell_A():
    head("A. THE SPEC -- R165a3's membership rule, verbatim")
    print("""  ROUTES.md:36515, the class and its rule:

    'SUBSTRATE SIGNATURES AWAITING RENDERING MAPS: an in-model quantity that
     (i) is EXACT AND BANKED on the substrate, (ii) is PREDICTION-SHAPED (it
     varies and could in principle be confronted), and (iii) has NO IDENTIFIED
     OBSERVABLE because the map from the substrate coordinate to a measured one
     has not been written.  MEMBERSHIP RULE, so future candidates JOIN THE CLASS
     INSTEAD OF BEING STAKED PREMATURELY: a candidate is a MEMBER, not a
     prediction, until BOTH halves of its map are exhibited -- WHAT OBSERVABLE IS
     THE SUBSTRATE QUANTITY, AND WHAT OBSERVABLE IS ITS PARAMETER.'

  So a map is a pair of identifications, not one.  The founding members are
  registered with 'BOTH HALVES ARE MISSING' (R164c's dark fraction versus
  fold-age) -- which is the corpus telling us the rule has teeth and that nobody
  has met it.

  R224's audit is what makes writing this worthwhile: TWELVE invocations, ZERO
  supplied maps.  The gate has never opened, so nobody knows what opening it
  looks like.  A template plus one worked instance fixes that whether or not the
  instance passes.""")
    led("A", "R165a3's rule requires BOTH halves exhibited -- what observable is the "
             "substrate quantity, and what observable is its parameter; founding members "
             "are registered with both halves missing, and the gate is at 12/0")


def cell_B():
    head("B. THE TEMPLATE -- nine components")
    print("""  Derived from the membership rule (M3, M4), the gate order of C022 (M9), and
  C018's acceptance tests (M7, M8).  A supplied map must contain all nine; a
  candidate missing any one is a MEMBER of the class, not a prediction.

    M1  SUBSTRATE QUANTITY.  Named, exact, banked, with its round.  The thing
        that varies.
    M2  SUBSTRATE PARAMETER.  Named, with the range over which M1 varies.  A map
        of a constant is not prediction-shaped and fails rule (ii).
    M3  HALF ONE.  The OBSERVABLE identified with M1: what is measured, by what
        instrument, with what present uncertainty.
    M4  HALF TWO.  The OBSERVABLE identified with M2.  Same standard.  This is
        the half that founding members are missing, and it is the harder one --
        a substrate parameter is usually a count with no obvious dial.
    M5  UNIT BRIDGE.  How substrate units become SI units, factor by factor, with
        the provenance of each.  This is where 'Landauer converts bits to joules
        and we have no joules' lives, and it is where most candidates die.
    M6  FUNCTIONAL FORM.  The predicted relation between M3 and M4, with NO free
        parameters.  A form with a fitted constant is a fit, not a map.
    M7  PRE-REGISTRATION.  M6 fixed and recorded before comparison (T-3).
    M8  FALSIFIER.  The measurement outcome that kills it -- and crucially, the
        outcome that DISTINGUISHES it from the standard physics of the same
        quantity.  A map whose prediction coincides with textbook physics adds
        nothing even when correct.
    M9  SELF-AUDIT.  The candidate run against C022's gates G1-G4 and C018's
        tests T-1..T-7, with failures stated.""")
    led("B", "nine-component template: M1 substrate quantity, M2 parameter, M3/M4 the "
             "two halves, M5 unit bridge, M6 parameter-free form, M7 pre-registration, "
             "M8 falsifier INCLUDING discrimination from textbook physics, M9 self-audit")


def cell_C():
    head("C. THE WORKED HYPOTHETICAL -- H2's Landauer invoice")
    print("  *** HYPOTHETICAL THROUGHOUT.  NO MAP IS BEING SUPPLIED. ***\n")
    print("""  Chosen because the corpus calls H2 'the sharpest quantitative physical
  prediction the theory currently owns', because it is a LABORATORY quantity so
  the observables are nameable, and because C023 has just located where its
  exactness comes from.

  M1  SUBSTRATE QUANTITY.  The total Landauer cost of running the fold tower to
      completion: E_total = n / log2 p energy quanta, at the model's temperature
      T = 1/log p.  Banked EXACT at R52 (ROUTES.md:11291).

  M2  SUBSTRATE PARAMETER.  n, the domain size = the boundary register width in
      bits (R48.5: every configuration is a subset, so the register is n bits).
      Varies over admissible 2-powers, so rule (ii) is satisfied.

  M3  HALF ONE.  The observable identified with E_total: the HEAT DISSIPATED in
      erasing an n-bit register, measured in joules by single-shot calorimetry.
      Present state of the art resolves ~1 k_B T per erasure. NAMEABLE. [OK]

  M4  HALF TWO.  The observable identified with n: the NUMBER OF PHYSICAL BITS in
      the register.  A lab register has a countable width, and the experimenter
      sets it.  NAMEABLE, AND SETTABLE -- which is unusual; this is the half the
      founding members are missing, and here it is available.

  M5  UNIT BRIDGE.  One substrate quantum = k_B * T_model * ln 2, where T_model =
      1/log p is DIMENSIONLESS.  To reach joules the bridge must supply a KELVIN
      for T_model.  Nothing in Layer 0 supplies one: R54 banks c, hbar and G as
      units conventions and the corpus states plainly 'Landauer converts bits to
      joules and we have no joules'.
      >>> M5 IS THE ENTIRE CONTENT OF THIS MAP, AND IT IS EMPTY. <<<

  M6  FUNCTIONAL FORM.  What the map would predict, written out:""")
    # the arithmetic
    p_bits = 256.0
    T_model = 1.0 / (p_bits * math.log(2))
    kB = 1.380649e-23
    print(f"        E_joules(n)  =  n * k_B * T_model_in_kelvin * ln 2")
    print(f"      and the model's own temperature is dimensionless:")
    print(f"        T = 1/log p  =  1/(256 ln 2)  =  {T_model:.7f}   [at a 256-bit field]")
    print(f"""
      NOW COMPARE WITH TEXTBOOK LANDAUER, which for the same register says
        E_joules(n)  =  n * k_B * T_lab * ln 2
      with T_lab the ACTUAL temperature of the apparatus.

      THE TWO FORMS ARE THE SAME EQUATION.  The model's contribution is
      entirely the claim that T_model corresponds to some particular T_lab --
      i.e. M5 -- and with M5 empty the prediction reduces to Landauer's
      principle, discovered in 1961 and measured in 2012.

  M7  PRE-REGISTRATION.  Would require fixing the T_model <-> T_lab
      correspondence before measurement.  Cannot be done: there is nothing to fix
      it to.

  M8  FALSIFIER, and the discrimination clause is the one that bites.  Erasure
      calorimetry at two lab temperatures:""")
    for T in (300.0, 4.2):
        print(f"        T_lab = {T:6.1f} K :  cost per bit = k_B T ln2 = "
              f"{kB * T * math.log(2):.3e} J")
    print("""      Both the model form and textbook Landauer predict the SAME linear
      scaling in T_lab, because they are the same equation.  NO MEASUREMENT
      DISTINGUISHES THEM.  The map, completed honestly, is unfalsifiable
      against the physics it would have to beat.""")
    led("C", "worked hypothetical filled M1-M8 for H2: M3 and M4 are BOTH nameable "
             "(rare -- founding members lack M4), but M5 is EMPTY (T_model is "
             "dimensionless, nothing supplies a kelvin) and with M5 empty M6 reduces "
             "EXACTLY to textbook Landauer, so M8's discrimination clause fails")


def cell_D():
    head("D. THE SELF-AUDIT")
    rows = [
        ("G1 SI-defined exclusion", "PASS", "heat in joules is measured, not defined"),
        ("G2 in-model referent", "PASS", "the Landauer cost is banked EXACT at R52"),
        ("G3 rendering map", "FAIL", "M5 empty -- this is the gate itself"),
        ("G4 evaluability", "FAIL", "needs n and q; both free at the cosmological "
                                    "instance (R132)"),
        ("T-1 description length", "FAIL", "buys nothing textbook Landauer does not "
                                           "already give"),
        ("T-2 no measured inputs", "PASS", "the form takes n and a temperature"),
        ("T-3 pre-registration", "FAIL", "nothing to pre-register: M5 is empty"),
        ("T-4 the next constant", "N/A", "no second map exists"),
        ("T-5 dimensional type", "FAIL", "T_model is DIMENSIONLESS and T_lab is in "
                                         "kelvin -- C023's pattern, a fourth time"),
        ("T-6 time-independence", "PASS", "the cost is a constant of the register"),
        ("T-7 defined-constant", "PASS", "the target is heat, not an SI-fixed constant"),
    ]
    print(f"  {'gate / test':28s} {'verdict':>8s}  reason")
    for n, v, w in rows:
        print(f"  {n:28s} {v:>8s}  {w}")
    npass = sum(1 for _, v, _ in rows if v == "PASS")
    nfail = sum(1 for _, v, _ in rows if v == "FAIL")
    print(f"\n  {npass} pass, {nfail} fail, 1 not applicable.")
    print("""
  AND THE FAILURES ARE THE PRODUCT, because they are specific rather than
  general.  This candidate does not fail for want of effort; it fails at M5, and
  M5's emptiness has a single cause: THE MODEL'S TEMPERATURE IS A PURE NUMBER.
  Every other component is fillable, and two of them (M3 and M4) are fillable
  MORE EASILY than for any other candidate in the corpus.

  So the worked example teaches something the abstract rule did not: the binding
  constraint on this map is not the observable identifications the membership
  rule emphasises -- both halves are available here -- but the UNIT BRIDGE, which
  the rule does not mention at all.  That is a gap in R165a3's own rule, found by
  trying to satisfy it.""")
    led("D", f"self-audit: {npass} pass, {nfail} fail; fails at G3, G4, T-1, T-3, T-5 -- "
             f"and the single cause is M5, the unit bridge, because the model's "
             f"temperature is a pure number; both membership-rule halves were fillable, "
             f"which is a gap in the rule itself")


def cell_E():
    head("E. WHAT THE EXERCISE ESTABLISHES")
    print("""  THREE THINGS, and the second is the one R224 asked for.

  1. A TEMPLATE EXISTS.  Nine components, M1-M9, derived from the membership
     rule, the gates and the acceptance tests.  A future candidate can be sorted
     in one pass instead of argued about.

  2. THE GATE NOW HAS A CALIBRATION.  R224's complaint was that with 12
     invocations and 0 passes, nobody could say what passing looks like. It can
     now be said precisely: PASSING MEANS M1-M9 ALL FILLED, WITH M5 CARRYING A
     UNIT BRIDGE WHOSE EVERY FACTOR HAS A NAMED PROVENANCE, AND M8 EXHIBITING A
     MEASUREMENT THAT DISTINGUISHES THE PREDICTION FROM THE TEXTBOOK PHYSICS OF
     THE SAME QUANTITY.  The worked instance shows what falling short looks like:
     seven of nine components fillable, one empty, and the prediction collapsing
     onto Landauer 1961.

  3. THE RULE ITSELF HAS A GAP.  R165a3 demands both observable halves and is
     silent on units.  The worked instance had BOTH halves available -- M3
     calorimetry, M4 the register width the experimenter sets -- and still could
     not be supplied, because a dimensionless substrate temperature cannot be
     converted to joules.  RECOMMENDED AMENDMENT: the membership rule should
     require THREE exhibits, not two -- the two observables AND the unit bridge.

  AND ONE HONEST NOTE ABOUT WHAT THIS IS NOT.  No map has been supplied here and
  the gate's count stands at 12 invocations and 0 passes; this round adds a
  thirteenth invocation and does not pass it.  What it removes is R224's specific
  complaint -- that the standard was unstatable -- and it removes it by producing
  a case where the standard is met to seven-ninths and the missing ninth is
  named.  That is a smaller thing than opening the gate, and it is the thing that
  was actually missing.""")
    led("E", "delivered: a 9-component template, a statable pass-condition (M1-M9 with "
             "M5's provenance and M8's discrimination clause), and a found gap in "
             "R165a3 itself -- the rule demands two exhibits and needs three, since the "
             "worked instance had both halves and still died on units")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    cell_C()
    cell_D()
    cell_E()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
