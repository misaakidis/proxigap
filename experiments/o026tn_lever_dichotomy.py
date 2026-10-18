"""o026tn -- the reach of the conjugacy lever: gamma-free conjugate windows only (framework section 386).
mu_n inside F_p, configurations T subset of Z/n, locator L_T = prod (1 + g^m X), start-band window: positions 1 .. a-1 of
(C_1 + gamma C_2) L_T vanish.  By Newton (char p > a) this prescribes the power sums: (-1)^(j-1) p_j(T)/j = [X^j](-log(C_1 + gamma C_2)),
j < a.  The multi-place norm bound (section 385) closes a level exactly when the defect's odd power sums are prescribed to zero, i.e. when
gamma is absent from the odd part of log(C_1 + gamma C_2) at that level.

Claims.
  (1) [P] odd/even split: L_U(X)/L_U(-X) = exp(2 sum_(j odd) p_j(U) X^j/j) and L_U(X) L_U(-X) = L_(U^2)-type fold, so a locator is
          determined by its fold and its odd power sums; [T] checked to order 24 modulo p for random sets at n = 64.
  (2) [T] coordinate line (window e_1 = e_2 = 0, gamma-free), n = 16, a = 3: the floors certify p > 4096; at every p = 1 mod 16 in
          (4096, 6000] the mod-p pierced family equals the exact one (16 sets, the unions of mu_4-cosets, computed against two 31-bit
          proxy primes); below the floor, among the 66 primes p = 1 mod 16 in [17, 4096], only p = 17 has accidents (208): the floor is
          sufficient and far from necessary.
  (3) [T] the start-band pencil (1, X), n = 16, a = 3 (gamma at the odd position 1; eliminating gamma = -e_1 leaves the single equation
          e_2 = e_1^2, i.e. p_2 + p_1^2 in P, one nonlinear equation and no intersection of conjugate primes; exact family 304 sets):
          accidents at every prime p = 1 mod 16 below 1000 (448 at 97, 80 at 433), at some primes in (1000, 4096], in multiples of the
          rotation orbit 16, and none at the 26 primes in (4096, 6000].  The truth at large p is clean for both windows; the difference is
          the proof: for the coordinate line it is a theorem from the floor on, for the gamma-dependent window the lever certifies nothing.
  (4) [P] middle bands: by (1) every condition is a function of the fold and of the residues of p_1(U) at the conjugate primes, one
          equation per level; the lever reduces to the single-element bound, which for the horizon minor (norm at most 2^125 in
          Z[zeta_128]) allows at most floor(64 * 125 / log2 p) = 31 accidents in every dilation orbit of 64, at BN254 and BLS12-381.
Runtime: about 30 s.
"""
import math
import random
import time

import numpy as np
from sympy import isprime, nextprime


def prim_root(p, n):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // n, p)
        if pow(r, n // 2, p) != 1:
            return r


def series_exp(c, p, m):
    """exp of a power series with zero constant term, mod p (p > m), to order m."""
    e = [1] + [0] * (m - 1)
    # e' = c' e  => k e_k = sum_{i=1..k} i c_i e_{k-i}
    for k in range(1, m):
        s = 0
        for i in range(1, k + 1):
            s += i * c[i] * e[k - i]
        e[k] = s * pow(k, -1, p) % p
    return e


def locator(points, p, m):
    L = [1] + [0] * (m - 1)
    for x in points:
        for j in range(m - 1, 0, -1):
            L[j] = (L[j] + x * L[j - 1]) % p
    return L


def subset_records(n, p, r, J):
    """e_0 .. e_J of every subset of Z/n (bitmask index), mod p."""
    E = np.zeros((1, J + 1), dtype=np.int64)
    E[0, 0] = 1
    for m in range(n):
        x = pow(r, m, p)
        new = E.copy()
        new[:, 1:] = (new[:, 1:] + x * E[:, :-1]) % p
        E = np.concatenate([E, new], axis=0)
    return E


def run():
    t0 = time.time()
    rng = random.Random(5)
    # (1)
    p = 7681  # 1 mod 64? 7681 = 1 + 2^9 * 15
    assert (p - 1) % 64 == 0 and isprime(p)
    r = prim_root(p, 64)
    m = 24
    for _ in range(20):
        U = rng.sample(range(64), rng.randrange(2, 12))
        pts = [pow(r, u, p) for u in U]
        L = locator(pts, p, m)
        Lm = locator([(-x) % p for x in pts], p, m)
        c = [0] * m
        for j in range(1, m, 2):
            c[j] = 2 * sum(pow(x, j, p) for x in pts) * pow(j, -1, p) % p
        ex = series_exp(c, p, m)
        lhs = [sum(L[i] * 0 for i in range(1)) for _ in range(m)]
        prod = [0] * m
        for i in range(m):
            for j in range(m - i):
                prod[i + j] = (prod[i + j] + Lm[i] * ex[j]) % p
        assert prod == L  # L_U(X) = L_U(-X) * exp(2 sum_odd p_j X^j / j)
    # (2), (3)
    n = 16
    proxies = [q for q in (2147483713, 2147484097) if isprime(q) and (q - 1) % n == 0]
    if len(proxies) < 2:
        q, proxies = 2**31, []
        while len(proxies) < 2:
            q = nextprime(q)
            if (q - 1) % n == 0:
                proxies.append(q)

    def families(p):
        r = prim_root(p, n)
        E = subset_records(n, p, r, 2)
        e1, e2 = E[:, 1], E[:, 2]
        coord = set(np.nonzero((e1 == 0) & (e2 == 0))[0].tolist())
        pen = set(np.nonzero(((e2 - e1 * e1) % p) == 0)[0].tolist())
        return coord, pen

    exact = [families(q) for q in proxies]
    assert exact[0][0] == exact[1][0] and exact[0][1] == exact[1][1]
    C_coord, C_pen = exact[0]
    cert_primes = [q for q in range(4097, 6000) if isprime(q) and (q - 1) % n == 0]
    low_primes = [q for q in range(17, 4097) if isprime(q) and (q - 1) % n == 0]
    # floors at n = 16, a = 3: level 0 K = 1, phi = 8 needs p^(1/4) > 8; level 1 K = 1, phi = 4 needs p^(1/2) > 4
    assert all(q ** 0.25 > 8 for q in cert_primes) and all(q ** 0.25 <= 8 for q in low_primes)
    extra_cert_coord, extra_cert_pen, extra_low_coord, extra_low_pen = [], [], [], []
    for q in cert_primes:
        co, pe = families(q)
        assert C_coord <= co and C_pen <= pe
        extra_cert_coord.append(len(co - C_coord))
        extra_cert_pen.append(len(pe - C_pen))
    for q in low_primes:
        co, pe = families(q)
        extra_low_coord.append(len(co - C_coord))
        extra_low_pen.append(len(pe - C_pen))
    assert all(x == 0 for x in extra_cert_coord)  # (2): certified primes have no coordinate-line accident
    assert len(C_coord) == 16 and len(C_pen) == 304 and len(low_primes) == 66
    assert [(q, x) for q, x in zip(low_primes, extra_low_coord) if x > 0] == [(17, 208)]  # (2): sufficient, not necessary
    below1000 = [x for q, x in zip(low_primes, extra_low_pen) if q < 1000]
    assert all(x > 0 for x in below1000) and all(x % 16 == 0 for x in extra_low_pen)  # (3)
    assert len(cert_primes) == 26
    assert all(x == 0 for x in extra_cert_pen)  # (3): clean at the certified primes, but not by the lever
    # (4)
    orbit = {name: math.floor(64 * 125 / math.log2(pp)) for name, pp in (
        ("BN254", 21888242871839275222246405745257275088548364400416034343698204186575808495617),
        ("BLS12-381", 52435875175126190479447740508185965837690552500527637822603658699938581184513))}
    assert orbit == {"BN254": 31, "BLS12-381": 31}
    mean_pen = sum(extra_cert_pen) / len(extra_cert_pen)
    print(f"(1) L_U(X) = L_U(-X) exp(2 sum_odd p_j X^j/j) on 20 random sets at n = 64; (2) coordinate line at n = 16, a = 3: exact family "
          f"{len(C_coord)} sets, no accident at the {len(cert_primes)} certified primes in (4096, 6000], accidents at "
          f"{sum(1 for x in extra_low_coord if x > 0)} of {len(low_primes)} primes below the floor (p = 17 only); (3) pencil (1, X): exact family "
          f"{len(C_pen)} sets, accidents at all {len(below1000)} primes below 1000 and at {sum(1 for x in extra_low_pen if x > 0)} of {len(low_primes)} below 4096, none at the {len(cert_primes)} certified primes; "
          f"(4) at most {orbit['BN254']} accidents per dilation orbit of 64 for the horizon minor")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
