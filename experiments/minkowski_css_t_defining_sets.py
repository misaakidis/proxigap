#!/usr/bin/env python3
"""Exact small cyclic CSS-T / star-product defining-set witnesses.

For binary cyclic CSS-T, Camps-Moreno et al., Theorem 4.8 says
    I2 subset I1 and 0 not in I1 + I1 + I2 (mod n).
This file checks an equal-orbit-mass PASS/FAIL pair at n=15, p=2.

It also checks the same exponent geometry as a monomial star-product
inclusion over F_31, where mu_15 is present.  The latter is only the
algebraic inclusion used in Krishna--Tillich-style constructions.
"""

from itertools import product


def frobenius_orbit(n: int, p: int, seed: int) -> frozenset[int]:
    orbit: set[int] = set()
    value = seed % n
    while value not in orbit:
        orbit.add(value)
        value = (p * value) % n
    return frozenset(orbit)


def triple_zero_witness(
    left: frozenset[int], right: frozenset[int], n: int
) -> tuple[int, int, int] | None:
    return next(
        (
            (a, b, c)
            for a, b, c in product(left, left, right)
            if (a + b + c) % n == 0
        ),
        None,
    )


def css_t_holds(i1: frozenset[int], i2: frozenset[int], n: int) -> bool:
    return i2 <= i1 and triple_zero_witness(i1, i2, n) is None


def main() -> None:
    n = 15
    c0 = frobenius_orbit(n, 2, 0)
    c1 = frobenius_orbit(n, 2, 1)
    c3 = frobenius_orbit(n, 2, 3)
    assert c0 == frozenset({0})
    assert c1 == frozenset({1, 2, 4, 8})
    assert c3 == frozenset({3, 6, 9, 12})

    binary_pairs = {
        "PASS": (c0 | c1, c1),
        "FAIL": (c0 | c3, c3),
    }
    for label, (i1, i2) in binary_pairs.items():
        witness = triple_zero_witness(i1, i2, n)
        print(
            f"binary {label}: |I1|={len(i1)}, |I2|={len(i2)}, "
            f"I1={sorted(i1)}, I2={sorted(i2)}, witness={witness}, "
            f"CSS-T={css_t_holds(i1, i2, n)}"
        )

    # Since 15 | 31-1, evaluation on mu_15 is over F_31.  For monomial
    # spaces V_A, V_A*V_A subset V_A^perp iff A+A+A avoids 0 mod 15.
    for label, degrees in {"PASS": c1, "FAIL": c3}.items():
        witness = triple_zero_witness(degrees, degrees, n)
        print(
            f"F_31 star-product {label}: |A|={len(degrees)}, "
            f"A={sorted(degrees)}, triple-zero witness={witness}, "
            f"V_A*V_A subset V_A^perp={witness is None}"
        )


if __name__ == "__main__":
    main()
