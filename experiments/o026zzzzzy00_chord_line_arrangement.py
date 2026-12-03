"""Section 358. Check the line arrangement for several moving chord factors.

Verify the signed chord normalization and triple-move challenge formula
against direct syndrome tests at N=32 and at the prize prime. Runs in a
few seconds.
"""

from itertools import combinations, product
from math import comb, prod
from random import Random

import o026gb_mixed_stratum as mixed
import ns1011_squeezed_window as ring
from o026zzzzzzxu_real_dipoles import N, R
from o026zzzzzzxx_folded_dipoles import embed, unit


def signed_options(line, available):
    zeta = line.pt[1]
    p = line.q
    d0 = (1 - pow(zeta, -1, p)) % p
    options = {}
    for orbit in available:
        choices = []
        for sheet in (0, 1):
            roots = line.orbs[orbit][2 * sheet:2 * sheet + 2]
            exponent = 2 * roots[0] - 1
            chord = sum(pow(line.pt[i], -1, p) for i in roots) * pow(d0, -1, p) % p
            normalized = (
                -pow(zeta, (1 - exponent) // 2, p)
                * (1 - pow(zeta, exponent, p))
                * pow((1 - zeta) % p, -1, p)
            ) % p
            assert chord == normalized
            choices.append((roots, chord))
        options[orbit] = choices
    return d0, options


def compare(line, t, fixed, available, direct_checks, rng):
    p = line.q
    d0, options = signed_options(line, available)
    roots = [1] + [line.pt[i] for i in fixed]
    j = sum(pow(x, -1, p) for x in roots) * pow(d0, -1, p) % p
    fixed_product = -pow(line.pt[1], line.n // 4 - 1, p) % p
    constant = (
        pow(t * line.pt[1], 3, p) * prod(t - x for x in roots)
        * d0**2 * pow(t * fixed_product % p, -1, p)
    ) % p
    choices = [
        (i, k, l, sheets)
        for i, k, l in combinations(available, 3)
        for sheets in product((0, 1), repeat=3)
    ]
    direct = set(rng.sample(range(len(choices)), min(len(choices), direct_checks)))
    lines = set()
    values = set()
    dead = 0
    for index, (i, k, l, sheets) in enumerate(choices):
        picked = [options[orbit][sheet] for orbit, sheet in zip((i, k, l), sheets)]
        chords = [chord for _, chord in picked]
        total, mult = sum(chords) % p, prod(chords) % p
        slope = pow(mult, -1, p)
        intercept = total * slope % p
        lines.add((slope, intercept))
        z = (j * slope + intercept) % p
        gamma = None if z == 0 else constant * pow(z, -1, p) % p
        if gamma is None:
            dead += 1
        else:
            values.add(gamma)
        if index in direct:
            errors = fixed + [x for pair, _ in picked for x in pair]
            assert line.gamma(errors) == gamma
    return len(choices), len(lines), len(values), dead


def check_chord_norm():
    for n in (16, 32, 64, 128, 256):
        for exponents in ((3, 5), (3, 7, 11), (3, 5, 7, n - 3)):
            upper = ring.mono(n, 0)
            lower = ring.mono(n // 2, 0)
            for a in exponents:
                upper = ring.mul(upper, unit(n, a))
                lower = ring.mul(lower, unit(n // 2, a))
            other = [(-1) ** j * c for j, c in enumerate(upper)]
            sign = (-1) ** sum((a - 1) // 2 for a in exponents)
            assert ring.mul(upper, other) == embed([sign * c for c in lower])


def check():
    check_chord_norm()
    rng = Random(358)
    toy = mixed.Line(32, 16, 193)
    t_toy = next(i for i in range(193) if i * i % 193 == toy.pt[1])
    fixed = toy.build([17], [1], [0], [], [], [2])
    toy_result = compare(toy, t_toy, fixed, range(3, 8), 80, rng)
    assert toy_result == (80, 80, 64, 0)
    print("N=32 (selections, lines, challenges, dead):", toy_result)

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
        raise AssertionError("No pinned three-move fixture")
    fixed = line.build([N // 2 + 1], mirror, [0] * len(mirror), anti, patterns[0], full)
    prize_result = compare(line, t, fixed, available, 128, rng)
    assert prize_result == (4480, 4480, 4480, 0)
    excluded = 4 * comb(16, 2) * comb(28, 2)
    assert comb(4480, 2) - excluded == 9851520
    assert 10000 * 9851520 < 46 * 2**31
    assert 4 * (32 + 31) == 252
    print("BLS12-381:", prize_result)


if __name__ == "__main__":
    check()
