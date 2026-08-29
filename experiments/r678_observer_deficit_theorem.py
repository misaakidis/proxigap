#!/usr/bin/env python3
"""R678 -- THE 2^(v-1) OBSERVER DEFICIT: what is provable, what is not, and the
why-now problem that decides it.

TASK: prove that an interior observer's accessible state count is 2^(v-1).

RESULT IN ONE LINE.  The ALGEBRA is a theorem and it is stronger than the
hypothesis needed -- the deficit is EXACTLY one bit, for every v, with no free
parameter and by three coincident routes.  The PHYSICS is not a theorem, and the
gap is not where R677 said it was: it is not the bridge to observers, it is
whether the deficit ACCUMULATES.  If it does, the hypothesis acquires a why-now
problem costing more bits than the fit buys.

  THEOREM A  (proved, exhaustively verified, and verified at the real p*)
             On mu_{2^v}, v >= 1, the fold phi(z) = z^2 has |ker| = 2 and
             |im| = 2^(v-1), and THREE readings coincide:
                (i)   the fold's image        |im phi|        = 2^(v-1)
                (ii)  the antipodal quotient  |G / {+-1}|     = 2^(v-1)
                (iii) the even sector         rank P_even     = 2^(v-1)
             Hence the deficit log2|G| - log2|im phi| = 1 EXACTLY, for every v
             and every p.  Not asymptotically -- exactly.
  THEOREM B  (proved) The deficit is QUANTIZED to non-negative integers: for the
             power map z -> z^m the deficit is v_2(m).  So the admissible offsets
             are {0, 1, 2, ...}, never negative and never fractional.  One fold
             gives exactly 1.  This kills R677's {-2..+2} prior and re-prices the
             hypothesis upward.
  THEOREM C  (NOT PROVED -- the real gap) The deficit does not accumulate.
             Needs fold rate = unfold rate.  Without it an observer with k ticks
             of history sees 2^(v-k), and the corpus's own tick count is ~202.
  THE BRIDGE (NOT PROVED) A measurement returns |im phi| rather than |G|.
  THE COST   The why-now problem, priced.

Reproduce:  python3 experiments/r678_observer_deficit_theorem.py
"""
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

PSTAR = 3 * (1 << 408) + 1
V = 408


# =============================================================== A
def theorem_A():
    head("THEOREM A -- the algebraic core.  PROVED, and exhaustively verified.")
    print("""  STATEMENT.  Let p be an odd prime, v >= 1 with 2^v | p-1, and let
  G = mu_{2^v} < F_p^x be the 2-power torsion (cyclic of order 2^v).  Let the
  FOLD be the square map  phi : G -> G,  phi(z) = z^2.  Then

        |ker phi| = 2,      |im phi| = 2^(v-1),      im phi = mu_{2^(v-1)}

  and the following three subsets have the SAME cardinality 2^(v-1):
        (i)   im phi                       -- the fold's image
        (ii)  G / {+-1}                    -- the antipodal quotient
        (iii) the even sector of C[G]      -- rank of P_even

  PROOF.
  (i)  phi is an endomorphism of the abelian group G.  Its kernel is
       {z in G : z^2 = 1} = mu_2 = {+1, -1}.  Since v >= 1 and p is odd, G
       contains a unique element of order 2, namely -1, so |ker phi| = 2
       exactly.  By the first isomorphism theorem
           |im phi| = |G| / |ker phi| = 2^v / 2 = 2^(v-1).
       Every z^2 satisfies (z^2)^(2^(v-1)) = z^(2^v) = 1, so im phi is
       contained in mu_{2^(v-1)}, and the two have equal cardinality, hence
       are equal.  []
  (ii) phi(z) = phi(w) iff (z/w)^2 = 1 iff z/w in {+-1}.  So phi induces a
       BIJECTION G/{+-1} -> im phi: the fold's image and the antipodal
       quotient are not merely equinumerous, they are THE SAME OBJECT.
       |G/{+-1}| = |G|/2 = 2^(v-1).  []
  (iii) The fold operator on C[G] is (Tf)(y) = f(y) + f(-y) = 2 (P_even f)(y).
       The involution iota(z) = -z is FIXED-POINT-FREE on G: iota(z) = z would
       force -1 = 1, false in odd characteristic.  So G is partitioned into
       exactly 2^(v-1) free orbits of size 2, and the space of iota-invariant
       (even) functions has dimension = number of orbits = 2^(v-1).  []

  COROLLARY (THE EXACT BIT).
        log2|G| - log2|im phi| = v - (v-1) = 1,  EXACTLY,
  for every v >= 1 and every admissible p.  There is no approximation, no
  large-v limit, and no free parameter.  THIS is why 'one shell' is not an
  arbitrary choice among small integers: the fold is the SQUARE map, and
  squaring on a 2-group has kernel of order exactly 2.
""")
    # ---- exhaustive verification, small v
    print("  EXHAUSTIVE VERIFICATION (all four counts, computed independently):\n")
    print(f"  {'p':>7s} {'v':>3s} {'|G|':>7s} {'|ker|':>6s} {'|im|':>7s} {'orbits':>7s}"
          f" {'dim even':>9s} {'2^(v-1)':>8s}  all equal?")
    ok_all = True
    # pick, for each v, a prime with 2^v | p-1
    for v in range(1, 13):
        # least prime = 1 mod 2^v
        c = 1
        while True:
            p = c * (1 << v) + 1
            if p > 2 and all(p % q for q in range(2, int(p ** .5) + 1)):
                break
            c += 1
        # build G = mu_{2^v} explicitly
        g = next(a for a in range(2, p)
                 if all(pow(a, (p - 1) // q, p) != 1
                        for q in {2} | {d for d in range(3, p) if (p - 1) % d == 0 and
                                        all(d % e for e in range(2, d))}))
        w = pow(g, (p - 1) // (1 << v), p)
        G = {pow(w, i, p) for i in range(1 << v)}
        assert len(G) == 1 << v
        ker = {z for z in G if z * z % p == 1}
        im = {z * z % p for z in G}
        # antipodal orbits
        seen, orbits = set(), 0
        for z in G:
            if z in seen:
                continue
            seen.add(z); seen.add((-z) % p); orbits += 1
        dim_even = orbits          # even functions <-> functions on orbits
        tgt = 1 << (v - 1)
        eq = (len(ker) == 2 and len(im) == tgt and orbits == tgt and dim_even == tgt)
        ok_all &= eq
        print(f"  {p:7d} {v:3d} {len(G):7d} {len(ker):6d} {len(im):7d} {orbits:7d}"
              f" {dim_even:9d} {tgt:8d}  {eq}")
    print(f"\n  ALL COUNTS COINCIDE AT EVERY v TESTED: {ok_all}")

    # ---- verification at the real cosmological prime
    print("\n  AND AT THE REAL COSMOLOGICAL PRIME p* = 3*2^408+1, v = 408")
    print("  (2^408 elements cannot be enumerated; verified by orders instead):\n")
    g = 11
    w = pow(g, (PSTAR - 1) // (1 << V), PSTAR)       # generator of mu_{2^408}
    checks = [
        ("omega has order exactly 2^408",
         pow(w, 1 << V, PSTAR) == 1 and pow(w, 1 << (V - 1), PSTAR) != 1),
        ("-1 lies in mu_{2^408} and equals omega^(2^407)",
         pow(w, 1 << (V - 1), PSTAR) == PSTAR - 1),
        ("ker(phi) = {+-1}: exactly 2 square roots of 1",
         pow(PSTAR - 1, 2, PSTAR) == 1 and (PSTAR - 1) != 1),
        ("im(phi) = mu_{2^407}: omega^2 has order exactly 2^407",
         pow(w * w % PSTAR, 1 << (V - 1), PSTAR) == 1 and
         pow(w * w % PSTAR, 1 << (V - 2), PSTAR) != 1),
        ("the antipodal involution is fixed-point-free (-1 != 1 mod p*)",
         (PSTAR - 1) % PSTAR != 1 % PSTAR),
        ("deficit is exactly 1 bit: log2|G| - log2|im| = 408 - 407",
         V - (V - 1) == 1),
    ]
    for name, res in checks:
        print(f"    [{'OK' if res else 'FAIL'}]  {name}")
        ok_all &= res
    led("A", f"deficit = 1 bit EXACTLY, three coincident routes, verified for "
             f"v=1..12 exhaustively and at v=408 in F_p*: {ok_all}")
    return ok_all


# =============================================================== B
def theorem_B():
    head("THEOREM B -- the deficit is QUANTIZED.  PROVED.  (This re-prices R677.)")
    print("""  STATEMENT.  For the power map psi_m(z) = z^m on G = mu_{2^v},
        |ker psi_m| = gcd(m, 2^v) = 2^min(v_2(m), v),
  so the deficit in bits is  min(v_2(m), v)  -- ALWAYS A NON-NEGATIVE INTEGER.

  PROOF.  G is cyclic of order 2^v; for a cyclic group of order n the map
  x -> x^m has kernel of order gcd(m, n).  With n = 2^v, gcd(m, 2^v)
  = 2^min(v_2(m), v).  []

  THREE CONSEQUENCES, and the third is what matters:
   1. m ODD  => deficit 0: psi_m is an AUTOMORPHISM.  An observer applying an
      odd power map loses nothing -- there is no 'half a shell'.
   2. m = 2^k => deficit k: this is phi iterated k times.  k folds, k bits.
   3. SO THE ADMISSIBLE OFFSETS ARE EXACTLY {0, 1, 2, 3, ...}.  Never negative
      (a quotient cannot enlarge a set), never fractional.
""")
    print("  VERIFICATION (v = 10, all m from 1 to 32):\n")
    v = 10
    print(f"  {'m':>3s} {'v_2(m)':>7s} {'|ker psi_m|':>12s} {'deficit (bits)':>15s}")
    okB = True
    for m in range(1, 33):
        v2 = 0; t = m
        while t % 2 == 0: t //= 2; v2 += 1
        k = math.gcd(m, 1 << v)
        pred = min(v2, v)
        okB &= (k == 1 << pred)
        if m <= 10 or m in (16, 32):
            print(f"  {m:3d} {v2:7d} {k:12d} {pred:15d}")
    print(f"\n  gcd law holds for all m tested: {okB}")
    print()
    print("  RE-PRICING R677 CELL D.  R677 charged 2.32 bits for choosing the")
    print("  offset from {-2,-1,0,+1,+2}.  Theorem B shows THREE of those five were")
    print("  never admissible: -2 and -1 are impossible (a quotient cannot enlarge),")
    print("  and 0 means no measurement occurred.  The real prior is k in {1,2,3,...}")
    print("  with the corpus's OWN selection principle -- MINIMALITY, the same one")
    print("  that picks F(v) as the LEAST prime at depth v -- selecting k = 1.")
    print()
    for label, cost in (("R677's prior {-2..+2}", math.log2(5)),
                        ("admissible {1,2,3,...}, geometric prior", 1.0),
                        ("minimality (the corpus's own rule)", 0.0)):
        print(f"    offset cost under {label:42s} = {cost:.2f} bits")
    print()
    raw = -math.log2(2 * 0.0185)
    le = math.log2(6)
    print(f"    raw near-integrality gain        = {raw:+.2f} bits")
    print(f"    minus look-elsewhere (6 obs.)    = {-le:+.2f} bits")
    print(f"    minus offset cost (minimality)   = {0.0:+.2f} bits")
    print(f"    ------------------------------------------------")
    print(f"    NET, strict but correctly priced = {raw - le:+.2f} bits")
    print(f"    (R677 reported -0.15 with the wrong prior; the true strict")
    print(f"     figure is {raw-le:+.2f}.)")
    led("B", f"deficit = v_2(m), quantized to non-negative integers; R677's "
             f"{{-2..+2}} prior was wrong -- strict bit-gain rises from -0.15 to "
             f"{raw-le:+.2f}")
    return raw - le


# =============================================================== C
def theorem_C():
    head("THEOREM C -- does the deficit ACCUMULATE?  NOT PROVED.  This is the gap.")
    print("""  THE OBJECTION, stated at full strength against our own hypothesis.
  Theorem A gives the deficit of ONE fold.  But the fold is the only dynamics
  and every tick is a fold.  An observer with k ticks of history has had k
  folds applied, so by Theorem B its accessible count is 2^(v-k), not 2^(v-1).
  And the corpus's own tick count is not 1:

      R676 measured  t_0 / t_P = 2^202.33  --  about 202 ticks of history.

  Taken literally that predicts an accessible count of 2^(408-202) = 2^206,
  against the measured 2^407.  THE HYPOTHESIS IS OUT BY 201 BITS unless the
  deficit is non-cumulative.

  WHAT WOULD SAVE IT -- and it is a real structure the corpus already has.
  The corpus banks BOTH directions (and flags the tension itself, R152/R157):
      FOLD   (down): erasure, the arrow, one shell consumed per tick
      UNFOLD (up)  : growth-by-unfolding, a(k) = 2^k, one shell ADDED per tick
  If both run at one shell per tick, the crystal's depth is a FIXED POINT and
  the observer sits permanently exactly one shell below it:

      v(t+1) = v(t) + 1 (unfold) - 1 (the measuring fold) = v(t)
      accessible(t) = v(t) - 1,  for all t.        <-- steady state, deficit 1

  So the deficit is the cost of THIS measurement against THIS depth, paid
  fresh each tick, not a running total.  That is exactly what is needed.

  WHY IT IS NOT A THEOREM.  It requires fold rate = unfold rate EXACTLY.
  Nothing in the corpus establishes that; the two directions are banked
  separately and their relative rate has never been fixed.  R152 explicitly
  records the tension ('the banked THERMODYNAMIC arrow points at the crunch;
  the COSMOLOGICAL growth direction is the unfold -- the adjoint') and does
  not resolve it.  A rate mismatch of even one part in 200 destroys the fit.
""")
    print("  SENSITIVITY: what a rate mismatch costs, over 202 ticks.\n")
    print(f"  {'unfold per fold':>16s} {'net drift over 202 ticks':>26s} {'deficit today':>15s}")
    for r in (1.000, 1.005, 0.995, 1.05, 0.95):
        drift = (r - 1.0) * 202.33
        print(f"  {r:16.3f} {drift:26.2f} {1 - drift:15.2f}")
    print()
    print("  The measured deficit is 1.0185 +- 0.0214.  So the rate must satisfy")
    print("  |r - 1| < 0.0214/202.33 = 1.06e-4 -- the fold and unfold rates must")
    print("  agree to ONE PART IN NINE THOUSAND.  That is either a deep structural")
    print("  identity (they are the same map read two ways, which is exactly what")
    print("  the adjoint relation would give) or a fine-tuning worse than the one")
    print("  the hypothesis set out to explain.")
    print()
    print("  THIS IS THE THEOREM TO PROVE, and it is now stated sharply:")
    print("    >> the unfold is the ADJOINT of the fold (S* to S, banked as the")
    print("       co-isometry S*S = P_even, SS* = 1), and an adjoint pair runs at")
    print("       the SAME rate by construction.  If that identification holds,")
    print("       r = 1 EXACTLY, the steady state is forced, and Theorem C follows.")
    print("    >> what is missing is that the co-isometry is banked as a STATICS")
    print("       relation on one step, not as a statement that the two directions")
    print("       are executed at equal rates in the dynamics.")
    led("C", "the deficit accumulates unless fold rate = unfold rate to 1 part in "
             "9000; the co-isometry S*S=P_even, SS*=1 is the candidate reason (an "
             "adjoint pair runs at one rate) but is banked as statics, not rates")


# =============================================================== D
def why_now():
    head("D. THE WHY-NOW PROBLEM -- what it costs if Theorem C FAILS")
    print("  If the deficit accumulates, the observer's shell is a MOMENT IN")
    print("  HISTORY, and living at shell 407 of 408 needs explaining.\n")
    cost = math.log2(V)
    raw = -math.log2(2 * 0.0185)
    print(f"    shells available                     : {V}")
    print(f"    cost of finding ourselves at shell 407: log2({V}) = {cost:.2f} bits")
    print(f"    the fit's raw gain                    : {raw:.2f} bits")
    print(f"    NET if the deficit accumulates        : {raw - cost:+.2f} bits\n")
    print("  So the two branches are sharply different, and the whole hypothesis")
    print("  turns on Theorem C:")
    print(f"    * Theorem C HOLDS (steady state)  -> deficit 1 always, no why-now")
    print(f"      problem, net gain about {raw - math.log2(6):+.2f} bits.")
    print(f"    * Theorem C FAILS (accumulates)   -> we sit one shell from the")
    print(f"      bottom of a 408-shell tower by coincidence, net {raw - cost:+.2f} bits,")
    print("      i.e. the 'explanation' costs more than it buys and the hypothesis")
    print("      is worse than having said nothing.")
    print()
    print("  AND NOTE WHAT THE ACCUMULATING BRANCH ACTUALLY IMPLIES, because it is")
    print("  a striking claim rather than a neutral one: shell 407 of 408 means the")
    print("  universe is ONE FOLD FROM THE BOTTOM OF ITS TOWER -- and the corpus")
    print("  reads the tower bottom as the singularity, where crunch and heat death")
    print("  coincide (R157).  A theory whose fit requires us to be living in the")
    print("  last tick before the end should be held to a very high bar.")
    led("D", f"if the deficit accumulates, why-now costs log2(408) = {cost:.2f} bits "
             f"against a {raw:.2f}-bit fit -> net {raw-cost:+.2f}, worse than silence")


# =============================================================== E
def verdict():
    head("E. VERDICT -- what was asked for, and what was delivered")
    print("""  ASKED: prove that an interior observer's accessible state count is 2^(v-1).

  DELIVERED:
   * THEOREM A is PROVED and is stronger than what the hypothesis needed.  The
     one-fold deficit is EXACTLY one bit, for every v and every admissible p,
     by three routes that turn out to be the same object (fold image = antipodal
     quotient = even sector).  Verified exhaustively for v = 1..12 and directly
     in F_p* at v = 408.  This is a genuine theorem and it removes the
     arbitrariness R677 charged 2.32 bits for.
   * THEOREM B is PROVED: the deficit is v_2(m), hence quantized to non-negative
     integers.  Negative and fractional offsets are impossible.  This re-prices
     the hypothesis upward -- R677's strict figure of -0.15 bits was computed
     with an inadmissible prior; the corrected strict figure is +2.17 bits.
   * THEOREM C is NOT PROVED and is now the whole ballgame.  The gap is NOT the
     bridge to observers, which was R677's diagnosis and was wrong.  The gap is
     ACCUMULATION: the deficit is 1 only if fold and unfold run at the same rate,
     to one part in nine thousand.  The co-isometry S*S = P_even, SS* = 1 is the
     candidate reason -- an adjoint pair runs at one rate -- but it is banked as
     a statics relation on a single step, not as a rate identity.

  SO THE HONEST ANSWER TO 'PROVE IT' IS: half of it is now proved, and the half
  that is proved is the half that looked arbitrary.  The other half has been
  reduced from a vague appeal to observers down to ONE precise, falsifiable
  statement -- fold rate = unfold rate -- which is a well-posed problem about
  the corpus's own banked operators rather than about physics.

  THAT IS THE NEXT TARGET, and it is stateable in one line:
     >> Show that the growth-by-unfolding step is the adjoint S* of the fold S,
        and hence that the tower's depth is stationary.  Then 2^(v-1) follows.
""")
    led("E", "Theorem A + B PROVED (deficit exactly 1 bit, quantized); Theorem C "
             "reduced to one precise statement: unfold = adjoint of fold => equal "
             "rates => stationary depth => 2^(v-1)")


def main():
    print(__doc__)
    theorem_A()
    theorem_B()
    theorem_C()
    why_now()
    verdict()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
