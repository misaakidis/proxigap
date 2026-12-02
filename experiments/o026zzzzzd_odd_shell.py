"""The odd shell of a smooth circle is empty for a shallow tangent.

In the 2-power cyclotomic ring the depth of a point zeta^a is 2 to the
2-valuation of a. A tangent quadratic whose constant term, in the
coordinate z = x - 1, has depth exactly 1 is then carried by that
constant term alone, so it has no root on the circle. The model tangent
x^2 + 1 meets the circle at the two primitive fourth roots, both at
depth 2^{n-2}.

[P] v(zeta^a - 1) = 2^{v_2(a)}, and a unit leading term with v(A) = 1
    and v(B) >= 1 does not vanish on the circle.
[T] The depths on the circles of order 8, 16, 32 and 64, the two roots
    of x^2 + 1, and the strict inequality on those circles.

Runtime under a second.
The prize is not proved.
"""


def phi(level):
    return 2 ** (level - 1)


def multiply(left, right, level):
    degree = phi(level)
    raw = [0] * (2 * degree)
    for i, coeff in enumerate(left):
        if not coeff:
            continue
        for j, other in enumerate(right):
            if other:
                raw[i + j] += coeff * other
    reduced = [0] * degree
    for index, value in enumerate(raw):
        place = index % degree
        reduced[place] += -value if (index // degree) % 2 else value
    return reduced


def power(level, exponent):
    degree = phi(level)
    exponent %= 2 * degree
    vector = [0] * degree
    if exponent >= degree:
        vector[exponent - degree] = -1
    else:
        vector[exponent] = 1
    return vector


def zero(vector):
    return all(entry == 0 for entry in vector)


def divide_by_uniformiser(element, level):
    degree = phi(level)
    tail = sum(element[1:])
    if (element[0] - tail) % 2:
        return None
    quotient = [0] * degree
    quotient[0] = (element[0] - tail) // 2
    for index in range(1, degree):
        quotient[index] = quotient[index - 1] + element[index]
    rebuilt = [quotient[index] - multiply(quotient, power(level, 1), level)[index] for index in range(degree)]
    if rebuilt != element:
        raise AssertionError("division")
    return quotient


def depth(element, level):
    value = 0
    current = element[:]
    while not zero(current):
        current = divide_by_uniformiser(current, level)
        if current is None:
            break
        value += 1
    return value


def check_depths(level):
    order = 2 ** level
    two = [2] + [0] * (phi(level) - 1)
    if depth(two, level) != phi(level):
        raise AssertionError(level)
    shells = {}
    for exponent in range(1, order):
        element = power(level, exponent)[:]
        element[0] -= 1
        found = depth(element, level)
        valuation = 0
        reduced = exponent
        while reduced % 2 == 0:
            reduced //= 2
            valuation += 1
        if found != 2 ** valuation:
            raise AssertionError((level, exponent, found))
        shells[found] = shells.get(found, 0) + 1
    for valuation in range(level):
        if shells[2 ** valuation] != 2 ** (level - 1 - valuation):
            raise AssertionError((level, valuation, shells))


def check_shallow(level):
    order = 2 ** level
    # A unit leading coefficient, constant term of depth 1, linear term deeper.
    constant = power(level, 0)[:]
    constant = [constant[i] - power(level, 1)[i] for i in range(phi(level))]  # 1 - zeta, depth 1
    linear = multiply(constant, constant, level)  # depth 2
    leading = power(level, 0)
    if depth(constant, level) != 1 or depth(linear, level) < 2:
        raise AssertionError("digits")
    for exponent in range(1, order):
        point = power(level, exponent)
        step = [point[i] - power(level, 0)[i] for i in range(phi(level))]
        moved = multiply(linear, step, level)
        square = multiply(step, step, level)
        value = [constant[i] + moved[i] + square[i] for i in range(phi(level))]
        if zero(value):
            raise AssertionError((level, exponent))
        if depth(moved, level) < 2 or depth(square, level) < 2:
            raise AssertionError((level, exponent, depth(moved, level), depth(square, level)))


def check_fourth_roots(level):
    order = 2 ** level
    hits = []
    for exponent in range(order):
        point = power(level, exponent)
        value = multiply(point, point, level)[:]
        value[0] += 1
        if zero(value):
            hits.append(exponent)
    expect = {order // 4, 3 * order // 4}
    if set(hits) != expect:
        raise AssertionError(hits)
    for exponent in hits:
        element = power(level, exponent)[:]
        element[0] -= 1
        if depth(element, level) != 2 ** (level - 2):
            raise AssertionError(exponent)


def main():
    for level in (3, 4, 5, 6):
        check_depths(level)
        check_shallow(level)
        check_fourth_roots(level)
    print("odd shell ok")


if __name__ == "__main__":
    main()
