"""o026sz -- the level-128 prime-ideal lattice of named fields: resonance at the ground level (framework section 353).
For p = 1 mod 128 and r a primitive 128th root of unity mod p, the lattice L_p = {a in Z^64 : sum_g a_g r^g = 0 mod p} is the prime
ideal (p, zeta_128 - r) of Z[zeta_128] in the power basis (zeta^64 = -1), of determinant p. A nonzero vector of L_p is a vanishing sum
of 128th roots of unity modulo p with integer multiplicities, an annihilation channel the exact vacuum lacks (framework sections 307,
350-352); the vectors with entries in {-2..2} of squared norm <= 128 are the collision class of two subsets' subset sums.

Claims.
  (1) [T] BabyBear (2^31 - 2^27 + 1) and Goldilocks (2^64 - 2^32 + 1): lambda_1(L_p)^2 = 7, a relation sum of c_g r^g = 0 mod p with
          sum c_g^2 = 7 and |c_g| <= 2 (seven terms +-1, or four terms with one coefficient 2); both fields are resonant at level 128
          (the Gaussian heuristic gives 2.7 and 3.9).
  (2) [T] BN254 scalar, BLS12-381 scalar, and the smallest prime > 2^255 that is 1 mod 2^20: a complete enumeration on a BKZ-20 basis
          finds no nonzero vector of squared norm <= 128, so lambda_1 > 11.31 and no two subsets of mu_128 have equal subset sums
          modulo p; the BKZ-20 shortest vectors have norm below 37 against a Gaussian heuristic of about 30.5.
  (3) [D] At 255 bits the ground level is non-resonant (framework section 350's criterion), at 31 and 64 bits it is resonant: the
          resonance measure of section 307 separates the prize's fields from the small STARK fields at the lowest level.
Requires fpylll (pip install --user fpylll cysignals). Runtime: about 30 s (dominated by the BabyBear and Goldilocks exact SVP).
"""
import math
import random
import time

from fpylll import BKZ, GSO, LLL, Enumeration, EnumerationError, IntegerMatrix
from sympy import isprime

N, n = 128, 64
SMALL = {"BabyBear": 2**31 - 2**27 + 1, "Goldilocks": 2**64 - 2**32 + 1}
LARGE = {
    "BN254 scalar": 21888242871839275222246405745257275088548364400416034343698204186575808495617,
    "BLS12-381 scalar": 52435875175126190479447740508185965837690552500527637822603658699938581184513,
}


def control_prime():
    q = 2**255 + 1
    while not (q % 2**20 == 1 and isprime(q)):
        q += 2**20
    return q


def prim_root(p, order):
    rng = random.Random(1)
    while True:
        a = rng.randrange(2, p - 1)
        r = pow(a, (p - 1) // order, p)
        if pow(r, order // 2, p) != 1:
            return r


def lattice(p, r):
    rows = [[p] + [0] * (n - 1)] + [[(-pow(r, g, p)) % p] + [1 if i == g else 0 for i in range(1, n)] for g in range(1, n)]
    A = IntegerMatrix.from_matrix(rows)
    LLL.reduction(A)
    BKZ.reduction(A, BKZ.Param(block_size=20, max_loops=4))
    return A


def shortest(A, R2):
    """all coefficient vectors of lattice vectors with squared norm <= R2 (complete enumeration), or [] if none."""
    M = GSO.Mat(A)
    M.update_gso()
    try:
        return Enumeration(M, nr_solutions=1000).enumerate(0, n, R2 + 0.5, 0)
    except EnumerationError:
        return []


def to_vector(A, coeffs):
    return [sum(int(round(coeffs[j])) * A[j][i] for j in range(n)) for i in range(n)]


def run():
    t0 = time.time()
    out = {}
    for name, p in SMALL.items():
        r = prim_root(p, N)
        A = lattice(p, r)
        R2 = float(sum(int(t) ** 2 for t in A[0]))
        sols = shortest(A, R2)
        v = to_vector(A, min(sols)[1])
        nv = sum(t * t for t in v)
        assert nv == 7 and max(abs(t) for t in v) <= 2, (name, nv, v)
        assert sum(t * pow(r, g, p) for g, t in enumerate(v)) % p == 0
        out[name] = (nv, {g: t for g, t in enumerate(v) if t})
    for name, p in {**LARGE, "control": control_prime()}.items():
        r = prim_root(p, N)
        A = lattice(p, r)
        sols = shortest(A, 128.0)
        assert sols == [], (name, len(sols))
        bkz = min(math.sqrt(sum(int(t) ** 2 for t in A[i])) for i in range(n))
        gh = math.sqrt(n / (2 * math.pi * math.e)) * p ** (1.0 / n)
        assert 11.31 < bkz < 37.0 and 30.0 < gh < 31.0, (name, bkz, gh)
        out[name] = (round(bkz, 2), round(gh, 2))
    print(f"(1) resonant at level 128: BabyBear and Goldilocks, lambda_1^2 = 7 with relations {out['BabyBear'][1]} and {out['Goldilocks'][1]}; "
          f"(2) non-resonant: {', '.join(f'{k} (BKZ shortest {v[0]}, GH {v[1]})' for k, v in out.items() if k not in SMALL)}, no vector of squared norm <= 128")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
