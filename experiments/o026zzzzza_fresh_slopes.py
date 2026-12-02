"""The star of a grating reuses one slope. The other breaks open fresh ones.

An energy-25 mask is a grating with the partner replaced by one foreign
label. Its locator is the grating minus a scalar times the even pullback
Q = (Y^2 - s1)(Y^2 - s2). A slope is a linear condition on the locator, so
the whole star inherits the grating slope whenever Q lies on it.

[P] (Y - a) Q = (Y + 1) Q - (1 + a) Q. If both terms have slope gamma, so
    does every mask in the star, as long as the image stays nonzero.
    Every energy-25 mask arises once: two intact pairs plus one singleton.
[T] On the eight carrier envelopes, Q shares the grating slope for exactly
    one of the 21 gratings, on the first envelope, at slope 172. All ten
    neighbors inherit it. No other energy-25 mask certifies. The gratings
    use 21, 21, 21, 20, 21, 21, 20, 21 slopes. The slopes of masks with
    positive octave energy, outside that set, number 5, 3, 7, 6, 6, 9, 8, 10.

Runtime under a second.
The prize is not proved.
"""

import itertools
import random

P = 193
Z = 11
N = 64
K = 32
M = 4
A_WIN = 9
T_ERR = 23
D = 6


def mu_group():
    return [pow(Z, i, P) for i in range(N)]


def coeff_of(roots):
    coeff = [1]
    for root in roots:
        coeff = [0] + coeff
        for index in range(len(coeff) - 1):
            coeff[index] = (coeff[index] - root * coeff[index + 1]) % P
    while len(coeff) < D:
        coeff.append(0)
    return coeff[:D]


def even_pullback(pair_a, pair_b):
    square_a = pow(pair_a[0], 2, P)
    square_b = pow(pair_b[0], 2, P)
    return [
        (square_a * square_b) % P,
        0,
        (-(square_a + square_b)) % P,
        0,
        1,
        0,
    ]


def syndrome(mu, word):
    values = [0] * (N // 2)
    for index in range(N // 2):
        shift = K + index
        values[index] = sum(word[point] * pow(point, (-shift) % N, P) for point in mu) % P
    return values


def columns(mu, word, x0):
    values = syndrome(mu, word)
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
    if not any(right_image):
        return None
    found = None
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


def main():
    mu = mu_group()
    x0 = mu[0]
    labels = sorted({pow(point, M, P) for point in mu if pow(point, M, P) != 1})
    fibres = {}
    for label in labels:
        fibres.setdefault(pow(label, 2, P), []).append(label)
    partner = next(label for label in labels if pow(label, 2, P) == 1)
    if partner != P - 1:
        raise AssertionError(partner)
    pairs = [tuple(sorted(fibre)) for fibre in fibres.values() if len(fibre) == 2]
    if len(pairs) != 7:
        raise AssertionError(len(pairs))

    # The star identity, for every grating and every foreign label.
    stars = []
    for left_index, right_index in itertools.combinations(range(7), 2):
        pair_a, pair_b = pairs[left_index], pairs[right_index]
        pullback = even_pullback(pair_a, pair_b)
        grating = coeff_of(pair_a + pair_b + (partner,))
        rebuilt = [0] * D
        for index, value in enumerate(pullback):
            rebuilt[index] = (rebuilt[index] + value) % P
            if index + 1 < D:
                rebuilt[index + 1] = (rebuilt[index + 1] + value) % P
        if rebuilt != grating:
            raise AssertionError(rebuilt)
        banned = set(pair_a + pair_b + (partner,))
        star = [label for label in labels if label not in banned]
        if len(star) != 10:
            raise AssertionError(len(star))
        for label in star:
            neighbor = [(grating[index] - (1 + label) * pullback[index]) % P for index in range(D)]
            if neighbor != coeff_of(pair_a + pair_b + (label,)):
                raise AssertionError(label)
        stars.append((pullback, grating, star))
    if len(stars) != 21:
        raise AssertionError(len(stars))

    def energy_of(roots):
        taken = set(roots)
        broken = sum(sum(label in taken for label in pair) == 1 for pair in pairs)
        epsilon = int(partner in taken)
        return (3 - 4 * epsilon) ** 2 + 16 * broken

    polynomials = []
    energy_25 = 0
    for roots in itertools.combinations(labels, 5):
        energy = energy_of(roots)
        if energy == 25:
            energy_25 += 1
        polynomials.append((coeff_of(roots), energy))
    if energy_25 != 210 or len(polynomials) != 3003:
        raise AssertionError((energy_25, len(polynomials)))

    coarse = sorted({pow(point, 8, P) for point in mu})
    generator = random.Random(0)
    grating_counts = []
    fresh_counts = []
    shared_counts = []
    star_hits = []
    for _seed in range(8):
        envelope_u = {label: generator.randrange(P) for label in coarse}
        envelope_w = {label: generator.randrange(P) for label in coarse}
        left_word = {
            point: ((point - x0) % P) * envelope_u[pow(point, 8, P)] % P for point in mu
        }
        right_word = {
            point: ((point - x0) % P) * envelope_w[pow(point, 8, P)] % P for point in mu
        }
        left = columns(mu, left_word, x0)
        right = columns(mu, right_word, x0)
        grating_slopes = set()
        loud_slopes = set()
        energy_25_slopes = set()
        for coefficient, energy in polynomials:
            slope = gamma_of(image(left, coefficient), image(right, coefficient))
            if slope is None:
                continue
            if energy == 1:
                grating_slopes.add(slope)
            else:
                loud_slopes.add(slope)
                if energy == 25:
                    energy_25_slopes.add(slope)
        fresh = loud_slopes - grating_slopes
        shared = loud_slopes & grating_slopes
        grating_counts.append(len(grating_slopes))
        fresh_counts.append(len(fresh))
        shared_counts.append(len(shared))

        hits = []
        for pullback, grating, star in stars:
            grating_slope = gamma_of(image(left, grating), image(right, grating))
            pullback_slope = gamma_of(image(left, pullback), image(right, pullback))
            if grating_slope is None or pullback_slope != grating_slope:
                continue
            inherited = []
            for label in star:
                neighbor = [
                    (grating[index] - (1 + label) * pullback[index]) % P for index in range(D)
                ]
                inherited.append(gamma_of(image(left, neighbor), image(right, neighbor)))
            hits.append((grating_slope, inherited))
        star_hits.append(hits)
        if energy_25_slopes and energy_25_slopes != {hit[0] for hit in hits}:
            raise AssertionError(energy_25_slopes)

    if grating_counts != [21, 21, 21, 20, 21, 21, 20, 21]:
        raise AssertionError(grating_counts)
    if fresh_counts != [5, 3, 7, 6, 6, 9, 8, 10]:
        raise AssertionError(fresh_counts)
    if shared_counts != [1, 0, 1, 2, 0, 0, 2, 1]:
        raise AssertionError(shared_counts)
    if any(len(hits) for hits in star_hits[1:]):
        raise AssertionError(star_hits)
    if len(star_hits[0]) != 1 or star_hits[0][0][0] != 172:
        raise AssertionError(star_hits[0])
    if star_hits[0][0][1] != [172] * 10:
        raise AssertionError(star_hits[0][0][1])
    if any(count <= 0 for count in fresh_counts):
        raise AssertionError(fresh_counts)
    print("fresh slopes ok", fresh_counts)


if __name__ == "__main__":
    main()
