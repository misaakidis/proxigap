"""Verify §340's CA puncture cover on the eight-label F17 horizon.

Check the full union and the detached-slope incidence bound for
one and two punctures. Runtime under a second, standard library only.
"""

from collections import Counter
from itertools import combinations
from math import comb


def agrees(word, support, prime):
    first, second = sorted(support)[:2]
    slope = (word[second] - word[first]) * pow(second - first, -1, prime) % prime
    return all((word[x] - word[first] - slope * (x - first)) % prime == 0 for x in support)


def verify(first_values, second_values, agreement):
    prime, dimension = 17, 2
    domain, anchor = set(range(1, 9)), set(range(1, 5))
    first = dict(zip(sorted(domain), first_values))
    second = dict(zip(sorted(domain), second_values))
    supports = [set(points) for points in combinations(sorted(domain), agreement)]
    joint = [support for support in supports
             if agrees(first, support, prime) and agrees(second, support, prime)]
    assert joint and all(support <= anchor for support in joint)
    assert joint == [support for support in supports if support <= anchor]

    bad, detached = set(), set()
    puncture_size = len(anchor) - agreement + 1
    punctures = [set(points) for points in combinations(sorted(anchor), puncture_size)]
    punctured_bad = [set() for _ in punctures]
    for scalar in range(prime):
        folded = {x: (first[x] + scalar * second[x]) % prime for x in domain}
        for support in supports:
            if support <= anchor or not agrees(folded, support, prime):
                continue
            bad.add(scalar)
            if len(support & anchor) < dimension:
                detached.add(scalar)
            for i, puncture in enumerate(punctures):
                if not support & puncture:
                    punctured_bad[i].add(scalar)

    for puncture, scalars in zip(punctures, punctured_bad):
        assert all(puncture & support for support in joint)
        expected = set()
        for scalar in range(prime):
            folded = {x: (first[x] + scalar * second[x]) % prime for x in domain - puncture}
            if any(agrees(folded, support, prime) for support in supports if not support & puncture):
                expected.add(scalar)
        assert scalars == expected
    assert set().union(*punctured_bad) == bad

    incidences = Counter(scalar for scalars in punctured_bad for scalar in scalars)
    multiplicity = comb(len(anchor) - dimension + 1, puncture_size)
    assert all(incidences[scalar] >= multiplicity for scalar in detached)
    return len(bad), len(detached), tuple(map(len, punctured_bad))


if __name__ == "__main__":
    one = verify((0, 0, 0, 0, 1, 0, 3, 4), (0, 0, 0, 0, 7, 12, 1, 15), 4)
    assert one == (8, 5, (7, 7, 7, 8))
    two = verify((0, 0, 0, 0, 2, 3, 4, 8), (0, 0, 0, 0, 1, 6, 9, 1), 3)
    assert two[:2] == (16, 15)
    print("One puncture: eight MCA slopes, recovered by the four CA sets")
    print("Two punctures: sixteen MCA slopes, recovered by the six CA sets")
