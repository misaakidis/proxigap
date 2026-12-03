"""Verify §339's final phase bounds after the subfield norm cuts.

Check the phase inequalities against exact small-field norms, then
evaluate the two uniform phase cuts and the scalar remainder at
the prize prime. Runtime about 75 seconds, standard library only.
"""

from collections import Counter

from o026zzzzzn_mixed_record_involutions import PRIZE_PRIME, root_of_order
from o026zzzzzxd_arithmetic_mixed_barrier import (
    arithmetic_test, candidates, collision_forms, cyclotomic_data, energy,
)
from o026zzzzzxf_subfield_norm_barrier import norm, projected_energy, subfield_bound


def multiply(left, right, length):
    if not left or not right:
        return {}
    out = Counter()
    if len(left) * len(right) < 400:
        for i, a in left.items():
            for j, b in right.items():
                k = i + j
                out[k % length] += a * b * (1 if k < length else -1)
    else:
        # Integer convolution with signed digits and room for every coefficient.
        bound = max(map(abs, left.values())) * max(map(abs, right.values()))
        width = (bound * min(len(left), len(right))).bit_length() + 1
        radix = 1 << width
        packed = (sum(a << (i * width) for i, a in left.items())
                  * sum(b << (j * width) for j, b in right.items()))
        for k in range(max(left) + max(right) + 1):
            digit = packed & (radix - 1)
            if digit >= radix // 2:
                digit -= radix
            out[k % length] += digit if k < length else -digit
            packed = (packed - digit) >> width
        assert packed == 0
    return {i: a for i, a in out.items() if a}


def conjugate(polynomial, length):
    return {(-i) % length: -a if i else a for i, a in polynomial.items()}


def squared_norm(polynomial):
    return sum(a**2 for a in polynomial.values())


def sectors(coordinates, terms, length):
    result = []
    for group in terms:
        coefficients = Counter()
        for row, sign in group:
            exponent = sum(a * b for a, b in zip(row, coordinates))
            coefficients[exponent % length] += sign if exponent % (2 * length) < length else -sign
        result.append({i: a for i, a in coefficients.items() if a})
    return result


def test_calibration():
    length = 4
    a, b = {0: 1, 1: -2, 3: 1}, {0: 2, 2: 1}
    aa, bb = multiply(a, a, length), multiply(b, b, length)
    cross = multiply(aa, conjugate(bb, length), length)
    product = multiply(a, b, length)
    w = Counter(multiply(a, conjugate(a, length), length))
    w.update(multiply(b, conjugate(b, length), length))
    square_w = multiply(w, w, length)
    weighted_cross = multiply(square_w, cross, length)
    weighted = squared_norm(multiply(w, product, length))
    bound = norm([w[i] for i in range(length)])
    for k in range(1, 2 * length, 2):
        zeta = {k % length: 1 if k < length else -1}
        relative = Counter(aa)
        relative.subtract(multiply(zeta, bb, length))
        exact = abs(norm([relative[i] for i in range(length)]))
        sign, index = (1 if k < length else -1), k % length
        correction = sign * cross.get(index, 0)
        assert squared_norm(relative) == squared_norm(aa) + squared_norm(bb) - 2 * correction
        assert exact <= squared_norm(relative) ** (length // 2)
        numerator = 2 * (squared_norm(product) + correction)**2
        denominator = weighted + sign * weighted_cross.get(index, 0)
        assert 0 < denominator and 0 <= numerator <= denominator
        assert exact * denominator**(length // 2) <= (
            bound * (denominator - numerator)**(length // 2)
        )

    dense = dict.fromkeys(range(64), 1)
    alternating = {i: (-1)**i for i in dense}
    expected = {}
    for k in range(64):
        expected[k] = sum(alternating[(k - i) % 64] * (1 if i <= k else -1)
                          for i in dense)
    assert multiply(dense, alternating, 64) == {i: a for i, a in expected.items() if a}


def phase_cut(a, b, w, bound, target, length=64):
    aa, bb = multiply(a, a, length), multiply(b, b, length)
    cross = multiply(aa, conjugate(bb, length), length)
    largest = max((abs(value) for k, value in cross.items() if k % 2), default=0)
    relative_energy = squared_norm(aa) + squared_norm(bb)
    if (relative_energy + 2 * largest)**32 < target:
        return "trace"
    product = multiply(a, b, length)
    base = squared_norm(product)
    if largest == base:
        return "scalar"
    weighted_cross = multiply(multiply(w, w, length), cross, length)
    weighted = squared_norm(multiply(w, product, length))
    numerator, denominator = 1, 1
    for k in range(1, length, 2):
        x, y = cross.get(k, 0), weighted_cross.get(k, 0)
        for sign in (1, -1):
            candidate_n = 2 * (base + sign * x)**2
            candidate_d = weighted + sign * y
            if candidate_d == 0:
                return "scalar"
            if candidate_n * denominator < candidate_d * numerator:
                numerator, denominator = candidate_n, candidate_d
    if bound * (denominator - numerator)**32 < target * denominator**32:
        return "phase"
    return "scalar"


def test_prize():
    order, prime = 128, PRIZE_PRIME
    terms, relations = collision_forms()
    expansions = [sum(1 << k for k in range(order) if k & j == k) for j in range(order)]
    even_root = root_of_order(order, prime)**2 % prime
    roots = [pow(even_root, j, prime) for j in range(order)]
    counts = Counter()
    for coordinates in candidates(order, relations):
        trace_energy = energy(coordinates, order, relations)
        if trace_energy <= 16:
            continue
        coefficients, depth = cyclotomic_data(coordinates, order, terms, expansions)
        target = prime << depth
        if trace_energy**64 < target:
            continue
        bound, level = subfield_bound(coefficients, trace_energy, target)
        if level is not None:
            continue
        a, b = sectors(coordinates, terms, 64)
        w = {i: value for i, value in enumerate(projected_energy(coefficients, 2)) if value}
        verdict = phase_cut(a, b, w, bound, target)
        counts[verdict] += 1
        if verdict == "scalar":
            assert not arithmetic_test(order, coordinates, roots, prime)
    assert counts == {"trace": 3324, "phase": 61680, "scalar": 34152}
    print(f"Final phase inequalities exclude {counts['trace'] + counts['phase']:,}; "
          f"{counts['scalar']:,} scalar tests remain")


if __name__ == "__main__":
    test_calibration()
    test_prize()
