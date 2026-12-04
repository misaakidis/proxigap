"""Section 372. Check Fourier defects, connected swaps, and the star boundary.

Exhausts eight-point fibre masks over F_97 and checks exact interpolation
at the tight overlap and the one-point-short cases. Runs in seconds.
"""

from collections import defaultdict
from itertools import combinations
from math import prod

import o026zzzzzzyg_polyphase_reduction as orbit
from o026zzzzzy02_locator_projection import evaluate, locator
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup


def rank(rows):
    rows = [row[:] for row in rows]
    height = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(height, len(rows)) if rows[i][col] % P), None)
        if pivot is None:
            continue
        rows[height], rows[pivot] = rows[pivot], rows[height]
        rows[height] = [v * pow(rows[height][col] % P, -1, P) % P for v in rows[height]]
        for i in range(height + 1, len(rows)):
            factor = rows[i][col]
            rows[i] = [(a - factor * b) % P for a, b in zip(rows[i], rows[height])]
        height += 1
    return height


def check_fourier():
    m = 8
    w = subgroup(m)[1]
    scale = pow(m, -1, P)
    for size in range(m + 1):
        for mask in combinations(range(m), size):
            selected = set(mask)
            projector = [
                [scale * sum(pow(w, j * (b - a), P) for j in mask) % P for b in range(m)]
                for a in range(m)
            ]
            assert rank(projector) == size
            total = 0
            for step in range(m):
                diagonal = [pow(w, step * j, P) for j in range(m)]
                matrix = [
                    [(diagonal[a] - diagonal[b]) * projector[a][b] % P for b in range(m)]
                    for a in range(m)
                ]
                defect = len(selected ^ {(j + step) % m for j in selected})
                assert rank(matrix) == defect
                total += defect
            distance = min(size, m - size)
            assert m * distance <= total <= 2 * m * distance


def check_connected_swaps():
    domain = subgroup(16)
    base = set(domain[:10])
    supports = [
        (base - {domain[i], domain[i + 1]}) | {domain[10 + i]} for i in range(4)
    ]
    assert [(i, j) for i, j in combinations(range(4), 2) if len(supports[i] - supports[j]) <= 2] == [
        (0, 1), (1, 2), (2, 3)
    ]
    u = {x: 1 + x * x for x in domain}
    v = {x: 2 + x for x in domain}
    for i in range(4):
        v[domain[10 + i]] += 1
        u[domain[10 + i]] -= i + 1
    for gamma, support in enumerate(supports, 1):
        assert all((u[x] + gamma * v[x] - 1 - x * x - gamma * (2 + x)) % P == 0 for x in support)
        assert sum(v[x] == 2 + x for x in support) == 8

    base = set(domain[:9])
    first = (base - set(domain[:2])) | set(domain[9:11])
    last = (base - set(domain[2:5])) | set(domain[11:14])
    supports = (first, base, last)
    common = set.intersection(*supports)
    assert (len(base - first), len(base - last), len(common)) == (2, 3, 4)
    q3 = locator(common, P)
    polynomials = ([0], [0], q3)
    for x in domain:
        incident = [i for i, support in enumerate(supports) if x in support]
        if len(incident) >= 2:
            i, j = incident[:2]
            v[x] = (evaluate(polynomials[j], x, P) - evaluate(polynomials[i], x, P)) * pow(j - i, -1, P) % P
        elif incident:
            i = incident[0]
            v[x] = evaluate(polynomials[i], x, P) + 1
        if incident:
            i = incident[0]
            u[x] = evaluate(polynomials[i], x, P) - i * v[x]
    for i, support in enumerate(supports):
        assert all((u[x] + i * v[x]) % P == evaluate(polynomials[i], x, P) for x in support)
        reference = q3 if i == 2 else [0]
        matches = sum(v[x] % P == evaluate(reference, x, P) for x in support)
        assert 5 <= matches < len(support)
    assert q3[-1] == 1


def check_star_boundary():
    p, m, k = orbit.p, orbit.M, orbit.k
    classes = defaultdict(list)
    for labels in combinations([y for y in orbit.labels if y != 1], k // m + 2):
        classes[prod(labels) % p].append(frozenset(labels))
    family = max(classes.values(), key=len)
    alpha = next(x for x in range(2, p) if x not in orbit.fib)
    v0 = prod(alpha - x for x in family[0])
    challenges = {
        labels: (v0 - prod(alpha - x for x in labels)) * pow(alpha, -1, p) % p
        for labels in family
    }
    for pivot in family:
        swaps = {
            frozenset(pivot - other): other for other in family
            if len(pivot - other) == 2 and challenges[pivot] != challenges[other]
        }
        triangle = next(
            (t for t in combinations(sorted(pivot), 3) if all(frozenset(q) in swaps for q in combinations(t, 2))),
            None,
        )
        if triangle is not None:
            break
    assert triangle == (527, 583, 849)
    fixtures = [pivot] + [swaps[frozenset(q)] for q in combinations(triangle, 2)]
    core = orbit.fib[1][1:]
    r = [prod(x - orbit.X[i] for i in core) % p for x in orbit.X]
    u = [
        c * prod(y - b for b in family[0]) * pow(y * (y - alpha) % p, -1, p) % p
        for c, y in zip(r, orbit.z)
    ]
    v = [-c * pow((y - alpha) % p, -1, p) % p for c, y in zip(r, orbit.z)]
    for labels in fixtures:
        points = core + [i for y in labels for i in orbit.fib[y]]
        gamma = challenges[labels]
        assert len(points) == k + 3 * m - 1
        assert orbit.agrees(points, [(a + gamma * b) % p for a, b in zip(u, v)], k)
        assert not orbit.agrees(points, v, k)


if __name__ == "__main__":
    check_fourier()
    check_connected_swaps()
    check_star_boundary()
    print("2,048 Fourier ranks, connected interpolation, and rung-11 triangle checked.")
