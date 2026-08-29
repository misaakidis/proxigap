#!/usr/bin/env python3
"""C015 -- THE MAPPING TABLE: pick any constant, find its corpus mapping, find
the crystal quantity.  Done systematically, and it tests the hole in C013.

C013 asked whether any observable is 'speakable and independent' and concluded
none is.  But it only ever tested ONE crystal-side target: the depth v.  The
crystal determines TWO numbers -- v and the multiplier c, hence log2 p -- so the
obstruction was under-tested.  This round tests both targets, for every major
constant, with the corpus's own verdict cited for each.

  A. THE TARGET SET.  What is actually determined at the cosmological instance,
     and it is a shorter list than the corpus's constants pool suggests.
  B. THE MAPPING TABLE.  Constant -> corpus mapping -> crystal quantity -> verdict.
  C. THE c CHANNEL -- the one C013 missed.  Three physical 3s, tested.
  D. VERDICT, and what the best case would actually have bought.

Reproduce:  python3 experiments/c015_the_constant_mapping_table.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

V, C_MULT = 408, 3
PSTAR = C_MULT * (1 << V) + 1


# =============================================================== A
def cell_A():
    head("A. THE TARGET SET -- what the cosmological instance actually determines")
    print("""  The corpus's constants pool is (n, q, D, B, d_0, log2 p, budget, (B-1)/2,
  10.5, c, 16, 2^128).  Most of it is UNAVAILABLE at the cosmological instance,
  and the corpus says so twice, in its own words:

    R132 / reasoner #6's handoff: 'There is no banked (n,t) for the cosmological
    instance, and there cannot be one from F alone.  F DETERMINES p* AND NOTHING
    ELSE.  Admissibility requires only n | p* - 1 = 3*2^408, so n may be ANY
    2-power up to 2^408, and t is unconstrained beyond 2t <= n.'

    R166: '(n,t) does not exist at the cosmological instance, SO THERE IS NO D
    AND NO RATE.'
""")
    print(f"  {'crystal quantity':22s} {'status at the cosmological instance':44s}")
    for n, s in [
        ("v  (tower depth)",      "DETERMINED = 408  -- from p*"),
        ("c  (odd part)",         "DETERMINED = 3    -- from p*"),
        ("log2 p",                f"DETERMINED = {V + math.log2(C_MULT):.3f} = v + log2 c"),
        ("n  (domain size)",      "FREE -- any 2-power up to 2^408 (~408 choices)"),
        ("t  (weight)",           "FREE -- unconstrained beyond 2t <= n"),
        ("q  (rate parameter)",   "FREE -- needs n"),
        ("D, B, d_0, budget",     "FREE -- all need (n,t)"),
        ("the rate",              "DOES NOT EXIST -- R166, explicitly"),
    ]:
        print(f"  {n:22s} {s}")
    print()
    print("  SO THE ENTIRE MAPPING QUESTION REDUCES TO ONE LINE:")
    print("      does any physical constant reach v, or reach c?")
    print("  Nothing else is evaluable, so nothing else can be a determination --")
    print("  which is why the corpus's sharpest quantitative prediction (H2, the")
    print("  exact Landauer invoice q = n/log2 p) CANNOT be evaluated here: it")
    print("  needs n and q, and both are free.")
    led("A", "at the cosmological instance ONLY p* is determined, hence only v and c; "
             "n, t, q, D, B and the rate are all free (R132/R166) -- so the mapping "
             "question reduces to: does any constant reach v or c?")


# =============================================================== B
def cell_B():
    head("B. THE MAPPING TABLE -- every major constant, mapped")
    rows = [
        # constant, corpus mapping, crystal quantity, verdict
        ("c, h, e, k_B, N_A", "unit conventions; c and e^{ipi} are the archimedean "
         "rendering (R129: 2 is the crystal's base, e the rendering's)",
         "none -- exact by SI", "NO TARGET (C002: zero information)"),
        ("ln 2 in Landauer", "THE EXCHANGE RATE between crystal and rendering "
         "(R129); the fold is Landauer-priced at every step",
         "a MECHANISM constant", "EXPLAINED but carries no p: any bit-based "
         "theory gives ln 2, so zero discriminating power"),
        ("Lambda / S_dS", "the holographic state count; capacity = agreement + "
         "loss (R120)", "2^(v-1)  -- reaches v", "*** THE ONE CHANNEL ***"),
        ("G", "R147 WITHDREW the gravity noun", "none", "NO TARGET"),
        ("alpha^-1", "R50/R54: alpha is NOT fundamental; Layer-1 dressed, and "
         "it runs", "none", "NO TARGET"),
        ("m_p/m_e, mass ratios", "the shell spectrum m_r ~ 2^{v_2(r)} -- but "
         "R50.1 removed the fermions, so ROUTES records 'the mass ladder' as a "
         "theorem WITH NO MEASURED PARTNER", "would reach v, if it existed",
         "NO TARGET -- no fermions"),
        ("eta_B", "the fold's parity selection -- and it is MAXIMAL by theorem "
         "(C013)", "asymmetry = 1, not 6e-10", "NO TARGET -- wrong shape"),
        ("sin^2 theta_W", "runs; no couplings in the substrate (R40/R54)",
         "none", "NO TARGET"),
        ("T_CMB", "thermal history = Layer 1", "none", "NO TARGET"),
        ("D - 2 in {8, 24}", "the mod-8 anomaly arithmetic -- SAME ORIGIN as the "
         "crystal's zeta_8 (C009, Gauss sums verified)", "the modulus 8, not v",
         "NO TARGET -- and R65 excludes the crystal from the class (rank 1)"),
        ("d = 3 (spatial)", "R267: spatial dimensionality is NOT POSABLE in-model; "
         "R274: the three d-linear exponents all inherit d from the OBSERVED "
         "universe", "would reach c, if posable", "NO TARGET -- priced ZERO"),
        ("N_generations = 3", "no fermions (R50.1)", "would reach c", "NO TARGET"),
        ("SU(3) colour", "R133's ADE placement: the abelian machinery is "
         "A-type-specific; nonabelian is OUTSIDE (G,R,H) as axiomatised",
         "would reach c", "NO TARGET -- outside the axioms"),
    ]
    for con, mapping, crystal, verdict in rows:
        print(f"\n  {con}")
        print(f"     corpus mapping : {mapping}")
        print(f"     crystal side   : {crystal}")
        print(f"     VERDICT        : {verdict}")
    print()
    hits = [r for r in rows if "THE ONE CHANNEL" in r[3]]
    print(f"  CONSTANTS REACHING AN EVALUABLE CRYSTAL QUANTITY: {len(hits)}")
    print(f"    {[h[0] for h in hits]}")
    led("B", f"of 13 constant families exactly ONE reaches an evaluable crystal "
             f"quantity (Lambda/S_dS -> v); every other is blocked by a NAMED banked "
             f"verdict -- R147, R50.1, R40/R54, R65, R267/R274, R133")


# =============================================================== C
def cell_C():
    head("C. THE c CHANNEL -- the target C013 never tested")
    print(f"""  The crystal's second determined number is the odd part c = {C_MULT}, i.e.
  mu_3 < F_p*^x: the field contains primitive cube roots of unity.  The corpus
  gives that structure real weight -- Phi_3 is repeatedly named THE TERNARY
  KERNEL, and the condensate is exactly the mu_3-cosets.  So the honest question
  the challenge demands: is there a physical 3 that maps to it?

  THREE CANDIDATES, and each is blocked by a DIFFERENT banked verdict:

   d = 3 SPATIAL DIMENSIONS.  The obvious one, and the corpus already ran it.
     R267: spatial dimensionality is NOT POSABLE in-model.  R274 went further and
     checked the three d-linear rendered exponents (Coulomb d-1, radiation d+1,
     matter-era pacing d/2): all three return d = 3, but ALL THREE INHERIT d FROM
     THE SAME EXTERNAL SOURCE -- the observed universe -- so the agreement is one
     number entering three times, and R167d prices it at ZERO.

   THREE GENERATIONS.  Blocked at the root: R50.1 removed the fermions, so there
     are no generations to count.

   SU(3) COLOUR.  Blocked by the axioms: R133's ADE placement banks that the
     abelian machinery is A-type-specific and that nonabelian content costs
     nonabelian Fourier, placing SU(3) OUTSIDE (G,R,H) as axiomatised.

  SO THE c CHANNEL IS EMPTY TOO -- and it is empty for three independent reasons
  rather than one, which is the pattern this whole track keeps producing.

  AND HERE IS THE PART THAT MATTERS MOST, because it survives even if I am wrong
  about all three: SUPPOSE a physical constant DID determine c = 3.  What would
  it buy?  NOT a second determination of the depth.  C007 proved c is already
  forced from v up to a minimality tie-break -- parity forced, c = 1 forced to
  fail unless v is a 2-power, covering congruences pruning the rest.  A constant
  reaching c would therefore CLOSE C007's tie-break, which is a real and wanted
  result, and would leave the depth exactly where it is.

  The depth has one channel.  It had one channel before this round and it has one
  channel after it, and now the reason is enumerated rather than asserted.""")
    led("C", "the c channel is empty three times over -- d=3 not posable and priced "
             "zero (R267/R274), generations blocked by R50.1, SU(3) outside the axioms "
             "(R133); and even a success there would close C007's tie-break, not "
             "determine the depth")


# =============================================================== D
def cell_D():
    head("D. VERDICT")
    print("""  THE CHALLENGE WAS FAIR AND C013 WAS UNDER-TESTED.  It checked one target
  where there are two.  Testing both, with the corpus's verdict cited for each
  of thirteen constant families, the result is unchanged but now enumerated:

     EXACTLY ONE physical constant reaches an evaluable crystal quantity --
     Lambda, through the de Sitter state count, reaching v.

  Every other constant is blocked, and the blocks are not one excuse repeated.
  They are six distinct banked verdicts, each established for its own reasons
  before this track began: R147 (the gravity noun withdrawn), R50.1 (no
  fermions), R40/R54 (no couplings, alpha not fundamental), R65 (rank 1, excluded
  from the anomaly class), R267/R274 (dimensionality not posable, priced zero),
  R133 (nonabelian outside the axioms).

  WHY A THEORY OF EVERYTHING STILL HAS ONE CHANNEL.  There is no contradiction
  here, and it is worth stating precisely because it looks like one.  The corpus
  positions itself as a CONSTRAINT layer, not a theory of contents -- 'what
  thermodynamics is to engines: not a blueprint for building one, but the
  constraint theory every possible one obeys'.  Carnot's theory covers every
  engine and predicts no engine's horsepower.  A layer that fixes structure and
  never values will map every constant and DETERMINE none of them, which is
  exactly the table above: thirteen constants mapped, one determined.

  SO THE ANSWER TO 'PICK ANY CONSTANT' IS: the mapping exists for most of them,
  and it is genuinely informative -- ln 2 in Landauer is the crystal's exchange
  rate, the mod-8 of the critical dimension is the crystal's own zeta_8, the mass
  ladder is the shell spectrum.  What none of them does is carry a NUMBER back to
  the prime, because the only numbers the instance fixes are v and c, and only
  Lambda reaches either.""")
    led("D", "challenge answered: 13 constant families mapped, exactly ONE (Lambda "
             "-> S_dS -> v) reaches an evaluable quantity; the other twelve blocked by "
             "SIX distinct banked verdicts -- a constraint layer maps everything and "
             "determines nothing, which is the corpus's own self-description")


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
