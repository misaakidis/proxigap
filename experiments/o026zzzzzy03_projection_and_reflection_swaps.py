"""Section 367. Test the augmented row projection and exact reflection swaps.

Checks the strict-row regression and the two-pole swap graph on mu_16
over F_97. Runs in under a second.
"""

from collections import defaultdict
from itertools import combinations
from math import comb, prod

import ns1011_squeezed_window as ring


P = 97


def subgroup(n):
    root = ring.order_n_elt(n, P)
    return [pow(root, i, P) for i in range(n)]


def top_moment(points, values):
    return sum(
        v * pow(prod(x - y for y in points if y != x), -1, P)
        for x, v in zip(points, values)
    ) % P


def check_strict_row():
    domain = subgroup(32)
    labels = sorted({pow(x, 4, P) for x in domain} - {1})[:4]
    agreement = [1] + [x for x in domain if pow(x, 4, P) in labels]
    u = [(x - 1) * x**3 * (2 + x**8) for x in agreement]
    v = [(x - 1) * x**11 for x in agreement]
    assert len(agreement) == 17
    assert all((a - b - 2 * (x - 1) * x**3) % P == 0 for x, a, b in zip(agreement, u, v))
    assert top_moment(agreement[:13], v[:13]) == 1
    # Normalisation leaves only the strict row. Its obstruction appears
    # when lifted by Y into the degree-<3 label comparison.
    assert top_moment(labels, [y**2 for y in labels]) == 0
    assert top_moment(labels, [y**3 for y in labels]) == 1


def check_swaps(index):
    domain = subgroup(16)
    c = domain[index] if index is not None else next(x for x in range(1, P) if x not in domain)
    reflection = {x: c * pow(x, -1, P) % P for x in domain}
    alpha, beta = next(
        (a, c * pow(a, -1, P) % P)
        for a in range(1, P)
        if a not in domain and c * pow(a, -1, P) % P not in {*domain, a}
    )
    valid = defaultdict(list)
    for roots in combinations(domain, 6):
        ratio = prod(alpha - x for x in roots) * pow(prod(beta - x for x in roots) % P, -1, P) % P
        valid[prod(roots) % P, ratio].append(frozenset(roots))
    edges = 0
    for witnesses in valid.values():
        cores = defaultdict(list)
        for witness in witnesses:
            for core in combinations(sorted(witness), 4):
                cores[frozenset(core)].append(witness)
        for core, completions in cores.items():
            if len(completions) < 2:
                continue
            edges += comb(len(completions), 2)
            assert all(prod(witness - core) % P == c for witness in completions)
        if index is None:
            continue

        def singleton_record(witness):
            return frozenset(
                x for x in witness
                if reflection[x] == x or reflection[x] not in witness
            )

        classes = defaultdict(int)
        for witness in witnesses:
            classes[singleton_record(witness)] += 1
        for singletons, actual in classes.items():
            blocked = singletons | {reflection[x] for x in singletons}
            eligible = sum(x < reflection[x] and x not in blocked for x in domain)
            assert actual == comb(eligible, (6 - len(singletons)) // 2)
    return edges


if __name__ == "__main__":
    check_strict_row()
    edges = tuple(map(check_swaps, (1, 2, None)))
    assert edges == (13860, 10395, 0)
    print(f"Strict-row projection verified. Reflection swap edges: {edges}")
