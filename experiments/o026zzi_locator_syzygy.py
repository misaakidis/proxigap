"""[T] Section 259. Dual ranks and minimal locator syzygy degrees.
Stdlib, under one second. The prize is not proved.
"""
import runpy

data = runpy.run_path('experiments/o026zzg_rs_witness_graph.py')
rank, locator = data['rank'], data['locator']
agreements, challenges = data['agreements'], data['challenges']

for p, root, full, dual in [(97, 8, 39, 15), (193, 64, 40, 16)]:
    points = [pow(root, i, p) for i in range(16)]
    columns = []
    for agreement, z in zip(agreements, challenges):
        loc = locator([x for j, x in enumerate(points) if j not in agreement], p)
        for exponent in range(len(agreement) - 8):
            coefficients = [0] * exponent + loc + [0] * (8 - exponent - len(loc))
            columns.append(coefficients + [z * h % p for h in coefficients])
    local_dimension = sum(max(sum(i in a for a in agreements) - 2, 0) for i in range(16))
    assert len(columns) == 21 and local_dimension == 45
    assert rank(columns, p) == dual
    assert local_dimension - (len(columns) - dual) == full
    print(p, 'dual matrix 16 x 21, rank', dual, 'full witness rank', full)
    locators = [locator([x for j, x in enumerate(points) if j not in agreement], p)
                for agreement in agreements]
    nullities = [0]
    for c in range(1, 8):
        width = 5 + c
        shifted = []
        for loc, z in zip(locators, challenges):
            for shift in range(c):
                coeffs = [0] * shift + loc + [0] * (width - shift - len(loc))
                shifted.append(coeffs + [z * v % p for v in coeffs])
        nullities.append(7 * c - rank(shifted, p))
    differences = [b - a for a, b in zip(nullities, nullities[1:])]
    indices = []
    last = 0
    for degree, total in enumerate(differences):
        indices.extend([degree] * (total - last))
        last = total
    assert indices == ([1, 1, 2, 2, 4] if p == 97 else [2, 2, 2, 2, 2]), indices
    print(p, 'syzygy degrees', indices)
