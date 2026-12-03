"""Verify §329's exact joint support and twist images.

Enumerate complete product-law families on 8 and 16 labels. Compare fine
twists directly with projection from the pair product over the Boolean
semiring, for both sum and product label formulae. Runtime under a second.
"""

from itertools import combinations
from math import comb, prod

from o026zzzzzn_mixed_record_involutions import root_of_order


def pair_data(squares, kappa, prime):
    pairs = {}
    for x, lift in squares.items():
        y = kappa**2 * pow(x, -1, prime) % prime
        pair = frozenset((x, y))
        root = (lift + kappa * pow(lift, -1, prime)) % prime
        pair_sum = (x + y) % prime
        factor = (pair_sum + 2 * kappa) % prime
        assert factor and factor == root**2 % prime
        assert prod((-kappa - label) % prime for label in pair) % prime == kappa * factor % prime
        pairs[pair] = (pair_sum, factor, root)
    return pairs


def direct_labels(supports, pairs, kappa, prime):
    labels = (set(), set())
    witnesses = 0
    for support in supports:
        empty = [values for pair, values in pairs.items() if not pair & support]
        selected_sum = sum(support)
        selected_product = prod((-kappa - x) % prime for x in support) % prime
        witnesses += 2 * comb(len(empty), 2)
        for first, second in combinations(empty, 2):
            unsigned = first[2] * second[2] % prime
            for twist in (unsigned, -unsigned):
                labels[0].add((twist - selected_sum + kappa) % prime)
                labels[1].add(twist * selected_product % prime)
    return labels, witnesses


def boolean_labels(optional, occupied, base, kappa, prime):
    # The two tags are the twist square and the normalized product-label square.
    states = {(0, 0, 0, 1, 1)}
    for pair_sum, factor, _ in optional:
        updated = set(states)
        for doubled, marked, value, twist_tag, product_tag in states:
            if doubled < occupied:
                updated.add((doubled + 1, marked, (value + pair_sum) % prime,
                             twist_tag, product_tag * factor**2 % prime))
            if marked < 2:
                updated.add((doubled, marked + 1, value, twist_tag * factor % prime,
                             product_tag * factor % prime))
        states = updated

    roots = {}
    for x in range(1, prime):
        roots.setdefault(x**2 % prime, []).append(x)
    base_sum = sum(base) % prime
    base_product = prod((-kappa - x) % prime for x in base) % prime
    base_product = base_product * pow(kappa, occupied, prime) % prime
    labels = (set(), set())
    for doubled, marked, value, twist_tag, product_tag in states:
        if (doubled, marked) == (occupied, 2):
            labels[0].update((root - base_sum - value + kappa) % prime
                             for root in roots[twist_tag])
            labels[1].update(root * base_product % prime for root in roots[product_tag])
    return labels


def compare_family(length, size, prime, forced_exponents):
    generator = root_of_order(length, prime)
    squares = {pow(generator, 2 * j, prime): pow(generator, j, prime)
               for j in range(length)}
    forced = {pow(generator, 2 * j, prime) for j in forced_exponents}
    families = {}
    for added in combinations(sorted(set(squares) - forced), size - len(forced)):
        support = forced | set(added)
        kappa = -generator * pow(prod(support) % prime, -1, prime) % prime
        singletons = frozenset(x for x in support
                               if kappa**2 * pow(x, -1, prime) % prime not in support)
        families.setdefault((kappa, singletons), []).append(support)

    witness_count = 0
    union = [set(), set()]
    for (kappa, singletons), supports in families.items():
        pairs = pair_data(squares, kappa, prime)
        mandatory = [pair for pair in pairs if not pair & singletons and pair & forced]
        base = set(singletons).union(*mandatory)
        optional = [values for pair, values in pairs.items() if not pair & base]
        occupied = (size - len(base)) // 2
        labels, witnesses = direct_labels(supports, pairs, kappa, prime)
        assert len(supports) == comb(len(optional), occupied)
        assert labels == boolean_labels(optional, occupied, base, kappa, prime)
        witness_count += witnesses
        for index, found in enumerate(labels):
            union[index].update(found)
    return witness_count, *(len(found) for found in union)


if __name__ == "__main__":
    small = compare_family(8, 2, 17, (0,))
    assert small == (18, 12, 14)
    print("8 labels, 2-point parts (signed choices, sum labels, product labels):", small)
    medium = compare_family(16, 6, 97, (0, 1, 4))
    assert medium == (1856, 97, 96)
    print("16 labels, 6-point parts, three forced:", medium)
