"""One wave for a grating, two waves for a break.

On mu_64 the carrier (x - x0) U(x^8) has Fourier support on two residues.
A one-hole locator at scale 4 is the geometric kernel G times a polynomial Q
of degree 5. When the roots are the partner of the hole and two intact pairs,
G(X) (X^4 + x0^4) is the Dirichlet kernel of length 8, and the window collapses
to one wave on the quotient mu_8. Every other 5-subset leaves two waves.

[P] (X^4 - x0^4)/(X - x0) * (X^4 + x0^4) = (X^8 - x0^8)/(X - x0).
    For x0 = 1 this is (X^8 - 1)/(X - 1), and the 21 polynomials
    (Y + 1)(Y^2 - s1)(Y^2 - s2) are exactly those gratings.
[T] Of the 3003 monic 5-subsets of the remaining labels, those 21 induce a
    single wave, supported on frequencies {4, 5, 6, 7}. The other 2982 induce
    two waves. For 2832 of them the second wave is supported on {5, 6, 7}.
[T] On one envelope all 21 one-wave locators certify, and the two-wave
    locators that certify are the further supports.

Runtime about a second.
The prize is not proved.
"""

import itertools
import random
from collections import Counter

P = 193
Z = 11
N = 64
K = 32
A_WIN = 9
T_ERR = 23
M = 4


def dirichlet_identity():
    # (X^4 - 1)/(X - 1) * (X^4 + 1) = (X^8 - 1)/(X - 1).
    geometric = [1, 1, 1, 1]  # 1 + X + X^2 + X^3
    partner = [1, 0, 0, 0, 1]  # 1 + X^4
    product = [0] * 8
    for i, a in enumerate(geometric):
        for j, b in enumerate(partner):
            product[i + j] += a * b
    full = [1] * 8
    if product != full:
        raise AssertionError(product)


def mu_group():
    return [pow(Z, i, P) for i in range(N)]


def poly_from_roots(roots):
    coeff = [1]
    for root in roots:
        coeff = [0] + coeff
        for i in range(len(coeff) - 1):
            coeff[i] = (coeff[i] - root * coeff[i + 1]) % P
    while len(coeff) < 6:
        coeff.append(0)
    return coeff[:6]


def wave_tensor(mu, x0):
    geometric = [pow(x0, M - 1 - t, P) for t in range(M)]
    pts = sorted({pow(x, 8, P) for x in mu})
    tensor = [[{z: 0 for z in pts} for _ in range(A_WIN)] for _ in range(6)]
    for i in range(6):
        for t, coeff in enumerate(geometric):
            for pos in range(T_ERR, T_ERR + A_WIN):
                src = pos - (M * i + t)
                if not 0 <= src < N // 2:
                    continue
                shift = K + src
                row = pos - T_ERR
                for x in mu:
                    z = pow(x, 8, P)
                    tensor[i][row][z] = (
                        tensor[i][row][z] + coeff * ((x - x0) % P) * pow(x, (-shift) % N, P)
                    ) % P
    return pts, tensor


def matrix_of(q, pts, tensor):
    rows = []
    for row in range(A_WIN):
        acc = []
        for z in pts:
            total = 0
            for i, coeff in enumerate(q):
                if coeff:
                    total = (total + coeff * tensor[i][row][z]) % P
            acc.append(total)
        rows.append(acc)
    return rows


def rank_of(rows):
    mat = [row[:] for row in rows]
    rank = 0
    cols = len(mat[0])
    for col in range(cols):
        pivot = None
        for row in range(rank, len(mat)):
            if mat[row][col]:
                pivot = row
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        inverse = pow(mat[rank][col], -1, P)
        mat[rank] = [entry * inverse % P for entry in mat[rank]]
        for row in range(len(mat)):
            if row != rank and mat[row][col]:
                factor = mat[row][col]
                mat[row] = [(mat[row][j] - factor * mat[rank][j]) % P for j in range(cols)]
        rank += 1
    return rank


def live_supports(rows, pts):
    supports = []
    for row in rows:
        if not any(row):
            continue
        hat = []
        for tau in range(8):
            total = 0
            for z, value in zip(pts, row):
                total = (total + value * pow(z, tau, P)) % P
            hat.append(total)
        supports.append(tuple(tau for tau, value in enumerate(hat) if value))
    return tuple(supports)


def shape_of(roots, partner, fibres):
    taken = set(roots)
    intact = 0
    broken = 0
    for pair in fibres.values():
        inside = sum(point in taken for point in pair)
        if inside == 2:
            intact += 1
        elif inside == 1:
            broken += 1
    return (partner in taken, intact, broken)


def main():
    dirichlet_identity()
    mu = mu_group()
    x0 = mu[0]
    if pow(x0, 8, P) != 1:
        raise AssertionError(x0)
    labels = sorted({pow(x, 4, P) for x in mu if pow(x, 4, P) != 1})
    partner = next(y for y in labels if pow(y, 2, P) == 1)
    if partner != P - 1:
        raise AssertionError(partner)
    fibres = {}
    for y in labels:
        if y == partner:
            continue
        fibres.setdefault(pow(y, 2, P), []).append(y)
    if len(fibres) != 7 or any(len(pair) != 2 for pair in fibres.values()):
        raise AssertionError(len(fibres))
    pts, tensor = wave_tensor(mu, x0)
    ranks = Counter()
    supports = Counter()
    for roots in itertools.combinations(labels, 5):
        q = poly_from_roots(roots)
        rows = matrix_of(q, pts, tensor)
        rank = rank_of(rows)
        kind = shape_of(roots, partner, fibres)
        ranks[(rank, kind)] += 1
        supports[live_supports(rows, pts)] += 1
    if ranks[(1, (True, 2, 0))] != 21:
        raise AssertionError(ranks)
    if sum(count for (rank, _), count in ranks.items() if rank == 1) != 21:
        raise AssertionError(ranks)
    if sum(ranks.values()) != 3003:
        raise AssertionError(sum(ranks.values()))
    if supports[((4, 5, 6, 7),)] != 21:
        raise AssertionError(supports)
    if supports[((4, 5, 6, 7), (5, 6, 7))] != 2832:
        raise AssertionError(supports[((4, 5, 6, 7), (5, 6, 7))])
    two_wave = sum(count for supp, count in supports.items() if len(supp) == 2)
    if two_wave != 2982:
        raise AssertionError(two_wave)

    # One envelope: every one-wave locator certifies, and the hits of the
    # two-wave locators are the further supports.
    coarse = sorted(pts)
    rng = random.Random(0)
    eu = {z: rng.randrange(P) for z in coarse}
    ew = {z: rng.randrange(P) for z in coarse}
    one_hits = 0
    two_hits = 0
    for roots in itertools.combinations(labels, 5):
        q = poly_from_roots(roots)
        rows = matrix_of(q, pts, tensor)
        left = [sum(value * eu[z] for z, value in zip(pts, row)) % P for row in rows]
        right = [sum(value * ew[z] for z, value in zip(pts, row)) % P for row in rows]
        gamma = None
        good = True
        seen = False
        for a, b in zip(left, right):
            if b:
                seen = True
                found = (-a * pow(b, -1, P)) % P
                if gamma is None:
                    gamma = found
                elif gamma != found:
                    good = False
            elif a:
                good = False
        if not good or not seen:
            continue
        if rank_of(rows) == 1:
            one_hits += 1
        else:
            two_hits += 1
    if one_hits != 21 or two_hits != 15:
        raise AssertionError((one_hits, two_hits))
    print("two wave ok", dict(supports))


if __name__ == "__main__":
    main()
