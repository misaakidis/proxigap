#!/usr/bin/env python3
"""r95_quantitative_spatiality.py -- R95 (task #154), the locale frame.

CORE ITEM: harith as QUANTITATIVE SPATIALITY -- "are the prime-points below 2^256
enough?"  The honest question is whether locale theory's enough-points literature
has any QUANTITATIVE theorem usable at a finite cutoff.

THE ANSWER IS NO, AND THE CLASSICAL ANALOGUE MAKES IT EXACT:
    spatiality              =  DIRICHLET  ("points exist")          -- qualitative
    quantitative spatiality =  LINNIK     ("the least point is <= X") -- separate,
                                                                        harder
and Linnik is NOT a corollary of Dirichlet.  Section 1 exhibits the gap with the
least admissible prime; section 2 counts the points inside the prize's cutoff.

Exact integer arithmetic.  Pure stdlib.
Run: python3 experiments/r95_quantitative_spatiality.py
"""

from math import log2, log
import itertools

# ---------------------------------------------------------------------------


def is_prime(m):
    if m < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % p == 0:
            return m == p
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


print("=" * 78)
print("1.  SPATIALITY IS DIRICHLET; QUANTITATIVE SPATIALITY IS LINNIK  [exact]")
print("=" * 78)
print("  'The locale has enough points' <-> 'admissible primes p = 1 mod n exist'")
print("  is DIRICHLET: qualitative, no bound.  'The LEAST such point is <= X' is")
print("  LINNIK: a separate theorem, with a large effective constant.  Measured:")
print()
print("%4s %10s %16s %10s %14s"
      % ("v", "n = 2^v", "least p = 1 mod n", "log2 p", "log2 p - v"))
print("-" * 60)
for v in range(1, 21):
    n = 2 ** v
    k = 1
    while True:
        cand = k * n + 1
        if is_prime(cand):
            break
        k += 1
    print("%4d %10d %16d %10.3f %14.3f"
          % (v, n, cand, log2(cand), log2(cand) - v))
print()
print("  The least point GROWS with n and its position is NOT predicted by the")
print("  existence statement -- Dirichlet gives no k at all.  This is exactly the")
print("  shape of the enough-points literature: existence is proved, LOCATION is a")
print("  different theorem.  And Linnik's own constant is effective but large,")
print("  while the truth (under GRH) is far smaller -- the R39.5 ineffectivity")
print("  rhyme, appearing here for the third time.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("2.  HOW MANY POINTS ARE INSIDE THE PRIZE'S CUTOFF?")
print("=" * 78)
n = 2 ** 20
X = 2 ** 256
# pi(X; n, 1) ~ X / (phi(n) ln X)
phin = n // 2
approx_log2 = 256 - log2(phin) - log2(log(2) * 256)
print("  admissible points = primes p = 1 mod 2^20 with p < 2^256.")
print("  pi(X; n, 1) ~ X / (phi(n) ln X) :")
print("      log2 count ~ 256 - log2(2^19) - log2(ln 2^256)")
print("                 = 256 - %.4f - %.4f = %.4f" % (log2(phin), log2(log(2) * 256), approx_log2))
print("  => about 2^%.1f admissible prime-points inside the cutoff." % approx_log2)
print()
print("  SO 'ARE THERE ENOUGH POINTS' IS NOT THE DIFFICULTY: there are 2^%.0f of"
      % approx_log2)
print("  them.  The difficulty is that EACH ONE MUST BE CHECKED, and the lattice")
print("  statement does not certify any of them.  Quantitative spatiality here is")
print("  not a shortage of points -- it is the absence of a UNIFORM certificate")
print("  over an astronomically large point set.  That is R74/R80's barrier, not a")
print("  topological one.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("3.  THE COSTUME CHECK: IS THE LOCALE FRAME THE SCHEME FRAME?")
print("=" * 78)
print("  SOURCED (scan sec 3): a SPECTRAL SPACE is by definition homeomorphic to")
print("  Spec of a commutative ring, and the equivalent four-condition form is")
print("  'compact; compact opens a basis; closed under finite intersection;")
print("  SOBER WITH UNIQUE GENERIC POINTS'.")
print("  R91 metadata 7 named the corpus's quantifier as the CLOSED-POINT /")
print("  GENERIC-POINT split.  SOBRIETY IS THAT CONDITION.  So:")
print("      spectral space  =  Spec  =  the scheme frame")
print("      sobriety        =  unique generic points  =  R91's naming")
print("  COSTUME DUPLICATION: CONFIRMED.")
print()
print("  THE ONE GENUINE ADDITION, and it provably does not apply to us:")
print("  locale theory admits POINTLESS locales -- the scan's example, the locale")
print("  of surjections N -> R, nontrivial as a lattice with NO points -- whereas")
print("  in schemes Spec(R) is empty IFF R is the zero ring.  So lattice-truth CAN")
print("  exceed point-truth absolutely.  BUT our object lives in Spec(Z), which is")
print("  a SPECTRAL space, hence SOBER, hence SPATIAL: the pointless phenomenon")
print("  CANNOT occur for us.  The one thing locale theory adds is unavailable")
print("  here by a sourced theorem.")

# ---------------------------------------------------------------------------

print()
print("=" * 78)
print("4.  WHY THERE IS NO QUANTITATIVE ENOUGH-POINTS THEOREM  [structural]")
print("=" * 78)
print("  (i) THE POINTS ARE ULTRAFILTERS.  Sourced verbatim: 'The points in S(B)")
print("      are the ultrafilters on B, or equivalently the homomorphisms from B")
print("      to the two-element Boolean algebra.'  Ultrafilter existence is the")
print("      Boolean prime ideal theorem -- a CHOICE principle.  A choice-based")
print("      existence proof produces a point with NO bound on its size, by")
print("      construction: there is no object to measure.")
print("  (ii) AND THE CONSTRUCTIVE PART OF THE THEORY IS THE POINT-FREE PART.")
print("      Sourced: 'Some important facts of classical topology depending on")
print("      choice principles become choice-free' -- localic Tychonoff proves the")
print("      product of compact LOCALES compact WITHOUT constructing points.  So")
print("      locale theory's constructive strength comes precisely from NOT")
print("      needing points, which is the opposite of what a quantitative")
print("      enough-points theorem would require.")
print("  => THE THEORY IS ARCHITECTURALLY UNABLE to supply a finite cutoff:")
print("     where it is quantitative it is point-free, and where it is about")
print("     points it is choice-based.  This is a STRUCTURAL negative, not a")
print("     literature-search miss.")

print()
print("=" * 78)
print("5.  THE PLACE-2 BRIDGE, AND A THIRD NAME FOR R91's THEOREM")
print("=" * 78)
print("  SOURCED: 'A profinite group is a Hausdorff, compact and totally")
print("  disconnected topological group: that is, a topological group that is")
print("  also a Stone space', and Z_p is profinite with 'the topology ... the")
print("  same as the topology arising from the p-adic valuation'.")
print("  So Z_2's ball tree IS the Stone space of its clopen algebra -- the")
print("  citation chain for the place-2/Stone thesis is complete, and R52's")
print("  'the cones are ultrametric balls, nested or disjoint' is that statement.")
print()
print("  COMPOSITION [exact]: a Stone space is TOTALLY DISCONNECTED.  R has the")
print("  ORDER (intermediate value theorem) and the ANGLE (inner product); both")
print("  are supported by CONNECTEDNESS.  Q_p is totally disconnected, and R91")
print("  proved it has neither order nor angle.  TOTAL DISCONNECTEDNESS IS THE")
print("  TOPOLOGICAL NAME FOR R91's THEOREM -- a third name, in the frame this")
print("  round was sent to test.  Not new content; a correct and pleasing")
print("  consistency check, and the round's honest positive.")
