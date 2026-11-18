"""[T] Section 258. Totient packets, overlap cycles and split-prime gains.
Stdlib, under one second. The prize is not proved.
"""
from itertools import combinations
import runpy

previous = runpy.run_path('experiments/o026zzg_rs_witness_graph.py')
rank = previous['rank']
agreements = previous['agreements']
challenges = previous['challenges']

for p, generator in [(97, 8), (193, 64)]:
    rows = []
    for coordinate in range(16):
        x = pow(generator, coordinate, p)
        incident = [i for i, agreement in enumerate(agreements) if coordinate in agreement]
        for i, j, l in combinations(incident, 3):
            coefficients = {i: challenges[j] - challenges[l],
                            j: challenges[l] - challenges[i],
                            l: challenges[i] - challenges[j]}
            rows.append([coefficients.get(h, 0) * pow(x, e, p)
                         for e in range(8) for h in range(2, 7)])
    packets = [[0], [4], [2, 6], [1, 3, 5, 7]]
    def restriction(exponents):
        return [[row[e * 5 + j] for e in exponents for j in range(5)] for row in rows]
    individual = [rank(restriction(packet), p) for packet in packets]
    assert individual == [5, 5, 10, 20]
    assert rank(rows, p) == (39 if p == 97 else 40)
    print(p, 'packet ranks', individual, 'full rank', rank(rows, p))

# The intersection can have a cycle with no common graph edge.
# Red blocks 01 and 23, blue blocks 12 and 30.
red = [[1, -1, 0, 0], [0, 0, 1, -1]]
blue = [[0, 1, -1, 0], [-1, 0, 0, 1]]
for p in [5, 97, 193]:
    assert rank(red + blue, p) == 3
    assert [1, -1, 1, -1] == [a + b for a, b in zip(*red)]
    assert [-1, 1, -1, 1] == [a + b for a, b in zip(*blue)]
print('Alternating 4-cycle contributes a shared constraint with no common edge.')

def flow_rank(left, right, labels, p):
    rows = []
    for endpoints in (left, right):
        for vertex in sorted(set(endpoints)):
            rows.append([int(endpoint == vertex) for endpoint in endpoints])
            rows.append([int(endpoint == vertex) * label
                         for endpoint, label in zip(endpoints, labels)])
    return rank(rows, p)


left = [i for i in range(3) for j in range(3)]
right = [j for i in range(3) for j in range(3)]
labels = [10 * i + j for i, j in zip(left, right)]
labels[-1] += 97
for p, expected in [(97, 1), (193, 0)]:
    assert len({z % p for z in labels}) == 9
    assert 9 - flow_rank(left, right, labels, p) == expected
    incidences = [[i for i, v in enumerate(endpoints) if v == at]
                  for endpoints in (left, right) for at in range(3)]
    vectors = []
    for a, b, c in incidences:
        vectors.append({a: (labels[b] - labels[c]) % p,
                        b: (labels[c] - labels[a]) % p,
                        c: (labels[a] - labels[b]) % p})
    scales = {0: 1}
    for _ in range(6):
        for edge, (i, j) in enumerate(zip(left, right)):
            if i in scales:
                scales.setdefault(j + 3, scales[i] * vectors[i][edge]
                                  * pow(vectors[j + 3][edge], -1, p) % p)
            if j + 3 in scales:
                scales.setdefault(i, scales[j + 3] * vectors[j + 3][edge]
                                  * pow(vectors[i][edge], -1, p) % p)
    consistent = all((scales[i] * vectors[i][edge] -
                      scales[j + 3] * vectors[j + 3][edge]) % p == 0
                     for edge, (i, j) in enumerate(zip(left, right)))
    assert consistent == bool(expected)
    print(p, 'weighted K3,3 flow nullity', expected, 'gain cycle consistency', consistent)
