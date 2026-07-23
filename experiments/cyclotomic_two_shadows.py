#!/usr/bin/env python3
"""One parent, two shadows: Z[zeta_8] -> octagonal point set AND -> mu_8 in F_p.

Backs notes/physical_crystal_of_the_domain.md. The cyclotomic lattice
L = Z[zeta_8] (rank phi(8) = 4) has two standard shadows:

  GEOMETRIC (cut-and-project): physical embedding s1(zeta) = e^{i pi/4},
  internal embedding s3(zeta) = e^{3 i pi/4}; the model set
  {s1(x) : x in L, |s3(x)| <= R} is the 8-fold quasicrystal point set
  (Ammann-Beenker vertices arise this way with the canonical window).

  ARITHMETIC (reduction mod p): for p = 17 = Phi_8(2), the map zeta -> 2
  is a ring homomorphism L -> F_17 sending the C_8 orbit <zeta> to the
  dilation group mu_8 = <2> - our information-crystal domain at f = 1.

The SAME C_8 action (multiplication by zeta) is a 45-degree rotation of the
geometric shadow and the dilation x -> 2x of the arithmetic shadow.
At f = 2 (p = 7) the arithmetic shadow degrades: Phi_8 has no root in F_7,
the octagon is only visible in F_49 (conjugate vertices identified).
"""

import cmath
import itertools

Z8 = cmath.exp(1j * cmath.pi / 4)          # physical embedding of zeta_8
Z8_INT = cmath.exp(3j * cmath.pi / 4)      # internal (Galois-conjugate) embedding


def embed(a, z):
    """a = (a0,a1,a2,a3) integer coeffs of 1, zeta, zeta^2, zeta^3."""
    return sum(ai * z**i for i, ai in enumerate(a))


def mult_by_zeta(a):
    """Multiplication by zeta on coefficients: zeta^4 = -1."""
    a0, a1, a2, a3 = a
    return (-a3, a0, a1, a2)


def main():
    # --- arithmetic shadow: p = 17 = Phi_8(2) ------------------------------
    p = 17
    assert 2**4 + 1 == p, "Phi_8(2) = 17: the prime IS the cyclotomic value"
    mu8 = [pow(2, j, p) for j in range(8)]
    assert len(set(mu8)) == 8 and pow(2, 8, p) == 1
    print(f"[A] Phi_8(2) = 2^4+1 = {p}; zeta -> 2 gives mu_8 = <2> mod 17 = {sorted(mu8)}")

    # ring-hom check on random-ish lattice points: embed-then-reduce respects +,*
    def red(a):  # reduction L -> F_p via zeta -> 2
        return sum(ai * pow(2, i, p) for i, ai in enumerate(a)) % p

    x, y = (1, -2, 0, 3), (2, 1, -1, 0)
    # product in L: multiply polynomials mod X^4 + 1
    prod = [0] * 4
    for i, xi in enumerate(x):
        for j, yj in enumerate(y):
            k, sign = (i + j) % 4, (-1) ** ((i + j) // 4)
            prod[k] += sign * xi * yj
    assert red(tuple(prod)) == (red(x) * red(y)) % p
    assert red(tuple(xi + yi for xi, yi in zip(x, y))) == (red(x) + red(y)) % p
    print("[A] zeta -> 2 is a ring homomorphism Z[zeta_8] -> F_17  OK")

    # --- geometric shadow: cut-and-project model set -----------------------
    N, R = 2, 1.8
    box = set(itertools.product(range(-N, N + 1), repeat=4))
    assert all(mult_by_zeta(a) in box for a in box), "box closed under zeta (exact)"
    model = {a for a in box if abs(embed(a, Z8_INT)) <= R}
    # no lattice point within 1e-9 of the window boundary -> membership is stable
    margin = min(abs(abs(embed(a, Z8_INT)) - R) for a in box)
    assert margin > 1e-9, "window boundary must not graze a lattice point"
    # |s3(zeta x)| = |s3(x)| and the box is zeta-closed => model set zeta-invariant
    assert {mult_by_zeta(a) for a in model} == model
    # physical embedding is injective on the lattice -> projected point set is
    # exactly 8-fold symmetric (multiplication by zeta = rotation by 45 degrees)
    pts = [embed(a, Z8) for a in model]
    assert len({(round(z.real, 6), round(z.imag, 6)) for z in pts}) == len(model)
    print(f"[G] model set from box N={N}, window R={R}: {len(model)} points, "
          f"zeta-invariant upstairs (exact) -> 8-fold symmetric projection  OK")

    # the C_8 orbit of 1 upstairs: octagon downstairs-geometric, mu_8 downstairs-mod-p
    orbit = [(1, 0, 0, 0)]
    for _ in range(7):
        orbit.append(mult_by_zeta(orbit[-1]))
    geo = [embed(a, Z8) for a in orbit]
    ari = [red(a) for a in orbit]
    assert all(abs(abs(z) - 1) < 1e-12 for z in geo), "octagon on the unit circle"
    assert sorted(ari) == sorted(mu8), "same orbit reduces onto mu_8"
    print("[G+A] one C_8 orbit upstairs -> regular octagon (geometric) AND mu_8 (mod 17)")

    # --- f = 2 degradation: p = 7 ------------------------------------------
    assert all((x**4 + 1) % 7 != 0 for x in range(7)), "Phi_8 has no root in F_7"
    f = 1
    while pow(7, f, 8) != 1:
        f += 1
    assert f == 2
    print("[F] p=7: Phi_8 rootless in F_7, f = ord_8(7) = 2 -> octagon only in F_49 "
          "(conjugate vertices identified)  OK")


if __name__ == "__main__":
    main()
