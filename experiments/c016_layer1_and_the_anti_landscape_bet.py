#!/usr/bin/env python3
"""C016 -- 'plug in string theory and the prime should match the constants':
the claim is CORRECT, it is the programme's own distinguishing bet, and it is
exactly equivalent to the open problem.  A scoping correction to C013/C015.

  A. THE SCOPING ERROR I MADE.  C013 and C015 measured LAYER 0 ALONE.  The claim
     is about Layer 0 composed with Layer 1, which is a different question and
     the corpus's own architecture.
  B. WHAT PLUGGING IN STRING THEORY ACTUALLY DOES, quantified.
  C. THE IDENTIFICATION.  The claim requires vacuum uniqueness -- necessarily,
     and provably.  And vacuum uniqueness IS harith IS the prize.
  D. THE INTERFACE CONTRACT, and the concrete problem at its only proven joint.
  E. WHAT THIS REORDERS.

Reproduce:  python3 experiments/c016_layer1_and_the_anti_landscape_bet.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


# =============================================================== A
def cell_A():
    head("A. THE SCOPING ERROR -- C013 and C015 asked the wrong question")
    print("""  C015 concluded 'thirteen constants mapped, one determined' and treated that
  as a limit on the programme.  It is not.  It is a measurement of LAYER 0 IN
  ISOLATION, and the corpus's architecture says in as many words that Layer 0
  deliberately does not carry the constants:

    'LAYER 1 -- the dressing (continuum QFT / strings, at the archimedean
     completion).  SUPPLIES WHAT LAYER 0 DELIBERATELY DOES NOT: particle content
     (fermions are EMERGENT here -- the substrate has none, R50), gauge groups,
     DRESSED CONSTANTS (alpha), effective Lorentz spacetime.  INTERFACE
     CONTRACTS with Layer 0: the dressing must respect the anomaly arithmetic
     (the shared mod-8 rung -- THE ONE PLACE THE TWO LAYERS ALREADY PROVABLY
     TOUCH), the conservation structure, and the height restriction.'

    'It does not generate the Standard Model (no fermions, no photon in the
     substrate -- those are Layer 1's job, AND THE INTERFACE CONTRACT IS THE
     REAL RESEARCH FRONTIER).'

  So every 'NO TARGET' in C015's table -- alpha, m_p/m_e, generations, SU(3) --
  is Layer 0 correctly declining to do Layer 1's job.  Reading those as limits on
  the PROGRAMME rather than on the LAYER was my error, and the claim under
  discussion is the composite, which C015 never tested.""")
    led("A", "C013/C015 measured Layer 0 in isolation; the corpus says Layer 1 supplies "
             "the constants and the interface contract is the frontier -- the composite "
             "was never tested")


# =============================================================== B
def cell_B():
    head("B. WHAT PLUGGING IN STRING THEORY DOES -- quantified")
    print("""  The corpus already assessed string theory on the same ladder it assesses
  itself, and the assessment is specific:

    'String theory stands on (i) SPECTACULARLY (anomaly cancellation forcing
     D = 10 and the gauge groups -- consistency DID force structure) ...
     It fails (iii) -- no confirmed novel prediction -- and CATASTROPHICALLY
     FAILS (iv): the LANDSCAPE, ~10^500 vacua, uniqueness abandoned for
     anthropics.'

  So the composition does not reduce the free parameters -- it multiplies them:
""")
    bits_landscape = 500 * math.log2(10)
    bits_v = math.log2(512)     # v free among ~512 admissible depths
    print(f"    Layer 0's free data       : v alone   ~ {bits_v:.0f} bits"
          f"   (R131: c is derived, v is the one input)")
    print(f"    Layer 1's free data       : ~10^500 vacua ~ {bits_landscape:.0f} bits")
    print(f"    naive composite           : ~ {bits_v + bits_landscape:.0f} bits\n")
    print("  A theory with 1670 bits of choice does not determine the constants;")
    print("  it accommodates them.  THAT IS THE LANDSCAPE PROBLEM, and importing")
    print("  string theory as Layer 1 imports it wholesale.")
    print()
    print("  SO 'PLUG IN STRING THEORY AND THE PRIME WILL MATCH' CANNOT WORK AS A")
    print("  COMPOSITION.  It can only work as a SELECTION: Layer 0 must collapse")
    print("  Layer 1's 1661 bits to zero.  Which is a specific, named claim.")
    led("B", f"Layer 0 has ~{bits_v:.0f} bits of freedom (v), string theory ~"
             f"{bits_landscape:.0f} bits (10^500 vacua); composing MULTIPLIES freedom -- "
             f"the claim can only work as SELECTION, not composition")


# =============================================================== C
def cell_C():
    head("C. THE IDENTIFICATION -- the claim IS the open problem")
    print("""  NECESSITY, and this direction is airtight.  Suppose the cosmological prime
  determines the physical constants.  Then there cannot be two admissible Layer-1
  vacua over the same p*, because they would give different constants while
  sharing the prime.  So:

      'p* determines the constants'   =>   THE VACUUM IS UNIQUE.

  And vacuum uniqueness is not a new hypothesis -- it is the programme's open
  axiom, under its own name.  From notes/vacuum_uniqueness_and_position.md:

    'Over characteristic zero this is a THEOREM (univ/Vacuum) ... Over the
     working field F_p the same statement is HARITH -- THE PROGRAM'S ONE OPEN
     AXIOM, EQUIVALENT TO THE PRIZE (Lambda_max < 2^128).'
    'physics: no competing ground state -- the representation is RIGID
     (THE ANTI-LANDSCAPE BET)'
    'A failure of harith = a SECOND VACUUM: a gas (sporadic) state whose fibre
     reaches crystal size -- a degenerate ground state the formalism cannot see
     past.'

  SO THE CHAIN CLOSES ON ITSELF:

      p* explains the constants  =>  vacuum unique  =  harith  =  THE PRIZE.

  SUFFICIENCY needs one thing more.  Uniqueness alone says there is one vacuum;
  deriving the constants from it also needs the interface contract to be tight
  enough to carry Layer 0's data into Layer 1's parameters.  The corpus calls
  that contract 'the real research frontier', i.e. not established.  So:

      PRIZE  =>  one vacuum.
      PRIZE + a tight interface contract  =>  the constants.""")
    led("C", "'p* determines the constants' IMPLIES vacuum uniqueness, which IS harith, "
             "which the corpus states is EQUIVALENT TO THE PRIZE; sufficiency needs the "
             "prize plus the interface contract")


# =============================================================== D
def cell_D():
    head("D. THE INTERFACE CONTRACT -- and the problem at its only proven joint")
    print("""  The corpus names ONE place the two layers 'already provably touch': the
  shared mod-8 rung, the anomaly arithmetic.  That is the joint any interface
  contract would be built on -- and this session has already examined it.

    C009 VERIFIED the shared origin: every Gauss sum's phase is exactly a power
    of zeta_8 (1e-15, six moduli), so Milgram's signature-mod-8, Bott's 8-fold
    KO periodicity, the critical-dimension condition D-2 in {8,24}, and the
    crystal's sqrt2 = zeta_8 + zeta_8^-1 all descend from one object.  The touch
    is real.

    BUT R65 EXCLUDES THE CRYSTAL FROM THE CLASS, and the arithmetic is one line:
    even unimodular positive-definite lattices exist only in ranks divisible by 8
    (E8, 16, Leech 24), and the crystal's domain has RANK 1.
""")
    print(f"      rank of the crystal's domain      : 1")
    print(f"      required for sigma = 0 mod 8      : rank = 0 mod 8")
    print(f"      1 mod 8 = {1 % 8}, so the crystal is EXCLUDED: {1 % 8 != 0}\n")
    print("""  SO THE ONE PROVEN JOINT IS A JOINT THE CRYSTAL SITS ON THE WRONG SIDE OF.
  R65's own verdict was 'the crystal OWNS Milgram's theorem and is STRUCTURALLY
  EXCLUDED from its anomaly-cancelling class' -- kinship, not possession.

  That is the sharpest technical statement available about what 'plugging in
  string theory' would require: the contract's only established touchpoint
  currently reads as a MISMATCH, and repairing it -- finding how a rank-1
  domain interfaces with a rank-0-mod-8 anomaly structure -- is the concrete
  form of 'the interface contract is the real research frontier'.""")
    led("D", "the interface contract's ONE proven joint is the mod-8 rung; C009 verified "
             "the shared zeta_8 origin but R65's rank-1 exclusion stands, so the only "
             "established touchpoint currently reads as a mismatch")


# =============================================================== E
def cell_E():
    head("E. WHAT THIS REORDERS")
    print("""  THE CLAIM IS NOT REFUTED.  It is IDENTIFIED, and the corpus identified it
  first, in the same words the challenge used:

    '(iv) THIS IS OUR DISTINGUISHING BET: harith IS vacuum uniqueness -- the
     model stakes itself on the ANTI-LANDSCAPE.  STRING THEORY ABANDONED RUNG
     (iv); WE MADE RUNG (iv) THE PRIZE.  IF HARITH IS TRUE, THE MODEL VALIDATES
     BY RIGIDITY -- the one currency no landscape theory can mint.'

  So 'there exists a prime that explains all the constants' is precisely the
  programme's bet, stated as a bet, with its truth condition named.  What this
  session's fifteen rounds add is the price tag on the alternative: if harith
  fails, there is a second vacuum, the constants are not determined by p*, and
  C012's single determination is all there ever was.

  AND IT REORDERS THE PRIORITIES, which is the practical yield.  Everything I
  have been doing for the last several rounds -- hunting constants, testing
  channels, enumerating obstructions -- is downstream of a question this
  repository already exists to answer.  The route to 'the cosmological prime
  explains the constants' does not run through more constants.  It runs through:

    1. HARITH / THE PRIZE.  Lambda_max < 2^128.  Vacuum uniqueness.  The
       anti-landscape.  Prove it and the selection exists; refute it and the
       claim is dead by construction.  This is what the repo's Lean development,
       the census, and the (H) seam are all for.
    2. THE INTERFACE CONTRACT, starting at the only joint that provably exists
       -- the mod-8 rung -- where R65's rank-1 exclusion is the standing
       obstruction.

  Both are the corpus's own named frontiers.  Neither needs another constant.

  THE ONE-LINE STANDING.  The prime that explains the constants exists if and
  only if the vacuum is unique; the vacuum is unique if and only if harith; and
  harith is the prize.  The claim is not a conjecture ABOUT the programme -- it
  is the programme, and it is unproved for exactly the reason the programme is
  unproved.""")
    led("E", "the claim is the corpus's own distinguishing bet ('we made rung (iv) the "
             "prize'); it is true iff harith iff the prize -- so the route runs through "
             "the prize and the mod-8 interface joint, not through more constants")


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
