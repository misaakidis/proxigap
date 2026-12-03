"""Verify §345's phase tensor contraction and fold energy identity.

Check a joint phase density with carries at size eight. Then impose
a coupled phase constraint on the 128-label product-law fixture.
Runtime under a second, standard library only.
"""

from fractions import Fraction

from o026zzzzzzxj_fold_time_stress import fold


def channel(field, sign_a, sign_b):
    half = len(field) // 2
    return [
        [Fraction(field[i][j] + sign_a * field[i + half][j]
                  + sign_b * field[i][j + half]
                  + sign_a * sign_b * field[i + half][j + half], 4)
         for j in range(half)]
        for i in range(half)
    ]


def squared_field_norm(field):
    return Fraction(sum(value**2 for row in field for value in row), len(field)**2)


def direct(score, field, alpha, beta, offset):
    size = len(score)
    return Fraction(sum(weight * score[(alpha * i + beta * j + offset) % size]
                        for i, row in enumerate(field) for j, weight in enumerate(row)),
                    size**2)


def folded_score(score, field, alpha, beta, offset):
    shared_energy, correlations = 0, []
    starting_energy = squared_field_norm(field)
    mean = Fraction(sum(score), len(score))
    variance = Fraction(sum((value - mean)**2 for value in score), len(score))
    while len(score) > 1:
        half = len(score) // 2
        coarse, both = channel(field, 1, 1), channel(field, -1, -1)
        first, second = channel(field, -1, 1), channel(field, 1, -1)
        detail_score = fold(score, -1)
        frame = Fraction(0)
        for i in range(half):
            for j in range(half):
                unwrapped = alpha * i + beta * j + offset
                carry, index = divmod(unwrapped, half)
                frame += (1 if carry % 2 == 0 else -1) * detail_score[index] * both[i][j]
        correlations.append(frame / half**2)
        shared_energy += squared_field_norm(both)
        assert squared_field_norm(field) == sum(map(squared_field_norm, (coarse, both, first, second)))
        score, field = fold(score), coarse
    assert field == [[1]]
    assert shared_energy <= starting_energy - 1
    assert sum(correlations)**2 <= variance * shared_energy
    return mean, correlations


def test_carries():
    size = 8
    score = [3, 1, 9, 5, 0, 2, 3, 8]
    entries = [[1 + (i**2 + j + 3 * i * j) % 7 for j in range(size)] for i in range(size)]
    total = sum(value for row in entries for value in row)
    field = [[Fraction(size**2 * value, total) for value in row] for row in entries]
    mean, corrections = folded_score(score, field, 3, 5, 6)
    assert mean + sum(corrections) == direct(score, field, 3, 5, 6)


def test_coupled_record():
    size, length, step = 8, 64, 8
    first = {j for j in range(length) if j % step in (1, 2, 3, 4)} | {5, 15}
    second = {j for j in range(length) if j % step in (0, 1, 2, 3)} | {4, 22}
    score = []
    for phase in range(size):
        k = (19 + step * phase) % length
        empty = sum((k - x) % length in second for x in first)
        score.append(empty * (empty - 1))
    field = [[size * int((i + j) % size == 0) for j in range(size)] for i in range(size)]
    assert all(sum(row) == size for row in field)
    assert all(sum(row[j] for row in field) == size for j in range(size))
    for i in range(size):
        j = -i % size
        a = {(x + step * i) % length for x in first}
        b = {(x + step * j) % length for x in second}
        record = (21 + 2 * sum(a) + 2 * sum(b) + len(b)) % length
        assert record == 19
        assert sum((record - x) % length in b for x in a) == 25
    mean, corrections = folded_score(score, field, 3, 3, 0)
    assert mean == 564 and sum(corrections) == 36
    assert direct(score, field, 3, 3, 0) == 600
    print("128 labels: uniform marginals, coupled record gives score 600 instead of 564")


if __name__ == "__main__":
    test_carries()
    test_coupled_record()
