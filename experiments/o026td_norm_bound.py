"""o026td -- the norm bound on the prime-ideal lattice (framework section 368): for a prime p = 1 mod N' and the prime ideal
P = (p, zeta_N' - r) of Z[zeta_N'], every nonzero alpha in P has coefficient l2-norm at least p^(1/phi(N')), because Parseval for the
2-power cyclotomic basis gives sum over the phi(N') embeddings of |alpha(zeta^c)|^2 = phi(N') * ||a||^2 and AM-GM then bounds
|N(alpha)|^(2/phi) <= ||a||^2 with |N(alpha)| >= p.  So a signed configuration of weight w < p^(2/phi(N')) never has a vanishing first
record modulo P, at any level and any prime, with no computation; the o026sz certificate lambda_1 > 11.31 at level 128 is superseded by
lambda_1 >= p^(1/64) >= 15.6 for the prize fields, and the resonant fields BabyBear and Goldilocks (lambda_1 = sqrt 7) satisfy the bound.

Claims.
  (1) [P] Parseval: for N' = 128 and random integer vectors a in Z^64, sum_c |a(zeta^c)|^2 = 64 ||a||^2 to double precision.
  (2) [P]/[T] the norm bound: for BabyBear and Goldilocks the o026sz relation vectors (squared norm 7) have norms divisible by p and
          7 >= p^(1/32) (1.96 and 4.0); for BN254 scalar, BLS12-381 scalar and the control prime p^(1/64) is 15.6, 15.9, 15.8,
          above the computational certificate 11.31 of o026sz; at level 256 the thresholds p^(1/128) are 3.95, 3.99, 3.97 (weight <= 15
          excluded) and at level 512 p^(1/256) is 1.99 (weight <= 3).
  (3) [P] a nonzero element of coefficient height below p that lies in P_c for all c is zero; an element of coefficient l2-norm H lies in
          at most floor(64 log2(H) / log2 p) of the 64 places; for the rung-two minor of section 367 (H <= 2^125) at most 31.
Runtime: about 90 s (needs fpylll for the two small fields).
"""
import cmath
import math
import random
import sys
import time

from sympy import Poly, cyclotomic_poly, resultant, symbols

sys.path.insert(0, __file__.rsplit("/", 1)[0])

PRIMES = {"BabyBear": 2**31 - 2**27 + 1, "Goldilocks": 2**64 - 2**32 + 1,
          "BN254 scalar": 21888242871839275222246405745257275088548364400416034343698204186575808495617,
          "BLS12-381 scalar": 52435875175126190479447740508185965837690552500527637822603658699938581184513}
X = symbols("x")


def prim_root(p, order):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // order, p)
        if pow(r, order // 2, p) != 1:
            return r
    raise ValueError


def short_relation(p, r):
    """the shortest vector of the level-128 lattice (p, zeta - r) by o026sz's LLL/BKZ plus complete enumeration (fpylll)."""
    from o026sz_level128_lattice import lattice, shortest, to_vector
    A = lattice(p, r)
    R2 = float(sum(int(t) ** 2 for t in A[0]))
    sols = shortest(A, R2)
    return to_vector(A, min(sols)[1])


def run():
    t0 = time.time()
    n = 64
    rng = random.Random(3)
    zetas = [cmath.exp(2j * math.pi * c / 128) for c in range(1, 128, 2)]
    for _ in range(20):
        a = [rng.randint(-50, 50) for _ in range(n)]
        lhs = sum(abs(sum(a[m] * z**m for m in range(n)))**2 for z in zetas)
        assert abs(lhs - 64 * sum(x * x for x in a)) < 1e-6 * (1 + lhs)  # (1)
    phi = cyclotomic_poly(128, X)
    out = {}
    for name, p in PRIMES.items():
        b64, b128, b256 = p ** (1 / 64), p ** (1 / 128), p ** (1 / 256)
        out[name] = (b64, b128, b256)
        if name in ("BabyBear", "Goldilocks"):
            r = prim_root(p, 128)
            v = short_relation(p, r)
            assert v is not None and sum(x * x for x in v) == 7
            alpha = Poly(list(reversed(v)), X)
            Nalpha = int(resultant(phi, alpha.as_expr(), X))
            assert Nalpha % p == 0 and 7 >= p ** (2 / 64), (name, Nalpha % p)  # (2): norm divisible by p, bound respected
            out[name] += (v, Nalpha % p)
        else:
            assert b64 > 11.31 and 15.5 < b64 < 16.0  # (2): the AM-GM bound beats the o026sz certificate
    control = 2**255
    while True:
        control += 1
        if control % 2**20 == 1:
            from sympy import isprime
            if isprime(control):
                break
    assert 15.5 < control ** (1 / 64) < 16.0
    H = 2.0**125
    assert math.floor(64 * 125 / math.log2(PRIMES["BN254 scalar"])) == 31  # (3)
    print("p^(1/64), p^(1/128), p^(1/256): " + "; ".join(f"{k}: {v[0]:.2f}, {v[1]:.2f}, {v[2]:.2f}" for k, v in out.items()))
    print(f"BabyBear relation {out['BabyBear'][3]} (norm = 0 mod p: {out['BabyBear'][4] == 0}); Goldilocks relation {out['Goldilocks'][3]} (norm = 0 mod p: {out['Goldilocks'][4] == 0})")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
