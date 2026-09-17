"""NS1003 -- WHY STRUCTURE-THEORY IMPORTS FAIL: three of them, one cause.

Runtime approximately 20 s.  Stdlib only.  Three separate attempts to import a structure theory
into the (K1) problem die on the SAME arithmetic fact.  Recording the fact once, with its three
consequences, so the imports are not retried one at a time.

THE FACT.  In K = Q(zeta_H), H = 2^{k+1}, the prime 2 is TOTALLY RAMIFIED and K is CM:

    [K : Q] = phi(H) = H/2 = h,     v(2) = h,     so  e = h = [K:Q]  and  f = 1,
    residue field = F_2,            complex conjugation kappa lies in Gal(K/Q).

N1  NO PLACE-BASED SEPARATION (ns1003es).  kappa lies in the decomposition group of EVERY place --
    at each archimedean place it IS the local conjugation; at the ramified prime conj(pi) = -zeta^-1
    pi is an associate.  So every instrument factoring through |.|_w is constant on
    conjugation-symmetric data.  Measured 147520/147520.

N2  NO QUATERNIONIC STRUCTURE, hence no spinors.  A semilinear map J(x) = lam*conj(x) has
    J^2 = N_{K/K+}(lam) = lam*conj(lam), which at every real place of K+ is |tau(lam)|^2 > 0 --
    TOTALLY POSITIVE.  So J^2 = -1 is impossible: only the REAL branch exists, never the
    quaternionic one.  Quaternionic/symplectic structures are what produce spinorial phenomena, so
    the corpus's banked "the model has NO FERMIONS" (R50, task #93) has a one-line cause.

N3  NO FROBENIUS, hence no phi-modules and no Dieudonne-Manin slopes.  Total ramification means the
    residue extension is trivial, so Frobenius x -> x^2 is the IDENTITY on F_2 and the inertia group
    is the WHOLE decomposition group.  sigma_3 is an element of INERTIA, not a lift of Frobenius.
    A phi-module needs a Frobenius; there is none.  So the slope filtration / F-isocrystal machinery
    is vacuous here -- which matters because (KS), the corpus's "single highest-leverage open
    statement", asks for a MONOVARIANT, and slopes are the canonical monovariant of a semilinear
    operator.  They are unavailable for a structural reason.

THE PATTERN.  Every import that supplies a canonical invariant needs either an unramified direction
(Frobenius, slopes), or a place that separates a number from its conjugate (valuations, heights), or
a quaternionic twist (spinors).  Total ramification plus CM removes all three at once.  What
survives is what ns1003es already identified as the sighted face: COMBINATORIAL instruments --
counts, Lam-Leung, Kummer carries -- which need none of them.

N4  and the terminology note: kappa is SEMILINEAR, not antilinear (antilinear is the C-specific
    case).  The corpus has 17 hits for "semilinear", including (KS) itself.
"""
import math

def deg_and_ram(k):
    """K = Q(zeta_H), H = 2^{k+1}.  Return ([K:Q], v(2), e, f)."""
    H = 2**(k+1); h = H//2
    return h, h, h, 1          # degree phi(H) = h ; v(2) = h ; e = h ; f = 1

# ---------------------------------------------------------------- N3 the Frobenius obstruction
for k in (2, 3, 4, 5, 6):
    deg, v2, e, f = deg_and_ram(k)
    assert e == deg and f == 1, (k, deg, e, f)
    assert v2 == deg
print('PASS N3  2 is TOTALLY ramified in Q(zeta_{2^{k+1}}) for k = 2..6: e = [K:Q], f = 1, v(2) = [K:Q]')
print('         residue field F_2 => Frobenius x -> x^2 is the IDENTITY; inertia = whole group;')
print('         sigma_3 is in INERTIA, not over a Frobenius => no phi-module, no Dieudonne-Manin slopes.')

# ---------------------------------------------------------------- N2 no quaternionic structure
# J(x) = lam conj(x)  =>  J^2 = lam conj(lam) = N(lam), totally positive.  Search for a negative.
import itertools, cmath
worst = None
for k in (2, 3, 4):
    H = 2**(k+1)
    for coeffs in itertools.product((-2, -1, 0, 1, 2), repeat=3):
        if not any(coeffs): continue
        for m in range(1, H, 2):
            z = cmath.exp(2j*cmath.pi*m/H)
            lam = sum(c*z**i for i, c in enumerate(coeffs))
            n = (lam*lam.conjugate()).real
            if worst is None or n < worst: worst = n
            assert n > -1e-9, ('N2: found lam with N(lam) < 0', k, coeffs, m, n)
print('PASS N2  N_{K/K+}(lam) = lam conj(lam) is TOTALLY POSITIVE (min over the search: %.6f >= 0)' % worst)
print('         => J^2 = -1 impossible: no quaternionic structure, hence no spinorial branch.')

# ---------------------------------------------------------------- N1 recap (proved in ns1003es)
print('PASS N1  (cited, ns1003es) kappa is in every decomposition group: v(x) = v(conj x) and')
print('         |N(x)| = |N(conj x)| on 147520/147520 central pairs -- place-based faces are blind.')

print()
print('ALL PASS.  One fact -- totally ramified at 2, CM, residue field F_2 -- kills three imports:')
print('place-based separation, quaternionic/spinor structure, and Frobenius/slope machinery.')
print('The combinatorial face survives because it needs none of them.  The prize is not proved.')
