"""Verify §338's nested cyclotomic norm bounds.

Check exact quadratic norm contractions on sparse calibration
polynomials, then apply five subfield bounds to the residual triples
of §336. The final checks use the BLS12-381 scalar field.
Runtime under a minute, standard library only.
"""

from collections import Counter, defaultdict

from o026zzzzzn_mixed_record_involutions import PRIZE_PRIME, root_of_order
from o026zzzzzxd_arithmetic_mixed_barrier import (
    arithmetic_test,
    candidates,
    collision_forms,
    cyclotomic_data,
    energy,
)


def add_product(out, left, right, shift, sign):
    length = len(out)
    left_terms = [(i, a) for i, a in enumerate(left) if a]
    right_terms = [(i, a) for i, a in enumerate(right) if a]
    for i, a in left_terms:
        for j, b in right_terms:
            k = i + j + shift
            out[k % length] += sign * a * b * (1 if k < length else -1)


def norm(coefficients):
    """Norm in the cyclotomic field with polynomial X^len + 1."""
    while len(coefficients) > 1:
        contracted = [0] * (len(coefficients) // 2)
        even, odd = coefficients[::2], coefficients[1::2]
        add_product(contracted, even, even, 0, 1)
        add_product(contracted, odd, odd, 1, -1)
        coefficients = contracted
    return coefficients[0]


def projected_energy(coefficients, step):
    """Average D conjugate(D) over the subgroup fixing zeta^step."""
    buckets = defaultdict(list)
    for index, coefficient in coefficients.items():
        if coefficient:
            buckets[index % step].append((index // step, coefficient))
    projected = [0] * (128 // step)
    for bucket in buckets.values():
        for i, a in bucket:
            for j, b in bucket:
                projected[(i - j) % len(projected)] += a * b * (1 if i >= j else -1)
    return projected


def test_calibration():
    for root_order in (8, 16, 32):
        degree = root_order // 2
        step = 256 // root_order
        trace = projected_energy({0: 1, step: 1}, step)
        assert trace == [2, 1] + [0] * (degree - 3) + [-1]
        assert norm(trace) == 4
        assert norm(trace) ** (128 // root_order) == 2 ** (256 // root_order)
    trace = projected_energy({0: 2, 32: 1}, 32)
    assert trace == [5, 2, 0, -2]
    assert norm(trace) == (5**2 - 2 * 2**2)**2


def subfield_bound(coefficients, trace_energy, target):
    bound = trace_energy**64
    for level in range(3, 8):
        trace = projected_energy(coefficients, 256 >> level)
        if not any(trace[1::2]):
            continue  # This energy already belongs to the preceding field.
        bound = norm(trace) ** (128 >> level)
        if bound < target:
            return bound, level
    return bound, None


def test_prize():
    order, prime = 128, PRIZE_PRIME
    terms, relations = collision_forms()
    expansions = [sum(1 << k for k in range(order) if k & j == k)
                  for j in range(order)]
    even_root = root_of_order(order, prime)**2 % prime
    roots = [pow(even_root, j, prime) for j in range(order)]
    excluded = Counter()
    checked = 0
    for coordinates in candidates(order, relations):
        trace_energy = energy(coordinates, order, relations)
        if trace_energy <= 16:
            continue
        coefficients, depth = cyclotomic_data(coordinates, order, terms, expansions)
        target = prime << depth
        if trace_energy**64 < target:
            continue
        _, level = subfield_bound(coefficients, trace_energy, target)
        if level is not None:
            excluded[level] += 1
        else:
            checked += 1
            assert not arithmetic_test(order, coordinates, roots, prime)
    assert excluded == {3: 6528, 4: 11856, 5: 23664, 6: 60192, 7: 132288}
    assert checked == 99156
    print(f"Subfield norms exclude {sum(excluded.values()):,}; {checked:,} scalar tests remain")


if __name__ == "__main__":
    test_calibration()
    test_prize()
