"""The break is one quantum at the octave above the hole.

On mu_64 every one-hole disagreement is a union of mu_4-cosets with one
point removed. Its octave energies satisfy E_0 = E_1 = 1, the energy of
that one point. The next octave reads the breaks:

    E_2 = (3 - 4*epsilon)^2 + 16*beta

where epsilon is 1 when the partner bin is filled and beta is the number
of antipodal pairs taken in exactly one bin. The 21 gratings are exactly
the masks with E_2 = 1. Every break has E_2 >= 25.

[P] The two low energies and the formula for E_2, by antipodal balance
    of a mu_4-coset. The class sizes are C(7, 2) = 21 and the five
    break classes 210, 420, 1120, 560, 672.
[T] On the eight carrier envelopes of the one-hole minor, every grating
    certifies, and the further certificates have E_2 in {25, 57, 65, 89}.
    The value 33 does not occur on these eight envelopes. The further
    counts are 15, 5, 9, 9, 6, 11, 12, 12.

Runtime under a second.
The prize is not proved.
"""

import itertools
import random
from collections import Counter

P = 193
Z = 11
N = 64
K = 32
M = 4
A_WIN = 9
T_ERR = 23
D = 6


def energies(exponents):
    out = []
    for level in range(6):
        modulus = N >> level
        half = modulus >> 1
        counts = [0] * modulus
        for exponent in exponents:
            counts[exponent % modulus] += 1
        out.append(
            sum((counts[bin_] - counts[bin_ + half]) ** 2 for bin_ in range(half))
        )
    return tuple(out)


def parseval(vector, weight):
    return sum(vector[level] << (5 - level) for level in range(6)) == weight * (N - weight)


def mu_group():
    return [pow(Z, i, P) for i in range(N)]


def main():
    if energies([0]) != (1, 1, 1, 1, 1, 1):
        raise AssertionError("point")
    if energies([0, N // 2]) != (0, 4, 4, 4, 4, 4):
        raise AssertionError("diameter")

    mu = mu_group()
    log = {point: exponent for exponent, point in enumerate(mu)}
    subgroup = [point for point in mu if pow(point, M, P) == 1]
    remaining = set(mu)
    fine = []
    for point in mu:
        if point not in remaining:
            continue
        block = frozenset((point * step) % P for step in subgroup)
        remaining -= set(block)
        fine.append(block)
    x0 = mu[0]
    y0 = pow(x0, M, P)
    if y0 != 1:
        raise AssertionError(y0)
    labels = sorted({pow(point, M, P) for point in mu if pow(point, M, P) != y0})
    fibres = {}
    for label in labels:
        fibres.setdefault(pow(label, 2, P), []).append(label)
    partner = next(label for label in labels if pow(label, 2, P) == 1)
    doubletons = [pair for pair in fibres.values() if len(pair) == 2]
    if len(doubletons) != 7 or fibres[1] != [partner]:
        raise AssertionError(len(doubletons))

    def exponents_of(roots):
        wanted = set(roots) | {y0}
        out = []
        for block in fine:
            label = pow(next(iter(block)), M, P)
            if label == y0:
                out.extend(log[point] for point in block if point != x0)
            elif label in wanted:
                out.extend(log[point] for point in block)
        return out

    def breaks_of(roots):
        taken = set(roots)
        return sum(sum(label in taken for label in pair) == 1 for pair in doubletons)

    classes = Counter()
    polynomials = []
    for roots in itertools.combinations(labels, 5):
        epsilon = int(partner in roots)
        beta = breaks_of(roots)
        vector = energies(exponents_of(roots))
        predicted = (3 - 4 * epsilon) ** 2 + 16 * beta
        if vector[0] != 1 or vector[1] != 1 or vector[2] != predicted:
            raise AssertionError((epsilon, beta, vector))
        if not parseval(vector, 23):
            raise AssertionError(vector)
        classes[(epsilon, beta, predicted)] += 1
        coefficient = [1]
        for root in roots:
            coefficient = [0] + coefficient
            for index in range(len(coefficient) - 1):
                coefficient[index] = (coefficient[index] - root * coefficient[index + 1]) % P
        while len(coefficient) < D:
            coefficient.append(0)
        polynomials.append((coefficient[:D], predicted))
    expected = {
        (1, 0, 1): 21,
        (0, 1, 25): 210,
        (1, 2, 33): 420,
        (0, 3, 57): 1120,
        (1, 4, 65): 560,
        (0, 5, 89): 672,
    }
    if dict(classes) != expected or sum(expected.values()) != 3003:
        raise AssertionError(dict(classes))

    def syndrome(word):
        values = [0] * (N // 2)
        for index in range(N // 2):
            shift = K + index
            values[index] = sum(
                word[point] * pow(point, (-shift) % N, P) for point in mu
            ) % P
        return values

    def columns(word):
        values = syndrome(word)
        geometric = [pow(x0, M - 1 - step, P) for step in range(M)]
        basis = [[0] * (M * index) + geometric for index in range(D)]
        out = []
        for locator in basis:
            column = []
            for pos in range(T_ERR, T_ERR + A_WIN):
                column.append(
                    sum(
                        coeff * values[pos - index]
                        for index, coeff in enumerate(locator)
                        if 0 <= pos - index < len(values)
                    )
                    % P
                )
            out.append(column)
        return out

    def image(cols, vector):
        total = [0] * A_WIN
        for index, value in enumerate(vector):
            if value:
                for row in range(A_WIN):
                    total[row] = (total[row] + value * cols[index][row]) % P
        return total

    def gamma_of(left_image, right_image):
        found = None
        if not any(right_image):
            return None
        for left_entry, right_entry in zip(left_image, right_image):
            if right_entry:
                found_now = (-left_entry * pow(right_entry, -1, P)) % P
                if found is None:
                    found = found_now
                elif found != found_now:
                    return None
            elif left_entry:
                return None
        return found

    coarse_labels = sorted({pow(point, 8, P) for point in mu})
    generator = random.Random(0)
    per_seed = []
    for _seed in range(8):
        envelope_u = {label: generator.randrange(P) for label in coarse_labels}
        envelope_w = {label: generator.randrange(P) for label in coarse_labels}
        left_word = {
            point: ((point - x0) % P) * envelope_u[pow(point, 8, P)] % P for point in mu
        }
        right_word = {
            point: ((point - x0) % P) * envelope_w[pow(point, 8, P)] % P for point in mu
        }
        left = columns(left_word)
        right = columns(right_word)
        hits = Counter()
        for coefficient, energy in polynomials:
            if gamma_of(image(left, coefficient), image(right, coefficient)) is not None:
                hits[energy] += 1
        per_seed.append(dict(hits))
    expected_hits = [
        {1: 21, 25: 10, 57: 3, 89: 2},
        {1: 21, 57: 1, 65: 2, 89: 2},
        {1: 21, 57: 5, 65: 2, 89: 2},
        {1: 21, 57: 8, 89: 1},
        {1: 21, 57: 4, 89: 2},
        {1: 21, 57: 6, 65: 2, 89: 3},
        {1: 21, 57: 4, 65: 4, 89: 4},
        {1: 21, 89: 5, 57: 5, 65: 2},
    ]
    if per_seed != expected_hits:
        raise AssertionError(per_seed)
    further = [sum(count for energy, count in hits.items() if energy != 1) for hits in per_seed]
    if further != [15, 5, 9, 9, 6, 11, 12, 12]:
        raise AssertionError(further)
    print("octave energy ok", dict(classes))


if __name__ == "__main__":
    main()
