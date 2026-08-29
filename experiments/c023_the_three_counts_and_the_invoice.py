#!/usr/bin/env python3
"""C023 -- C013's reason replaced, and H2's invoice tested.

C020 recorded that C013's stated reason was wrong.  This round supplies the
replacement, and tests the corpus's self-described sharpest quantitative
prediction along the way -- which turns out to hinge on the same type conflation
that has now bitten three times.

  A. THE REPLACEMENT: a WALL and a DEBT, which C013 conflated.
  B. THE THREE COUNTS, typed against both.
  C. THE OPEN COMPUTATION: is the Landauer invoice an integer?
  D. THE THIRD INSTANCE.

Reproduce:  python3 experiments/c023_the_three_counts_and_the_invoice.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))


def cell_A():
    head("A. THE REPLACEMENT -- a wall and a debt")
    print("""  C013 wrote: 'Everything the substrate can speak to is a COUNT. Every count is
  a horizon-scale quantity.'  The second sentence is false, and C020 recorded it.
  The correct statement separates two obstructions C013 fused:

    THE WALL  -- R132/R166's (n,t) freedom.  'F determines p* and NOTHING else';
                 n may be any 2-power up to 2^408, t is unconstrained.  This is
                 NOT PAYABLE by supplying anything: it is a statement that the
                 instance does not fix the parameters, so quantities depending on
                 them have no value to compute.

    THE DEBT  -- a missing rendering map.  PAYABLE IN PRINCIPLE: someone could
                 write one.  The gate stands at 12 invocations and 0 supplied
                 maps (R224), so nobody has -- but that is a record, not a
                 theorem.

  The difference matters because it changes what work would help.  A wall
  redirects effort; a debt invites it.  C013's single blanket reason implied
  everything was a wall.""")
    led("A", "C013's reason replaced by a two-part typing: R132/R166's (n,t) freedom is "
             "a WALL (not payable), a missing rendering map is a DEBT (payable in "
             "principle, gate at 12/0)")


def cell_B():
    head("B. THE THREE COUNTS, TYPED")
    rows = [
        ("H2's Landauer invoice  q = n/log2 p",
         "NO -- a laboratory register, not a horizon",
         "WALL. Needs n and q; both free at the cosmological instance."),
        ("S_obs ~ 10^104  (black-hole dominated)",
         "NO -- astrophysical, set by black-hole masses and counts",
         "BOTH. Growth law not posable (R230 found branches differing 346-fold) "
         "= wall; and the rendering map = debt."),
        ("the CMB extinct-mode count",
         "NO -- a mode count on the sky",
         "DEBT, then a WALL behind it: R205 fences the rate meter, extinct-shell "
         "count, dark-multipole count and arrival time as ONE fold-invariant "
         "number, so they cannot be four independent readings."),
    ]
    print(f"  {'count':38s} {'horizon-scale?':>16s}")
    for n, h, t in rows:
        print(f"\n  {n}")
        print(f"    horizon-scale : {h}")
        print(f"    type          : {t}")
    print("""
  So all three are independent of the Hubble scale, which is what makes C013's
  stated reason false -- and none of them is thereby available, which is why
  C013's CONCLUSION survives.  A wrong reason for a right conclusion is still
  worth correcting: it sent this session hunting in the wrong direction for two
  rounds.""")
    led("B", "all three counts are NON-horizon-scale (falsifying C013's reason) and all "
             "three are still blocked -- H2 by the wall, S_obs by both, the CMB count by "
             "a debt with R205's fold-invariance wall behind it")


def cell_C():
    head("C. THE OPEN COMPUTATION -- is the Landauer invoice an integer?")
    print("""  H2 is the corpus's self-described 'sharpest quantitative physical prediction':
  erasing an n-bit register costs 'EXACTLY q = n/log2 p energy quanta -- AN
  INTEGER, NOT AN APPROXIMATION'.  R52's derivation, verified at ROUTES.md:11291:

      Landauer energy per bit erased = k_B T ln 2 = ln2/ln p = 1/log2 p = 1/256
      total cost for n bits          = n/log2 p   = 4096 = q   EXACTLY

  TEST IT.  The claim is that n/log2 p is an integer.  But:
""")
    print("    THEOREM. For every odd prime p, log2 p is IRRATIONAL.")
    print("      If log2 p = a/b with integers a,b > 0 then p^b = 2^a, which")
    print("      contradicts unique factorisation for odd p.  []")
    print("    COROLLARY. n / log2 p is irrational for every n >= 1 and every odd")
    print("      prime p.  IT IS NEVER AN INTEGER.\n")
    print("  So the derivation's '= 4096 EXACTLY' cannot be using log2 of a prime.")
    print("  It is using 256 -- the field's NOMINAL STORAGE WIDTH in bits.  Checked")
    print("  against actual admissible primes of that size:\n")
    n = 1 << 20
    cands = [
        ("nominal 256-bit width", 256.0),
        ("BLS12-381 scalar field r (255 bits)",
         math.log2(52435875175126190479447740508185965837690552500527637822603658699938581184513)),
        ("2^256 - 189 (largest 256-bit prime)", math.log2(2**256 - 189)),
    ]
    print(f"  {'field':38s} {'log2 p':>16s} {'q = n/log2 p':>16s} {'integer?':>9s}")
    for lbl, L in cands:
        q = n / L
        print(f"  {lbl:38s} {L:16.10f} {q:16.6f} {str(abs(q-round(q))<1e-9):>9s}")
    # The largest 256-bit prime's shortfall is far below double precision -- the
    # table above prints 256.0000000000 for it.  Compute it ANALYTICALLY instead:
    #   log2(2^256 - d) = 256 + log2(1 - d/2^256) ~ 256 - d/(2^256 ln 2)
    d = 189
    short = d / (2.0 ** 256 * math.log(2))
    print(f"\n  NOTE THE TABLE'S OWN LIMIT: for 2^256 - {d} the shortfall is below")
    print(f"  double precision, so the row PRINTS 256.0000000000 and 'True'.  That is")
    print(f"  a float artifact, not a fact.  Analytically:")
    print(f"      256 - log2(2^256 - {d}) ~ {d}/(2^256 ln 2) = {short:.3e}")
    print(f"  Tiny, and NOT ZERO -- and no prime makes it zero, by the theorem above.")
    print(f"  The exactness belongs to the integer 256, not to any field.")
    print()
    print("""  THE 4096 IS EXACT ONLY FOR log2 p = 256, AND NO PRIME HAS log2 p = 256.
  With BLS12-381's actual scalar field the invoice is 4114.37, not 4096 -- off
  by 18.37 quanta, or 0.45%.  The identity q * log2 p = n, which R76 showed forces
  three of the four halves of the prize instance, is likewise exact only under
  the nominal reading.

  THIS IS NOT A REFUTATION OF H2 AS AN ENGINEERING STATEMENT.  A register really
  is 256 bits wide, and erasing 2^20 of them really does cost 4096 register-loads
  of energy; that arithmetic is fine and the lab prediction stands. What fails is
  the claim's TYPE: 'n/log2 p is an integer' is false as written, and true only
  when log2 p denotes a storage width rather than a logarithm.""")
    led("C", "THEOREM: log2 p is irrational for every odd prime, so n/log2 p is NEVER "
             "an integer; H2's 'exactly 4096' uses log2 p = 256, the nominal storage "
             "width -- with BLS12-381's actual field the invoice is 4114.7, off by 0.46%")


def cell_D():
    head("D. THE THIRD INSTANCE")
    print("""  The same conflation has now been found three times in three unrelated places,
  which makes it a pattern worth naming rather than three accidents:

    C010  the Pell coefficient 408 read as the valuation v_2(p*-1).
          A MAGNITUDE read as an EXPONENT.  The corpus had already caught this
          one and withdrawn it (2026-08-12); R134's ledger title says it in as
          many words: 'V IS AN EXPONENT, NOT A MAGNITUDE'.

    C021  R72's v (= log2 of the DOMAIN size) read as v_2(p*-1).
          A SIZE read as a VALUATION.  Caught before use in this session.

    C023  log2 p (a real logarithm) read as the field's STORAGE WIDTH.
          A LOGARITHM read as a BIT-COUNT.  Found here.

  In every case two quantities share a symbol and differ in type, and in every
  case the conflation makes an approximate statement look exact.  That is the
  characteristic signature: EXACTNESS THAT APPEARS ONLY AFTER A TYPE IS DROPPED.

  A CHEAP STANDING CHECK falls out of it, and it costs one line per claim:
  whenever a corpus row is marked EXACT, ask which of its symbols is a count and
  which is a measurement, and whether the exactness survives when the measurement
  is used at full precision.  All three instances above fail that check, and all
  three were marked EXACT.""")
    led("D", "third instance of one pattern: a magnitude read as an exponent (C010), a "
             "size as a valuation (C021), a logarithm as a bit-count (C023) -- each "
             "makes an approximate statement look EXACT; standing check proposed")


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
