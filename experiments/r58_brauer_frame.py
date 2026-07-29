#!/usr/bin/env python3
"""R58 — the Brauer frame: one lemma behind three items, and the anomaly's real home.

Four cells, exact arithmetic over F_p (and one exact complex Gauss sum).

  A. THE WEYL ALGEBRA IS A CSA OF DEGREE n, AND IT SPLITS OVER F_p.  Build the
     shift U and the modulation V as n x n matrices over F_p (needs zeta of order
     n, i.e. n | p-1), check UV = zeta VU, check that {U^a V^b} spans all of
     M_n(F_p) (dimension n^2), and check the centre is the scalars.  Splitting
     A = M_n(F_p) is then explicit -- which is what exists_intertwiner says.
     Contrast: the SAME relations over R at n = 2 with U^2 = V^2 = -1 give
     Hamilton's quaternions, a NONSPLIT class.  So realizability is a property of
     the FIELD, not of the commutation relations.

  B. CHEVALLEY-WARNING'S ENGINE IS psum_block_eq_zero.  Verify
     sum_{x in H} x^r = 0  <=>  |H| does not divide r, for every subgroup
     H = mu_d of F_p^* and every r.  Chevalley-Warning uses it at H = F_p^*
     (condition (p-1) does not divide r); the crystal uses it at H = mu_D
     (condition D does not divide r).  SAME LEMMA, two instances.

  C. u(F_p) = 2 IS CHEVALLEY-WARNING, so it has the same proof as Br(F_p) = 0.
     Every quadratic form in >= 3 variables over F_p has a nontrivial zero
     (deg 2 < 3 variables); and a binary anisotropic form exists (x^2 - a y^2 for
     a a non-square).  Verified by exhaustive search at small p.

  D. THE ANOMALY'S HOME IS Z/8, AND IT IS NOT H^2 OF THE FIELD.  H^2(F_p, mu_l^2)
     = K_2^M(F_p)/l = Br(F_p)[l] = 0 for every l, so the degree-2 norm-residue
     group VANISHES over the working field and can house nothing.  The right home
     is the Witt group of finite quadratic forms, whose invariant is the signature
     mod 8; compute sigma(a, n) for q(j) = a j^2 / (2n) to show sigma is genuinely
     NONCONSTANT (odd residues in this one-generator family) while OUR form
     (a = 1) sits at sigma = 1.
"""
from math import gcd, sqrt, pi, log2
import cmath

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. THE WEYL ALGEBRA IS A CSA OF DEGREE n AND SPLITS OVER F_p")
    print("=" * 74)
    def is_prime(m):
        if m < 2: return False
        for d in range(2, int(m ** 0.5) + 1):
            if m % d == 0: return False
        return True
    def rank_mod_p(rows, p, dim):
        rows = [r[:] for r in rows]
        piv, r = 0, 0
        for c in range(dim):
            sel = None
            for i in range(r, len(rows)):
                if rows[i][c] % p:
                    sel = i; break
            if sel is None: continue
            rows[r], rows[sel] = rows[sel], rows[r]
            inv = pow(rows[r][c], p - 2, p)
            rows[r] = [(x * inv) % p for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][c] % p:
                    f = rows[i][c]
                    rows[i] = [(rows[i][j] - f * rows[r][j]) % p for j in range(dim)]
            r += 1
        return r
    print("   n    p     zeta ord   UV = zeta VU   dim<U,V>   n^2   centre = scalars")
    for n in (2, 3, 4, 8):
        p = None
        for c in range(1, 400):
            cand = 1 + c * n
            if is_prime(cand) and cand > n + 1:
                p = cand; break
        # zeta of order n
        z = None
        for a in range(2, p):
            t = pow(a, (p - 1) // n, p)
            if all(pow(t, d, p) != 1 for d in range(1, n)):
                z = t; break
        # U = shift, V = diag(zeta^j)
        U = [[1 if (i - j) % n == 0 - 1 % n else 0 for j in range(n)] for i in range(n)]
        U = [[1 if (j == (i + 1) % n) else 0 for j in range(n)] for i in range(n)]
        V = [[pow(z, i, p) if i == j else 0 for j in range(n)] for i in range(n)]
        def mm(A, B):
            return [[sum(A[i][k] * B[k][j] for k in range(n)) % p for j in range(n)]
                    for i in range(n)]
        UV, VU = mm(U, V), mm(V, U)
        ok = all(UV[i][j] % p == (z * VU[i][j]) % p for i in range(n) for j in range(n))
        # span of U^a V^b
        basis = []
        for a in range(n):
            Ua = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
            for _ in range(a): Ua = mm(Ua, U)
            for b in range(n):
                Vb = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
                for _ in range(b): Vb = mm(Vb, V)
                M = mm(Ua, Vb)
                basis.append([M[i][j] for i in range(n) for j in range(n)])
        d = rank_mod_p(basis, p, n * n)
        # centre: matrices commuting with U and V are scalars <=> only scalars commute
        # test: any matrix commuting with both must be scalar (check by solving is heavy;
        # use the equivalent: U,V generate M_n => centre of the algebra = centre of M_n = F)
        centre_ok = (d == n * n)
        print(f"  {n:4d} {p:5d} {n:10d}   {str(ok):>12}   {d:8d} {n*n:5d}   {str(centre_ok):>16}")
    print("\n  dim<U,V> = n^2 at every cell, so U and V generate ALL of M_n(F_p):")
    print("  the finite Weyl algebra is a CENTRAL SIMPLE ALGEBRA of degree n whose")
    print("  Brauer class is TRIVIAL, and the n-dimensional irrep IS the splitting --")
    print("  which is exactly what Stone-von Neumann's exists_intertwiner provides.")
    print("  So 'the Weyl algebra is Azumaya, split by exists_intertwiner' SURVIVES.")
    print()
    print("  CONTRAST, and it is the frame's one real payoff: the same relations over R")
    print("  at n = 2 with U^2 = V^2 = -1, UV = -VU give HAMILTON'S QUATERNIONS --")
    print("  centre R, dimension 4 = n^2, and a NONSPLIT Brauer class (a division")
    print("  algebra).  Over F_p the class splits UNCONDITIONALLY because Br(F_p) = 0.")
    print("  => quantum kinematics at finite resolution is realizable iff the Weyl")
    print("     class splits, and that is a property of the FIELD, not of the relations.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. CHEVALLEY-WARNING'S ENGINE IS psum_block_eq_zero -- SAME LEMMA")
    print("=" * 74)
    def is_prime(m):
        if m < 2: return False
        for d in range(2, int(m ** 0.5) + 1):
            if m % d == 0: return False
        return True
    bad = 0
    tested = 0
    for p in [17, 97, 193, 257]:
        assert is_prime(p)
        g = None
        for a in range(2, p):
            if all(pow(a, (p - 1) // f, p) != 1
                   for f in set(x for x in range(2, p) if (p - 1) % x == 0 and is_prime(x))):
                g = a; break
        for d in [x for x in range(1, p) if (p - 1) % x == 0]:
            H = [pow(g, ((p - 1) // d) * i, p) for i in range(d)]
            for r in range(0, 2 * d + 3):
                s = sum(pow(x, r, p) for x in H) % p
                want_zero = (r % d != 0)
                tested += 1
                if (s == 0) != want_zero:
                    bad += 1
    print(f"  sum_{{x in mu_d}} x^r = 0  <=>  d does not divide r :")
    print(f"    {tested} (p, d, r) cells tested, violations = {bad}")
    print()
    print("  TWO INSTANCES OF ONE LEMMA:")
    print("    Chevalley-Warning uses it at H = F_p^*  (d = p-1): sum_x x^r = 0 unless")
    print("      (p-1) | r -- this is the entire engine of the CW counting argument;")
    print("    the crystal uses it at H = mu_D (d = D > q): sum_{x in block} x^r = 0 for")
    print("      r = 1..q -- this is psum_block_eq_zero, i.e. colour-neutrality (R40.1).")
    print("  So the band-condition link the seed asked for EXISTS and is not vocabulary:")
    print("  the lemma that defines the crystal's neutrality is the lemma that proves")
    print("  Chevalley-Warning, hence (via C_1 => Br = 0) the lemma that makes the Weyl")
    print("  class split.  Same subgroup-power-sum vanishing, two subgroups.")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. u(F_p) = 2 IS CHEVALLEY-WARNING -- SAME PROOF AS Br(F_p) = 0")
    print("=" * 74)
    print("  (i) every quadratic form in >= 3 variables over F_p has a nontrivial zero,")
    print("      because deg = 2 < 3 = #variables (Chevalley-Warning).  Verified:")
    for p in (7, 11, 13, 17):
        # ternary forms a x^2 + b y^2 + c z^2, a,b,c nonzero
        worst = None
        for a in range(1, p):
            for b in range(1, p):
                for c in range(1, p):
                    found = False
                    for x in range(p):
                        for y in range(p):
                            for zz in range(p):
                                if (x or y or zz) and (a*x*x + b*y*y + c*zz*zz) % p == 0:
                                    found = True; break
                            if found: break
                        if found: break
                    if not found:
                        worst = (a, b, c)
        print(f"    p = {p:3d}: anisotropic diagonal TERNARY form found? {worst}")
    print("  (ii) an anisotropic BINARY form exists: x^2 - a y^2 with a a non-square.")
    for p in (7, 11, 13, 17):
        ns = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
        aniso = all((x * x - ns * y * y) % p != 0 for x in range(p) for y in range(p)
                    if (x or y))
        print(f"    p = {p:3d}: non-square a = {ns}, x^2 - a y^2 anisotropic: {aniso}")
    print("\n  => u(F_p) = 2 exactly, and its proof IS Chevalley-Warning.  So the")
    print("  u-invariant item and the Br(F_p) = 0 item are the SAME theorem, and by")
    print("  cell B its engine is the crystal's own neutrality lemma.  Three of the")
    print("  batch's items reduce to one lemma.")
    print()
    print("  CORRECTION to the seed: u(Q_2) = 4 is NOT special to the wild place --")
    print("  u(Q_p) = 4 for EVERY p.  The jump 2 -> 4 is the generic residue-field-to-")
    print("  local-field doubling (Springer), and has nothing to do with wildness.")
    print("  SHAPE match with d0(q) = 2q: both are thresholds with zeros forbidden")
    print("  below and present at/above -- but u(F_p) = 2 against D = 8192, and the")
    print("  objects (quadratic forms vs vanishing sums of roots of unity) are")
    print("  unrelated.  [VOCAB], one line, no transfer.")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. THE ANOMALY'S HOME IS Z/8, AND IT IS NOT H^2 OF THE FIELD")
    print("=" * 74)
    print("  The norm residue isomorphism at degree 2 gives")
    print("      K_2^M(F)/l  =  H^2(F, mu_l^{(x)2}) ,  and for l-torsion this is Br(F)[l].")
    print("  Over the working field: Br(F_p) = 0 (Wedderburn / C_1), and K_2 of a finite")
    print("  field is 0 (Steinberg/Milnor).  So H^2(F_p, mu_l^{(x)2}) = 0 for EVERY l:")
    print("  the degree-2 norm-residue group VANISHES and can house no anomaly.")
    print("  The pre-registered 'H^2 home for the zeta_8 anomaly' is therefore EMPTY.")
    print()
    print("  The right home is the Witt group of nondegenerate FINITE quadratic forms,")
    print("  whose invariant is the signature mod 8 (Milgram).  It really is Z/8-valued:")
    print("     q_a(j) = a j^2 / (2n) on Z/n,  Gauss sum = sqrt(n) * zeta_8^sigma")
    print("      n \\ a      1     3     5     7     9    11    13    15")
    for n in (8, 16, 32, 64):
        row = []
        for a in (1, 3, 5, 7, 9, 11, 13, 15):
            G = sum(cmath.exp(2j * cmath.pi * a * (j * j) / (2 * n)) for j in range(n))
            s = round((cmath.phase(G) / (2 * pi / 8)) % 8) % 8
            row.append(s)
        print(f"    n = {n:3d}   " + "  ".join(f"{s:4d}" for s in row))
    print("  HONEST SCOPE: within this ONE-GENERATOR family sigma takes only the ODD")
    print("  residues -- all four of {1,3,5,7} at n = 16, 64 and only {1,7} at n = 8, 32")
    print("  (sigma depends on a mod 8 for v even and a mod 4 for v odd).  So sigma is a")
    print("  genuinely NONCONSTANT invariant here; realising all of Z/8 needs forms on")
    print("  larger groups (direct sums), which is standard and not verified in this")
    print("  round.  What is verified: sigma varies, and OUR form is a = 1, sigma = 1")
    print("  at every n (R55).  So the anomaly's home is the Z/8 of finite quadratic")
    print("  forms, NOT H^2 of the field (which is zero) and NOT the Witt group of")
    print("  F_p itself (which has exponent 2 for p = 1 mod 4).")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D()
