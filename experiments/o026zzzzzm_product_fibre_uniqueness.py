"""Check product-fibre spanning and density rigidity for one even capture.

On the 8-label horizon over F17, check every product class of two-subset
locators omitting one fixed label. Check the sharp minimum number of
nonzeros of a linear test on those locators. At the prize compute the
exact lower bound on failures in a product fibre of a non-extreme test.
Runtime under a second, standard library only.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb

from o026zzzzzl_reflection_tail_capacity import locator


def test_horizon():
    prime, generator = 17, 3
    ground = [pow(generator, 2 * exponent, prime) for exponent in range(1, 8)]
    classes = defaultdict(set)
    for pair in combinations(ground, 2):
        polynomial = tuple(locator(pair, prime))
        classes[polynomial[0]].add(polynomial)
    assert len(classes) == 8
    # Two distinct monic quadratics with the same constant span that slice.
    assert all(len(polynomials) >= 2 for polynomials in classes.values())
    all_locators = set().union(*classes.values())

    min_nonzeros = len(all_locators)
    for pivot in range(3):
        for trailing in product(range(prime), repeat=2 - pivot):
            functional = (0,) * pivot + (1,) + trailing
            nonzeros = sum(
                sum(a * b for a, b in zip(functional, polynomial)) % prime != 0
                for polynomial in all_locators
            )
            min_nonzeros = min(min_nonzeros, nonzeros)
    assert min_nonzeros == comb(6, 2)
    print("8 labels over F17: all eight product slices span; sharp minimum 15 nonzeros")


def fixed_core_histogram(pair_count, fixed_count, anchor_fixed):
    """Empty pairs of a reflection in a 58-core containing one fixed label."""
    histogram = Counter()
    pairs_left = pair_count - (not anchor_fixed)
    fixed_left = fixed_count - anchor_fixed
    mates = (0,) if anchor_fixed else (0, 1)
    for mate in mates:
        for fixed_chosen in range(fixed_left + 1):
            chosen = 57 - mate - fixed_chosen
            for doubled in range(chosen // 2 + 1):
                singles = chosen - 2 * doubled
                if doubled + singles <= pairs_left:
                    empty = pairs_left - doubled - singles
                    histogram[empty] += (
                        comb(fixed_left, fixed_chosen) * comb(pairs_left, doubled)
                        * comb(pairs_left - doubled, singles) * 2**singles
                    )
    return histogram


def largest_fibre():
    """Subset-product histogram on mu_128 with the anchor 1 omitted."""
    counts = [[0] * 128 for _ in range(60)]
    counts[0][0] = 1
    for exponent in range(1, 128):
        for size in range(min(59, exponent), 0, -1):
            for residue, count in enumerate(counts[size - 1]):
                counts[size][(residue + exponent) % 128] += count
    assert sum(counts[59]) == comb(127, 59)
    return max(counts[59])


def test_prize():
    population = comb(127, 57)
    nonzero = comb(126, 57)
    reflection_types = [
        (64, fixed_core_histogram(64, 0, False)),
        (63, fixed_core_histogram(63, 2, False)),
        (1, fixed_core_histogram(63, 2, True)),
    ]
    assert all(sum(histogram.values()) == population for _, histogram in reflection_types)
    failures = 0
    for threshold in range(2, 36):
        bad_cores = sum(
            multiplicity * sum(count for empty, count in histogram.items() if empty < threshold)
            for multiplicity, histogram in reflection_types
        )
        failures += max(0, nonzero - bad_cores)
    failure_share = Fraction(failures, comb(59, 2) * largest_fibre())
    assert Fraction(353140, 10**6) < failure_share < Fraction(353141, 10**6)
    assert 1 - failure_share < Fraction(65, 100)
    print(f"Prize product slice: non-extreme tests fail on at least {float(failure_share):.9%}")


if __name__ == "__main__":
    test_horizon()
    test_prize()
