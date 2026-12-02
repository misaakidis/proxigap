"""Past the odd shell, a tangent of depth at most 2 is empty.

A tangent quadratic A + B z + C z^2 has C a unit and the linear
coefficient of depth at least 1. If the constant term has depth at most
2, then at every point of depth at least 2 the constant term is strictly
shallower than the other two, so those shells contribute no root.

[P] v(z) >= 2 forces v(B z) >= 3 and v(C z^2) >= 4.
[T] On the circles of order 8, 16, 32 and 64, a constant of depth 2 and a
    linear coefficient of depth 1 or 2 vanish at no point of depth >= 2.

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
    rebuilt = [
        quotient[index] - multiply(quotient, power(level, 1), level)[index]
        for index in range(degree)
    ]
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


def uniformiser(level):
    one = power(level, 0)
    zeta = power(level, 1)
    return [one[i] - zeta[i] for i in range(phi(level))]


def check_level(level):
    order = 2 ** level
    lam = uniformiser(level)
    if depth(lam, level) != 1:
        raise AssertionError(level)
    lam2 = multiply(lam, lam, level)
    if depth(lam2, level) != 2:
        raise AssertionError("constant")
    for linear_depth, linear in ((1, lam), (2, lam2)):
        if depth(linear, level) != linear_depth:
            raise AssertionError(linear_depth)
        deep = 0
        for exponent in range(1, order):
            step = [power(level, exponent)[i] - power(level, 0)[i] for i in range(phi(level))]
            point_depth = depth(step, level)
            if point_depth < 2:
                continue
            deep += 1
            moved = multiply(linear, step, level)
            square = multiply(step, step, level)
            if depth(moved, level) < 3 or depth(square, level) < 4:
                raise AssertionError((level, exponent, depth(moved, level), depth(square, level)))
            value = [lam2[i] + moved[i] + square[i] for i in range(phi(level))]
            if zero(value) or depth(value, level) != 2:
                raise AssertionError((level, exponent))
        if deep != order // 2 - 1:
            raise AssertionError((level, deep))


def main():
    for level in (3, 4, 5, 6):
        check_level(level)
    print("depth two ok")


if __name__ == "__main__":
    main()
