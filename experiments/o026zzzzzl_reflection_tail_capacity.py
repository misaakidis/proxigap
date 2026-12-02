"""Check the involution tail bound and the odd-record even-capture example.

At the 8-label horizon count how disjoint pairs determine the involutions
and exhaust compatible reflection twists for a top-coefficient capture
over F17. At 128 labels compute the exact upper bound for every minimum
one-odd capture size and the two bounds on witnesses versus labels.
Runtime under a second, standard library only.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb

from o026zzzzzj_cubic_record_capacity import core_histogram
from o026zzzzzk_capture_propagation import pointed_share, prize_charges


def test_involutions():
    prime, generator = 17, 3
    labels = tuple(pow(generator, 2 * i, prime) for i in range(8))
    pairs = tuple(combinations(labels, 2))
    by_pairs = defaultdict(int)
    for a, b in product(range(prime), repeat=2):
        if (a * a + b) % prime == 0:
            continue
        match = frozenset(
            frozenset((x, y)) for x, y in pairs
            if (x * y - a * (x + y) - b) % prime == 0
        )
        by_pairs[match] += 1
    # Matrices with c=0 complete the affine involutions in projective coordinates.
    for b in range(prime):
        match = frozenset(
            frozenset((x, y)) for x, y in pairs if (x + y + b) % prime == 0
        )
        by_pairs[match] += 1
    used = set()
    for match, multiplicity in by_pairs.items():
        if len(match) >= 2:
            assert multiplicity == 1
            assert len(frozenset().union(*match)) == 2 * len(match)
            for pair_of_pairs in map(frozenset, combinations(match, 2)):
                assert pair_of_pairs not in used
                used.add(pair_of_pairs)
    assert len(used) == 3 * comb(8, 4)
    print("8 labels over F17: each of the 210 disjoint pair-of-pairs specifies one involution")


def weight_bound(minimum_even_support, anchored, label_tails, involution_tails, charges):
    core_count = comb(128, 58)
    pointed = pointed_share(minimum_even_support, anchored) * core_count
    total = Fraction(0)
    for empty, tail in label_tails.items():
        eligible = min(pointed, (63 if anchored else 64) * tail) + anchored * tail
        excess = sum(min(eligible, involution_tails[k]) for k in range(3, 36))
        count = min(35 * core_count, 128 * tail + excess)
        total += (charges[empty] - charges[empty - 1]) * count
    return total / (comb(60, 2) * comb(127, 62))


def test_prize_bounds():
    core_count = comb(128, 58)
    histogram = core_histogram(128, 60)
    tails = {
        empty: sum(count for missing, count in histogram.items() if missing >= empty)
        for empty in range(4, 36)
    }
    by_involution = {3: core_count}
    for k, tail in tails.items():
        map_count = 3 * comb(128, 4) // comb(k, 2)
        by_involution[k] = min(core_count, map_count * tail)
    charges = prize_charges()

    candidates = {}
    for size in range(1, 59):
        generic = weight_bound(size, False, tails, by_involution, charges)
        anchored = weight_bound(size, True, tails, by_involution, charges) if size < 58 else generic
        candidates[size] = min(generic, anchored)
    worst = max(candidates, key=candidates.get)
    assert worst == 24
    assert Fraction(11017940, 10**6) < candidates[worst] < Fraction(11017941, 10**6)
    assert candidates[worst] < Fraction(56, 5)
    assert Fraction(9589046, 10**6) < candidates[58] < Fraction(9589047, 10**6)
    print(f"All capture sizes: worst {float(candidates[worst]):.9f} C1 at b={worst}; "
          f"no short odd capture {float(candidates[58]):.9f} C1")


def multiply(first, second, prime):
    output = [0] * (len(first) + len(second) - 1)
    for i, a in enumerate(first):
        for j, b in enumerate(second):
            output[i + j] = (output[i + j] + a * b) % prime
    return output


def locator(roots, prime):
    polynomial = [1]
    for root in roots:
        polynomial = multiply(polynomial, [-root, 1], prime)
    return polynomial


def test_even_capture():
    prime, alpha, captured = 17, 3, 1
    labels = tuple(pow(alpha, 2 * i, prime) for i in range(8))
    circle = tuple(range(1, prime))
    challenges = set()
    witnesses = 0
    separate_labels = 0
    for others in combinations(labels[1:], 1):
        part = {captured, *others}
        base = locator(part, prime)
        kappa = -alpha * pow(base[0], -1, prime) % prime
        assert kappa not in labels

        def read(poly):
            coefficients = poly + [0] * (5 - len(poly))
            first = (coefficients[0] + alpha * coefficients[3]) % prime
            second = (sum(poly) + coefficients[4]) % prime
            return first, second

        local_challenges = set()
        for twist in combinations(circle, 4):
            if len({x * x % prime for x in twist}) != 4:
                continue
            if any(x * x % prime in part for x in twist):
                continue
            if {kappa * pow(x, -1, prime) % prime for x in twist} != set(twist):
                continue
            poly = locator(twist, prime)
            even, odd = poly[::2], poly[1::2]
            assert read(multiply(base, odd, prime)) == (0, 0)
            value, direction = read(multiply(base, even, prime))
            t = (even[1] - 2 * kappa) % prime
            assert direction == 1
            assert value == alpha * (t - sum(part) + kappa) % prime
            witnesses += 1
            local_challenges.add(value)
        separate_labels += len(local_challenges)
        challenges.update(local_challenges)

    assert (witnesses, separate_labels, len(challenges)) == (36, 18, 12)
    print(f"Even capture over F17: {witnesses} twist witnesses, {separate_labels} per-part labels, "
          f"{len(challenges)} labels in the union")


def test_even_capture_prize():
    unit = comb(127, 62)
    many_supports = 20 * comb(127, 59) - 8 * 64 * comb(63, 59) * 2**59
    few_challenges = 128 * 4032 * 3**64
    assert Fraction(many_supports, unit) > Fraction(15092984, 10**6)
    assert Fraction(few_challenges, unit) < Fraction(152675, 10**6)
    print(f"Even capture at the prize: weight > 15.092984 C1; distinct labels <= 0.152675 C1")


if __name__ == "__main__":
    test_involutions()
    test_prize_bounds()
    test_even_capture()
    test_even_capture_prize()
