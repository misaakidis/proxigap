"""o026wt: Conjecture B as the random-energy-model (REM) statement for the cyclotomic number-partitioning problem
(notes/CONDITIONAL_THEOREM_20261022.md 9.15).

Dictionary.  Odd sector at conductor N = 2d: spins t in {0,+-1}^d (pair-free ternary), weights w_e = (a^(ke))_{k in W} in (Z/p)^m with a of order
N and W the m = d/64 odd window frequencies, energy E(t) = sum_e t_e w_e, distance ||E|| = max_k min(E_k, p - E_k); a perfect partition
E(t) = 0 is a bad odd part (T in a_W).  Control parameter kappa = m log2 p / (d log2 3) = b/(64 log2 3) = b/101.4, level-independent at the
prize ratio; the random-weight problem (Mertens; Borgs-Chayes-Pittel) has its phase transition at kappa = 1 and REM statistics on both sides.

Claims.
  1. [P] kappa(r) = 2.513 for the BLS12-381 prime (b = 254.86); kappa = 1 at b = 101.4 bits; REM ground state (lowest accidental energy)
     at ||E|| = (p/2) 3^(-d/m) = p 2^(-102.5): 152.4 bits at r, the same at every level.
  2. [P] Doublets.  With t_0 = +1 fixed (sign quotient), the involution t -> (t_0, -t_1, ..., -t_(d-1)) satisfies E_k(t~) = 2 - E_k(t) for every
     k (the weight a^0 = 1 is a unit), so the spectrum is symmetric about 1 in every coordinate and consists of M/2 doublets {E, 2 - E}.
     Asserted exactly at N = 32 for one prime.
  3. [M] REM statistics of the full-weight cyclotomic instance (t in {+-1}^d), m = 1, against the law P(min > x) = exp(-M' 2x/p) with
     M' = M/2 doublets: at N = 32, b = 40, 150 primes, the gap normalised with M (not M/2) has mean 1.96 (law: 2.00) and the near-zero
     level density is 1.015 of the REM value (se 0.027); at N = 16, b = 30, 400 primes, mean 2.28 (M = 128, 64 doublets); random weights
     (no unit weight, no doublets) give mean 0.97 and density 1.03.  Tolerances in the asserts.

Runtime: about 5 s.
"""
import itertools, math, random
import numpy as np

LOG2R = 254.857


def is_prime(n):
    if n < 4:
        return n in (2, 3)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def root_of_unity(p, N):
    for g in range(2, p):
        a = pow(g, (p - 1) // N, p)
        if pow(a, N // 2, p) == p - 1:
            return a


def primes_mod(N, bits, n):
    out, p = [], (1 << bits) + 1
    while len(out) < n:
        if p % N == 1 and is_prime(p):
            out.append(p)
        p += 2
    return out


def configs(d):
    T = np.array(list(itertools.product((-1, 1), repeat=d)), dtype=np.int64)
    return T[T[:, 0] == 1]


def stats(N, bits, nprimes, weight_fn, seed=7):
    d = N // 2
    T = configs(d)
    M = len(T)
    rng = random.Random(seed)
    gaps, dens = [], []
    for p in primes_mod(N, bits, nprimes):
        pw = np.array(weight_fn(p, N, rng), dtype=np.int64)
        E = (T @ pw) % p
        D = np.minimum(E, p - E)
        gaps.append(2 * M * D.min() / p)
        x = 20 * p / (2 * M)
        dens.append(np.sum(D <= x) / 20.0)
    return np.array(gaps), np.array(dens), M


def cyclo(p, N, rng):
    a = root_of_unity(p, N)
    return [pow(a, e, p) for e in range(N // 2)]


def randw(p, N, rng):
    return [rng.randrange(1, p) for _ in range(N // 2)]


def main():
    kappa = LOG2R / (64 * math.log2(3))
    assert abs(kappa - 2.513) < 0.002 and abs(64 * math.log2(3) - 101.4) < 0.05
    assert abs((LOG2R - 1 - 64 * math.log2(3)) - 152.4) < 0.1
    # 2. doublets, exact
    p = primes_mod(32, 40, 1)[0]
    a = root_of_unity(p, 32)
    T = configs(16)
    for k in (1, 3, 5):
        pw = np.array([pow(a, k * e, p) for e in range(16)], dtype=np.int64)
        E = (T @ pw) % p
        Tt = T.copy()
        Tt[:, 1:] *= -1
        Et = (Tt @ pw) % p
        assert np.all((E + Et) % p == 2), k
    # 3. REM statistics
    g32, d32, M32 = stats(32, 40, 150, cyclo)
    assert 1.7 < g32.mean() < 2.3 and 0.93 < d32.mean() < 1.10, (g32.mean(), d32.mean())
    assert np.sum(g32 == 0) == 0
    g16, d16, M16 = stats(16, 30, 400, cyclo)
    assert 1.6 < g16.mean() < 2.7, g16.mean()
    gr, dr, _ = stats(32, 40, 150, randw)
    assert 0.8 < gr.mean() < 1.2 and 0.9 < dr.mean() < 1.1, (gr.mean(), dr.mean())
    print("kappa(r) = %.3f, kappa = 1 at b = %.1f, REM gap 2^%.1f" % (kappa, 64 * math.log2(3), LOG2R - 1 - 64 * math.log2(3)))
    print("N=32 cyclotomic: gap/M-law mean %.3f (doublet law 2), near-zero density %.3f; random weights: %.3f, %.3f; N=16 cyclotomic gap mean %.3f"
          % (g32.mean(), d32.mean(), gr.mean(), dr.mean(), g16.mean()))
    print("o026wt: the odd-sector cyclotomic partitioning instance is REM up to the exact unit-weight doublets")


if __name__ == "__main__":
    main()
