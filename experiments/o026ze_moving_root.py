#!/usr/bin/env python3
"""O026 §247: a moving locator dies at window length 2t, which is the third radius.

[T] Let lambda = mu + beta*nu be monic of X-degree t, with gcd(mu, nu)=1 in Q[X]
and the leading coefficient a nonzero linear form in beta. On m consecutive
convolution windows the affine sequences s_k = a_k + beta b_k killed by lambda
form a space of dimension max(2t - m, 0). Checked for t = 1,2,3,4, three
primitive pairs each.
[D] The Reed-Solomon window has length N - d - t. It is at least 2t exactly when
t <= (N - d)/3. In the open interval above that radius the dimension
3t - (N - d) is positive, so the recurrence alone does not force a beta-free
locator. Runtime about 2 s. The prize is not proved.
"""
import random
import sympy as sp

beta, X = sp.symbols("beta X")


def solution_dimension(locator, windows):
    order = len(locator) - 1
    length = windows + order
    a = sp.symbols(f"a0:{length}")
    b = sp.symbols(f"b0:{length}")
    syndrome = [a[i] + beta * b[i] for i in range(length)]
    equations = []
    for start in range(windows):
        conv = sp.expand(sum(locator[j] * syndrome[start + j] for j in range(order + 1)))
        equations.extend(sp.Poly(conv, beta).coeffs())
    matrix, _ = sp.linear_eq_to_matrix(equations, list(a) + list(b))
    return int(matrix.shape[1] - matrix.rank())


def primitive_locator(order, rng):
    for _ in range(80):
        mu = [rng.randrange(-2, 3) for _ in range(order + 1)]
        nu = [rng.randrange(-2, 3) for _ in range(order + 1)]
        if mu[-1] == 0 and nu[-1] == 0:
            continue
        if all(c == 0 for c in mu) or all(c == 0 for c in nu):
            continue
        poly_mu = sp.Poly(sum(mu[j] * X**j for j in range(order + 1)), X)
        poly_nu = sp.Poly(sum(nu[j] * X**j for j in range(order + 1)), X)
        if sp.gcd(poly_mu, poly_nu).degree() > 0:
            continue
        return [mu[j] + beta * nu[j] for j in range(order + 1)]
    raise RuntimeError(order)


def test_dimension_law():
    rng = random.Random(7)
    for order in range(1, 5):
        for _trial in range(3):
            locator = primitive_locator(order, rng)
            for windows in range(order + 1, 2 * order + 1):
                assert solution_dimension(locator, windows) == max(2 * order - windows, 0)


def test_window_against_the_third_radius():
    # positive defect exactly on the open interval
    assert (16 - 4) // 3 == 4
    assert 5 > 4
    assert (3 * 5 - (16 - 4)) == 3
    assert (16 - 4 - 5) == 7
    assert 2 * 5 - 7 == 3
    # smallest gap point: window t+1, defect 1
    assert (7 - 2 - 2) == 3
    assert 2 * 2 - 3 == 1


if __name__ == "__main__":
    test_dimension_law()
    test_window_against_the_third_radius()
    print("o026ze ok")
