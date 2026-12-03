"""Section 359. Check the parity-resolved Euler product and collision energy.

The toy comparison uses exact Fourier arithmetic in an auxiliary field.
The prize fixture exhausts 256 fixed orientations and 4,480 triples each.
Runtime is a few seconds.
"""

from collections import Counter
from itertools import combinations, product
from math import isqrt, prod
from random import Random

import o026gb_mixed_stratum as mixed
from o026zzzzzzxu_real_dipoles import N, R
from o026zzzzzy00_chord_line_arrangement import signed_options


def moving_records(options, available, p):
    records = []
    for orbits in combinations(available, 3):
        for choices in product(*(options[o] for o in orbits)):
            roots, chords = zip(*choices)
            records.append(([x for pair in roots for x in pair], sum(chords) % p, prod(chords) % p))
    return records


def moving_euler_product(options, available, p):
    coefficients = [Counter({(0, 1): 1}), Counter(), Counter(), Counter()]
    for orbit in available:
        for degree in range(3, 0, -1):
            for (_, q) in options[orbit]:
                for (s, mult), count in coefficients[degree - 1].items():
                    coefficients[degree][(s + q) % p, mult * q % p] += count
    return coefficients[3]


def evaluate(records, core_chords, fixed_sum, p):
    counts = Counter()
    lines = [(s, pow(mult, -1, p)) for _, s, mult in records]
    for signs in product((1, -1), repeat=len(core_chords)):
        j = (fixed_sum + sum(a * b for a, b in zip(signs, core_chords))) % p
        sign = prod(signs)
        counts.update(sign * (j + s) * inverse % p for s, inverse in lines)
    return counts


def fourier_energy(counts, records, core_chords, j0, p):
    # Use an exact primitive p-th root in an auxiliary field, with modulus
    # larger than the largest possible integer collision energy.
    auxiliary, root = 26249, 11971
    assert all(auxiliary % d for d in range(2, isqrt(auxiliary) + 1))
    assert root != 1 and pow(root, p, auxiliary) == 1
    assert sum(counts.values()) ** 2 < auxiliary
    phase = [pow(root, i, auxiliary) for i in range(p)]
    halves = pow(2, -1, auxiliary)
    transforms = []
    for t in range(p):
        total = 0
        for _, s, mult in records:
            inverse = pow(mult, -1, p)
            for sign in (1, -1):
                frequency = t * sign * inverse % p
                even = prod(phase[frequency * q % p] + phase[-frequency * q % p] for q in core_chords)
                odd = prod(phase[frequency * q % p] - phase[-frequency * q % p] for q in core_chords)
                total += phase[frequency * (j0 + s) % p] * (even + sign * odd) * halves
        value = total % auxiliary
        assert value == sum(count * phase[t * z % p] for z, count in counts.items()) % auxiliary
        transforms.append(value)
    energy = (
        sum(transforms[t] * transforms[-t % p] for t in range(p)) * pow(p, -1, auxiliary)
    ) % auxiliary
    assert energy == sum(count**2 for count in counts.values())
    return energy


def check_product_norms():
    terms = ((-2, 1), (-1, -4), (0, 6), (1, -4), (2, 1))

    def trace(exponent):
        return 0 if exponent % (N // 2) else (-1) ** (exponent // (N // 2) % 2)

    moments = Counter(
        sum(c * d * trace(j * a + k * b) for (j, c), (k, d) in product(terms, repeat=2))
        for a, b in combinations(range(1, N // 2, 2), 2)
    )
    assert moments == {36: 1920, 34: 64, 6: 32}
    assert 256**64 < 2**3 * R**2 and 144**64 < 2**4 * R**2


def check():
    check_product_norms()
    toy = mixed.Line(32, 16, 193)
    root = next(i for i in range(193) if i * i % 193 == toy.pt[1])
    d0, options = signed_options(toy, range(1, 8))
    records = moving_records(options, range(3, 8), toy.q)
    assert moving_euler_product(options, range(3, 8), toy.q) == Counter(
        (s, mult) for _, s, mult in records
    )
    chord = options[1][0][1]
    fixed = [1] + [toy.pt[i] for i in toy.build([17], [1], [0], [], [], [2])]
    p0 = -pow(toy.pt[1], 7, toy.q) % toy.q
    constant = pow(root * toy.pt[1], 3, toy.q) * prod(root - x for x in fixed) * d0**2
    constant = constant * pow(root * p0 % toy.q, -1, toy.q) % toy.q
    counts = evaluate(records, [chord], 1, toy.q)
    direct = Counter()
    for sheet in (0, 1):
        errors = toy.build([17], [1], [sheet], [], [], [2])
        for roots, _, _ in records:
            gamma = toy.gamma(errors + roots)
            z = 0 if gamma is None else constant * pow(gamma, -1, toy.q) % toy.q
            direct[z] += 1
    assert direct == counts
    energy = fourier_energy(counts, records, [chord], 1, toy.q)
    assert (sum(counts.values()), len(counts), energy) == (160, 104, 308)
    print("N=32 (selections, inverse values including zero, energy):", sum(counts.values()), len(counts), energy)

    rng = Random(359)
    t = mixed.W.order_n_elt(2 * N, R)
    zeta = t * t % R
    line = mixed.Line(N, N // 2, R)
    line.pt = [pow(zeta, i, R) for i in range(N)]
    line.su, line.sw = mixed.W.reduce_line(mixed.line_for(N, N // 2), zeta, R)
    for _ in range(500):
        order = rng.sample(range(1, N // 4), N // 4 - 1)
        mirror, anti, full, available = order[:31], order[31:35], order[35:47], order[47:]
        patterns = mixed.pin_patterns(N, anti, 0)
        if patterns:
            break
    else:
        raise AssertionError("No pinned prize fixture")
    d0, options = signed_options(line, mirror + available)
    records = moving_records(options, available, R)
    chords = [options[orbit][0][1] for orbit in mirror]
    j0 = (1 + sum(chords[8:])) % R
    counts = evaluate(records, chords[:8], j0, R)
    assert len(counts) == sum(counts.values()) == 1146880 and 0 not in counts

    base = line.build([N // 2 + 1], mirror, [0] * len(mirror), anti, patterns[0], full)
    roots = [1] + [line.pt[i] for i in base]
    p0 = -pow(zeta, N // 4 - 1, R) % R
    constant = pow(t * zeta, 3, R) * prod(t - x for x in roots) * d0**2
    constant = constant * pow(t * p0 % R, -1, R) % R
    for _ in range(64):
        sheets = [rng.randrange(2) for _ in range(8)]
        signs = [(-1) ** sheet for sheet in sheets]
        prefix = line.build([N // 2 + 1], mirror, sheets + [0] * 23, anti, patterns[0], full)
        moving, s, mult = rng.choice(records)
        j = (j0 + sum(a * b for a, b in zip(signs, chords))) % R
        z = prod(signs) * (j + s) * pow(mult, -1, R) % R
        assert line.gamma(prefix + moving) == constant * pow(z, -1, R) % R
    print("BLS12-381: 1146880 distinct challenges across 256 fixed orientations")


if __name__ == "__main__":
    check()
