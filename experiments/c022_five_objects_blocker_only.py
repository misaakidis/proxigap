#!/usr/bin/env python3
"""C022 -- THE FIVE-OBJECT SURVEY: cosmological Lambda, quantum, atomic mass,
elementary charge, entropy.  Gate order fixed BEFORE any constant is opened.

Per the standing decision: where no map is earned, the output is the NAMED
BLOCKER and NO NUMBER.  No provisional maps.

  A. THE GATE ORDER, fixed in advance (T-3 compliance).
  B. THE FIVE OBJECTS, run through the gates.
  C. THE ARITHMETIC G1 EARNS -- why three of the five cannot be asked at all.
  D. THE COUNT, which is the re-opened depth's answer.
  E. UNBLOCKING CONDITIONS.

Reproduce:  python3 experiments/c022_five_objects_blocker_only.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


# =============================================================== A
def cell_A():
    head("A. THE GATE ORDER -- fixed before any constant is opened")
    print("""  Declared first so no constant can be routed to a gate chosen after seeing it
  (C018's T-3).  The first gate to FIRE is the blocker; the output is that gate's
  name and the banked verdict ID, and NOTHING ELSE.

    G1  SI-DEFINED EXCLUSION.  Is the constant exact by definition?  Post-2019
        the SI fixes c, h, e, k_B, N_A, dNu_Cs and K_cd.  C018's T-7: any
        'derivation' of one derives a committee's rounding.
    G2  IN-MODEL REFERENT.  Is there a noun in Layer 0 for this quantity?
        (R147 withdrew gravity's; R50.1-narrow, per C021, withdraws fermionic
        STATES.)
    G3  RENDERING MAP.  Does a map exist, in BOTH halves -- what observable is
        the substrate quantity, and what observable is its parameter?
        Governing law (ROUTES.md:39688): 'no observed exponent may be routed
        until a rendering map exists for the quantity it is an exponent of.'
    G4  EVALUABILITY.  Is the crystal side computable at the cosmological
        instance?  R132: 'F determines p* and NOTHING else' -- n, t, q, D, B are
        free.

  AND THE BASE RATE, which is the number to hold in mind while reading cell B.
  R224's adversarial audit (ROUTES.md:43696), verbatim: 'BOTH of the corpus's
  main gates are 100% refusal.  The counting law has 263 APPLICATIONS AND 0
  PASSES; the rendering-map law has 12 INVOCATIONS AND 0 SUPPLIED MAPS.  Neither
  has a worked positive instance, so the corpus has NO CALIBRATION FOR WHAT
  PASSING LOOKS LIKE -- and a gate that has never opened is operationally
  indistinguishable from a wall.'""")
    led("A", "gate order fixed in advance: G1 SI-defined, G2 in-model referent, G3 "
             "rendering map, G4 evaluability; base rate is R224's 263/0 and 12/0 -- "
             "both gates at 100% refusal")


# =============================================================== B
def cell_B():
    head("B. THE FIVE OBJECTS")
    rows = [
        ("COSMOLOGICAL Lambda / Omega_Lambda",
         "S_dS = 3pi/(Lambda l_P^2) <-> the boundary dimension n; the holographic "
         "state count",
         "passes G1 (measured), G2 (the count is a noun), G3 (Gibbons-Hawking, no "
         "convention freedom)",
         "R228 CALIBRATION. The one object with a number -- and R228 shows the "
         "number is its own INPUT: 'S_dS ~ 10^122 -> v = 405 -> (overshoot) -> "
         "v = 408', priced by R54 'an INPUT. 0 bits'. Direction is "
         "MEASUREMENT-BACKWARD, never DETERMINATION."),
        ("QUANTUM  (h, hbar)",
         "hbar = 2pi/n, the quantum-torus noncommutativity parameter",
         "G1 FIRES",
         "T-7 DEFINED (h is exact by SI 2019) + R54's own price on the row, "
         "verified at ROUTES.md:11666: 'Planck constant hbar = 2pi/n  EXACT  "
         "STANDS as a dictionary entry ... Dimensional, so not a prediction. "
         "0 bits.'"),
        ("ELEMENTARY CHARGE e",
         "charge quantization = finiteness + cyclicity of the character group",
         "G1 FIRES",
         "T-7 DEFINED (e is exact by SI 2019) + R121 item 3 NATIVE-BUT-TRIVIAL: "
         "'WE NEED NO EMBEDDING: the character group of a finite cyclic group is "
         "finite cyclic, so discreteness is FINITENESS and the ratios are fixed "
         "by CYCLICITY.' Self-graded 'two different facts, one of them trivial.'"),
        ("ENTROPY  (k_B; Bekenstein; S_obs)",
         "in-model entropy is the LEDGER; S_BH = A/4G with the boundary register "
         "n bits",
         "G1 FIRES for k_B; G3/G4 for the rest",
         "T-7 DEFINED (k_B is a joule-kelvin conversion) + DEEP's deflation: "
         "'S_max = boundary dimension = n and area = n, so Bekenstein-Hawking "
         "S = A/4G holds with 4G = 1 -- THERE IS NO SEPARATE G TO PREDICT' + "
         "R230 on S_obs ~ 10^104: zero-point CALIBRATED, growth law NOT POSABLE, "
         "map MISSING."),
        ("ATOMIC MASS m_u",
         "the shell spectrum; the derived ladder m_l = C * 2^l",
         "passes G1 (measured); G2 narrowed by C021; G3 and G4 FIRE",
         "R54 NO EXTERNAL CALIBRATION (R206 c4: 'a statement missing an input') "
         "+ R132 n UNPINNED. And per C021, once the ladder is granted it is "
         "REFUTED by every measured mass ratio at up to 6.3e9 sigma."),
    ]
    for name, handle, gate, blocker in rows:
        print(f"\n  {name}")
        print(f"     crystal handle : {handle}")
        print(f"     gates          : {gate}")
        print(f"     BLOCKER        : {blocker}")
        print(f"     NUMBER         : none")
    print()
    print("  EVERY ROW RETURNS A NAMED BLOCKER AND NO NUMBER -- INCLUDING Lambda,")
    print("  whose number is disqualified not by a missing map but by being the")
    print("  input the depth was set from.")
    led("B", "5 objects, 5 blockers, 0 numbers: Lambda blocked by R228 CALIBRATION; "
             "h, e and k_B by T-7 SI-DEFINED (+R54, R121, DEEP's 4G=1 deflation); m_u "
             "by R54 no-calibration + R132 n-unpinned")


# =============================================================== C
def cell_C():
    head("C. THE ARITHMETIC G1 EARNS")
    print("""  Three of the user's five objects die at the FIRST gate, and that deserves
  arithmetic rather than assertion.  Since 2019-05-20 the SI fixes these exactly:
""")
    defined = [
        ("h    (quantum)",         "6.62607015e-34",  "6.62607015"),
        ("e    (charge)",          "1.602176634e-19", "1.602176634"),
        ("k_B  (entropy)",         "1.380649e-23",    "1.380649"),
    ]
    print(f"  {'constant':18s} {'exact SI value':>18s} {'digits':>7s} {'mantissa':>12s}"
          f" {'bits':>6s}")
    tot = 0
    for n, val, mant in defined:
        d = mant.replace(".", "")
        bits = len(bin(int(d))) - 2
        tot += bits
        print(f"  {n:18s} {val:>18s} {len(d):7d} {int(d):12d} {bits:6d}")
    print(f"\n  A crystal expression reproducing e = 1.602176634e-19 to all ten digits")
    print(f"  reproduces a {len(str(1602176634))}-digit integer that a CIPM committee CHOSE in 2018.")
    print(f"  Across the three: {tot} bits of committee decision, and 0 bits of physics.")
    print()
    print("""  AND THE MIGRATION, which is the useful half.  The 2019 redefinition did not
  destroy the measured content -- it MOVED it.  What was uncertainty in h, e and
  k_B is now uncertainty in the quantities the SI did NOT fix, principally the
  fine-structure constant and the atomic mass constant.  So of the five objects
  named, exactly TWO carry physical information at all:

        Lambda   -- and its number is the input the depth was set from (R228)
        m_u      -- and it is blocked at G3/G4 (R54, R132)

  THREE OF THE FIVE CANNOT BE ASKED, AND THE FIFTH ANSWERS WITH THE NUMBER IT
  WAS GIVEN.  This re-derives C018's T-7 from the SI's own structure rather than
  asserting it.""")
    led("C", f"h, e and k_B are exact by SI: matching them to full precision "
             f"reproduces {tot} bits of CIPM committee decision and 0 bits of physics; "
             f"post-2019 the measured content migrated to alpha and m_u, so only 2 of "
             f"the 5 objects carry information and both are blocked")


# =============================================================== D
def cell_D():
    head("D. THE COUNT -- and it is the re-opened depth's answer")
    print(f"""  The standing decision for this round was to re-open the depth entirely and
  ignore 408, deriving v only from constants with EARNED maps.  Running that:

      objects surveyed                                  5
      objects with an EARNED map                        0
      objects returning a number                        0
      objects whose number is its own input             1   (Lambda, R228)
      distinct named blockers                           7   (T-7, R54, R121,
                                                             R228, R230, R132,
                                                             DEEP's 4G = 1)

  >>> WITH 408 SET ASIDE, THE DEPTH IS UNDETERMINED. <<<

  Not 'hard to determine' -- undetermined, because the set of earned maps is
  empty and an empty set constrains nothing.  That is the honest answer to the
  question as posed, and it is a result rather than a failure: it says the
  quantity is not currently a function of anything measured.

  AND IT IS CONSISTENT WITH THE CORPUS'S OWN STANDING, which said so first:
  R131 banks 'v = 408 remains UNDERIVED', R122 banks the UNSUPPORTED HINGE, and
  R228 adds only WHICH DATUM it was calibrated against.  Three rounds of this
  session tried to improve on that and the improvement did not survive audit.""")
    led("D", "5 objects, 0 earned maps, 0 numbers, 7 distinct blockers -- with 408 set "
             "aside THE DEPTH IS UNDETERMINED, matching R131's 'v = 408 remains "
             "UNDERIVED' and R122's unsupported hinge")


# =============================================================== E
def cell_E():
    head("E. UNBLOCKING CONDITIONS")
    print("""  One line each, and each names what would have to be SUPPLIED rather than
  argued.

    Lambda   A source of v independent of S_dS. Nothing else repairs a round
             trip: the datum cannot both set the parameter and test it.

    h, e,    Nothing. These are unaskable by construction while the SI defines
    k_B      them. The question would have to be re-posed on a quantity the SI
             did not fix -- for the quantum sector that is alpha, which R40/R54
             block separately (no couplings; alpha runs; alpha is not
             fundamental).

    m_u      An external calibration for the ladder (R54's absent input) AND a
             pinned n (R132). Both, not either: with n free there is no shell
             structure, and with no calibration the ladder has no units. C021
             adds that even granting both, the dyadic ladder is refuted at up to
             6.3e9 sigma -- so this row would need a NEW ladder, not a
             calibration of the banked one.

    S_obs    A posable growth law (R230 found two branches differing 346-fold)
             and a rendering map. Neither exists.

  AND THE BASE RATE GOVERNS ALL FIVE.  Every one of these unblocking conditions
  is 'supply a rendering map' in some costume, and R224 records that gate at
  TWELVE INVOCATIONS AND ZERO SUPPLIED MAPS. Nobody has ever passed it. R224's
  own reading is the one to carry: a gate that has never opened is operationally
  indistinguishable from a wall -- and the corpus has NO CALIBRATION FOR WHAT
  PASSING WOULD EVEN LOOK LIKE.

  WHICH MAKES THE HIGHEST-VALUE NEXT TARGET NOT A CONSTANT AT ALL, but R224's
  own unactioned recommendation: write down what a supplied rendering map WOULD
  contain -- one worked hypothetical, for any quantity. That is the corpus's
  largest self-declared hole, no C-round has touched it, and until it exists
  every row above is blocked on a standard nobody can state.""")
    led("E", "every unblocking condition reduces to 'supply a rendering map', a gate at "
             "12 invocations / 0 passes; the highest-value next target is R224's "
             "unactioned recommendation -- one worked hypothetical of what a supplied "
             "map would contain")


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
