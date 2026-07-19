#!/usr/bin/env python3
"""Route 1 honesty probe: multiplicative energy of mu_s vs random.

E_x(A) = #{(a,b,c,d) in A^4: ab=cd} = sum_c r(c)^2, r(c)=#{ab=c}.
For A=mu_s: E_x = s^3 (maximal). Random A of size s: E_x ~ s^2.
So mu_s x mu_s is MORE structured for MM-style multiplicative incidences —
subgroup specialization of MM Lemma 3.1 is not an automatic improvement.

See notes/live_routes_B2.md Route 1.
"""
import random
from collections import Counter


def find_gen(p):
    n, fac, x, q = p - 1, [], p - 1, 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    return 2


def mul_energy(A, p):
    r = Counter()
    for a in A:
        for b in A:
            r[(a * b) % p] += 1
    return sum(v * v for v in r.values()), len(r)


def run(p, s):
    assert (p - 1) % s == 0
    g = find_gen(p)
    z = pow(g, (p - 1) // s, p)
    mu = [pow(z, i, p) for i in range(s)]
    E_mu, supp_mu = mul_energy(mu, p)
    rnd = random.sample(range(1, p), s)
    E_rnd, supp_rnd = mul_energy(rnd, p)
    print(f"p={p} s={s}")
    print(f"  mu:  E_x={E_mu} (s^3={s**3}) supp={supp_mu}")
    print(f"  rnd: E_x={E_rnd} supp={supp_rnd}  E_mu/E_rnd={E_mu / max(E_rnd, 1):.3f}")


if __name__ == "__main__":
    random.seed(0)
    for p, s in ((73, 8), (101, 10), (163, 18), (257, 16), (577, 24)):
        if (p - 1) % s == 0:
            run(p, s)
