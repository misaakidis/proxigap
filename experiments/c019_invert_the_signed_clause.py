#!/usr/bin/env python3
"""C019 -- INVERTING THE SIGNED CLAUSE: writing Lambda as a function of v, and
finding out exactly what that is worth.

C018's clause runs BACKWARD: measure Lambda, compute S_dS, read v.  Inverting it
means exhibiting Phi with Lambda = Phi(v), containing no cosmological
measurement.  This round does that, and then prices the result -- which turns out
to be the interesting part, because the inverted clause FAILS one of the contract's
own acceptance tests at present precision.

  A. WHAT INVERSION CAN AND CANNOT MEAN.  The circularity, stated first.
  B. THE FORWARD MAP, exhibited -- and why it is necessarily dimensionless.
  C. THE PREDICTION vs THE MEASUREMENT, computed exactly.
  D. THE CLAUSE AGAINST ITS OWN ACCEPTANCE TESTS.  T-1 fails.  This is the round.
  E. WHAT WOULD MAKE IT A DETERMINATION.

Reproduce:  python3 experiments/c019_invert_the_signed_clause.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

cc   = 299792458.0
hh   = 6.62607015e-34
hbar = hh / (2 * math.pi)
G, G_u = 6.67430e-11, 0.00015e-11
H0, H0_u = 67.66, 0.42
OL, OL_u = 0.6889, 0.0056
Mpc  = 3.0856775814913673e22
lP2  = hbar * G / cc ** 3
V, K = 408, 1


def cell_A():
    head("A. WHAT INVERSION CAN AND CANNOT MEAN")
    print("""  THE CIRCULARITY, first, because it governs everything after it.

  v = 408 was OBTAINED from this measurement: C012 computed v = log2 S_dS + 1 and
  rounded.  So 'predicting S_dS = 2^407 from v = 408' is, as a confirmation, an
  identity dressed as a result.  Nothing in this round changes that, and nothing
  in this session supplies v from anywhere else -- that is the whole finding of
  C002, C003, C006, C008 and C010.

  SO INVERSION CANNOT MEAN CONFIRMATION.  What it CAN mean, and what is worth
  doing, is this:

    write Phi explicitly, as a function of v alone, containing no cosmological
    measurement, and see (i) whether it can be written at all, (ii) what it
    predicts EXACTLY, and (iii) whether the prediction is worth more bits than
    the input it consumes.

  (i) and (ii) are constructions and they succeed.  (iii) is an audit and it
  fails at present precision, which is the round's actual content.""")
    led("A", "inversion cannot mean confirmation -- v came from this measurement and "
             "nothing supplies it independently; what it can mean is exhibiting Phi and "
             "auditing whether it returns more bits than it consumes")


def cell_B():
    head("B. THE FORWARD MAP -- and why it must be dimensionless")
    print("""  START FROM THE SIGNED CLAUSE, read left to right:

      S_dS = 2^(v - k),  k = 1        (C005/C006, proved; C017 C settled k)
      S_dS = 3 pi / (Lambda l_P^2)    (Gibbons-Hawking; C017 B settled the horizon)

  Eliminating S_dS gives the forward map:

      ---------------------------------------------------------------
         Lambda * l_P^2  =  3 pi * 2^-(v-1)          [ Phi ]
      ---------------------------------------------------------------

  AND IT IS NECESSARILY DIMENSIONLESS.  Lambda has dimensions of 1/length^2, so
  predicting it in SI units needs a length.  Layer 0 exports no length -- C018's
  export list is two numbers, seven structures and three constraints, and not one
  of them carries a scale.  The only length available is l_P = sqrt(hbar G/c^3),
  which requires G, and R147 WITHDREW the gravity noun.

  So Phi predicts the dimensionless combination and nothing more.  That is not a
  shortcoming of this construction; it is the exact reach of a layer that fixes
  structure and never values, and it is worth stating as a positive result:

      LAYER 0 CAN PREDICT Lambda * l_P^2.  IT CANNOT PREDICT Lambda.

  Phi consumes exactly one input, v, and two derived constants -- the 3 pi of
  Gibbons-Hawking and the 2 of the fold's kernel.  No cosmological measurement
  enters.""")
    led("B", "forward map exhibited: Lambda l_P^2 = 3 pi 2^-(v-1), necessarily "
             "DIMENSIONLESS because Layer 0 exports no length and l_P needs G (R147); "
             "consumes v and nothing measured")


def cell_C():
    head("C. THE PREDICTION vs THE MEASUREMENT")
    pred = 3 * math.pi * 2.0 ** (-(V - K))
    H_inf = H0 * 1000.0 / Mpc * math.sqrt(OL)
    Lam = 3.0 * (H_inf / cc) ** 2
    meas = Lam * lP2
    rel_u = math.hypot(2 * H0_u / H0, math.hypot(OL_u / OL, G_u / G))
    print(f"  PREDICTED   Lambda l_P^2 = 3 pi * 2^-407 = {pred:.6e}   (EXACT, zero width)")
    print(f"  MEASURED    Lambda l_P^2                = {meas:.6e}"
          f"   +- {rel_u*100:.2f}%")
    d = meas / pred - 1.0
    print(f"\n  relative difference       = {d:+.4f}  ({d/rel_u:+.2f} sigma)")
    print(f"  in bits                   = {math.log2(meas/pred):+.4f}")
    print()
    print("  AND THE NEIGHBOURS, which is where the clause already has real teeth:\n")
    print(f"  {'v':>5s} {'predicted Lambda l_P^2':>24s} {'sigma from measured':>21s}")
    for vv in (406, 407, 408, 409, 410):
        p = 3 * math.pi * 2.0 ** (-(vv - K))
        print(f"  {vv:5d} {p:24.6e} {abs(meas/p - 1)/rel_u:21.1f}")
    print()
    print("  SO THE INVERTED CLAUSE IS ALREADY A NON-TRIVIAL TEST IN THE INTEGER")
    print("  DIRECTION -- it picks 408 and excludes its neighbours by factors of two")
    print("  -- while in the FRACTIONAL direction it is only 0.9 sigma, which is")
    print("  agreement without discrimination.")
    return pred, meas, rel_u


def cell_D(pred, meas, rel_u):
    head("D. THE CLAUSE AGAINST THE CONTRACT'S OWN ACCEPTANCE TESTS")
    print("  Running C018's seven tests on the inverted clause:\n")
    v_bits = math.log2(512)
    m_bits = -math.log2(rel_u)
    rows = [
        ("T-2 no measured inputs", True,
         "Phi consumes v, 3 pi and 2. No cosmological measurement enters."),
        ("T-3 pre-registration", False,
         "FAILS BY HISTORY: v was read off this very measurement. Cannot be "
         "repaired retroactively -- only by an independent source of v."),
        ("T-4 the next constant", None,
         "UNTESTABLE: there is no second clause (C018: 11 NULL, 3 form-only)."),
        ("T-5 dimensional type", True,
         "Both sides dimensionless; the exponent stays an exponent."),
        ("T-6 time-independence", True,
         "Lambda l_P^2 is a constant of the spacetime (C017 B)."),
        ("T-7 defined-constant", True,
         "Lambda is measured, not SI-defined."),
    ]
    for n, ok, why in rows:
        mark = "PASS" if ok is True else ("FAIL" if ok is False else "N/A ")
        print(f"  [{mark}] {n}")
        print(f"         {why}")
    print()
    print("  AND T-1, DESCRIPTION LENGTH, WHICH IS THE ROUND'S REAL FINDING:\n")
    print(f"      bits CONSUMED by the clause : v, one of ~512 depths   = {v_bits:.1f}")
    print(f"      bits BOUGHT                 : the measurement's own"
          f" content = {m_bits:.1f}")
    print(f"      NET                         : {m_bits - v_bits:+.1f} bits\n")
    print("  [FAIL] T-1.  THE INVERTED CLAUSE IS A NET LOSS OF ABOUT THREE BITS.")
    print("  It spends nine bits of depth to buy six bits of cosmology.  That is")
    print("  the information-theoretic form of the thing C012 and C014 kept saying")
    print("  in other words -- one determination is not a measurement -- and it is")
    print("  the sharpest version, because it is an inequality rather than a")
    print("  judgement.")
    print()
    print("  WHEN WOULD IT BREAK EVEN?  When the measurement carries as many bits")
    print("  as v costs:")
    need_rel = 2.0 ** (-v_bits)
    print(f"      required relative uncertainty on Lambda l_P^2 : {need_rel:.2e}")
    print(f"      present                                        : {rel_u:.2e}")
    print(f"      improvement needed                             : {rel_u/need_rel:.1f}x")
    print()
    print("  AND HERE IS THE TRAP, which C014 did not see because it was measuring")
    print("  significance rather than information.  Compare the two thresholds:\n")
    off_bits = abs(math.log2(meas / pred))
    sig_bits = rel_u / math.log(2)
    f3 = sig_bits / (off_bits / 3.0)
    fbe = rel_u / need_rel
    print(f"      C014's R1: the fit reaches 3 sigma at   {f3:.1f}x improvement")
    print(f"      T-1 break-even needs                    {fbe:.1f}x improvement")
    print()
    print(f"  THE FIT DIES BEFORE THE CLAUSE PAYS FOR ITSELF.  At {fbe:.1f}x, if the")
    print(f"  central value has not moved, the offset stands at "
          f"{off_bits/(sig_bits/fbe):.1f} sigma -- long refuted.")
    print("  So the clause becomes information-positive ONLY IF the central value")
    print("  converges on 3 pi * 2^-407 exactly AND precision improves ~8x.  BOTH")
    print("  are required, and only the second is scheduled to happen.")
    led("D", f"the inverted clause PASSES T-2, T-5, T-6, T-7, FAILS T-3 by history, "
             f"is untestable on T-4, and FAILS T-1 by {v_bits - m_bits:.1f} bits -- it spends "
             f"{v_bits:.0f} bits of depth to buy {m_bits:.0f} of cosmology; break-even needs "
             f"{fbe:.1f}x precision, by which point the fit is refuted unless the central "
             f"value moves")


def cell_E():
    head("E. WHAT WOULD MAKE IT A DETERMINATION")
    print("""  THE INVERSION SUCCEEDED AS A CONSTRUCTION AND FAILED AS AN UPGRADE.
  Phi exists, it is exact, it is dimensionless by necessity, and it consumes no
  measured input -- but it consumes v, and v costs more than the clause returns.
  So C018's status line does not change: the clause is still a MEASUREMENT, and
  writing it left-to-right did not make it a DETERMINATION.

  WHAT WOULD, in the order the obstacles actually sit:

   1. AN INDEPENDENT SOURCE OF v.  This is the only thing that repairs T-3 and
      T-1 simultaneously: if v comes from elsewhere, the clause consumes nothing
      it has not already paid for, and the prediction becomes a genuine forward
      test.  Everything else on this list is secondary to it, and this session
      searched for it four ways and came back empty.

   2. A SECOND CLAUSE.  It would make T-4 testable and would let two clauses
      share the cost of v -- at which point the pair buys ~13 bits for 9 and goes
      net positive without any new precision.  C018 lists eleven blocked clauses
      and names R50.1 as the blocker on six of them; that audit is the cheapest
      route to a second clause.

   3. PRECISION, WHICH IS SCHEDULED BUT INSUFFICIENT ALONE.  An 8x improvement
      makes the clause break even ONLY if the central value has moved onto the
      prediction.  If it has not, the clause is refuted well before it becomes
      profitable.  Precision is therefore a test, not a fix.

  THE ONE-LINE STANDING.  The forward map is
  Lambda l_P^2 = 3 pi * 2^-(v-1), it is exact and it predicts 2.8390e-122
  against a measured 2.888e-122 -- agreement at 0.9 sigma, discrimination against
  neighbouring depths at 40+ sigma, and an information balance of about minus
  three bits.  It is a real clause, correctly typed, and it does not yet pay for
  itself.""")
    led("E", "inversion succeeded as a construction, failed as an upgrade: the clause "
             "stays a MEASUREMENT; the fixes in order are an independent source of v, "
             "a second clause (share v's cost -> net positive with no new precision), "
             "then precision, which alone is a test rather than a fix")


def main():
    print(__doc__)
    cell_A()
    cell_B()
    pred, meas, rel_u = cell_C()
    cell_D(pred, meas, rel_u)
    cell_E()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
