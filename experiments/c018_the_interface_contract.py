#!/usr/bin/env python3
"""C018 -- THE INTERFACE CONTRACT for the fifteen constants.

A contract is a SPECIFICATION, not a set of derivations.  It states what each
side exports, what each side owes, in which direction each obligation runs, what
budget each obligation carries, and the acceptance tests that separate a
derivation from a fit.  Writing it is what 'the interface contract is the real
research frontier' means: the spec has to exist before anyone can fill it.

Nothing here derives a constant.  Where the corpus blocks a derivation the
contract records the blocker rather than inventing a formula -- an unfillable
clause is information, and a fabricated one is worse than a blank.

  A. EXPORTS -- what Layer 0 provides, exactly and completely.
  B. OBLIGATIONS -- the fifteen clauses, by direction of flow.
  C. THE BIT BUDGET -- who owes what, and to whom.
  D. ACCEPTANCE TESTS -- the anti-fitting clauses.  The load-bearing section.
  E. SIGNABLE TODAY.

Reproduce:  python3 experiments/c018_the_interface_contract.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def sub(t):
    print(); print("-" * 78); print(t); print("-" * 78)
def led(k, v): LED.append((k, v))

V, C_MULT = 408, 3

# name, relative uncertainty, direction, layer-0 handle, blocker / obligation
CLAUSES = [
    ("Omega_Lambda / Lambda", 8.13e-3, "MEASUREMENT",
     "S_dS = 2^(v-1), asymptotic de Sitter horizon (C017 B), offset k=1 (C017 C)",
     "SIGNABLE. The only clause with an exhibited map. Runs BACKWARD: the "
     "constant reads v, it is not yet predicted from v."),
    ("alpha^-1", 1.53e-10, "CONSTRAINT",
     "the height restriction (B1 form); the mod-8 anomaly rung",
     "BLOCKED: R40/R54 -- no couplings in the substrate, and alpha RUNS, so any "
     "clause must also import an RG scale from Layer 1. Layer 0 supplies a FORM "
     "restriction only."),
    ("sin^2 theta_W", 1.73e-4, "CONSTRAINT",
     "the height restriction; mod-8",
     "BLOCKED: same as alpha, and additionally a mixing angle presupposes a "
     "gauge group, which is Layer 1's to supply."),
    ("m_p/m_e", 1.74e-11, "NULL",
     "the shell spectrum m_r ~ 2^{v_2(r)}",
     "BLOCKED at the root: R50.1 removed the fermions. ROUTES records the mass "
     "ladder as 'a theorem with no measured partner'. The structure exists; the "
     "objects it would weigh do not."),
    ("m_u/m_e", 2.91e-11, "NULL", "the shell spectrum", "BLOCKED: R50.1, as above."),
    ("m_H/m_u", 8.93e-11, "NULL", "the shell spectrum", "BLOCKED: R50.1, as above."),
    ("m_p/m_n", 4.01e-10, "NULL", "the shell spectrum", "BLOCKED: R50.1, as above."),
    ("m_mu/m_e", 2.20e-8, "NULL", "the shell spectrum",
     "BLOCKED: R50.1; and generations are Layer 1's (C015 C)."),
    ("m_tau/m_e", 6.80e-5, "NULL", "the shell spectrum", "BLOCKED: R50.1, as above."),
    ("m_W/m_Z", 1.50e-4, "NULL", "none",
     "BLOCKED: gauge boson masses presuppose the gauge group and the Higgs "
     "sector, both Layer 1. R50 also removed the photon from the substrate."),
    ("G", 2.25e-5, "NULL", "none",
     "BLOCKED: R147 WITHDREW the gravity noun. There is no in-model referent, "
     "so there is nothing for a clause to relate."),
    ("eta_B", 6.20e-3, "CONSTRAINT",
     "the fold's parity selection: kernel {+-1}, odd sector annihilated",
     "BLOCKED BY SHAPE: the mechanism exists and is MAXIMAL by theorem (C013) -- "
     "asymmetry 1, not 6e-10, with no small parameter in the fold. Layer 0 "
     "constrains the SIGN of the asymmetry, never its size."),
    ("T_CMB", 2.20e-4, "NULL", "none",
     "BLOCKED: thermal history is Layer 1. Layer 0 has no rate (R166: (n,t) do "
     "not exist at this instance, so there is no D and no rate)."),
    ("Omega_b", 1.00e-2, "NULL", "none",
     "BLOCKED: matter content is Layer 1; the substrate has no fermions to "
     "count (R50.1)."),
    ("n_s", 4.30e-3, "NULL", "none",
     "BLOCKED: an inflationary observable, and the model DISSOLVES inflation's "
     "motivation (R255) rather than predicting its spectrum."),
]


def cell_A():
    head("A. EXPORTS -- what Layer 0 provides, exactly and completely")
    print("""  NUMBERS (the complete list; R132: 'F determines p* and NOTHING else'):
      v       = 408          the 2-adic depth
      c       = 3            the odd part, forced from v up to a tie-break (C007)
      log2 p  = 409.585      = v + log2 c

  STRUCTURES (no numbers attached):
      mu_{2^v}                the torsion; the domain
      the fold z -> z^2       kernel {+-1}, |ker| = 2 exactly (C005 Thm A)
      S*S = P_even, SS* = I   the fold and its adjoint the unfold (C006)
      the even/odd split      one sector survives each step, the other is annihilated
      zeta_8 / mod 8          the 2-adic square classes, resolved at 8 and never
                              after (C009 A) -- the same object as Milgram's
                              signature-mod-8 and the critical dimension's arithmetic
      ln 2                    the Landauer exchange rate between crystal and rendering
      the vacuum = the crystal  the zero-energy ground state

  CONSTRAINTS Layer 0 imposes on Layer 1 (the corpus's own three):
      C-1  the anomaly arithmetic -- the shared mod-8 rung
      C-2  the conservation structure
      C-3  the height restriction on what may be fundamental

  NOT EXPORTED, and this is what most clauses founder on:
      n, t, q, D, B, d_0, budget, the rate  -- ALL FREE at this instance (R132/R166)
      any fermion, any coupling, any gauge group, any gravity noun, any dimension""")
    led("A", "Layer 0 exports 2 numbers (v, c), 7 structures and 3 constraints; "
             "n/t/q/D/B/rate are all free and no fermion, coupling, gauge group, "
             "gravity noun or dimension is exported")


def cell_B():
    head("B. OBLIGATIONS -- the fifteen clauses")
    print("""  DIRECTION OF FLOW is the contract's central column, and it is not decoration:

    DETERMINATION  Layer 0 fixes the value.  Layer 1 must reproduce it.
    MEASUREMENT    the constant READS a Layer 0 parameter.  Runs backward.
    CONSTRAINT     Layer 0 restricts the form but fixes no value.
    NULL           no relation; the clause is unfillable as the theory stands.
""")
    for grp in ("MEASUREMENT", "CONSTRAINT", "NULL"):
        sub(f"{grp} clauses")
        for name, u, d, handle, note in CLAUSES:
            if d != grp:
                continue
            print(f"\n  {name}   ({-math.log2(u):.1f} bits)")
            print(f"    layer-0 handle : {handle}")
            print(f"    status         : {note}")
    print()
    n_det = sum(1 for x in CLAUSES if x[2] == "DETERMINATION")
    print(f"  DETERMINATION clauses: {n_det}.")
    print("  THE CONTRACT CURRENTLY CONTAINS NO DETERMINATION CLAUSE AT ALL.")
    print("  Its one working clause is a MEASUREMENT -- Lambda reads v -- and under")
    print("  uniqueness that inverts in principle, but the inverse map has not been")
    print("  exhibited, so 'Lambda is predicted from v' is not yet signable.")
    led("B", "15 clauses: 1 MEASUREMENT (Lambda reads v), 3 CONSTRAINT, 11 NULL, and "
             "ZERO DETERMINATION -- the contract as it stands fixes no constant's value")


def cell_C():
    head("C. THE BIT BUDGET -- who owes what")
    tot = sum(-math.log2(u) for _, u, _, _, _ in CLAUSES)
    by = {}
    for _, u, d, _, _ in CLAUSES:
        by[d] = by.get(d, 0.0) + -math.log2(u)
    vbits = math.log2(512)
    print(f"  {'direction':16s} {'clauses':>8s} {'bits owed':>11s}")
    for d in ("DETERMINATION", "MEASUREMENT", "CONSTRAINT", "NULL"):
        k = sum(1 for x in CLAUSES if x[2] == d)
        print(f"  {d:16s} {k:8d} {by.get(d, 0.0):11.1f}")
    print(f"  {'':16s} {'':>8s} {'-'*11}")
    print(f"  {'TOTAL':16s} {len(CLAUSES):8d} {tot:11.1f}\n")
    print(f"  Layer 0 exports                        : {vbits:.0f} bits (v among ~512 depths)")
    print(f"  the contract must deliver              : {tot:.0f} bits")
    print(f"  LAYER 1 MUST THEREFORE SUPPLY          : {tot - vbits:.0f} bits")
    print(f"  ...and under uniqueness those {tot - vbits:.0f} bits cannot be free --")
    print(f"  they must be FORCED by C-1, C-2 and C-3.\n")
    print(f"  SO THE THREE CONSTRAINTS CARRY A COMBINED BUDGET OF {tot - vbits:.0f} BITS.")
    print("  That is the contract's sharpest single number, and it is the one to")
    print("  quote at anyone proposing a clause: an anomaly condition, a")
    print("  conservation law and a height restriction must, between them, force")
    print(f"  {tot - vbits:.0f} bits of measured physics.  For scale, C-1's known content")
    print("  (the mod-8 rung) is a condition modulo 8 -- 3 bits.")
    print()
    print("  THAT GAP IS THE CONTRACT'S REAL OPEN PROBLEM, and it is quantitative")
    print("  rather than philosophical.  Either the three constraints are far richer")
    print("  than their current statements, or clauses now marked NULL are wrong")
    print("  about being NULL, or uniqueness does not deliver what was assumed.")
    led("C", f"the contract owes {tot:.0f} bits, Layer 0 exports {vbits:.0f}, so C-1/C-2/C-3 "
             f"must force {tot - vbits:.0f} bits between them -- against C-1's known content "
             f"of ~3 bits (a condition mod 8)")


def cell_D():
    head("D. ACCEPTANCE TESTS -- the anti-fitting clauses")
    print("""  A contract that can be satisfied by fitting is worthless, and this session
  has already watched four candidate clauses fail in four different ways.  Each
  test below is a generalisation of one of those failures.

  T-1  DESCRIPTION LENGTH.  A clause is accepted only if the expression costs
       FEWER bits to write than the constant carries.
       Failure it generalises: alpha^-1 = 147141283741/2^30 costs 37.1 bits to
       buy 32.6 -- a compression FAILURE by 4.5 bits, i.e. worse than quoting the
       measurement (C002 C).

  T-2  NO MEASURED INPUTS.  A clause may not take any measured constant as an
       input, directly or through a derived quantity.
       Failure it generalises: R274's d = 3, where three exponents 'agreed' on
       the dimension but all three inherited d from the observed universe -- one
       number entering three times, priced ZERO by R167d.

  T-3  PRE-REGISTRATION.  The functional form must be fixed and recorded BEFORE
       comparison with the measured value.
       Failure it generalises: C009's Pell chain, constructed backwards from a
       known answer and refuted as a type error (C010).

  T-4  THE NEXT CONSTANT.  A clause family fitting N constants must be applied
       UNADJUSTED to the (N+1)st and survive.
       Failure it generalises: C002's B1 family search -- 1.1 million expressions
       that hit ZERO of six precisely-measured constants, and whose one hit
       (Omega_Lambda) was matched by 100% of random fakes at bit-gain -0.000.

  T-5  DIMENSIONAL TYPE.  A clause must not equate objects of different type.
       Failure it generalises: C010's finding, which is the corpus's own -- a
       2-adic valuation is an EXPONENT and a Pell coefficient is a MAGNITUDE;
       'same integer, unrelated roles'.

  T-6  TIME-INDEPENDENCE.  Any Layer-1 observable equated to a function of v must
       be a constant of the spacetime, since v is a fixed property of the field.
       Basis: C017 B, which is what disqualifies the apparent and particle
       horizons -- by TYPE, not by fit.

  T-7  DEFINED-CONSTANT EXCLUSION.  No clause may target a constant that is exact
       by SI definition (c, h, e, k_B, N_A, dNu_Cs): those carry zero information
       and any 'derivation' of one derives a committee's rounding (C002 A).""")
    led("D", "seven acceptance tests, each generalising a specific failure this session "
             "produced: description length, no measured inputs, pre-registration, the "
             "next constant, dimensional type, time-independence, defined-constant "
             "exclusion")


def cell_E():
    head("E. SIGNABLE TODAY")
    tot = sum(-math.log2(u) for _, u, _, _, _ in CLAUSES)
    print(f"""  SIGNED: 1 clause of 15.
      Lambda / Omega_Lambda, as a MEASUREMENT: S_dS = 2^(v-1) with the asymptotic
      de Sitter horizon (T-6 satisfied) and offset k = 1 (C005/C006, proved).
      It passes T-1 (the expression is shorter than the 6.9 bits it buys), T-2
      (no measured input beyond the target itself), T-5 and T-6 (both by type),
      and T-7. It has not been tested against T-3 or T-4, because there is no
      second clause to test it with.

  UNFILLABLE AS THE THEORY STANDS: 11 clauses, each with a NAMED blocker --
      R50.1 (no fermions): 6 clauses
      R147 (no gravity noun): 1
      R166 (no rate): 1
      Layer-1 content (matter fraction, inflation, gauge sector): 3

  FORM-ONLY: 3 clauses (alpha, sin^2 theta_W, eta_B) where Layer 0 supplies a
      restriction and no value -- and eta_B's restriction is on the SIGN of the
      asymmetry, never its size.

  WHAT WOULD MOVE THE CONTRACT, in the order I would attempt it:
    1. TURN THE ONE SIGNED CLAUSE AROUND. It currently reads v FROM Lambda.
       Under uniqueness the inverse exists; exhibiting it -- predicting
       S_dS = 2^407 from v = 408 without using the measurement -- converts a
       MEASUREMENT into a DETERMINATION and is the first thing that would make
       this a contract rather than a table.
    2. AUDIT THE ELEVEN BLOCKERS. Each is a banked verdict, and C010 showed this
       session that a banked verdict can be right and still be mis-scoped. The
       highest-value audit is R50.1: if fermions are emergent at Layer 1 rather
       than absent, six clauses change status at once.
    3. RAISE C-1 FROM 3 BITS. The mod-8 rung is the only proven joint and it
       currently carries a condition modulo 8. Everything the contract needs
       hangs on the three constraints being far richer than they look, and C-1
       is the one with a verified shared origin to build on (C009).

  THE CONTRACT'S HONEST HEADLINE: fifteen clauses, one signed, eleven blocked by
  named verdicts, three form-only, and a {tot - math.log2(512):.0f}-bit gap between what Layer 0
  exports and what the constants demand.""")
    led("E", "1 of 15 clauses signable (Lambda, and it runs backward); 11 unfillable "
             "with named blockers; 3 form-only; next moves are to invert the signed "
             "clause, audit R50.1, and raise C-1 above 3 bits")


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
