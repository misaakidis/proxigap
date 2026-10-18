"""o026tp -- the special subtori of the true horizon minor (framework section 389).
Section 367's minor at level N with the polyphase rows (even part, odd part) is D_n(E) = e_(2n) e_(2n-3) - e_(2n-4) e_(2n+1): positions
differing by 4, not by 2 as in the horizon model of sections 374 and 381-383.

Claims.
  (1) [P] first turn: for size t with t/2 = 2^k - 1 (the horizon's 63 and its models 3, 7) the unit of section 384 is
          C(t/2, n) C(t/2 - 1, n-2) + C(t/2, n-2) C(t/2 - 1, n) = 0 mod 2, so the unit law fails and the first turn does not decide.
  (2) [P] two singles: for E = P + {u, v} with P paired and pair base records w_j, D_n = (u + v) u v (w_(n-1) w_(n-2) - w_n w_(n-3)),
          the model minor of the base one level down; by the pairing lemma the two-singles witnesses are the configurations whose pairs
          form mu_4-cosets, with the two singles free.  Symbolically: D_n = 0 identically on (mu_4-cosets of free c_i) + {free u, v}.
  (3) [P] reflection quadruples: with pairs = mu_4-cosets + one pair {e, -e} and four singles {x, kappa/x, x', kappa/x'}, kappa = e^2,
          D_n = 0 identically for odd n (the odd-in-Y part of the second row is e_3(U) - e^2 e_1(U) = 0, the reflection identity of O026
          section 162(c)); symbolically with free c_1, c_2, e, x, x'.
  (4) [T] exact counts (two 31-bit proxy primes): N = 16, all 8008 six-subsets, n = 2: witnesses 56 paired + 240 = 4 mu_4-cosets x 60
          free single pairs; N = 32: every configuration of 6 pairs + 2 singles that is a witness has its pairs in 3 mu_4-cosets, 10080 =
          C(8,3) x 180 for every n = 2..6 (scratch offset4exact.py, all 1441440 configurations); among the first 3004320 of the 5-pair
          4-single configurations the 704 witnesses at n = 3 and at n = 5 are all mu_4-cosets + a pair + a reflection quadruple with
          kappa = e^2; random samples with 6 or more singles: none; fully reflection-symmetric configurations are not witnesses (none for
          odd kappa, 124-244 of 11440 for even kappa, the overlaps with the families above).
Runtime: about 20 s (the N = 16 census and the symbolic identities).
"""
import itertools
import time
from math import comb

import numpy as np
from sympy import I, Poly, expand, nextprime, symbols


def first_turn_unit(t, n):
    F = lambda k: comb(t // 2, k) % 2 if 0 <= k <= t // 2 else 0
    G = lambda k: comb(t // 2 - 1, k) % 2 if 0 <= k <= t // 2 - 1 else 0
    return (F(n) * G(n - 2) + F(n - 2) * G(n)) % 2


def records_poly(points):
    X = symbols("X")
    L = 1
    for x in points:
        L *= (1 + x * X)
    c = Poly(expand(L), X).all_coeffs()[::-1]
    return c + [0] * 6


def minor(e, n):
    return expand(e[2 * n] * e[2 * n - 3] - e[2 * n - 4] * e[2 * n + 1])


def prim_root(p, N):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1:
            return r


def run():
    t0 = time.time()
    # (1)
    for t in (6, 14, 126):
        assert all(first_turn_unit(t, n) == 0 for n in range(2, (t - 1) // 2 + 1)), t
    # (2) two singles on mu_4-cosets: three cosets {c, ic, -c, -ic} + u, v (size 14), all n
    c1, c2, c3, u, v, e, x, xp = symbols("c1 c2 c3 u v e x xp")
    coset = lambda c: [c, I * c, -c, -I * c]
    e2 = records_poly(coset(c1) + coset(c2) + coset(c3) + [u, v])
    assert all(minor(e2, n) == 0 for n in range(2, 7))
    # the identity D = (u+v) u v (w_(n-1) w_(n-2) - w_n w_(n-3)) for a generic paired part (three free pairs)
    p1, p2, p3, p4, p5, p6 = symbols("p1:7")
    eP = records_poly([p1, -p1, p2, -p2, p3, -p3, p4, -p4, p5, -p5, p6, -p6, u, v])
    w = records_poly([-q**2 for q in (p1, p2, p3, p4, p5, p6)])
    for n in (3, 4):
        assert expand(minor(eP, n) - (u + v) * u * v * (w[n - 1] * w[n - 2] - w[n] * w[n - 3])) == 0
    # (3) reflection quadruple with kappa = e^2, two mu_4-cosets and the pair {e, -e} (size 14), odd n
    kap = e**2
    e3 = records_poly(coset(c1) + coset(c2) + [e, -e, x, kap / x, xp, kap / xp])
    assert minor(e3, 3) == 0 and minor(e3, 5) == 0
    # (4) N = 16 census
    N, t = 16, 6
    fam = np.array(list(itertools.combinations(range(N), t)), dtype=np.int64)
    zero = np.ones(fam.shape[0], dtype=bool)
    q = 2**31
    for _ in range(2):
        q = nextprime(q)
        while (q - 1) % N:
            q = nextprime(q)
        r = prim_root(q, N)
        pw = np.array([pow(r, m, q) for m in range(N)], dtype=np.int64)
        X = pw[fam]
        E = np.zeros((fam.shape[0], t + 1), dtype=np.int64)
        E[:, 0] = 1
        for k in range(t):
            for j in range(k + 1, 0, -1):
                E[:, j] = (E[:, j] + X[:, k] * E[:, j - 1]) % q
        zero &= ((E[:, 4] * E[:, 1] - E[:, 0] * E[:, 5]) % q) == 0
    def kind(Eset):
        s = set(Eset)
        pairs = [m for m in s if m < 8 and m + 8 in s]
        mu4 = [c for c in range(4) if all(((c + 4 * j) % 16) in s for j in range(4))]
        if len(pairs) == 3:
            return "paired"
        if len(pairs) == 2 and len(mu4) == 1:
            return "mu4 + 2 singles"
        return "other"
    kinds = {}
    for Eset in fam[zero]:
        k = kind(Eset.tolist())
        kinds[k] = kinds.get(k, 0) + 1
    assert kinds == {"paired": 56, "mu4 + 2 singles": 240}, kinds
    print(f"(1) first-turn unit 0 at t = 6, 14, 126; (2) two-singles identity and mu_4 + 2 free singles in W (symbolic); (3) reflection "
          f"quadruple family in W at odd n (symbolic); (4) N = 16 witnesses {kinds}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
