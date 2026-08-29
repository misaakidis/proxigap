#!/usr/bin/env python3
"""C013 -- eta_B's offset: the derivation attempted, why it FAILS, and the
obstruction that says C012's single determination is the MAXIMUM, not a shortfall.

C012 named eta_B as the best candidate for a second determination.  That
recommendation was WRONG, and the corpus says so twice over.  Attempting the
derivation properly turns up an obstruction that is more valuable than the
derivation would have been.

  A. THE ATTEMPT.  What eta_B would need, and the two independent reasons the
     crystal cannot supply it.
  B. THE MAGNITUDE TEST.  Even granting the mechanism, it gives the wrong answer
     by construction -- and in the wrong DIRECTION.
  C. THE OBSTRUCTION.  Enumerate every candidate second observable and classify
     it on two axes.  The intersection is empty, and the reason is structural.
  D. CONSEQUENCE.  What this means for C012, and for the paper.

Reproduce:  python3 experiments/c013_eta_B_and_the_one_determination_bound.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

ETA_B, ETA_B_U = 6.129e-10, 0.038e-10
V = 408


# =============================================================== A
def cell_A():
    head("A. THE ATTEMPT -- what eta_B needs, and why it cannot have it")
    print("""  TO SERVE AS A SECOND DETERMINATION, eta_B needs the same two things S_dS
  has: a DERIVED dressing A and a DERIVED integer fold-offset k, such that
  eta_B = A * 2^-(v-k) with v the depth.  Then v drops out of the measurement
  and can be compared with C012's 408.

  REASON 1 THE CRYSTAL CANNOT SUPPLY THEM: THERE ARE NO BARYONS.
  R50.1 removed the fermions, and ROUTES carries the consequence verbatim --
  'with no fermions there are no quarks', 'the model has no fermions'.  eta_B is
  a BARYON-to-photon ratio.  A quantity whose numerator has no in-model referent
  cannot have an in-model dressing or offset.  This is the same failure mode as
  G, where R147 withdrew the gravity noun: not 'we have not derived it yet' but
  'the noun is not in the theory'.

  REASON 2, AND IT IS THE SHARPER ONE: THE MECHANISM EXISTS AND IS MAXIMAL.
  notes/misfits_reattachment.md attaches matter-antimatter asymmetry to the fold
  rather than to interactions, and states the result exactly:

     'the arrow is MAXIMALLY parity-asymmetric by theorem -- the fold annihilates
      the odd modes and keeps the even ones ... The crystal does not need
      baryogenesis dynamics: the asymmetry is the arrow's own selection, done at
      every step, AT MAXIMAL STRENGTH.'

  So the crystal DOES have a parity-asymmetry mechanism, and C005 Theorem A
  gives its strength exactly: the fold's kernel is {+-1}, the odd sector is
  annihilated ENTIRELY.  The asymmetry is 1.  Not small -- total.
""")
    led("A", "eta_B has no in-model referent (R50.1: no fermions, hence no baryons) "
             "and the one mechanism the corpus offers is MAXIMAL by theorem, not tunable")


# =============================================================== B
def cell_B():
    head("B. THE MAGNITUDE TEST -- the mechanism gives the wrong answer, and the")
    print("   wrong DIRECTION\n")
    obs = ETA_B
    print(f"  observed baryon asymmetry     eta_B = {obs:.4e}  +- {ETA_B_U:.1e}")
    print(f"                          log2(1/eta_B) = {math.log2(1/obs):.4f}"
          f"  +- {(ETA_B_U/obs)/math.log(2):.4f}")
    print(f"  crystal's fold asymmetry             = 1.0000e+00  (exact, C005 Thm A:")
    print(f"                                          |ker| = 2, odd sector annihilated)")
    print(f"\n  DISCREPANCY = {math.log2(1/obs):.1f} bits, i.e. a factor of {1/obs:.2e}.")
    print()
    print("  AND NOTE THE DIRECTION, which is what makes this fatal rather than")
    print("  merely unfitted.  Observation needs a TINY asymmetry: almost all")
    print("  matter and antimatter annihilated, and about one baryon in 1.6 billion")
    print("  survived.  The crystal's fold gives a TOTAL asymmetry: the odd sector")
    print("  is annihilated completely, every step, with nothing left over.  The")
    print("  mechanism does not merely have the wrong value -- it has the wrong")
    print("  SHAPE.  There is no small parameter anywhere in the fold to tune.")
    print()
    print("  FOR COMPLETENESS, the pure-2-power test, which also fails:")
    k = math.log2(1 / obs)
    s = (ETA_B_U / obs) / math.log(2)
    for cand in (30, 31):
        print(f"    eta_B = 2^-{cand}?  |{k:.4f} - {cand}| = {abs(k-cand):.4f} bits"
              f" = {abs(k-cand)/s:.0f} sigma  -> excluded")
    print("  So eta_B is not a power of two either, decisively.  Every route is shut.")
    led("B", f"the fold's parity asymmetry is exactly 1; eta_B is {math.log2(1/obs):.0f} "
             f"bits smaller, and the mechanism has the wrong SHAPE (total vs tiny) with "
             f"no small parameter to tune; eta_B is also not a 2-power (44-67 sigma)")


# =============================================================== C
def cell_C():
    head("C. THE OBSTRUCTION -- is there ANY second determination?")
    print("""  The eta_B failure is not bad luck.  Classify every candidate on two axes:

    SPEAKABLE  -- does the substrate have a mechanism producing this quantity?
                  R54 banked that the substrate 'fixes structure, never values';
                  its only dimensionless outputs are COUNTS (2^v and ratios).
    INDEPENDENT -- is it independent of the Hubble scale in Planck units, i.e.
                  does it carry information S_dS does not already carry?
""")
    rows = [
        ("S_dS  (de Sitter entropy)",      True,  False, "a count -- but = f(H_0, Omega_L)"),
        ("R_H / l_P",                      True,  False, "the same number, square-rooted"),
        ("t_0 / t_P",                      True,  False, "LambdaCDM ties t_0 H_0 = 0.954"),
        ("r_ph / l_P",                     True,  False, "same scale, different integral"),
        ("1 / (Lambda l_P^2)",             True,  False, "S_dS up to 3 pi"),
        ("N_Planck-cells in horizon",      True,  False, "S_dS^{3/2}, same number"),
        ("eta_B",                          False, True,  "no baryons (R50.1); mechanism maximal"),
        ("m_p / m_e",                      False, True,  "no fermions (R50.1)"),
        ("alpha^-1",                       False, True,  "no couplings (R40/R54); and it runs"),
        ("T_CMB / T_Planck",               False, True,  "thermal history = Layer 1, not substrate"),
        ("Omega_b, Omega_c",               False, True,  "matter content = Layer 1"),
        ("n_s, A_s",                       False, True,  "inflation, whose motivation the model dissolves"),
        ("G  (in Planck-free form)",       False, True,  "R147 withdrew the gravity noun"),
    ]
    print(f"  {'observable':30s} {'speakable':>10s} {'independent':>12s}  why")
    both = []
    for n, sp, ind, why in rows:
        if sp and ind:
            both.append(n)
        print(f"  {n:30s} {str(sp):>10s} {str(ind):>12s}  {why}")
    print(f"\n  OBSERVABLES THAT ARE BOTH: {both if both else 'NONE'}")
    print()
    print("""  THE PATTERN IS EXACT AND IT HAS A REASON.

    Everything the substrate can speak to is a COUNT.
    Every count is a horizon-scale quantity.
    Every horizon-scale quantity is a function of ONE number -- the Hubble
      scale in Planck units.
    Therefore all speakable observables carry ONE number between them.

    And everything independent of that number -- particle content, couplings,
    thermal history, matter fractions -- is Layer 1, the dressing, which R50,
    R40/R54 and R147 each independently confirm the substrate does not reach.

  SO: THE CRYSTAL ADMITS AT MOST ONE DETERMINATION OF ITS DEPTH, EVER.""")
    print()
    print("  This is an OBSTRUCTION ARGUMENT, not a theorem, and its load-bearing")
    print("  premise is R54's banked 'fixes structure, never values'.  What would")
    print("  break it: a substrate mechanism that produces a VALUE rather than a")
    print("  count.  R54 says there is none, and the four rounds of this track that")
    print("  went looking (C002, C003, C006, C013) each came back empty.")
    led("C", "speakable AND independent = EMPTY -- all substrate-speakable observables "
             "are counts, all counts are the Hubble scale, and everything independent "
             "of it is Layer 1; the crystal admits at most ONE determination, ever")


# =============================================================== D
def cell_D():
    head("D. CONSEQUENCE -- for C012, and for the paper")
    print("""  FOR C012.  Its result stands unchanged and its caveat changes meaning.
  The chain still gives v = 407.9815 +- 0.0214, still selects the integer 408
  uniquely at 0.86 sigma with neighbours excluded at 46 sigma, and still survives
  both sides of the Hubble tension and factor-of-two errors in every input.  What
  changes is the closing sentence.  C012 said a second determination 'does not
  exist yet'.  The correct statement is:

      A SECOND DETERMINATION DOES NOT EXIST, AND CANNOT.

  That is worse in one way and better in another.  Worse: the identification of
  S_dS with the crystal's state count can never be confirmed from inside the
  theory, so it stays an assumption permanently rather than provisionally.
  Better: 'one determination' stops being a shortfall that further work might
  fix, and becomes a stated structural limit -- which is a claim one can defend,
  where an open promissory note is not.

  FOR THE PAPER.  This sharpens C011's hint guidance rather than changing it.
  The defensible package is:
    * the FUNCTION F, with the multiplier forced up to a minimality tie-break
      (C007), and the depth named as the instance's one free input (R131);
    * the CHAIN of C012, presented as what it is -- a parameter-free computation
      from established SI that selects the integer 408 uniquely and robustly;
    * and this bound, stated openly: the theory admits one such determination
      and no more, so the chain is a consistency result and not a confirmation.

  Saying the bound out loud is stronger than leaving it implicit.  A referee who
  finds it themselves reads it as a gap; a paper that states it reads as one that
  knows its own limits.

  AND THE CORRECTION I OWE.  C012 cell F recommended eta_B specifically, on the
  grounds that baryogenesis is independent of expansion history.  That is true
  and irrelevant: independence was never the binding constraint -- SPEAKABILITY
  was, and eta_B fails it twice (no baryons; and the one mechanism is maximal).
  I had the axes and only checked one of them.""")
    led("D", "C012's result stands; its caveat upgrades from 'no second determination "
             "yet' to 'and there cannot be one' -- a defensible structural limit rather "
             "than an open promissory note; the eta_B recommendation is withdrawn")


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
