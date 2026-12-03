"""Section 357. Relabel mirror slopes and count the next local multiplier.

Checks phase-corrected Galois relabeling at N=32 and N=256, and verifies
the weighted transfer for u_5 against brute force at N=16 and N=32.
Runtime is a few seconds.
"""

from collections import Counter
from itertools import product
from random import Random

import ns1011_squeezed_window as ring
from o026zzzzzzxx_folded_dipoles import dipole, unit
from o026zzzzzzxy_signed_fold_transfer import SIGNS, STATES


def weight(*coeffs):
    return sum(map(bool, coeffs))


def transfer(pairs):
    counts = {}
    for (x, y), (u, v) in product(STATES, repeat=2):
        first = (u, y + v + u)
        if all(c in SIGNS for c in first):
            counts[(x, y), (u, v)] = Counter({(weight(x, y, u, v), weight(*first)): 1})

    for _ in range(pairs - 2):
        next_counts = {}
        for ((a, b), (x, y)), entries in counts.items():
            for u, v in STATES:
                middle = (u + x + a + y + b, b + y + v + x + u)
                if all(c in SIGNS for c in middle):
                    dest = next_counts.setdefault(((x, y), (u, v)), Counter())
                    for (s, t), count in entries.items():
                        dest[s + weight(u, v), t + weight(*middle)] += count
        counts = next_counts

    totals = Counter()
    for ((a, b), (x, y)), entries in counts.items():
        last = (a + x + 2 * y + b, b + 2 * y + 2 * x)
        if all(c in SIGNS for c in last):
            for (s, t), count in entries.items():
                totals[s, t + weight(*last)] += count
    return totals


def brute_force(size):
    totals = Counter()
    for record in product(SIGNS, repeat=size):
        def coeff(j):
            return (-1) ** (j // size % 2) * record[j % size]

        out = [
            coeff(j + 1) + coeff(j) + coeff(j - 1) - coeff(-j) - coeff(-j - 1)
            for j in range(size)
        ]
        if all(c in SIGNS for c in out):
            totals[weight(*record), weight(*out)] += 1
    return totals


def galois(n, coeffs, b, phase=0):
    result = ring.zero(n // 2)
    for j, c in enumerate(coeffs):
        if c:
            result = ring.add(result, ring.mono(n, b * j + phase, c))
    return result


def check_relabeling():
    rng = Random(357)
    for n in (32, 256):
        for _ in range(24):
            a, b = rng.randrange(1, n, 2), rng.randrange(1, n, 2)
            c = a * pow(b, -1, n) % n
            transported = galois(n, unit(n, c), b)
            target = unit(n, a)
            assert ring.mul(transported, unit(n, b)) in (target, [-v for v in target])

            record = [rng.choice(SIGNS) for _ in range(n // 4)]
            original = dipole(n, record)
            moved = galois(n, original, b, (b - 1) // 2)
            assert moved == dipole(n, moved[::2])
            assert weight(*record) == weight(*moved[::2])
            assert galois(n, ring.mul(unit(n, c), original), b, (b - 1) // 2) == ring.mul(
                transported, moved
            )


def check():
    check_relabeling()
    n = 256
    representatives = {
        min(c, n - c, pow(c, -1, n), n - pow(c, -1, n))
        for c in range(1, n, 2)
    }
    assert len(representatives) == 33
    for size in (4, 8):
        assert transfer(size // 2) == brute_force(size)

    counts = transfer(32)
    assert sum(counts.values()) == 28896364255520275898603
    assert counts[3, 3] == 264
    assert counts[25, 25] == 1240517725236496698
    assert 2 * 36 * 3 <= 252
    print(f"N=256: {sum(counts.values())} signed records preserved by u_5")
    print(f"equal weights 3 and 25: {counts[3, 3]}, {counts[25, 25]}")


if __name__ == "__main__":
    check()
