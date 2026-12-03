"""Section 361. Check the affine locator model on small polygons.

Compares the pole-value criterion with direct RS syndromes, checks the
generic two-coordinate projection by Kronecker substitution, and exhibits
a split locator pencil attaining the common-core bound. Runs in seconds.
"""

from collections import defaultdict
from itertools import combinations
from math import prod

import ns1011_squeezed_window as ring


def locator(points, p):
    result = [1]
    for x in points:
        result = [(-x * result[0]) % p] + [
            (a - x * b) % p for a, b in zip(result, result[1:])
        ] + result[-1:]
    return result


def evaluate(coeffs, x, p):
    result = 0
    for c in reversed(coeffs):
        result = (result * x + c) % p
    return result


def difference(left, right, p):
    return [(a - b) % p for a, b in zip(left, right)]


def check_residues():
    p, n, k, a = 97, 8, 2, 3
    zeta = ring.order_n_elt(n, p)
    domain = [pow(zeta, j, p) for j in range(n)]
    alpha, beta = [x for x in range(1, p) if x not in domain][:2]
    poles = (0, alpha, beta)
    denominator = locator(poles, p)
    l0, l1 = locator(domain[:5], p), locator(domain[3:], p)
    lv = difference(l1, l0, p)
    u = [(evaluate(l0, x, p) * pow(evaluate(denominator, x, p), -1, p) + x) % p for x in domain]
    v = [(evaluate(lv, x, p) * pow(evaluate(denominator, x, p), -1, p) + 2) % p for x in domain]
    tests = hits = 0
    for indices in combinations(range(n), k + a):
        roots = [domain[i] for i in indices]
        weights = [pow(prod(x - y for y in roots if y != x), -1, p) for x in roots]
        moments = [
            [sum(w * pow(domain[i], j, p) * word[i] for w, i in zip(weights, indices)) % p for j in range(a)]
            for word in (u, v)
        ]
        loc = locator(roots, p)
        for gamma in range(p):
            matches = all((cu + gamma * cv) % p == 0 for cu, cv in zip(*moments))
            predicted = all(
                (evaluate(loc, x, p) - evaluate(l0, x, p) - gamma * evaluate(lv, x, p)) % p == 0
                for x in poles
            )
            assert matches == predicted
            tests += 1
            hits += matches
    assert (tests, hits) == (5432, 2)
    return domain, p


def check_projection(domain, p):
    classes = defaultdict(list)
    for subset in combinations(domain, 5):
        coefficients = locator(subset, p)
        classes[coefficients[0]].append(coefficients)

    tests = accidental = 0
    for locators in classes.values():
        for f, g, h in combinations(locators, 3):
            u, v = difference(g, f, p)[:-1], difference(h, f, p)[:-1]
            minors = [(u[i] * v[j] - u[j] * v[i]) % p for i in range(5) for j in range(5)]
            projected = [0] * 25
            for i in range(5):
                for j in range(5):
                    projected[i + 5 * j] = (u[i] * v[j] - v[i] * u[j]) % p
            assert any(minors) == any(projected)
            tests += 1

            # Two fixed poles in the base field can give new collinear triples.
            for x, y in combinations([i for i in range(1, 12) if i not in domain], 2):
                det = evaluate(u, x, p) * evaluate(v, y, p) - evaluate(v, x, p) * evaluate(u, y, p)
                accidental += bool(any(minors) and det % p == 0)
    assert (tests, accidental) == (280, 66)
    print(f"Generic projection: {tests} triples; fixed-pole scans give {accidental} accidental incidences")


def check_sharpness():
    p, n = 97, 16
    zeta = ring.order_n_elt(n, p)
    unused = set(pow(zeta, j, p) for j in range(n))
    pairs = []
    while unused:
        x = min(unused)
        y = zeta * pow(x, -1, p) % p
        assert x != y
        pairs.append((x, y))
        unused.difference_update((x, y))
    core = [x for pair in pairs[:3] for x in pair]
    polynomials = [locator(core + list(pair), p) for pair in pairs[3:]]
    base = polynomials[0]
    direction = difference(polynomials[1], base, p)
    assert len(polynomials) == 1 + (n - 8) // 2 == 5
    assert len({poly[0] for poly in polynomials}) == 1
    for polynomial in polynomials[2:]:
        delta = difference(polynomial, base, p)
        assert all((a * d - b * c) % p == 0 for a, c in zip(direction, delta) for b, d in zip(direction, delta))


if __name__ == "__main__":
    domain, p = check_residues()
    check_projection(domain, p)
    check_sharpness()
