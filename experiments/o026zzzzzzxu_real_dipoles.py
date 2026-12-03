"""Section 352. Check the real-subfield cutoff and sheet counts.

Exercises all sheets on one pinned skeleton of each special-orbit type
at the BLS12-381 scalar prime. Runtime is under a minute.
"""

from itertools import product
from math import prod
from random import Random

import o026gb_mixed_stratum as mixed


R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
N = 256


def check():
    assert 252**64 < 2 * R**2 < 253**64
    t = mixed.W.order_n_elt(2 * N, R)
    zeta = t * t % R
    line = mixed.Line(N, N // 2, R)
    line.pt = [pow(zeta, i, R) for i in range(N)]
    line.su, line.sw = mixed.W.reduce_line(mixed.line_for(N, N // 2), zeta, R)
    rng = Random(184351)
    classes = mixed.mixed_classes(N, N // 2)
    for key in "BLAX":
        candidates = [row for row in classes if row[0] == key and 7 <= row[4] <= 9 and row[5] <= 10]
        for _ in range(500):
            _, special, pin, _, b, a, f = rng.choice(candidates)
            order = rng.sample(range(1, N // 4), b + a + f)
            mo, ao, fo = order[:b], order[b:b + a], order[b + a:]
            patterns = mixed.pin_patterns(N, ao, pin)
            if patterns:
                break
        else:
            raise AssertionError(f"No pinned skeleton of type {key}")

        challenges = set()
        for sheets in product((0, 1), repeat=b):
            errors = line.build(special, mo, sheets, ao, patterns[0], fo)
            points = [1] + [line.pt[i] for i in errors]
            constant = prod(points) % R
            plus = prod(t - x for x in points) % R
            minus = prod(-t - x for x in points) % R
            dipole = sum(pow(x, -1, R) for x in points) % R
            assert constant == -pow(zeta, N // 4 - 1, R) % R
            assert minus == -plus % R and dipole
            gamma = plus * pow(t * constant * dipole % R, -1, R) % R
            assert line.gamma(errors) == gamma
            challenges.add(gamma)
        assert len(challenges) == 2 ** (b - (key in "LA"))
        print(f"{key}: {2**b} sheets, {len(challenges)} challenges")


if __name__ == "__main__":
    check()
