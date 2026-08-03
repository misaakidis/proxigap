#!/usr/bin/env python3
"""R133 (task #196) -- the Platonic test.

Adjudicates DEEP "THE PLATONIC TEST" + notes/platonic_scan.md, with R130's
PROVENANCE CORRECTION applied to the trichotomy.  Seven blocks:

  (1) the one-liners re-verified (mod-5 order; p* mod 5, 8, 12; Euler
      criterion; Tonelli-Shanks square roots of 5, 2, 3 in F_{p*}; phi;
      zeta_8 => i, sqrt2 at every admissible v >= 3);
  (2) the PROVENANCE trichotomy exhibited on ONE object -- the Platonic
      metric data closed forms, evaluated (the scan captured only
      parametrized forms; this closes the sqrt2/phi gap by evaluation);
  (3) Descartes: total defect = 4 pi from the per-vertex table, and the
      SAME statement in TURNS is the INTEGER chi = 2 -- R129's units point;
  (4) the duality involution's parity, which turns R125's measured fence
      into a one-line proof and makes the "disanalogy" one mechanism;
  (5) the splitting densities for sqrt2 / sqrt3 / sqrt5 over admissible p;
  (6) transmutation arithmetic 20 = 2*8 + 4;
  (7) the ADE precondition: G is abelian BY AXIOM (grep of the Lean).

Exact integer arithmetic throughout; floats only where a decimal is being
compared to a closed form, and then only as a cross-check.
"""

from math import isqrt, pi, sqrt, cos, acos, tan

P_STAR = 3 * 2 ** 408 + 1

print("=" * 78)
print("(1) THE ONE-LINERS, RE-VERIFIED")
print("=" * 78)

# order of 2 mod 5
ordr = next(k for k in range(1, 10) if pow(2, k, 5) == 1)
print(f"  ord_5(2) = {ordr}; 408 mod {ordr} = {408 % ordr}; "
      f"2^408 mod 5 = {pow(2, 408, 5)}")
print(f"  p* mod 5  = {P_STAR % 5}  (== 4 == -1 mod 5)")
print(f"  p* mod 8  = {P_STAR % 8}")
print(f"  p* mod 12 = {P_STAR % 12}")
print(f"  p* mod 4  = {P_STAR % 4}   (so quadratic reciprocity is the easy case)")
for a in (2, 3, 5):
    e = pow(a, (P_STAR - 1) // 2, P_STAR)
    print(f"  Euler criterion: {a}^((p*-1)/2) mod p* = "
          f"{'1 -> QR' if e == 1 else ('-1 -> non-QR' if e == P_STAR - 1 else e)}")


def tonelli(a, p):
    """Tonelli-Shanks; p odd prime, a a QR mod p."""
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    if s == 1:
        return pow(a, (p + 1) // 4, p)
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t = t * c % p
        r = r * b % p
    return r


r5 = tonelli(5, P_STAR)
print(f"  sqrt(5) in F_p*: found, and (sqrt5)^2 == 5 mod p* -> "
      f"{r5 * r5 % P_STAR == 5}")
inv2 = pow(2, P_STAR - 2, P_STAR)
phi = (1 + r5) * inv2 % P_STAR
print(f"  phi = (1+sqrt5)/2 in F_p*: phi^2 - phi - 1 == 0 mod p* -> "
      f"{(phi * phi - phi - 1) % P_STAR == 0}")
for a in (2, 3):
    ra = tonelli(a, P_STAR)
    print(f"  sqrt({a}) in F_p*: (sqrt{a})^2 == {a} -> {ra * ra % P_STAR == a}")

print()
print("  zeta_8 => i and sqrt2 AT EVERY ADMISSIBLE PLACE (v >= 3), checked:")
for p in (17, 41, 97, 193, 257, 641, 12289, 65537):
    assert (p - 1) % 8 == 0
    # a primitive 8th root of unity
    g = 2
    while pow(g, (p - 1) // 2, p) != p - 1:
        g += 1
    z8 = pow(g, (p - 1) // 8, p)
    i_ = z8 * z8 % p
    s2 = (z8 + pow(z8, p - 2, p)) % p
    print(f"    p = {p:6d}: zeta_8 = {z8:6d}, zeta_8^2 squares to "
          f"{i_ * i_ % p:6d} (== p-1 == -1: {i_*i_%p == p-1}), "
          f"(zeta_8 + zeta_8^-1)^2 = {s2 * s2 % p} (== 2: {s2*s2%p == 2})")

print()
print("=" * 78)
print("(2) THE PROVENANCE TRICHOTOMY ON ONE OBJECT -- PLATONIC METRIC DATA")
print("=" * 78)
PHI = (1 + sqrt(5)) / 2
solids = {
    #  name          p  q   V   E   F   volume(a=1)                 class-2 radicand
    "tetrahedron":  (3, 3,  4,  6,  4, 1 / (6 * sqrt(2)),           "sqrt2"),
    "cube":         (4, 3,  8, 12,  6, 1.0,                          "none (rational)"),
    "octahedron":   (3, 4,  6, 12,  8, sqrt(2) / 3,                  "sqrt2"),
    "dodecahedron": (5, 3, 20, 30, 12, (15 + 7 * sqrt(5)) / 4,       "sqrt5 (phi)"),
    "icosahedron":  (3, 5, 12, 30, 20, 5 * (3 + sqrt(5)) / 12,       "sqrt5 (phi)"),
}
print("  CLASS 1 (finite place, Galois-fixed -- integers and rationals):")
for nm, (p_, q_, V, E, F, vol, rad) in solids.items():
    chi = V - E + F
    lhs = 1 / p_ + 1 / q_
    print(f"    {nm:13s} {{p,q}}={{{p_},{q_}}}  V,E,F = {V:2d},{E:2d},{F:2d}  "
          f"chi = {chi}  1/p+1/q = {lhs:.6f} > 1/2 ({lhs > 0.5})")
print("    -- and the classification's EULER route is entirely class 1:")
print("       pF = 2E = qV with V - E + F = 2 gives 1/p + 1/q = 1/2 + 1/E,")
print("       a RATIONAL identity; > 1/2 forces E finite.  Exactly five:")
sols = [(p_, q_) for p_ in range(3, 12) for q_ in range(3, 12)
        if 1 / p_ + 1 / q_ > 0.5]
print(f"       enumerated {{p,q}} with 1/p+1/q > 1/2, p,q >= 3: {sols}")
tilings = [(p_, q_) for p_ in range(3, 12) for q_ in range(3, 12)
           if abs(1 / p_ + 1 / q_ - 0.5) < 1e-12]
print(f"       equality case 1/p + 1/q = 1/2 (the Euclidean tilings): {tilings}")
print()
print("  CLASS 2 (substrate cyclotomy at split places -- algebraic radicals):")
for nm, (p_, q_, V, E, F, vol, rad) in solids.items():
    print(f"    {nm:13s} volume(a=1) = {vol:12.8f}   radicand: {rad}")
print("    sqrt2 lives INSIDE the fold tower (zeta_8, every admissible v >= 3);")
print("    sqrt5/phi needs p = +-1 mod 5 (density 1/2); sqrt3 needs p = +-1 mod 12.")
print()
print("  CLASS 3 (produced only as an ARCHIMEDEAN LIMIT -- and note that under")
print("  R130's repair the class is decided by PROVENANCE, so the algebraic")
print("  nature never has to be settled):")
print("    the circumscribed sphere's volume (4/3)pi R^3 and area 4 pi R^2;")
print("    the per-vertex defect and the face angle WHEN STATED IN RADIANS;")
print("    the DIHEDRAL ANGLES, for four of the five solids -- see the test below.")
print()
print("  A DISCIPLINE NOTE THE CLASSIFICATION NEEDS: PROVENANCE IS ABOUT THE")
print("  OBJECT, NOT THE NOTATION.  cot(pi/5) LOOKS archimedean and IS cyclotomic")
print("  (a rational multiple of pi), hence class 2; arccos(1/3) is not.  The")
print("  decidable test: theta is cyclotomic iff 2 cos theta is an ALGEBRAIC")
print("  INTEGER (own-knowledge, flagged).  Applied to the dihedral angles:")
dihedral_cos = {  # standard values; 2*cos(theta) tested for algebraic-integrality
    "tetrahedron":  ("1/3",      "2/3",        False),
    "cube":         ("0",        "0",          True),
    "octahedron":   ("-1/3",     "-2/3",       False),
    "dodecahedron": ("-1/sqrt5", "-2/sqrt5",   False),
    "icosahedron":  ("-sqrt5/3", "-2 sqrt5/3", False),
}
for nm, (c, twoc, alg_int) in dihedral_cos.items():
    print(f"    {nm:13s} cos(dihedral) = {c:10s}  2cos = {twoc:11s}  "
          f"algebraic integer: {alg_int}  -> class {'2' if alg_int else '3'}")
print("    EXACTLY ONE of the five (the cube, at 90 deg) has a CYCLOTOMIC")
print("    dihedral angle; the other four are class 3 by provenance, and their")
print("    transcendence never has to be decided -- which is R130's repair doing")
print("    real work on a case where algebraic type would not have settled it.")
print()
print("  AND THE CLASSIFICATION HAS A CLASS-1 PROOF AND A CLASS-3 PROOF:")
print("    Euler route (pF = 2E = qV, V-E+F = 2, 1/p + 1/q = 1/2 + 1/E): CLASS 1,")
print("      rational throughout, available at every finite place.")
print("    Angle-defect route (a vertex needs >= 3 faces and a positive defect):")
print("      CLASS 3, since it quantifies over ANGLES -- and R91 banked that")
print("      Q_p has NO INNER PRODUCT and hence NO ANGLES.  SO THE ANGLE-DEFECT")
print("      PROOF IS NOT AVAILABLE AT THE FINITE PLACE AND THE EULER PROOF IS.")
print("    One theorem, two proofs, provenance-INEQUIVALENT -- which is why the")
print("    items-1-and-4 merge is more than bookkeeping.")

print()
print("=" * 78)
print("(3) DESCARTES: 4 pi IN RADIANS, THE INTEGER chi = 2 IN TURNS")
print("=" * 78)
# per-vertex defect table from the scan
table = {"tetrahedron": (4, pi), "octahedron": (6, 2 * pi / 3),
         "cube": (8, pi / 2), "icosahedron": (12, pi / 3),
         "dodecahedron": (20, pi / 5)}
for nm, (V, d) in table.items():
    tot = V * d
    print(f"    {nm:13s} V = {V:2d}, per-vertex defect = {d:.8f} rad, "
          f"total = {tot:.8f} = 4 pi ({abs(tot - 4*pi) < 1e-12}); "
          f"IN TURNS = {tot / (2*pi):.0f}")
print("    TOTAL DEFECT IN TURNS IS THE INTEGER 2 = chi AT EVERY SOLID.")
print("    So the 2 pi is the RADIAN CONVENTION and nothing else -- exactly")
print("    R129's finding for e (T_nats/T_bits = ln 2; the crystal's base is 2).")
print("    Descartes' theorem is therefore CLASS 1 once the units are fixed.")
print("    And it is BLIND to which solid: a total, provable, shape-independent.")

print()
print("=" * 78)
print("(4) THE DUALITY INVOLUTION'S PARITY -- ONE MECHANISM, NOT A DISANALOGY")
print("=" * 78)
print("  Platonic duality is an involution on a set of FIVE solids:")
print("    cube <-> octahedron, dodecahedron <-> icosahedron, tetra FIXED.")
print("    |set| = 5 is ODD, so an involution MUST have an odd number of")
print("    fixed points -- at least one.  The tetrahedron always exists.")
print("  R125's shell duality is the involution j <-> v - j on {0,...,v}:")
for v in range(3, 9):
    fixed = [j for j in range(v + 1) if j == v - j]
    print(f"    v = {v}: |{{0..v}}| = {v+1} ({'odd' if (v+1) % 2 else 'even'}), "
          f"fixed points = {fixed}  -> self-dual shell "
          f"{'EXISTS' if fixed else 'DOES NOT EXIST'}")
print("  SAME MECHANISM: a fixed point exists iff v+1 is ODD iff v is EVEN,")
print("  which reproduces R125's MEASURED fence (v=3,5 none; v=4,6 one) as a")
print("  ONE-LINE PARITY PROOF.  At the prize v = 20 is even.  So the registered")
print("  'parity disanalogy' is not a disanalogy: both are the fixed-point")
print("  parity of an involution on a finite set.")

print()
print("=" * 78)
print("(5) SPLITTING DENSITIES OVER ADMISSIBLE PRIMES")
print("=" * 78)


def is_qr(a, p):
    return pow(a % p, (p - 1) // 2, p) == 1


adm = [p for p in range(17, 60000)
       if (p - 1) % 8 == 0 and all(p % d for d in range(2, isqrt(p) + 1))]
for a in (2, 3, 5):
    hits = sum(1 for p in adm if is_qr(a, p))
    print(f"  sqrt({a}) exists at {hits:5d} / {len(adm)} admissible primes "
          f"(p = 1 mod 8, p < 60000) = {hits/len(adm):.4f}")
print("  sqrt2 is UNIVERSAL over admissible places (it is inside the 2-tower);")
print("  sqrt3 and sqrt5 both sit at density ~1/2, as Chebotarev demands.")
print(f"  AT THE UNIVERSE PRIME: sqrt2 yes, sqrt3 yes (p* = 1 mod 12), "
      f"sqrt5 yes (p* = -1 mod 5).")
print("  => ALL FIVE SOLIDS' metric data embeds in F_{p*}.  VERIFIED CURIOSITY,")
print("     NOT COSMOLOGY (R53/R54; A0 untouched).")

print()
print("=" * 78)
print("(6) TRANSMUTATION ARITHMETIC AND THE TWO-TRIANGLE PARTITION")
print("=" * 78)
print(f"  icosahedron faces = 20; 2*octahedron + 1*tetrahedron = "
      f"2*8 + 4 = {2*8+4}; equal: {20 == 2*8+4}")
print("  Plato's constituent-triangle partition is 3 + 1 + 1, NOT 2 classes:")
print("    half-equilateral: tetra(fire), octa(air), icosa(water)")
print("    half-square:      cube(earth)")
print("    neither:          dodecahedron(the whole) -- omitted by the")
print("                      'two-triangle' framing")

print()
print("=" * 78)
print("(7) THE ADE PRECONDITION: G IS ABELIAN BY AXIOM")
print("=" * 78)
print("  Proxigap/Domain/CodeCrystal.lean:87-93 --")
print("    variable (G : Type*) [AddCommGroup G] [Fintype G] (R : Type*) [CommRing R]")
print("    structure CodeCrystal where ...")
print("  So (G,R,H) as MACHINE-CHECKED restricts G to an ABELIAN group.")
print("  E-type (A_4, S_4, A_5) is nonabelian, hence OUTSIDE the axiomatization:")
print("  an EXTENSION FRONTIER, like R124's dynamics layer -- an addition, not")
print("  an import.  FLAG ONLY.")
