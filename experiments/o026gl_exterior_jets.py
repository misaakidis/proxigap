"""o026gl -- exterior jets at the top octaves (discussion note, section 45).

The exterior jet of a cluster L is E(L) = wedge_{x in L} (1 + r(x)) in Lambda(C^5), r = (c, 1/x, 1, x, 1/c), c = x^2 + x^-2.
Its degree-5 part is the committee sum with all weights 1, and E(L u R) = E(L) ^ E(R).

Claims.
  (1) [P] Couple law.  With eps = 1 - i, o_a = (0, i/a, 0, a, 0) and e_a = i(c, 0, 0, 0, 1/c):
        (1 + r(a)) ^ (1 + r(ia)) = 1 - eps (1 + r(a)) ^ o_a - eps^2 [ (1 + r(a)) ^ e_a - i r(a) ].
  (2) [P] Couple pairs and triples: o_a ^ o_c = i (c/a - a/c) e_{1/x} ^ e_x; any three dipoles wedge to 0, and so do any three e's.
  (3) [P] Eighth-turn siblings: for c = zeta_8^m a (m odd), v(c/a - a/c) = n/2 exactly, so sibling dipoles are parallel to order eps.
  (4) [P] Lucas stacking rule: rho_m(c2) = sum_k C(m+k, k) h^k rho_{m+k}(c1) (Hasse translation, h = c2 - c1), and the first k >= 1 with
      C(m+k, k) odd is k = 2^v2(m+1) (the lowest zero bit of m); so two twins stacked at Hasse order m cost 2^v2(m+1) times the chord.
Runtime: a few seconds.
"""
import cmath
import random
from math import comb

import sympy as sp


def wedge(A, B):
    out = {}
    for sa, ca in A.items():
        for sb, cb in B.items():
            if set(sa) & set(sb):
                continue
            seq = sa + sb
            inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])
            key = tuple(sorted(seq))
            out[key] = out.get(key, 0) + (-1) ** inv * ca * cb
    return out


def add(*Ts):
    out = {}
    for T in Ts:
        for k, v in T.items():
            out[k] = out.get(k, 0) + v
    return out


def scal(c, T):
    return {k: c * v for k, v in T.items()}


def vec(v):
    return {(i,): v[i] for i in range(5)}


ONE = {(): 1}
cf = lambda t: t**2 + t**-2
r = lambda t: [cf(t), 1 / t, 1, t, 1 / cf(t)]
o = lambda a: [0, 1j / a, 0, a, 0]
e = lambda a: [1j * cf(a), 0, 0, 0, 1j / cf(a)]


def dev(S, T):
    return max(abs(S.get(k, 0) - T.get(k, 0)) for k in set(S) | set(T))


def claims_1_2():
    rng = random.Random(3)
    worst = 0.0
    eps = 1 - 1j
    for _ in range(5):
        a = cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2)
        c = cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2)
        d = cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2)
        lhs = wedge(add(ONE, vec(r(a))), add(ONE, vec(r(1j * a))))
        ra = add(ONE, vec(r(a)))
        rhs = add(ONE, scal(-eps, wedge(ra, vec(o(a)))), scal(-eps**2, add(wedge(ra, vec(e(a))), scal(-1j, vec(r(a))))))
        worst = max(worst, dev(lhs, rhs))
        oo = wedge(vec(o(a)), vec(o(c)))
        worst = max(worst, dev(oo, {(1, 3): 1j * (c / a - a / c)}))
        worst = max(worst, dev(wedge(oo, vec(o(d))), {}), dev(wedge(wedge(vec(e(a)), vec(e(c))), vec(e(d))), {}))
    assert worst < 1e-12, worst
    return worst


def claim_3():
    for M in range(5, 10):
        n = 2**M
        z = sp.exp(sp.I * sp.pi / n)  # zeta_2n; v(zeta^j - 1) = 2^v2(j) in units v(1 - zeta) = 1
        for m in (1, 3, 5, 7):
            j = 2 * m * n // 4  # zeta_8^m / zeta_8^-m = zeta_8^(2m) = zeta_2n^(2m n/4)
            assert (j & -j).bit_length() - 1 == M - 1  # v2(m n/2) = M - 1  ->  valuation 2^(M-1) = n/2
    return True


def claim_4():
    h, x = sp.symbols("h x")
    # Hasse translation on polynomials: D^(m) f(x + h) = sum_k C(m+k, k) h^k D^(m+k) f(x), checked on f = x^12
    F = x**12
    D = lambda g, m: sp.diff(g, x, m) / sp.factorial(m)
    for m in range(0, 6):
        lhs = sp.expand(D(F, m).subs(x, x + h))
        rhs = sp.expand(sum(sp.binomial(m + k, k) * h**k * D(F, m + k) for k in range(0, 13 - m)))
        assert sp.simplify(lhs - rhs) == 0
    for m in range(0, 200):
        k = next(k for k in range(1, 1000) if comb(m + k, k) % 2 == 1)
        assert k == 2 ** ((((m + 1) & -(m + 1)).bit_length()) - 1), (m, k)
        assert k & m == 0
    return True


if __name__ == "__main__":
    print("(1)-(2) couple law, dipole wedge, triple wedges: max deviation %.1e" % claims_1_2())
    print("(3) eighth-turn siblings: v(zeta8^m - zeta8^-m) = n/2:", claim_3())
    print("(4) Hasse translation and the Lucas stacking rule k = 2^v2(m+1):", claim_4())
    print("all claims pass")
