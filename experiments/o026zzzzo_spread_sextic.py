"""The sixteen transversal spans on mu_8 lie on five sextics.

At codimension 6 and weight 4 the excess is 2, so a spread support has more
than two singleton antipodal fibres. The only such supports are the 16 full
transversals. Their column spans lie on five explicit integer sextics and on
no form of degree at most 5. A polynomial of degree 6 that vanishes on a
4-flat pulls back to a polynomial of degree at most 6 in four coordinates,
and a polynomial of degree at most 6 in four variables that vanishes on a
grid of side 7 is identically zero. A line on which one of the sextics is
not identically zero therefore meets the union in at most six points.

Six is the degree of the polynomial. Two explicit lines, over F_73 and over
F_257, lie in no single span. Each meets the union in five projective points:
four affine parameters and the point at infinity. The common zeros of the
five sextics on each line are exactly those meetings, and any further root
of one sextic lies on no transversal. Pairwise intersections have dimension
2 or 3, so a line in an intersection lies inside a span and is bad at every
parameter. In five coordinates there is no form of degree at most 6. In seven
coordinates the first forms are cubics, a 3-dimensional space.

[P] A univariate polynomial of degree at most 6 has at most six roots, and a
    form of degree at most 6 vanishing on a grid of side 7 vanishes on the flat.
[T] The five integer sextics, their grid vanishing and rank over F_73 and
    F_257, the empty low-degree spaces, the two four-point lines, the join
    searches, the intersection dimensions, the codimension-5 emptiness, and
    the codimension-7 cubics.

Runtime about half a minute.
The prize is not proved.
"""

import itertools
import random


# Exponent vectors (power of x0, ..., power of x5). Each form is homogeneous of degree 6.
FORMS = [
    [
        (1, (4, 1, 0, 0, 1, 0)),
        (1, (4, 0, 1, 1, 0, 0)),
        (-4, (3, 2, 0, 1, 0, 0)),
        (-4, (3, 1, 2, 0, 0, 0)),
        (10, (2, 3, 1, 0, 0, 0)),
        (2, (2, 1, 1, 0, 0, 2)),
        (-4, (2, 1, 0, 1, 1, 1)),
        (2, (2, 1, 0, 0, 3, 0)),
        (4, (2, 0, 2, 0, 1, 1)),
        (-4, (2, 0, 1, 2, 0, 1)),
        (2, (2, 0, 1, 1, 2, 0)),
        (-4, (1, 5, 0, 0, 0, 0)),
        (-4, (1, 3, 0, 0, 0, 2)),
        (8, (1, 2, 0, 2, 0, 1)),
        (-4, (1, 2, 0, 1, 2, 0)),
        (8, (1, 1, 2, 1, 0, 1)),
        (-12, (1, 1, 2, 0, 2, 0)),
        (-8, (1, 0, 4, 0, 0, 1)),
        (8, (1, 0, 3, 1, 1, 0)),
        (8, (0, 4, 0, 0, 1, 1)),
        (-12, (0, 3, 1, 1, 0, 1)),
        (-6, (0, 3, 1, 0, 2, 0)),
        (4, (0, 3, 0, 2, 1, 0)),
        (4, (0, 2, 3, 0, 0, 1)),
        (16, (0, 2, 2, 1, 1, 0)),
        (-4, (0, 2, 1, 3, 0, 0)),
        (-4, (0, 1, 4, 0, 1, 0)),
        (-8, (0, 1, 3, 2, 0, 0)),
        (-4, (0, 1, 1, 1, 0, 3)),
        (2, (0, 1, 1, 0, 2, 2)),
        (4, (0, 1, 0, 2, 1, 2)),
        (-4, (0, 1, 0, 1, 3, 1)),
        (1, (0, 1, 0, 0, 5, 0)),
        (4, (0, 0, 5, 1, 0, 0)),
        (4, (0, 0, 3, 0, 0, 3)),
        (-8, (0, 0, 2, 1, 1, 2)),
        (4, (0, 0, 2, 0, 3, 1)),
        (4, (0, 0, 1, 3, 0, 2)),
        (-4, (0, 0, 1, 2, 2, 1)),
        (1, (0, 0, 1, 1, 4, 0)),
    ],
    [
        (1, (4, 0, 0, 2, 0, 0)),
        (-4, (3, 1, 1, 1, 0, 0)),
        (2, (2, 3, 0, 1, 0, 0)),
        (4, (2, 2, 2, 0, 0, 0)),
        (2, (2, 1, 0, 1, 0, 2)),
        (-4, (2, 1, 0, 0, 2, 1)),
        (4, (2, 0, 1, 1, 1, 1)),
        (-4, (2, 0, 0, 3, 0, 1)),
        (2, (2, 0, 0, 2, 2, 0)),
        (-4, (1, 4, 1, 0, 0, 0)),
        (-4, (1, 2, 1, 0, 0, 2)),
        (8, (1, 2, 0, 0, 3, 0)),
        (8, (1, 1, 2, 0, 1, 1)),
        (8, (1, 1, 1, 2, 0, 1)),
        (-20, (1, 1, 1, 1, 2, 0)),
        (-8, (1, 0, 3, 1, 0, 1)),
        (8, (1, 0, 2, 2, 1, 0)),
        (1, (0, 6, 0, 0, 0, 0)),
        (2, (0, 4, 0, 0, 0, 2)),
        (-4, (0, 3, 1, 0, 1, 1)),
        (-4, (0, 3, 0, 2, 0, 1)),
        (-6, (0, 3, 0, 1, 2, 0)),
        (4, (0, 2, 2, 1, 0, 1)),
        (4, (0, 2, 2, 0, 2, 0)),
        (16, (0, 2, 1, 2, 1, 0)),
        (1, (0, 2, 0, 0, 0, 4)),
        (-8, (0, 1, 3, 1, 1, 0)),
        (-8, (0, 1, 2, 3, 0, 0)),
        (-4, (0, 1, 1, 0, 1, 3)),
        (-4, (0, 1, 0, 2, 0, 3)),
        (10, (0, 1, 0, 1, 2, 2)),
        (-4, (0, 1, 0, 0, 4, 1)),
        (4, (0, 0, 4, 2, 0, 0)),
        (4, (0, 0, 2, 1, 0, 3)),
        (-8, (0, 0, 1, 2, 1, 2)),
        (4, (0, 0, 1, 1, 3, 1)),
        (4, (0, 0, 0, 4, 0, 2)),
        (-4, (0, 0, 0, 3, 2, 1)),
        (1, (0, 0, 0, 2, 4, 0)),
    ],
    [
        (1, (4, 0, 0, 1, 1, 0)),
        (-4, (3, 1, 0, 2, 0, 0)),
        (8, (2, 2, 1, 1, 0, 0)),
        (-4, (2, 1, 3, 0, 0, 0)),
        (4, (2, 0, 1, 0, 2, 1)),
        (-4, (2, 0, 0, 2, 1, 1)),
        (2, (2, 0, 0, 1, 3, 0)),
        (-4, (1, 4, 0, 1, 0, 0)),
        (4, (1, 3, 2, 0, 0, 0)),
        (-4, (1, 2, 0, 1, 0, 2)),
        (4, (1, 1, 2, 0, 0, 2)),
        (-8, (1, 1, 1, 0, 3, 0)),
        (8, (1, 1, 0, 3, 0, 1)),
        (-4, (1, 1, 0, 2, 2, 0)),
        (-8, (1, 0, 3, 0, 1, 1)),
        (8, (1, 0, 2, 1, 2, 0)),
        (-1, (0, 5, 1, 0, 0, 0)),
        (-2, (0, 3, 1, 0, 0, 2)),
        (8, (0, 3, 0, 1, 1, 1)),
        (4, (0, 2, 2, 0, 1, 1)),
        (-8, (0, 2, 1, 2, 0, 1)),
        (4, (0, 2, 0, 3, 1, 0)),
        (-4, (0, 1, 3, 0, 2, 0)),
        (-4, (0, 1, 1, 4, 0, 0)),
        (-1, (0, 1, 1, 0, 0, 4)),
        (4, (0, 0, 4, 1, 1, 0)),
        (4, (0, 0, 2, 0, 1, 3)),
        (-8, (0, 0, 1, 1, 2, 2)),
        (4, (0, 0, 1, 0, 4, 1)),
        (4, (0, 0, 0, 3, 1, 2)),
        (-4, (0, 0, 0, 2, 3, 1)),
        (1, (0, 0, 0, 1, 5, 0)),
    ],
    [
        (1, (4, 0, 0, 0, 2, 0)),
        (-4, (3, 1, 0, 1, 1, 0)),
        (-4, (3, 0, 2, 0, 1, 0)),
        (4, (3, 0, 1, 2, 0, 0)),
        (10, (2, 2, 1, 0, 1, 0)),
        (-8, (2, 1, 2, 1, 0, 0)),
        (4, (2, 0, 4, 0, 0, 0)),
        (2, (2, 0, 1, 0, 1, 2)),
        (-4, (2, 0, 0, 1, 2, 1)),
        (2, (2, 0, 0, 0, 4, 0)),
        (-4, (1, 4, 0, 0, 1, 0)),
        (4, (1, 3, 1, 1, 0, 0)),
        (-4, (1, 2, 3, 0, 0, 0)),
        (-4, (1, 2, 0, 0, 1, 2)),
        (4, (1, 1, 1, 1, 0, 2)),
        (8, (1, 1, 0, 2, 1, 1)),
        (-4, (1, 1, 0, 1, 3, 0)),
        (-4, (1, 0, 3, 0, 0, 2)),
        (8, (1, 0, 2, 1, 1, 1)),
        (-4, (1, 0, 2, 0, 3, 0)),
        (-8, (1, 0, 1, 3, 0, 1)),
        (4, (1, 0, 1, 2, 2, 0)),
        (1, (0, 4, 2, 0, 0, 0)),
        (8, (0, 3, 0, 0, 2, 1)),
        (2, (0, 2, 2, 0, 0, 2)),
        (-20, (0, 2, 1, 1, 1, 1)),
        (-6, (0, 2, 1, 0, 3, 0)),
        (4, (0, 2, 0, 2, 2, 0)),
        (8, (0, 1, 2, 2, 0, 1)),
        (16, (0, 1, 2, 1, 2, 0)),
        (-8, (0, 1, 1, 3, 1, 0)),
        (-8, (0, 0, 3, 2, 1, 0)),
        (4, (0, 0, 2, 4, 0, 0)),
        (1, (0, 0, 2, 0, 0, 4)),
        (-4, (0, 0, 1, 1, 1, 3)),
        (2, (0, 0, 1, 0, 3, 2)),
        (4, (0, 0, 0, 2, 2, 2)),
        (-4, (0, 0, 0, 1, 4, 1)),
        (1, (0, 0, 0, 0, 6, 0)),
    ],
    [
        (4, (3, 0, 1, 1, 1, 0)),
        (-4, (3, 0, 0, 3, 0, 0)),
        (-2, (2, 2, 0, 1, 1, 0)),
        (-4, (2, 1, 2, 0, 1, 0)),
        (8, (2, 1, 1, 2, 0, 0)),
        (-4, (2, 0, 3, 1, 0, 0)),
        (-2, (2, 0, 0, 1, 1, 2)),
        (4, (2, 0, 0, 0, 3, 1)),
        (4, (1, 3, 1, 0, 1, 0)),
        (-4, (1, 3, 0, 2, 0, 0)),
        (4, (1, 2, 2, 1, 0, 0)),
        (4, (1, 1, 1, 0, 1, 2)),
        (-4, (1, 1, 0, 2, 0, 2)),
        (-8, (1, 1, 0, 0, 4, 0)),
        (4, (1, 0, 2, 1, 0, 2)),
        (-8, (1, 0, 2, 0, 2, 1)),
        (-8, (1, 0, 1, 2, 1, 1)),
        (12, (1, 0, 1, 1, 3, 0)),
        (8, (1, 0, 0, 4, 0, 1)),
        (-4, (1, 0, 0, 3, 2, 0)),
        (-1, (0, 5, 0, 0, 1, 0)),
        (-1, (0, 4, 1, 1, 0, 0)),
        (-2, (0, 3, 0, 0, 1, 2)),
        (-2, (0, 2, 1, 1, 0, 2)),
        (4, (0, 2, 1, 0, 2, 1)),
        (12, (0, 2, 0, 2, 1, 1)),
        (6, (0, 2, 0, 1, 3, 0)),
        (-4, (0, 1, 2, 0, 3, 0)),
        (-8, (0, 1, 1, 3, 0, 1)),
        (-16, (0, 1, 1, 2, 2, 0)),
        (4, (0, 1, 0, 4, 1, 0)),
        (-1, (0, 1, 0, 0, 1, 4)),
        (4, (0, 0, 3, 1, 2, 0)),
        (8, (0, 0, 2, 3, 1, 0)),
        (-4, (0, 0, 1, 5, 0, 0)),
        (-1, (0, 0, 1, 1, 0, 4)),
        (4, (0, 0, 1, 0, 2, 3)),
        (4, (0, 0, 0, 2, 1, 3)),
        (-10, (0, 0, 0, 1, 3, 2)),
        (4, (0, 0, 0, 0, 5, 1)),
    ],
]


def element(prime, length):
    order = prime - 1
    factors = []
    rest = order
    divisor = 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            factors.append(divisor)
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1
    if rest > 1:
        factors.append(rest)
    generator = next(
        candidate
        for candidate in range(2, prime)
        if all(pow(candidate, order // factor, prime) != 1 for factor in factors)
    )
    return pow(generator, order // length, prime)


def monomials(dimension, degree):
    return list(itertools.combinations_with_replacement(range(dimension), degree))


def fibres_and_spans(prime, dimension):
    root = element(prime, 8)
    points = [pow(root, index, prime) for index in range(8)]
    antipode = {index: points.index((-points[index]) % prime) for index in range(8)}
    fibres = []
    seen = set()
    for index in range(8):
        key = tuple(sorted((index, antipode[index])))
        if key not in seen:
            seen.add(key)
            fibres.append(key)
    spans = []
    locators = []
    for signs in itertools.product((0, 1), repeat=4):
        chosen = [fibres[index][sign] for index, sign in enumerate(signs)]
        spans.append([[pow(points[index], power, prime) for power in range(dimension)] for index in chosen])
        coefficient = [1]
        for index in chosen:
            point = points[index]
            nxt = [0] * (len(coefficient) + 1)
            for place, value in enumerate(coefficient):
                nxt[place] = (nxt[place] - point * value) % prime
                nxt[place + 1] = (nxt[place + 1] + value) % prime
            coefficient = nxt
        locators.append(coefficient)
    return spans, locators


def evaluate(form, point, prime):
    total = 0
    for coefficient, exponents in form:
        value = coefficient % prime
        for index, power in enumerate(exponents):
            if power:
                value = value * pow(point[index], power, prime) % prime
        total = (total + value) % prime
    return total


def span_point(span, weights, prime, dimension):
    point = [0] * dimension
    for weight, column in zip(weights, span):
        if weight == 0:
            continue
        for index in range(dimension):
            point[index] = (point[index] + weight * column[index]) % prime
    return point


def grid_vanishes(form, span, prime, alphabet):
    dimension = len(span[0])
    for weights in itertools.product(alphabet, repeat=4):
        if evaluate(form, span_point(span, weights, prime, dimension), prime):
            return False
    return True


def sample_rank(prime, dimension, degree, spans, per_span):
    terms = monomials(dimension, degree)
    width = len(terms)
    reduced = []
    pivots = {}

    def add(row):
        current = row
        for column, position in pivots.items():
            factor = current[column]
            if factor:
                stored = reduced[position]
                current = [(current[index] - factor * stored[index]) % prime for index in range(width)]
        pivot = next((index for index in range(width) if current[index]), None)
        if pivot is None:
            return len(pivots) == width
        inverse = pow(current[pivot], prime - 2, prime)
        current = [(entry * inverse) % prime for entry in current]
        for column, position in list(pivots.items()):
            factor = reduced[position][pivot]
            if factor:
                reduced[position] = [
                    (reduced[position][index] - factor * current[index]) % prime for index in range(width)
                ]
        pivots[pivot] = len(reduced)
        reduced.append(current)
        return len(pivots) == width

    generator = random.Random(degree * 100 + dimension + prime)
    for span in spans:
        for _ in range(per_span):
            weights = [generator.randrange(1, prime) for _ in range(4)]
            point = span_point(span, weights, prime, dimension)
            row = []
            for term in terms:
                value = 1
                for index in term:
                    value = value * point[index] % prime
                row.append(value)
            if add(row):
                return width, []
    free = [index for index in range(width) if index not in pivots]
    basis = []
    for column in free:
        vector = [0] * width
        vector[column] = 1
        for pivot_column, position in pivots.items():
            vector[pivot_column] = (-reduced[position][column]) % prime
        basis.append(vector)
    return len(pivots), basis


def form_rank(prime):
    terms = monomials(6, 6)
    index = {}
    for place, term in enumerate(terms):
        exponents = [0] * 6
        for variable in term:
            exponents[variable] += 1
        index[tuple(exponents)] = place
    rows = []
    for form in FORMS:
        vector = [0] * len(terms)
        for coefficient, exponents in form:
            vector[index[exponents]] = coefficient % prime
        rows.append(vector)
    rank = 0
    for column in range(len(terms)):
        pivot = next((row for row in range(rank, 5) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], prime - 2, prime)
        rows[rank] = [(entry * inverse) % prime for entry in rows[rank]]
        for row in range(5):
            if row != rank and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [(rows[row][index] - factor * rows[rank][index]) % prime for index in range(len(terms))]
        rank += 1
    return rank


def spread_parameters(locators, left, right, prime, excess):
    found = set()
    infinity = False
    for locator in locators:
        parameter = None
        consistent = True
        for row in range(excess):
            left_value = sum(locator[index] * left[row + index] for index in range(5)) % prime
            right_value = sum(locator[index] * right[row + index] for index in range(5)) % prime
            if right_value == 0:
                if left_value:
                    consistent = False
                continue
            candidate = (-left_value * pow(right_value, prime - 2, prime)) % prime
            if parameter is None:
                parameter = candidate
            elif candidate != parameter:
                consistent = False
        if not consistent:
            continue
        if parameter is None:
            infinity = True
        else:
            found.add(parameter)
    return found, infinity


def random_point(span, generator, prime, dimension):
    weights = [generator.randrange(1, prime) for _ in range(4)]
    return span_point(span, weights, prime, dimension)


def join_maximum(prime, dimension, excess, trials, seed):
    spans, locators = fibres_and_spans(prime, dimension)
    generator = random.Random(seed)
    best = 0
    for _ in range(trials):
        left = random_point(spans[generator.randrange(16)], generator, prime, dimension)
        right = random_point(spans[generator.randrange(16)], generator, prime, dimension)
        found, infinity = spread_parameters(locators, left, right, prime, excess)
        if not infinity:
            best = max(best, len(found))
    return best


def intersection_dimensions(prime):
    spans, _ = fibres_and_spans(prime, 6)
    counts = {}
    for left, right in itertools.combinations(range(16), 2):
        columns = spans[left] + spans[right]
        matrix = [[columns[column][row] for column in range(8)] for row in range(6)]
        rank = 0
        for column in range(8):
            pivot = next((row for row in range(rank, 6) if matrix[row][column]), None)
            if pivot is None:
                continue
            matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
            inverse = pow(matrix[rank][column], prime - 2, prime)
            matrix[rank] = [(entry * inverse) % prime for entry in matrix[rank]]
            for row in range(6):
                if row != rank and matrix[row][column]:
                    factor = matrix[row][column]
                    matrix[row] = [(matrix[row][index] - factor * matrix[rank][index]) % prime for index in range(8)]
            rank += 1
        dimension = 8 - rank
        counts[dimension] = counts.get(dimension, 0) + 1
    return counts


def sextic_space():
    assert [len(form) for form in FORMS] == [40, 39, 32, 39, 40]
    for form in FORMS:
        assert all(sum(exponents) == 6 for _, exponents in form)
    for prime in (73, 257):
        spans, _ = fibres_and_spans(prime, 6)
        assert form_rank(prime) == 5
        for form in FORMS:
            for span in spans:
                assert grid_vanishes(form, span, prime, range(7))
        for degree in range(1, 6):
            rank, _ = sample_rank(prime, 6, degree, spans, 80)
            assert rank == len(monomials(6, degree))
        rank, _ = sample_rank(prime, 6, 6, spans, 80)
        assert rank == len(monomials(6, 6)) - 5


def spans_through(locators, vector, prime):
    found = []
    for index, locator in enumerate(locators):
        if all(sum(locator[place] * vector[row + place] for place in range(5)) % prime == 0 for row in range(2)):
            found.append(index)
    return found


def finite_zeros(form, left, right, prime):
    return {
        parameter
        for parameter in range(prime)
        if evaluate(
            form,
            [(left[index] + parameter * right[index]) % prime for index in range(6)],
            prime,
        )
        == 0
    }


def four_point_lines():
    prime = 73
    _, locators = fibres_and_spans(prime, 6)
    left = [22, 61, 19, 8, 58, 24]
    right = [28, 39, 49, 9, 35, 11]
    found, infinity = spread_parameters(locators, left, right, prime, 2)
    assert not infinity
    assert found == {0, 23, 38, 42}
    assert spans_through(locators, right, prime) == [14]
    assert spans_through(locators, left, prime) == [11]
    zeros = [finite_zeros(form, left, right, prime) for form in FORMS]
    assert zeros == [
        {0, 23, 38, 42, 64},
        {0, 23, 27, 38, 42},
        {0, 23, 38, 41, 42},
        {0, 23, 38, 42, 60},
        {0, 23, 38, 42, 51},
    ]
    assert set.intersection(*zeros) == found
    assert all(evaluate(form, right, prime) == 0 for form in FORMS)

    prime = 257
    _, locators = fibres_and_spans(prime, 6)
    left = [127, 133, 135, 8, 93, 94]
    right = [141, 174, 77, 50, 88, 21]
    found, infinity = spread_parameters(locators, left, right, prime, 2)
    assert not infinity
    assert found == {0, 116, 167, 233}
    assert spans_through(locators, right, prime) == [5]
    zeros = [finite_zeros(form, left, right, prime) for form in FORMS]
    assert zeros == [
        {0, 83, 116, 167, 233},
        {0, 116, 167, 233},
        {0, 116, 167, 233, 250},
        {0, 116, 167, 233},
        {0, 79, 116, 167, 233},
    ]
    assert set.intersection(*zeros) == found
    assert all(evaluate(form, right, prime) == 0 for form in FORMS)


def neighbouring_codimensions():
    spans, _ = fibres_and_spans(73, 5)
    for degree in range(1, 7):
        rank, _ = sample_rank(73, 5, degree, spans, 40)
        assert rank == len(monomials(5, degree))
    for prime in (73, 257):
        spans, _ = fibres_and_spans(prime, 7)
        for degree in range(1, 3):
            rank, _ = sample_rank(prime, 7, degree, spans, 40)
            assert rank == len(monomials(7, degree))
        rank, basis = sample_rank(prime, 7, 3, spans, 40)
        assert rank == len(monomials(7, 3)) - 3
        terms = monomials(7, 3)
        for vector in basis:
            form = [(coefficient, exponents_of(terms[index])) for index, coefficient in enumerate(vector) if coefficient]
            for span in spans:
                assert grid_vanishes(form, span, prime, range(4))


def exponents_of(term):
    exponents = [0] * 7
    for variable in term:
        exponents[variable] += 1
    return tuple(exponents)


def searches_and_intersections():
    for prime in (73, 257):
        assert intersection_dimensions(prime) == {2: 88, 3: 32}
    assert join_maximum(73, 6, 2, 50000, 0) == 4
    assert join_maximum(73, 6, 2, 20000, 1) == 4
    assert join_maximum(257, 6, 2, 50000, 0) == 3
    assert join_maximum(257, 6, 2, 20000, 1) == 4
    assert join_maximum(73, 7, 3, 4000, 1) == 2


def main():
    sextic_space()
    four_point_lines()
    neighbouring_codimensions()
    searches_and_intersections()
    print("sixteen transversal spans lie on five sextics; a line off them meets at most six")


if __name__ == "__main__":
    main()
