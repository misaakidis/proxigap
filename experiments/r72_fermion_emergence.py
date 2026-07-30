"""R72 (task #124) -- the fermion-emergence question (G7).

Pre-registration (DEEP "Three answers" item 3): the model's anyon data is the quadratic form
theta_j = e^{2 pi i j^2/(2n)} (R55's sigma-form), and theta_j = -1 <=> j^2 = n (mod 2n) <=>
v_2(j) = v/2 exactly -- fermionic statistics at the mid-tower shell, from the quadratic form alone.

Duties: (1) verify the assignment honestly; (2) the sigma-form / modular data; (3) CRITICAL --
reconcile with R50.1's no-fermions kill (states vs braiding); (4) the pattern question (toric code
has the fermion, double semion does not -- where does rank-n sit).

Stdlib only; exact where exactness is available (the phases are roots of unity, handled as exact
rationals j^2/(2n) mod 1).
"""
import math
from fractions import Fraction


def v2(j, v):
    if j == 0:
        return v
    k = 0
    while j % 2 == 0:
        j //= 2
        k += 1
    return k


def q_exact(j, n):
    """q(j) = j^2/(2n) mod 1, as an exact Fraction in [0,1)."""
    return Fraction(j * j, 2 * n) % 1


def b_exact(j, k, n):
    """the associated bilinear form b(j,k) = q(j+k) - q(j) - q(k) = jk/n mod 1."""
    return (q_exact((j + k) % n, n) - q_exact(j, n) - q_exact(k, n)) % 1


# ------------------------------------------------------------------ (1)

def section_1():
    print("=" * 78)
    print("1.  the assignment, verified: theta_j = -1  <=>  v_2(j) = v/2  (and v even)")
    print("=" * 78)
    print("  q is WELL DEFINED on Z/n for n even: q(j+n) - q(j) = j + n/2 = 0 mod 1.  Checked:")
    for v in (2, 3, 4, 5):
        n = 1 << v
        ok = all(Fraction((j + n) ** 2, 2 * n) % 1 == q_exact(j, n) for j in range(n))
        print("    v=%d n=%2d : well-defined %s ; b(j,k) = jk/n mod 1 : %s"
              % (v, n, ok,
                 all(b_exact(j, k, n) == Fraction(j * k, n) % 1
                     for j in range(n) for k in range(n))))
    print()
    print("  THE SPIN SPECTRUM BY SHELL (theta_j = e^{2 pi i q(j)}, q exact):")
    print("     v   n     shell a = v_2(j) :  q(j)  (exact)          theta_j            type")
    for v in (2, 3, 4, 5, 6):
        n = 1 << v
        seen = {}
        for j in range(1, n):
            a = v2(j, v)
            seen.setdefault(a, set()).add(q_exact(j, n))
        for a in sorted(seen):
            qs = sorted(seen[a])
            lab = ("BOSON" if all(x == 0 for x in qs) else
                   "FERMION" if all(x == Fraction(1, 2) for x in qs) else
                   "SEMION" if all(x in (Fraction(1, 4), Fraction(3, 4)) for x in qs) else
                   "anyon")
            print("    %2d %4d       a = %2d          : %-22s %-18s %s"
                  % (v, n, a, ",".join(str(x) for x in qs[:4]),
                     "-1" if lab == "FERMION" else ("+1" if lab == "BOSON" else
                                                    "+-i" if lab == "SEMION" else "root of 1"),
                     lab))
        print()
    print("  THE DICHOTOMY, asserted over v = 1..24:")
    for v in range(1, 25):
        n = 1 << v
        ferm = [j for j in range(1, n) if q_exact(j, n) == Fraction(1, 2)] if v <= 14 else None
        semi = [j for j in range(1, n) if q_exact(j, n) in (Fraction(1, 4), Fraction(3, 4))] \
            if v <= 14 else None
        if ferm is not None:
            fl = sorted({v2(j, v) for j in ferm})
            sl = sorted({v2(j, v) for j in semi})
            assert (fl == [v // 2]) if v % 2 == 0 else (fl == [])
            assert (sl == []) if v % 2 == 0 else (sl == [(v - 1) // 2])
            assert len(ferm) == (1 << (v // 2 - 1)) if v % 2 == 0 and v >= 2 else True
    print("    v EVEN : theta = -1 exactly on the shell v_2(j) = v/2, and NO label has")
    print("             theta = +-i  (no semions)")
    print("    v ODD  : NO label has theta = -1 (no fermion), and theta = +-i exactly on the")
    print("             shell v_2(j) = (v-1)/2  (semions)")
    print("    asserted exhaustively for v = 1..14; the count of fermionic labels is")
    print("    #{j : v_2(j) = v/2} = 2^{v/2 - 1}, i.e. 512 at the prize (v = 20).")
    print()
    print("  CORRECTION to the pre-registration's last clause ('the semion ... whose square")
    print("  sits at -1'): the fusion square of a semion is a BOSON, not a fermion --")
    print("  q(2j) = 4 q(j), so theta_{2j} = theta_j^4 = i^4 = 1.  Exhibited:")
    for v in (3, 5):
        n = 1 << v
        j = 1 << ((v - 1) // 2)
        print("    v=%d : j=%d q=%s theta=+-i ; 2j=%d q=%s theta=%s (boson)"
              % (v, j, q_exact(j, n), 2 * j, q_exact(2 * j, n),
                 "+1" if q_exact(2 * j, n) == 0 else "?"))
    print("  (Same as double semion: s x s = 1.  The semion and the fermion are ALTERNATIVES")
    print("   indexed by v mod 2, not a tower with one above the other.)")


# ------------------------------------------------------------------ (2)

def section_2():
    print()
    print("=" * 78)
    print("2.  the modular data: (Z/n, q) is a NONDEGENERATE metric group, and the")
    print("    fermionic shell generates a LAGRANGIAN subgroup")
    print("=" * 78)
    for v in (2, 4, 6, 8):
        n = 1 << v
        # nondegeneracy of b: j -> (k -> b(j,k)) injective
        deg = [j for j in range(n) if all(b_exact(j, k, n) == 0 for k in range(n))]
        G = sum(complex(math.cos(2 * math.pi * float(q_exact(j, n))),
                        math.sin(2 * math.pi * float(q_exact(j, n)))) for j in range(n))
        sigma = round(8 * math.atan2(G.imag, G.real) / (2 * math.pi)) % 8
        print("    v=%d n=%3d : b-radical = %s (nondegenerate iff {0}) ; Gauss sum = %.4f%+.4fi"
              % (v, n, deg, G.real, G.imag))
        print("             |G| = %.6f vs sqrt n = %.6f ; sigma = arg/(2pi/8) = %d mod 8"
              % (abs(G), math.sqrt(n), sigma))
    print()
    print("  So the anyon theory is MODULAR of rank n, the Gauss sum is sqrt(n) zeta_8^sigma")
    print("  with sigma = 1 (R55, two routes, eight n -- reproduced above), and Milgram's")
    print("  theorem identifies sigma as the framing anomaly (R58's Z/8 home).")
    print()
    print("  THE MID-SHELL IS A LAGRANGIAN SUBGROUP.  For v even let H = <2^{v/2}> (order")
    print("  2^{v/2} = sqrt n).  Then b vanishes identically on H (so the fermionic labels are")
    print("  mutually TRANSPARENT) while q does NOT (it is the Z/2-valued form u -> u^2/2):")
    for v in (2, 4, 6, 8, 10):
        n = 1 << v
        h = 1 << (v // 2)
        H = [(h * u) % n for u in range(n // h)]
        biso = all(b_exact(x, y, n) == 0 for x in H for y in H)
        qv = sorted({q_exact(x, n) for x in H})
        print("    v=%2d : |H| = %4d = sqrt n ; b|_H = 0 : %s ; q|_H values %s"
              % (v, len(H), biso, [str(x) for x in qv]))
    print("  ==> H is a MAXIMAL ISOTROPIC (Lagrangian) subgroup for the braiding that is NOT")
    print("  isotropic for q: it contains fermions.  In anyon language that is exactly a")
    print("  FERMIONIC gapped boundary rather than a boson condensation -- and it is the same")
    print("  sqrt n = 2^{v/2} scale R67 located the crystal's Lagrangian at.")


# ------------------------------------------------------------------ (3)

def section_3():
    print()
    print("=" * 78)
    print("3.  CRITICAL DUTY: reconciliation with R50.1's no-fermions kill")
    print("=" * 78)
    print("  R50.1, verbatim from the verdict table: 'Pauli exclusion is the definition of")
    print("  the configuration space' conflates HARD-CORE exclusion (multiplicity <= 1, a")
    print("  counting constraint) with FERMI statistics (an exchange SIGN).  Every state here")
    print("  is 1_M normalised -- non-negative (R48.5) -- and the banked odd-sector vanishing")
    print("  says no antisymmetric lift exists.  The model is hard-core BOSONIC throughout.")
    print()
    print("  THE TWO OBJECTS, written out so the layers cannot be confused:")
    print("    R50.1's object : the AMPLITUDE VECTOR of a state, 1_M/||1_M|| in C^{mu_n},")
    print("                     which is pointwise NON-NEGATIVE.  Its claim: there is no")
    print("                     antisymmetric vector in the model's state space, i.e. no")
    print("                     fermionic STATE.  A statement about the Hilbert space.")
    print("    R72's object   : the EIGENVALUE of the metaplectic T operator on the LABEL")
    print("                     group Z/n, T|j> = e^{2 pi i q(j)}|j>.  Its claim: one shell")
    print("                     of labels carries eigenvalue -1.  A statement about a")
    print("                     diagonal operator's spectrum on the label index.")
    print("  NEITHER IMPLIES THE OTHER, and the implication fails in both directions:")
    print("   * a -1 eigenvalue of a diagonal unitary says nothing about the SIGN PATTERN of")
    print("     any state vector (all our states stay non-negative; T acts by phases on the")
    print("     Fourier index, not by permuting occupation slots);")
    print("   * and non-negativity of every state vector does not constrain T's spectrum.")
    print("  PRECEDENT, and it is the standard one: the toric code's Hilbert space is a")
    print("  QUBIT (bosonic, tensor-product) space with no antisymmetric sector, and it still")
    print("  has an emergent fermion epsilon = e x m with theta = -1.  Bosonic microscopics +")
    print("  fermionic excitation label is the generic situation, not a contradiction.")
    print()
    print("  VERDICT: NO CONTRADICTION.  R50.1 and R72 hold on different layers, and the")
    print("  layer boundary is exactly 'state vector' vs 'label of a diagonal operator'.")
    print("  GAPS.md's flagged contradiction risk does NOT fire.  What must be carried:")
    print("  R50.1's scope is now explicitly 'no fermionic STATES', and R72's is 'a -1")
    print("  topological spin on the mid-shell LABELS' -- neither may be quoted as the other.")


# ------------------------------------------------------------------ (4)

def section_4():
    print()
    print("=" * 78)
    print("4.  where rank-n sits: the toric-code / double-semion dichotomy IS v mod 2")
    print("=" * 78)
    print("  Reference theories, by their spin multisets:")
    print("    toric code  Z_2 x Z_2 : 1, e, m bosons (theta = +1) and eps = e x m FERMION")
    print("                            (theta = -1)  -- has a fermion")
    print("    double semion         : 1, s, s-bar with theta = +-i, and s x s = 1")
    print("                            -- NO fermion")
    print("  Ours: the CYCLIC theory (Z_n, q(j) = j^2/(2n)), rank n, modular (section 2):")
    print("     v   n    fermionic labels                 semionic labels      nearest cousin")
    for v in (1, 2, 3, 4, 5, 6, 7, 8):
        n = 1 << v
        ferm = [j for j in range(1, n) if q_exact(j, n) == Fraction(1, 2)]
        semi = [j for j in range(1, n) if q_exact(j, n) in (Fraction(1, 4), Fraction(3, 4))]
        cousin = "toric-code-like (has a fermion)" if ferm else "double-semion-like (none)"
        print("    %2d %4d   %-32s %-20s %s"
              % (v, n, ("%d of them: %s" % (len(ferm), ferm[:4])) if ferm else "NONE",
                 ("%d: %s" % (len(semi), semi[:4])) if semi else "NONE", cousin))
    print()
    print("  ==> rank-n is NEITHER of the two reference theories: it is the cyclic")
    print("  quadratic-form theory, and the reference dichotomy is our v mod 2.  At v = 1")
    print("  (n = 2) we ARE the semion theory; at every EVEN v we have a fermion; at every")
    print("  ODD v we have none.  The prize sits at v = 20: FERMION, 512 labels, shell 10.")
    print()
    print("  IS IT A DECONFINED PARTICLE?  NO -- and the reason is already a theorem here.")
    print("  A topological spin becomes a PARTICLE statistic only through braiding, and")
    print("  braiding needs a configuration space with pi_1 != 0.  R67 proved every object in")
    print("  this frame is FINITE -- phase space (Z/n)^2, the Lagrangian Grassmannian (2n-1")
    print("  points), the reduction, the moment map -- so pi_1 = 0 and THERE ARE NO LOOPS TO")
    print("  BRAID ALONG (the same one-line reason that killed the Maslov index).  There is")
    print("  no 2+1d lattice model, no string operators, no worldlines.")
    print("  So the honest verdict on G7 is SPLIT, with an exact address:")
    print("    ALGEBRA layer  : POSITIVE.  The modular data (S, T) exists exactly, the theory")
    print("                     is a nondegenerate metric group of rank n with sigma = 1, and")
    print("                     it contains fermionic labels precisely on the shell v_2 = v/2")
    print("                     (512 of them at the prize), generating a Lagrangian subgroup")
    print("                     of order sqrt n.")
    print("    PARTICLE layer : NEGATIVE.  No braiding process exists (pi_1 = 0, R67), so the")
    print("                     -1 is an eigenvalue, not an exchange phase.  A CONFINED")
    print("                     CURIOSITY in the coordinator's terms -- exactly addressed,")
    print("                     and not a deconfined particle.")


if __name__ == '__main__':
    section_1()
    section_2()
    section_3()
    section_4()
