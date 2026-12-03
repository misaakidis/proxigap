"""Section 353. Check the mirror replacement law at the prize prime.

Compare the fractional linear formula to the direct three-row syndrome
test for all available replacements in one pinned family of each hole
type, and in a family with only one mirror pair. Runs in a few seconds.
"""

from math import prod
from random import Random

import o026gb_mixed_stratum as mixed
from o026zzzzzzxu_real_dipoles import N, R


def check_family(line, t, key, special, pin, b, a, f, rng):
    for _ in range(500):
        order = rng.sample(range(1, N // 4), b + a + f)
        mirrors, antipodes, full = order[:b], order[b:b + a], order[b + a:]
        patterns = mixed.pin_patterns(N, antipodes, pin)
        if patterns:
            break
    else:
        raise AssertionError(f"No pinned pattern of type {key}")

    fixed_mirrors = mirrors[:-1]
    errors = line.build(special, fixed_mirrors, [0] * (b - 1), antipodes, patterns[0], full)
    roots = [1] + [line.pt[i] for i in errors]
    core_sum = sum(pow(x, -1, R) for x in roots) % R
    core_value = prod(t - x for x in roots) % R
    p0 = -pow(line.pt[1], N // 4 - 1, R) % R
    constant = line.pt[1] * core_value * pow(p0, -1, R) % R
    seen = set()
    available = set(range(1, N // 4)) - set(fixed_mirrors + antipodes + full)
    for orbit in sorted(available):
        for sheet in (0, 1):
            pair = line.orbs[orbit][2 * sheet:2 * sheet + 2]
            dipole = sum(pow(line.pt[x], -1, R) for x in pair) % R
            gamma = constant * dipole * pow((core_sum + dipole) % R, -1, R) % R
            assert gamma == line.gamma(errors + pair)
            seen.add(gamma)
    assert len(seen) == (2 * len(available) if core_sum else 1)
    print(f"{key}: {2 * len(available)} replacements, {len(seen)} challenges")
    return core_sum != 0


def check():
    rng = Random(353)
    t = mixed.W.order_n_elt(2 * N, R)
    zeta = t * t % R
    line = mixed.Line(N, N // 2, R)
    line.pt = [pow(zeta, i, R) for i in range(N)]
    line.su, line.sw = mixed.W.reduce_line(mixed.line_for(N, N // 2), zeta, R)
    classes = mixed.mixed_classes(N, N // 2)
    for key in "BLAX":
        _, special, pin, _, b, a, f = next(
            row for row in classes
            if row[0] == key and 7 <= row[4] <= 9 and 3 <= row[5] <= 5 and row[5] % 2 == row[2]
        )
        assert check_family(line, t, key, special, pin, b, a, f, rng)
    assert not check_family(line, t, "L, one mirror", [N // 2], 1, 1, 3, 29, rng)


if __name__ == "__main__":
    check()
