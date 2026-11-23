"""[T] Agreement witness graphs and their triangle cycle test, under one second."""
from itertools import combinations


def locator(points, prime):
    result = [1]
    for point in points:
        updated = [0] * (len(result) + 1)
        for i, coefficient in enumerate(result):
            updated[i] = (updated[i] - point * coefficient) % prime
            updated[i + 1] = (updated[i + 1] + coefficient) % prime
        result = updated
    return result


def rank(rows, prime):
    pivots = {}
    for row in rows:
        row = [x % prime for x in row]
        for j in range(len(row)):
            x = row[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j] = [v * pow(x, -1, prime) % prime for v in row]
                break
            row = [(v - x * w) % prime for v, w in zip(row, pivots[j])]
    return len(pivots)


def cycle_test(labels, degree, prime):
    rows = []
    for label in labels:
        loc = locator(sorted(label), prime)
        for shift in range(max(0, degree - len(label))):
            rows.append([0] * shift + loc + [0] * (degree - shift - len(loc)))
    return len(rows) - rank(rows, prime)


def witnesses(domain, agreements, degree, prime):
    zeros = singles = 0
    for anchor in range(len(agreements)):
        for triple in combinations([i for i in range(len(agreements)) if i != anchor], 3):
            labels = [
                {domain[x] for x in agreements[anchor] & agreements[i] & agreements[j]}
                for i, j in combinations(triple, 2)
            ]
            if all(len(label) < degree for label in labels):
                singles += 1
                zeros += cycle_test(labels, degree, prime) == 0
    return zeros, singles


prime = 97
domain = [pow(8, i, prime) for i in range(16)]
# Three labels with two roots apiece. The three locator polynomials are independent.
triangle = [{domain[i] for i in pair} for pair in [(0, 1), (2, 3), (4, 5)]]
assert cycle_test(triangle, 3, prime) == 0
# Three antipodal labels with two roots apiece. Parity forces a relation.
antipodal = [{domain[i], domain[i + 8]} for i in range(3)]
assert cycle_test(antipodal, 3, prime) == 1
# Fixed exponent labels with a rank loss at one split prime.
for p, root, expected in [(97, 8, 1), (193, 64, 0)]:
    labels = [{pow(root, i, p) for i in pair} for pair in [(0, 1), (2, 4), (5, 15)]]
    assert cycle_test(labels, 3, p) == expected

errors = [
    {4, 5, 6, 11, 14}, {1, 4, 9, 13, 15}, {2, 3, 5, 7, 15},
    {1, 2, 9, 11, 12}, {3, 4, 6, 7, 9}, {6, 7, 8, 11, 12},
    {0, 3, 4, 10, 11},
]
agreements = [set(range(16)) - support for support in errors]
result = witnesses(domain, agreements, 8, prime)
assert result == (0, 140)
print('seven-witness graph: zero rigid anchored triangles among 140 tests')

challenges = [13, 31, 41, 42, 62, 76, 81]
for p, root, expected in [(97, 8, 39), (193, 64, 40)]:
    points = [pow(root, i, p) for i in range(16)]
    all_rows, anchored_rows = [], []
    for point_index, x in enumerate(points):
        incident = [i for i, agreement in enumerate(agreements) if point_index in agreement]
        for i, j, l in combinations(incident, 3):
            coefficients = {
                i: challenges[j] - challenges[l],
                j: challenges[l] - challenges[i],
                l: challenges[i] - challenges[j],
            }
            row = [
                coefficients.get(h, 0) * (challenges[h] - challenges[0]) * pow(x, e, p)
                for h in range(2, 7) for e in range(8)
            ]
            all_rows.append(row)
            if i == 0:
                anchored_rows.append(row)
    assert rank(all_rows, p) == expected
    assert rank(anchored_rows, p) == 34
    print('anchored and full witness graph ranks:', p, rank(anchored_rows, p), expected)
