"""Section 374. Check jet coalescence and exact folded MCA descent.

Checks Hasse-jet ranks at merged poles and the full/folded noncorrelation
test on a repeated-pole fixture. Runs in under a second.
"""

from itertools import combinations
from math import comb, prod

from o026zzzzzy02_locator_projection import evaluate, locator
from o026zzzzzy03_projection_and_reflection_swaps import P, subgroup
from o026zzzzzy08_defect_and_swaps import rank


def check_jet_rank(m, degree, poles):
    rows = []
    image_orders = {}
    for x, e in poles:
        y = pow(x, m, P)
        order = e if x else (e + m - 1) // m
        image_orders[y] = max(image_orders.get(y, 0), order)
        for j in range(e):
            rows.append([
                sum(
                    c * comb(m * i + b, j) * pow(x, m * i + b - j, P)
                    for b, c in enumerate((-1, 1)) if m * i + b >= j
                )
                for i in range(degree + 1)
            ])
    expected = min(degree + 1, sum(image_orders.values()))
    assert rank(rows) == expected
    return expected


def windows(points, word, size):
    weights = [pow(prod(x - z for z in points if z != x), -1, P) for x in points]
    return [
        sum(w * word[x] * pow(x, j, P) for w, x in zip(weights, points)) % P
        for j in range(size)
    ]


def bad(u, v, gamma):
    return any(v) and all((x + gamma * y) % P == 0 for x, y in zip(u, v))


def check_descent():
    m, k, e = 4, 8, 4
    domain = subgroup(32)
    labels = sorted({pow(x, m, P) for x in domain} - {1})
    alpha = next(x for x in range(1, P) if x not in domain)
    cluster = [x for x in range(1, P) if pow(x, m, P) == pow(alpha, m, P)]
    denominator = locator(cluster + [alpha], P)
    folded = locator([pow(alpha, m, P)] * 2, P)
    a = 1 + m * e - k
    d = len(denominator) - 1
    infinity = (a - d + m) // m
    folded_k = max(0, e + 1 - (len(folded) - 1) - infinity)
    assert (len(cluster), infinity, folded_k) == (4, 2, 1)
    q0 = locator(labels[:4], P)
    q1 = [(b - a) % P for a, b in zip(q0, locator(labels[-4:], P))]
    u = {
        x: ((x - 1) * evaluate(q0, pow(x, m, P), P) * pow(evaluate(denominator, x, P), -1, P) + x*x) % P
        for x in domain
    }
    v = {
        x: ((x - 1) * evaluate(q1, pow(x, m, P), P) * pow(evaluate(denominator, x, P), -1, P) + x) % P
        for x in domain
    }
    folded_u = {y: evaluate(q0, y, P) * pow(evaluate(folded, y, P), -1, P) % P for y in labels}
    folded_v = {y: evaluate(q1, y, P) * pow(evaluate(folded, y, P), -1, P) % P for y in labels}
    tests = hits = 0
    for label_support in combinations(labels, e):
        support = [1] + [x for x in domain if pow(x, m, P) in label_support]
        up, vp = windows(support, u, a), windows(support, v, a)
        uf = windows(label_support, folded_u, e - folded_k)
        vf = windows(label_support, folded_v, e - folded_k)
        for gamma in range(P):
            expected = bad(uf, vf, gamma)
            assert expected == bad(up, vp, gamma)
            tests += 1
            hits += expected
    assert (tests, hits) == (3395, 2)


if __name__ == "__main__":
    assert check_jet_rank(2, 10, [(2, 2), (-2, 3), (3, 1), (-3, 4), (0, 3)]) == 9
    i = subgroup(4)[1]
    pair = [(2, 2), (2 * i % P, 3)]
    assert check_jet_rank(2, 8, pair) == 5 and check_jet_rank(4, 8, pair) == 3
    check_descent()
    print("Folded jet ranks and all 3,395 full-versus-folded MCA tests checked.")
