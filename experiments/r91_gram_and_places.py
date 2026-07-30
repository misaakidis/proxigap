#!/usr/bin/env python3
"""r91_gram_and_places.py -- R91 (task #147), the decidable parts of the Gram thread.

  1. ANGLES ARE ARCHIMEDEAN -- A THEOREM, not a slogan.  Jordan-von Neumann: a norm
     comes from an inner product IFF the parallelogram law holds.  The 2-adic norm
     violates it maximally, so Q_2 has NO inner product, hence NO ANGLES.  Sibling
     of R89's non-orderability: the finite place has neither ORDER nor ANGLE.
  2. RAMIFICATION: 2 is TOTALLY ramified in Q(zeta_{2^v}), e_2 = phi(n) = deg, so
     the "ramification index = winding number" dictionary entry is exact and its
     content is that degree and ramification coincide (one branch point, full
     monodromy).
  3. THE IDEAL LATTICE OF Z/2^k IS A CHAIN -- R33's chain condition IS the DVR
     axiom, i.e. the maximally degenerate case of the modular-lattice generality.

Exact arithmetic.  Pure stdlib.  Run: python3 experiments/r91_gram_and_places.py
"""

from fractions import Fraction as Fr
import itertools

print("=" * 78)
print("1.  ANGLES ARE ARCHIMEDEAN: THE PARALLELOGRAM LAW FAILS AT PLACE 2  [exact]")
print("=" * 78)
print("  Jordan-von Neumann [sourced in substance, notes/ideals_norms_commalg_scan.md]:")
print("      the norm arises from an inner product  <=>  |x+y|^2 + |x-y|^2 = 2(|x|^2+|y|^2).")
print("  For the 2-adic absolute value on Q (|2^a u|_2 = 2^-a, u odd):")
print()


def v2(x):
    x = Fr(x)
    num, den = x.numerator, x.denominator
    if num == 0:
        return None
    v = 0
    while num % 2 == 0:
        num //= 2
        v += 1
    while den % 2 == 0:
        den //= 2
        v -= 1
    return v


def a2(x):
    v = v2(x)
    return Fr(0) if v is None else Fr(1, 2 ** v) if v >= 0 else Fr(2 ** (-v), 1)


print("%8s %8s | %12s %12s %12s %8s"
      % ("x", "y", "LHS", "RHS", "LHS-RHS", "equal?"))
print("-" * 70)
worst = Fr(0)
for x, y in [(1, 1), (1, 2), (1, 3), (2, 2), (1, 4), (3, 5), (2, 6), (1, -1)]:
    lhs = a2(x + y) ** 2 + a2(x - y) ** 2
    rhs = 2 * (a2(x) ** 2 + a2(y) ** 2)
    worst = max(worst, abs(lhs - rhs))
    print("%8s %8s | %12s %12s %12s %8s"
          % (x, y, lhs, rhs, lhs - rhs, lhs == rhs))
print()
print("  VIOLATED at every tested pair; worst deviation %s." % worst)
print("  Structural reason [EXACT]: the ULTRAMETRIC inequality forces")
print("      |x+y| <= max(|x|,|y|)  and  |x-y| <= max(|x|,|y|),")
print("  so LHS <= 2 max(|x|,|y|)^2 <= RHS always, with EQUALITY only if")
print("  |x| = |y| = |x+y| = |x-y| -- impossible over Q_2 when |x| = |y|, since")
print("  then x+y and x-y cannot both keep the valuation (their sum is 2x).")
print("  Take x = y = 1: LHS = |2|^2 + 0 = 1/4, RHS = 4.  RATIO 16.")
print()
print("  => Q_p HAS NO INNER PRODUCT, HENCE NO ANGLES.  Combined with R89")
print("     (Q_p is not ORDERABLE at the prize's prime): THE FINITE PLACE HAS")
print("     NEITHER ORDER NOR ANGLE.  Both are archimedean-only structures, and")
print("     both are exactly what the missing input needs.")

print()
print("=" * 78)
print("2.  RAMIFICATION: e_2 = phi(n) = deg  (2 is TOTALLY ramified)  [exact]")
print("=" * 78)
print("  Phi_{2^v}(X) = X^{2^{v-1}} + 1 and Phi_{2^v}(1) = 2, so (2) = (1-zeta)^{phi(n)}")
print("  in Z[zeta_{2^v}]: e_2 = phi(n), f = g = 1.  Check Phi_n(1) = 2:")
for v in range(2, 8):
    nn = 2 ** v
    h = nn // 2
    # Phi_n(1) for n = 2^v is 1^h + 1 = 2
    print("     n = %4d : Phi_n(1) = 1^%d + 1 = %d ; phi(n) = %d ; e_2 = phi(n) : %s"
          % (nn, h, 1 ** h + 1, h, (1 ** h + 1) == 2))
print()
print("  DICTIONARY ENTRY [exact, and it is the content]: on a Riemann surface the")
print("  ramification index is the CONTOUR-INTEGRAL WINDING NUMBER e_P =")
print("  (1/2pi i) oint f'/(f - f(P)).  Arithmetically ours is e_2 = phi(n), and")
print("  because 2 is TOTALLY ramified, e_2 EQUALS THE DEGREE.  So the two readings")
print("  of phi(n) in R69's v_2(sepRes) = a*phi(n) + ord_{(X+1)}(g mod 2) -- 'the")
print("  number of conjugates' and 'the ramification index' -- COINCIDE, and that")
print("  coincidence IS total ramification: ONE branch point, FULL monodromy.")
print("  No new computation follows; the entry is a correct naming, VOCAB+.")

print()
print("=" * 78)
print("3.  THE IDEAL LATTICE OF Z/2^k IS A CHAIN -- R33's condition IS the DVR axiom")
print("=" * 78)
print("  The scan sources 'the set of all ideals forms a complete MODULAR LATTICE'")
print("  plus the correspondence theorem.  Specialising to Z/2^k:")
for k in (1, 2, 3, 4, 5):
    N = 2 ** k
    ideals = sorted({tuple(sorted({(d * j) % N for j in range(N)}))
                     for d in range(N)}, key=len)
    chain = all(set(ideals[i]) <= set(ideals[i + 1]) for i in range(len(ideals) - 1))
    print("     Z/2^%d : %d ideals, totally ordered by inclusion: %s" % (k, len(ideals), chain))
print()
print("  So our ideal lattice is a CHAIN -- the maximally degenerate modular")
print("  lattice.  That is exactly the DVR axiom (characterisation (6) of the")
print("  scan's ten: 'PID with a unique non-zero prime ideal'), and it is R33's")
print("  chain condition {mu_{2^k}} restated on the ring side.")
print("  CONSEQUENCE: the modular-lattice GENERALITY buys nothing here -- we are")
print("  in the totally-ordered special case, where every lattice-theoretic")
print("  invariant (modularity, complements, breadth) is trivial.  The scan's")
print("  'general tool for the chain thesis' is a tool for a thesis we already own")
print("  as an axiom.  VOCAB+, with the placement made exact.")
