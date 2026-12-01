"""The one-hole minor: a non-singular line has at most d parameters per hole.

On mu_n, at excess a and disagreement t with a + t = n/2, a union of cosets of
mu_M minus one point has locator space of dimension d = (t + 1)/M whenever M
divides t + 1. The window conditions are an a by d matrix pencil in the line
parameter. Each entry is affine, so a maximal minor has degree at most d.

[P] If any maximal minor is a non-zero polynomial, that hole contributes at
    most d parameters. A common kernel vector would make every minor identically
    zero, so the non-singular case has no null locator.
[P] At the prize, t + 1 = 516096 = 63 * 2^13. For M = 2^e with 6 <= e <= 13 the
    pencil is tall, and the union over the domain is at most 63 * 2^(33 - e).
    The largest of these, 63 * 2^27, lies under the room above C(128, 63).
[T] On mu_64 at excess 9 the carrier pencil is the zero minor, every envelope
    realizes all 21 coarse supports, and each of eight envelopes also realizes
    further supports. The degree does not bound a singular pencil, and those
    further supports are not coarse pullbacks.
[T] Random lines on the same model have a minor of degree 6 and at most 6
    rank drops.

Runtime about a second.
The prize is not proved.
"""

import itertools
import random

P = 193
Z = 11
N = 64
K = 32
A_WIN = 9
T_ERR = 23
M = 4
D = 6
R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001


def mu_group():
    return [pow(Z, i, P) for i in range(N)]


def cosets(mu, subgroup):
    remaining = set(mu)
    out = []
    for x in mu:
        if x not in remaining:
            continue
        block = frozenset((x * s) % P for s in subgroup)
        remaining -= set(block)
        out.append(block)
    return out


def locator_basis(x0):
    geometric = [pow(x0, M - 1 - i, P) for i in range(M)]
    return [[0] * (M * i) + geometric for i in range(D)]


def syndrome(mu, word):
    values = [0] * (N // 2)
    for j in range(N // 2):
        acc = 0
        shift = K + j
        for x in mu:
            acc = (acc + word[x] * pow(x, (-shift) % N, P)) % P
        values[j] = acc
    return values


def columns(mu, word, basis):
    values = syndrome(mu, word)
    out = []
    for lam in basis:
        column = []
        for pos in range(T_ERR, T_ERR + A_WIN):
            acc = 0
            for i, coeff in enumerate(lam):
                if 0 <= pos - i < len(values):
                    acc = (acc + coeff * values[pos - i]) % P
            column.append(acc)
        out.append(column)
    return out


def det(matrix):
    size = len(matrix)
    work = [row[:] for row in matrix]
    sign = 1
    for col in range(size):
        pivot = None
        for row in range(col, size):
            if work[row][col]:
                pivot = row
                break
        if pivot is None:
            return 0
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            sign = -sign
        sign = sign * work[col][col] % P
        inverse = pow(work[col][col], -1, P)
        for row in range(col + 1, size):
            if work[row][col]:
                factor = work[row][col] * inverse % P
                for j in range(col, size):
                    work[row][j] = (work[row][j] - factor * work[col][j]) % P
    return sign % P


def minor(left, right, gamma, rows):
    matrix = [
        [(left[c][r] + gamma * right[c][r]) % P for c in range(D)] for r in rows
    ]
    return det(matrix)


def degree_of_minor(left, right, rows):
    samples = [minor(left, right, gamma, rows) for gamma in range(D + 2)]
    layer = samples[: D + 1]
    for step in range(D + 1):
        if all(value == 0 for value in layer):
            return step - 1
        layer = [(layer[i + 1] - layer[i]) % P for i in range(len(layer) - 1)]
    return D


def rank_at(left, right, gamma):
    matrix = [
        [(left[c][r] + gamma * right[c][r]) % P for c in range(D)]
        for r in range(A_WIN)
    ]
    rank = 0
    for col in range(D):
        pivot = None
        for row in range(rank, A_WIN):
            if matrix[row][col]:
                pivot = row
                break
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][col], -1, P)
        matrix[rank] = [entry * inverse % P for entry in matrix[rank]]
        for row in range(A_WIN):
            if row != rank and matrix[row][col]:
                factor = matrix[row][col]
                matrix[row] = [
                    (matrix[row][j] - factor * matrix[rank][j]) % P for j in range(D)
                ]
        rank += 1
    return rank


def apply_columns(cols, vector):
    image = [0] * A_WIN
    for index, value in enumerate(vector):
        if value % P == 0:
            continue
        for row in range(A_WIN):
            image[row] = (image[row] + value * cols[index][row]) % P
    return image


def parameter_of(left_image, right_image):
    found = None
    if all(entry == 0 for entry in right_image):
        if all(entry == 0 for entry in left_image):
            return "ALL"
        return None
    for left_entry, right_entry in zip(left_image, right_image):
        if right_entry:
            gamma = (-left_entry * pow(right_entry, -1, P)) % P
            if found is None:
                found = gamma
            elif found != gamma:
                return None
        elif left_entry:
            return None
    return found


def polynomial(roots):
    coeff = [1]
    for root in roots:
        coeff = [0] + coeff
        for i in range(len(coeff) - 1):
            coeff[i] = (coeff[i] - root * coeff[i + 1]) % P
    coeff.extend([0] * (D - len(coeff)))
    return coeff[:D]


def agrees(mu, word, support):
    outside = [x for x in mu if x not in support]
    matrix = [[pow(x, e, P) for e in range(K)] for x in outside]
    target = [word[x] % P for x in outside]
    rank = 0
    for col in range(K):
        pivot = None
        for row in range(rank, len(outside)):
            if matrix[row][col]:
                pivot = row
                break
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        target[rank], target[pivot] = target[pivot], target[rank]
        inverse = pow(matrix[rank][col], -1, P)
        matrix[rank] = [entry * inverse % P for entry in matrix[rank]]
        target[rank] = target[rank] * inverse % P
        for row in range(len(outside)):
            if row != rank and matrix[row][col]:
                factor = matrix[row][col]
                matrix[row] = [
                    (matrix[row][j] - factor * matrix[rank][j]) % P for j in range(K)
                ]
                target[row] = (target[row] - factor * target[rank]) % P
        rank += 1
    return all(entry % P == 0 for entry in target[rank:])


def point_support(fine, y0, x0, roots):
    wanted = set(roots) | {y0}
    support = set()
    for block in fine:
        label = pow(next(iter(block)), M, P)
        if label == y0:
            support |= set(block) - {x0}
        elif label in wanted:
            support |= set(block)
    return frozenset(support)


def binom(n, k):
    k = min(k, n - k)
    value = 1
    for i in range(k):
        value = value * (n - i) // (i + 1)
    return value


def prize_room():
    clique = binom(128, 63)
    if clique != 23582666872052266206656578733667004800:
        raise AssertionError(clique)
    # t + 1 = 2^19 - 8192 = 516096 = 63 * 2^13.
    if (1 << 19) - 8192 != 516096:
        raise AssertionError((1 << 19) - 8192)
    if 516096 != 63 * (1 << 13):
        raise AssertionError(516096)
    for exponent in range(6, 14):
        contribution = 63 * (1 << (33 - exponent))
        if (contribution + clique) * (1 << 128) >= R:
            raise AssertionError(exponent)
    if 63 * (1 << 27) >= 1 << 33:
        raise AssertionError("largest scale")
    return clique


def main():
    prize_room()
    mu = mu_group()
    subgroup = {x for x in mu if pow(x, M, P) == 1}
    fine = cosets(mu, subgroup)
    x0 = mu[0]
    y0 = pow(x0, M, P)
    basis = locator_basis(x0)
    labels = [y for y in sorted({pow(x, M, P) for x in mu}) if y != y0]
    pairs = {}
    for label in labels + [y0]:
        pairs.setdefault(pow(label, 2, P), []).append(label)
    partner = [y for y in labels if pow(y, 2, P) == pow(y0, 2, P)]
    if len(partner) != 1:
        raise AssertionError(partner)
    partner = partner[0]
    subsets = list(itertools.combinations(labels, D - 1))
    polynomials = []
    coarse = []
    for roots in subsets:
        polynomials.append(polynomial(roots))
        rest = set(roots) - {partner} if partner in roots else None
        coarse.append(
            rest is not None
            and all(
                set(z for z in pairs[pow(y, 2, P)] if z != y0) <= rest for y in rest
            )
        )
    if sum(coarse) != 21:
        raise AssertionError(sum(coarse))

    generator = random.Random(1)
    for trial in range(5):
        left_word = {x: generator.randrange(P) for x in mu}
        right_word = {x: generator.randrange(P) for x in mu}
        left = columns(mu, left_word, basis)
        right = columns(mu, right_word, basis)
        if degree_of_minor(left, right, list(range(D))) != D:
            raise AssertionError(trial)
        drops = sum(1 for gamma in range(P) if rank_at(left, right, gamma) < D)
        if drops > D:
            raise AssertionError((trial, drops))

    coarse_labels = sorted({pow(x, 2 * M, P) for x in mu})
    carrier_rng = random.Random(0)
    recorded = []
    verified = None
    for seed in range(8):
        envelope_u = {y: carrier_rng.randrange(P) for y in coarse_labels}
        envelope_w = {y: carrier_rng.randrange(P) for y in coarse_labels}
        left_word = {
            x: ((x - x0) % P) * envelope_u[pow(x, 2 * M, P)] % P for x in mu
        }
        right_word = {
            x: ((x - x0) % P) * envelope_w[pow(x, 2 * M, P)] % P for x in mu
        }
        left = columns(mu, left_word, basis)
        right = columns(mu, right_word, basis)
        if any(minor(left, right, gamma, list(range(D))) for gamma in range(D + 1)):
            raise AssertionError(seed)
        coarse_hits = 0
        extra_hits = 0
        gammas = set()
        matched = []
        for vector, is_coarse in zip(polynomials, coarse):
            gamma = parameter_of(apply_columns(left, vector), apply_columns(right, vector))
            if not isinstance(gamma, int):
                continue
            gammas.add(gamma)
            if is_coarse:
                coarse_hits += 1
            else:
                extra_hits += 1
            if seed == 0:
                matched.append((gamma, is_coarse, vector))
        if coarse_hits != 21 or extra_hits < 1 or len(gammas) <= D:
            raise AssertionError((seed, coarse_hits, extra_hits, len(gammas)))
        recorded.append((coarse_hits, extra_hits, len(gammas)))
        if seed == 0:
            verified = (left_word, right_word, matched)

    expected = [
        (21, 15, 26),
        (21, 5, 24),
        (21, 9, 28),
        (21, 9, 26),
        (21, 6, 27),
        (21, 11, 30),
        (21, 12, 28),
        (21, 12, 31),
    ]
    if recorded != expected:
        raise AssertionError(recorded)

    left_word, right_word, matched = verified
    for gamma, _is_coarse, vector in matched:
        # Recover roots by evaluation; the support is the certificate.
        roots = []
        for label in labels:
            acc = 0
            power = 1
            for coeff in vector:
                acc = (acc + coeff * power) % P
                power = power * label % P
            if acc == 0:
                roots.append(label)
        support = point_support(fine, y0, x0, roots)
        mixed = {
            x: (left_word[x] + gamma * right_word[x]) % P for x in mu
        }
        if not agrees(mu, mixed, support):
            raise AssertionError(gamma)

    print("hole minor ok", recorded)


if __name__ == "__main__":
    main()
