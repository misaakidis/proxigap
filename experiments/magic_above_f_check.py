#!/usr/bin/env python3
"""
Check the monomial-row power sums above the prime-field f=1 fence.

This is deliberately an *algebraic* extension of f_transversal_T_check.py:
Krishna--Tillich formulate their transversal U_{1,3} theorem for prime
physical dimension.  For F_(p^f) rows, this script checks the same
pair/triple/norm sums and the nonzero cubic coefficient, but does not claim a
prime-power-qudit gate theorem or an F_p-rational CSS construction.

Atoms:
  * (8, 17): the f=1 hydrogen control;
  * (16, 3, 4): mu_16 in F_81, the verified delineation example;
  * (8, 7, 2): a small circle atom, because 8 divides 7+1.
"""

from itertools import combinations


def factor_set(value):
    factors, divisor = set(), 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.add(divisor)
            value //= divisor
        divisor += 1
    if value > 1:
        factors.add(value)
    return factors


def multiplicative_order(a, n):
    assert n > 1 and a % n
    value, order = a % n, 1
    while value != 1:
        value = (value * a) % n
        order += 1
    return order


class FiniteField:
    """F_p[t] / (modulus), with elements encoded in base p."""

    def __init__(self, p, modulus):
        assert modulus[-1] == 1
        self.p = p
        self.modulus = tuple(modulus)
        self.degree = len(modulus) - 1
        self.order = p ** self.degree

    def coefficients(self, value):
        result = []
        for _ in range(self.degree):
            result.append(value % self.p)
            value //= self.p
        return result

    def encode(self, coefficients):
        value = 0
        for coefficient in reversed(coefficients):
            value = value * self.p + coefficient % self.p
        return value

    def add(self, left, right):
        return self.encode(
            [a + b for a, b in zip(self.coefficients(left),
                                   self.coefficients(right))]
        )

    def mul(self, left, right):
        a, b = self.coefficients(left), self.coefficients(right)
        product = [0] * (2 * self.degree - 1)
        for i, left_coefficient in enumerate(a):
            for j, right_coefficient in enumerate(b):
                product[i + j] = (product[i + j] +
                                  left_coefficient * right_coefficient) % self.p
        for power in range(len(product) - 1, self.degree - 1, -1):
            coefficient = product[power]
            if coefficient:
                for j in range(self.degree):
                    product[power - self.degree + j] = (
                        product[power - self.degree + j]
                        - coefficient * self.modulus[j]
                    ) % self.p
        return self.encode(product[:self.degree])

    def power(self, base, exponent):
        result = 1
        while exponent:
            if exponent & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            exponent //= 2
        return result

    def primitive_element(self):
        for candidate in range(2, self.order):
            if all(self.power(candidate, (self.order - 1) // divisor) != 1
                   for divisor in factor_set(self.order - 1)):
                return candidate
        raise ValueError("no primitive element found")


def mu_n(field, n):
    assert (field.order - 1) % n == 0
    zeta = field.power(field.primitive_element(), (field.order - 1) // n)
    return [field.power(zeta, exponent) for exponent in range(n)]


def power_sum(field, domain, exponents):
    total = 0
    exponent = sum(exponents)
    for point in domain:
        total = field.add(total, field.power(point, exponent))
    return total


def frobenius_closure(n, p, window):
    closure = set()
    for exponent in window:
        current = exponent % n
        while current not in closure:
            closure.add(current)
            current = (p * current) % n
    return sorted(closure)


def audit(label, n, p, field):
    f = multiplicative_order(p, n)
    domain = mu_n(field, n)
    r = (n - 1) // 3
    degrees = list(range(r + 1))  # 0 is H1; 1,...,r are H0.
    pair_ok = all(power_sum(field, domain, pair) == 0
                  for pair in combinations(degrees, 2))
    triple_ok = all(power_sum(field, domain, triple) == 0
                    for triple in combinations(degrees, 3))
    h0_norms_ok = all(power_sum(field, domain, (degree, degree)) == 0
                      for degree in degrees[1:])
    epsilon = power_sum(field, domain, (0, 0, 0))
    closure = frobenius_closure(n, p, range(1, r + 1))
    status = "PASS" if pair_ok and triple_ok and h0_norms_ok and epsilon else "FAIL"
    return (f"{label:15} n={n:>2}, p={p:>2}, F_{field.order:<2}, f={f}; "
            f"|closure[1..{r}]|={len(closure):>2}; {status}; epsilon={epsilon}")


def main():
    # t^4 + t + 2 is irreducible over F_3; t^2 + 1 is irreducible over F_7.
    atoms = [
        ("f=1 control", 8, 17, FiniteField(17, [1, 1])),
        ("F_81 atom", 16, 3, FiniteField(3, [2, 1, 0, 0, 1])),
        ("circle F_49", 8, 7, FiniteField(7, [1, 0, 1])),
    ]
    print("Monomial H=[1,x,...,x^floor((n-1)/3)] power-sum audit")
    print("PASS = analogous pair/triple/H0-norm sums vanish and epsilon != 0.")
    for atom in atoms:
        print(audit(*atom))


if __name__ == "__main__":
    main()
