"""The rate-1/2 code crosses the circle with phase -i.

A Reed-Solomon codeword of dimension k on a circle of 2-power order is an
arbitrary function on any coset of size k. The values on every other coset
are the convolution of those samples with the Dirichlet kernel

    (1/k) sum_{s < k} (beta/alpha)^s.

In the angular order of the coset the monomials are eigenvectors, and the
eigenvalue of X^r is the transport (eta/zeta)^r. The determinant is the
product of those phases. At rate 1/2 and order at least 8 the product is -i.

[P] The kernel, the eigenvalues, and the determinant.
[T] The identity in F_17, F_97, F_257, F_641 and F_65537, through order 64.

Runtime under a second.
The prize is not proved.
"""


def element_of_order(prime, order):
    for base in range(2, prime):
        root = pow(base, (prime - 1) // order, prime)
        if pow(root, order, prime) == 1 and pow(root, order // 2, prime) != 1:
            return root
    raise RuntimeError("no element of the requested order")


def determinant(matrix, prime):
    size = len(matrix)
    rows = [row[:] for row in matrix]
    sign = 1
    for col in range(size):
        pivot = next(row for row in range(col, size) if rows[row][col] % prime)
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            sign = -sign
        inverse = pow(rows[col][col], prime - 2, prime)
        for row in range(col + 1, size):
            factor = rows[row][col] * inverse % prime
            for index in range(col, size):
                rows[row][index] = (rows[row][index] - factor * rows[col][index]) % prime
    value = sign % prime
    for col in range(size):
        value = value * rows[col][col] % prime
    return value


def kernel(beta, alpha, dimension, prime):
    ratio = beta * pow(alpha, prime - 2, prime) % prime
    if ratio == 1:
        return 1
    geometric = (pow(ratio, dimension, prime) - 1) % prime
    return geometric * pow(dimension * (ratio - 1) % prime, prime - 2, prime) % prime


def coupling(prime, order, dimension, shift):
    root = element_of_order(prime, order)
    step = pow(root, order // dimension, prime)
    angles = [pow(step, index, prime) for index in range(dimension)]
    destination = pow(root, shift, prime)
    source = angles
    target = [destination * angle % prime for angle in angles]
    matrix = [
        [kernel(beta, alpha, dimension, prime) for alpha in source]
        for beta in target
    ]
    phase = pow(destination, dimension * (dimension - 1) // 2, prime)
    assert determinant(matrix, prime) == phase
    domain = [pow(root, index, prime) for index in range(order)]
    for frequency in range(dimension):
        for beta in domain:
            reproduced = sum(
                kernel(beta, alpha, dimension, prime) * pow(alpha, frequency, prime)
                for alpha in source
            ) % prime
            assert reproduced == pow(beta, frequency, prime)
    if dimension * 2 == order and order >= 8 and shift == 1:
        quarter = pow(root, order // 4, prime)
        assert phase == (-quarter) % prime


def main():
    cells = (
        (17, 4, 2, 1),
        (17, 8, 4, 1),
        (17, 16, 8, 1),
        (17, 16, 4, 1),
        (97, 16, 8, 1),
        (97, 32, 8, 3),
        (257, 32, 16, 1),
        (257, 32, 8, 1),
        (257, 32, 4, 1),
        (641, 64, 32, 1),
        (641, 64, 16, 1),
        (641, 64, 8, 3),
        (65537, 64, 32, 1),
        (65537, 64, 16, 5),
    )
    for prime, order, dimension, shift in cells:
        coupling(prime, order, dimension, shift)


if __name__ == "__main__":
    main()
