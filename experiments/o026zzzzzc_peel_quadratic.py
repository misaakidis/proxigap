"""Peeling one root of a locked register is one quadratic.

A locator (Y - a) Q reads two consecutive taps of a shift register.
The two words of a line give two jets (S0, S1, S-1). The three 2 x 2
minors of those jets are the coefficients of one quadratic in the peeled
root. A nonzero quadratic has at most two roots. If every minor vanishes,
the jets are proportional and every peel shares one slope.

[P] The certificate condition is that quadratic, over any field.
[T] The expansion and the root bound, over F_97 and F_193, on random jets
    and on the forced proportional jet. On mu_64 the grating star is that
    proportional jet, at slope 172, and the other grating bases have one root.

Runtime under a second.
The prize is not proved.
"""

import itertools
import random


def quad_value(jet_u, jet_w, peel, modulus):
    early_u = (jet_u[1] - peel * jet_u[0]) % modulus
    late_u = (jet_u[0] - peel * jet_u[2]) % modulus
    early_w = (jet_w[1] - peel * jet_w[0]) % modulus
    late_w = (jet_w[0] - peel * jet_w[2]) % modulus
    return (early_u * late_w - late_u * early_w) % modulus


def coefficients(jet_u, jet_w, modulus):
    square = (jet_u[0] * jet_w[2] - jet_u[2] * jet_w[0]) % modulus
    linear = (jet_u[2] * jet_w[1] - jet_u[1] * jet_w[2]) % modulus
    constant = (jet_u[1] * jet_w[0] - jet_u[0] * jet_w[1]) % modulus
    return square, linear, constant


def slope_at(jet_u, jet_w, peel, modulus):
    early_u = (jet_u[1] - peel * jet_u[0]) % modulus
    late_u = (jet_u[0] - peel * jet_u[2]) % modulus
    early_w = (jet_w[1] - peel * jet_w[0]) % modulus
    late_w = (jet_w[0] - peel * jet_w[2]) % modulus
    if early_w == 0 and late_w == 0:
        return None
    found = None
    for left, right in ((early_u, early_w), (late_u, late_w)):
        if right:
            now = (-left * pow(right, -1, modulus)) % modulus
            if found is None:
                found = now
            elif found != now:
                return None
        elif left:
            return None
    return found


def slopes_of(jet_u, jet_w, modulus):
    square, linear, constant = coefficients(jet_u, jet_w, modulus)
    found = []
    for peel in range(modulus):
        value = (square * peel * peel + linear * peel + constant) % modulus
        if quad_value(jet_u, jet_w, peel, modulus) != value:
            raise AssertionError(peel)
        if value == 0:
            slope = slope_at(jet_u, jet_w, peel, modulus)
            if slope is not None:
                found.append(slope)
    return (square, linear, constant), found


def check_abstract(modulus):
    generator = random.Random(modulus)
    for _trial in range(80):
        jet_u = tuple(generator.randrange(modulus) for _ in range(3))
        jet_w = tuple(generator.randrange(modulus) for _ in range(3))
        coeffs, found = slopes_of(jet_u, jet_w, modulus)
        if coeffs == (0, 0, 0):
            if len(set(found)) > 1:
                raise AssertionError(found)
        elif len(set(found)) > 2:
            raise AssertionError(found)
    jet_w = (3, 5, 7)
    scale = 4
    jet_u = tuple((scale * entry) % modulus for entry in jet_w)
    coeffs, found = slopes_of(jet_u, jet_w, modulus)
    if coeffs != (0, 0, 0) or set(found) != {(-scale) % modulus}:
        raise AssertionError((coeffs, set(found)))
    jet_u = (1, 0, 0)
    jet_w = (0, 1, 0)
    coeffs, found = slopes_of(jet_u, jet_w, modulus)
    if coeffs == (0, 0, 0) or len(set(found)) > 2:
        raise AssertionError((coeffs, found))


def model_star():
    prime = 193
    zeta = 11
    order = 64
    kernel = 4
    window = 9
    start = 23
    degree = 6
    group = [pow(zeta, index, prime) for index in range(order)]
    coarse = sorted({pow(point, 8, prime) for point in group})
    labels = sorted(
        {pow(point, kernel, prime) for point in group if pow(point, kernel, prime) != 1}
    )
    fibres = {}
    for label in labels:
        fibres.setdefault(pow(label, 2, prime), []).append(label)
    pairs = [tuple(sorted(fibre)) for fibre in fibres.values() if len(fibre) == 2]

    def columns(envelope):
        word = {
            point: ((point - 1) % prime) * envelope[pow(point, 8, prime)] % prime
            for point in group
        }
        syndrome = [
            sum(
                word[point] * pow(point, (-(order // 2 + index)) % order, prime)
                for point in group
            )
            % prime
            for index in range(order // 2)
        ]
        geometric = [1] * kernel
        basis = [[0] * (kernel * index) + geometric for index in range(degree)]
        out = []
        for locator in basis:
            out.append([
                sum(
                    coeff * syndrome[pos - index]
                    for index, coeff in enumerate(locator)
                    if 0 <= pos - index < len(syndrome)
                )
                % prime
                for pos in range(start, start + window)
            ])
        return out

    def jet(cols, base):
        sequence = [cols[0][5]] + [column[1] for column in cols]
        if any(cols[index][5] != cols[index - 1][1] for index in range(1, len(cols))):
            raise AssertionError("shift")
        contract = lambda shift: sum(base[index] * sequence[index + shift] for index in range(5)) % prime
        return (contract(1), contract(2), contract(0))

    generator = random.Random(0)
    stars = 0
    for seed in range(8):
        envelope_u = {label: generator.randrange(prime) for label in coarse}
        envelope_w = {label: generator.randrange(prime) for label in coarse}
        left = columns(envelope_u)
        right = columns(envelope_w)
        single = 0
        for left_index, right_index in itertools.combinations(range(7), 2):
            pair_a, pair_b = pairs[left_index], pairs[right_index]
            square_a = pow(pair_a[0], 2, prime)
            square_b = pow(pair_b[0], 2, prime)
            base = [(square_a * square_b) % prime, 0, (-(square_a + square_b)) % prime, 0, 1]
            coeffs, found = slopes_of(jet(left, base), jet(right, base), prime)
            if coeffs == (0, 0, 0):
                if set(found) != {172}:
                    raise AssertionError((seed, set(found)))
                stars += 1
            else:
                if len(set(found)) > 2:
                    raise AssertionError(found)
                if len(set(found)) == 1:
                    single += 1
        if seed == 0 and single != 20:
            raise AssertionError(single)
    if stars != 1:
        raise AssertionError(stars)


def main():
    for prime in (97, 193):
        check_abstract(prime)
    model_star()
    print("peel quadratic ok")


if __name__ == "__main__":
    main()
