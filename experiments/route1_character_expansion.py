"""Route 1 (priority 1): character-sum expansion of R_3 = J_3(mu_s).

Detecting both conditions of

    R_3 = #{(a,b) in mu_s^6 : sum a_i = sum b_i, sum a_i^2 = sum b_i^2}

with additive characters gives

    R_3 = (1/p^2) * sum_{u,v in F_p} |P(u,v)|^6,     P(u,v) = sum_{a in mu_s} e_p(u a + v a^2).

CLAIM (the point of this script).  Split off u=0.  For u != 0 the group mu_s acts
freely by (u,v) -> (u/lam, v/lam^2), the invariant is t = v/u^2, and the orbits are
indexed by (t, class of u in F_p^* / mu_s).  On an orbit,

    P(u_c, t u_c^2) = sum_{b in C_c} e_p(b + t b^2) = W_c(t),

the COSET SUM.  Hence exactly

    R_3 = (1/p^2) [ sum_v |P(0,v)|^6  +  s * M(3) ],    M(3) := sum_m sum_t |W_m(t)|^6.

So the character-sum route to J_3(mu_s) lands on precisely the quantity measured
in experiments/layer2_coset_gain.py -- the 6th moment of the coset sums.

Consistency worth noting: the Gaussian baseline M_base(3) = d*p*3!*s^3 feeds
through to (1/p^2)*s*M_base(3) ~ 6 s^3 = D_3.  "Each coset sum is a complex
Gaussian of variance s" is EXACTLY "R_3 = D_3".

R_3 is computed independently by an s^3 collision count (not s^6 enumeration).
"""

import cmath
import math

import numpy as np


def find_gen(p):
    x, fac, q = p - 1, [], 2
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
    raise ValueError


def brute_R3(p, s):
    """R_3 via collision counting over s^3 triples."""
    g = find_gen(p)
    d = (p - 1) // s
    zeta = pow(g, d, p)                       # generator of mu_s
    mu = [pow(zeta, i, p) for i in range(s)]
    from collections import defaultdict
    c = defaultdict(int)
    for a1 in mu:
        for a2 in mu:
            s12, q12 = a1 + a2, (a1 * a1 + a2 * a2) % p
            for a3 in mu:
                c[((s12 + a3) % p, (q12 + a3 * a3) % p)] += 1
    return sum(v * v for v in c.values())


def char_side(p, s):
    """(1/p^2)[ sum_v |P(0,v)|^6 + s * M(3) ] with M(3) over coset sums."""
    g = find_gen(p)
    d = (p - 1) // s
    dlog = [0] * p
    x = 1
    for m in range(p - 1):
        dlog[x] = m
        x = x * g % p
    a = np.arange(1, p, dtype=np.int64)
    cls = np.array([dlog[v] % d for v in a])
    t = np.arange(p, dtype=np.int64)
    expo = (a[None, :] + t[:, None] * (a * a % p)[None, :]) % p
    ph = np.exp(2j * np.pi * expo / p)
    W = np.zeros((p, d), dtype=np.complex128)
    np.add.at(W.T, cls, ph.T)                 # W[t, m]
    M3 = float(np.sum(np.abs(W) ** 6))

    # u = 0 term: P(0,v) = sum_{a in mu_s} e(v a^2)
    zeta = pow(g, d, p)
    mu = [pow(zeta, i, p) for i in range(s)]
    sq = np.array([x * x % p for x in mu])
    v = np.arange(p, dtype=np.int64)
    P0 = np.exp(2j * np.pi * np.outer(v, sq) / p).sum(axis=1)
    u0 = float(np.sum(np.abs(P0) ** 6))

    return (u0 + s * M3) / p ** 2, M3, u0, d


if __name__ == "__main__":
    print(f"{'p':>6}{'s':>5}{'d':>4}{'R3 brute':>13}{'R3 char':>13}{'rel err':>11}"
          f"{'D3=6s^3':>10}{'R3/D3':>8}{'M3/M_base':>10}")
    for p, s in [(41, 8), (41, 10), (73, 9), (101, 10), (97, 12), (163, 18),
                 (197, 14), (257, 16), (241, 20), (401, 20), (577, 24)]:
        if (p - 1) % s:
            continue
        R_b = brute_R3(p, s)
        R_c, M3, u0, d = char_side(p, s)
        D3 = 6 * s ** 3
        base = d * p * math.factorial(3) * s ** 3
        rel = abs(R_b - R_c) / R_b
        print(f"{p:>6}{s:>5}{d:>4}{R_b:>13d}{R_c:>13.2f}{rel:>11.2e}"
              f"{D3:>10d}{R_b / D3:>8.4f}{M3 / base:>10.4f}")
