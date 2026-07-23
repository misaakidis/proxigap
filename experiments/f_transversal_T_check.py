#!/usr/bin/env python3
"""
Audit the simplest prime-qudit triorthogonal CSS construction on mu_n <= F_p^x.

For n | p-1, evaluate monomials 1,x,...,x^r on mu_n, with
    r = floor((n-1)/3).
Put 1 in H1 (the sole logical-X row) and x,...,x^r in H0.  Orthogonality
is checked directly; the analytic reason is sum_{x in mu_n} x^e = 0 unless
n divides e.  Thus all pair/triple products of distinct rows vanish, H0 has
zero quadratic norms, and the logical cubic coefficient is epsilon = n mod p.

This is Krishna--Tillich prime-qudit triorthogonality, not binary T.  The
script also prints off-domain controls: ord_n(p)>1 means mu_n is not a subset
of F_p^x, so it cannot be an F_p evaluation domain of the stated kind.
"""

from itertools import combinations


def multiplicative_order(a, n):
    assert n > 1 and a % n
    value = a % n
    order = 1
    while value != 1:
        value = (value * a) % n
        order += 1
    return order


def primitive_root(p):
    def factors(x):
        result, d = set(), 2
        while d * d <= x:
            while x % d == 0:
                result.add(d)
                x //= d
            d += 1
        if x > 1:
            result.add(x)
        return result

    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors(p - 1)):
            return g
    raise ValueError("p is not prime")


def mu_n(n, p):
    assert (p - 1) % n == 0
    zeta = pow(primitive_root(p), (p - 1) // n, p)
    return [pow(zeta, j, p) for j in range(n)]


def dot_product_power(domain, exponents, p):
    return sum(pow(x, sum(exponents), p) for x in domain) % p


def audit(n, p):
    f = multiplicative_order(p, n)
    if (p - 1) % n:
        return f"{n:>3} {p:>4} {f:>2}   NO: mu_n is not in F_p^x"

    domain = mu_n(n, p)
    r = (n - 1) // 3
    degrees = list(range(r + 1))  # degree 0 is H1; the rest is H0
    pair_ok = all(dot_product_power(domain, pair, p) == 0
                  for pair in combinations(degrees, 2))
    triple_ok = all(dot_product_power(domain, triple, p) == 0
                    for triple in combinations(degrees, 3))
    h0_norms_ok = all(dot_product_power(domain, (d, d), p) == 0
                      for d in degrees[1:])
    epsilon = dot_product_power(domain, (0, 0, 0), p)
    status = "YES" if pair_ok and triple_ok and h0_norms_ok and epsilon else "FAIL"
    return (f"{n:>3} {p:>4} {f:>2}   {status}: H=[1,x,...,x^{r}], "
            f"k=1, epsilon={epsilon}")


def main():
    print("n    p  f   prime-qudit mu_n triorthogonal audit")
    print("-" * 72)
    # All YES rows are genuine F_p domains, hence necessarily f=1.
    for n, p in [(4, 5), (8, 17), (16, 17), (16, 97), (32, 97),
                 # Controls: their f is nontrivial, but they are off-domain.
                 (8, 3), (16, 3), (32, 3)]:
        print(audit(n, p))


if __name__ == "__main__":
    main()
