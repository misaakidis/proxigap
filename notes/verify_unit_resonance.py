"""Test the unit-resonance hypothesis: for coincidence pairs (tau, tau'),
is  alpha' = u * pi^k * sigma_t(alpha)  with u a unit of Z[zeta_s],
pi = 1 - zeta, sigma_t : zeta -> zeta^t?

Method: in Z[zeta] = Z[x]/Phi_s (power basis = maximal order for cyclotomic
fields), beta := alpha' / (pi^k * sigma_t(alpha)) with k = v2(N') - v2(N).
alpha' ~ pi^k sigma_t(alpha) (associates) iff beta and beta^{-1} are both
integral (all power-basis coordinates in Z).
"""
import sympy as sp
from sympy import QQ, Poly, gcdex

x = sp.symbols("x")


def check_pair(s, e1, e2):
    Phi = Poly(sp.cyclotomic_poly(s, x), x, domain=QQ)

    def poly_of(exps):
        return Poly(sum(x**k for k in exps), x, domain=QQ) % Phi

    def mulmod(a, b):
        return (a * b) % Phi

    def invmod(a):
        g, h, d = gcdex(a, Phi)
        assert d.degree() == 0
        return Poly(g / d.LC(), x, domain=QQ) % Phi

    def norm(a):
        return sp.resultant(Phi.as_expr(), a.as_expr())

    def is_integral(a):
        return all(c.q == 1 for c in a.all_coeffs())

    a1 = poly_of(e1)
    a2 = poly_of(e2)
    N1, N2 = abs(int(norm(a1))), abs(int(norm(a2)))
    v1 = (N1 & -N1).bit_length() - 1
    v2 = (N2 & -N2).bit_length() - 1
    k = v2 - v1
    pi = Poly(1 - x, x, domain=QQ)
    print(f"s={s} {e1} vs {e2}: N1={N1} N2={N2} k=v2(N2)-v2(N1)={k}")

    found = []
    for t in range(1, s, 2):
        # sigma_t(alpha1)
        st = Poly(sum(x**((k_ * t) % s) for k_ in e1), x, domain=QQ) % Phi
        target = st
        if k >= 0:
            for _ in range(k):
                target = mulmod(target, pi)
        else:
            piinv = invmod(pi)
            for _ in range(-k):
                target = mulmod(target, piinv)
        beta = mulmod(a2, invmod(target))
        if is_integral(beta) and is_integral(invmod(beta)):
            found.append((t, beta.as_expr()))
    if found:
        for t, u in found[:2]:
            print(f"  RESONANT: alpha' = u * pi^{k} * sigma_{t}(alpha), "
                  f"unit u = {u}")
        print(f"  ({len(found)} twist(s) work)")
    else:
        print("  NOT an associate of pi^k * sigma_t(alpha) for any twist t "
              "(genuine accident at ideal level)")
    return bool(found)


if __name__ == "__main__":
    # s=32: the original 'pure modular accident' pair (norms 2p, 4p)
    check_pair(32, (0, 0, 1, 2), (0, 0, 1, 3))
    # s=64: two equal-norm pairs from distinct Gamma-orbits
    check_pair(64, (0, 1, 3, 37), (0, 1, 3, 39))
    check_pair(64, (0, 1, 6, 14), (0, 1, 11, 41))
    # s=64: a ratio-2 pair
    check_pair(64, (0, 1, 2, 16), (0, 1, 2, 18))
    # s=64: the d=6 Fermat-prime cluster, ratio 2^16 pair
    check_pair(64, (0, 1, 2, 16), (0, 0, 1, 17))
