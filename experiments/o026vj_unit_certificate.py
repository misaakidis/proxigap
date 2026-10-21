#!/usr/bin/env python3
"""
o026vj — the structured families at the named prime r: the unit-lattice certificate for the multiplicative part, and the
no-excess-zero property of the unit-valued families (round note §203; certificate by lane C).

Runtime: about 1.5 min.  Needs sympy and fpylll.

Setting.  N = 2^m, zeta = zeta_N, K = Q(zeta), r = the BLS12-381 scalar-field prime (r = 1 mod 2^32).  A degree-one prime p above r
is fixed by an identification zeta -> z in F_r^*, z of order N; the N/2 identifications are the N/2 primes above r.
u_a = (1 - zeta^a)/(1 - zeta) for odd a (cyclotomic units), A = {3, 5, ..., N/2 - 1} (the odd classes mod ±1 other than 1; |A| = N/4 - 1).

Claims.
(1) [P] Two-term minors are 0 or 2-power norms.  On the two-term (antipodal, margin 2) line the minor of a t-set is
    1 + eps (-1)^t zeta^{sum T} = 1 - zeta^c for some c; its norm is 0 (c = 0) or 2^{N/2^j} (ord zeta^c = 2^j >= 2), so it lies in no
    prime above an odd prime unless it is 0 in characteristic 0: this line has no excess zeros at any odd prime.  Checked at N = 256
    for every c.
(2) [T] Unit-lattice certificate at N = 256, p above r.  The lattice
        L_tor = {m in Z^63 : prod_{a in A} u_a^{m_a} in mu_tor mod p} = {m : sum m_a log_g(u_a mod p) = 0 mod (r-1)/tor}
    has NO nonzero vector in the box {-2..2}^63, for tor = N = 256 (index 2^246.86) and for tor = 2N = 512 (index 2^245.86; this form
    also covers the half-angle normalisation 1 - zeta^a = zeta_{2N}^a (zeta_{2N}^{-a} - zeta_{2N}^a)).  Exact enumeration of
    ||m||^2 <= 4·63 after LLL; r - 1 is 2^27.9-smooth, so the 63 discrete logarithms are Pohlig–Hellman-easy.  Gaussian-heuristic first
    minimum (Gamma(n/2+1) det)^{1/n}/sqrt(pi) = 30.3 and 29.9 against the box radius sqrt(252) = 15.9.
(3) [P] One lattice covers all N/2 primes above r.  Index the classes by B = {1} ∪ A and take m in {-2..2}^B with sum m_b = 0; its
    lattice point is m|_A, since prod_B (1 - zeta^b)^{m_b} = prod_A u_a^{m_a}.  For odd c, sigma_c permutes the classes (pi(b) = ±cb) and
    1 - zeta^{-b} = -zeta^{-b}(1 - zeta^b), so sigma_c(prod_B (1 - zeta^b)^{m_b}) = omega·prod_B (1 - zeta^b)^{m'_b}, m' = m∘pi^{-1},
    omega in mu_N; m' is zero-sum in the box and m'|_A != 0 (a nonzero zero-sum vector is not supported on b = 1 alone); membership of the
    residue in mu_tau depends only on the residue in F_r.  So m collides at sigma_c^{-1}(p) iff m'|_A collides at p.  Checked at N = 32
    on every zero-sum m in {-2..2}^B and every odd c, at a prime with collisions.
(4) [T] Cross-validation: enumeration equals brute force over the whole box {-2..2}^7 at N = 32 for 12 primes p = 1 mod 32.
Consequences [P]: the values omega·prod_{b in B} (1 - zeta^b)^{n_b}, n_b in {0, 1, 2}, sum n_b fixed, omega in mu_{2N} (the tau = 512
lattice), that are distinct in characteristic 0 (the u_a, a in A, are independent modulo torsion) stay distinct modulo every prime above
r; none lies in a prime above r (its norm is a power of 2).  This covers the even family at margin 5, and the Klein numerators at
margin 3 within one hole type and one dipole sum not in the prime.

The prize is not proved.
"""
import itertools
import math
import time

import numpy as np
from fpylll import GSO, LLL, Enumeration, IntegerMatrix
from fpylll.fplll.enumeration import EnumerationError
from sympy import isprime, primitive_root
from sympy.ntheory import discrete_log

R_BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001


def setup(N, p, gen=None):
    gen = gen or primitive_root(p)
    z = pow(gen, (p - 1) // N, p)
    assert pow(z, N // 2, p) == p - 1
    A = list(range(3, N // 2, 2))
    inv1 = pow((1 - z) % p, p - 2, p)
    us = [(1 - pow(z, a, p)) * inv1 % p for a in A]
    return A, us, z, gen


def enum_cert(N, p, gen=None, tor=None):
    """box vectors m with prod u_a^{m_a} in mu_tor mod p (tor = N by default; tor = 2N also allows the half-angle roots of unity)"""
    A, us, z, gen = setup(N, p, gen)
    n, Mp = len(A), (p - 1) // (tor or N)
    ell = [discrete_log(p, u, gen) for u in us]
    for u, l in zip(us, ell):
        assert pow(gen, l, p) == u
    K = 2 ** (2 * p.bit_length() + 50)
    B = IntegerMatrix(n + 1, n + 1)
    for i in range(n):
        B[i, i] = 1
        B[i, n] = K * (ell[i] % Mp)
    B[n, n] = K * Mp
    LLL.reduction(B)
    kern = [[B[i, j] for j in range(n)] for i in range(n + 1) if B[i, n] == 0]
    assert len(kern) == n
    L = IntegerMatrix.from_matrix(kern)
    LLL.reduction(L)
    for i in range(n):
        assert sum(L[i, j] * ell[j] for j in range(n)) % Mp == 0
    M = GSO.Mat(L)
    M.update_gso()
    idx = Mp // math.gcd(Mp, *[l % Mp for l in ell])
    logdet = sum(math.log2(M.get_r(i, i)) for i in range(n)) / 2
    assert abs(logdet - math.log2(idx)) < 1e-6 * max(1.0, logdet)       # L is the full kernel lattice
    try:
        sols = Enumeration(M, nr_solutions=10 ** 6).enumerate(0, n, 4 * n + 0.5, 0)
    except EnumerationError:
        sols = []
    box = set()
    for _, coef in sols:
        v = tuple(int(round(sum(coef[i] * L[i, j] for i in range(n)))) for j in range(n))
        if any(v) and max(map(abs, v)) <= 2:
            box.add(v)
            box.add(tuple(-c for c in v))
    gh = math.exp((math.lgamma(n / 2 + 1) + math.log(idx)) / n) / math.sqrt(math.pi)
    return box, idx, n, gh


def brute(N, p, z):
    A = list(range(3, N // 2, 2))
    inv1 = pow((1 - z) % p, p - 2, p)
    us = [(1 - pow(z, a, p)) * inv1 % p for a in A]
    powtab = [{e: pow(u, e % (p - 1), p) for e in range(-2, 3)} for u in us]
    muN = {pow(z, j, p) for j in range(N)}
    out = set()
    for m in itertools.product(range(-2, 3), repeat=len(A)):
        if not any(m):
            continue
        v = 1
        for tab, e in zip(powtab, m):
            v = v * tab[e] % p
        if v in muN:
            out.add(m)
    return out


def galois_image(m, c, N):
    """m indexed by B = {1, 3, ..., N/2 - 1}; returns (m o pi^{-1}) restricted to A = B minus {1}"""
    B = list(range(1, N // 2, 2))
    pos = {b: i for i, b in enumerate(B)}
    out = [0] * len(B)
    for b, e in zip(B, m):
        d = (c * b) % N
        out[pos[min(d, N - d)]] += e
    return tuple(out[1:])


def collides_B(m, z, p, N):
    """prod_{b in B} (1 - z^b)^{m_b} in mu_N mod p"""
    v = 1
    for b, e in zip(range(1, N // 2, 2), m):
        x = (1 - pow(z, b, p)) % p
        v = v * pow(x, e % (p - 1), p) % p
    return pow(v, N, p) == 1


def check_norms(N):
    z = np.exp(2j * np.pi / N)
    odd = np.arange(1, N, 2)
    for c in range(1, N):
        lg = float(np.sum(np.log2(np.abs(1 - z ** (c * odd)))))
        j = (N // math.gcd(N, c)).bit_length() - 1                     # ord zeta^c = 2^j
        assert abs(lg - N / 2 ** j) < 1e-6, (c, lg)
    return N - 1


def main():
    t0 = time.time()
    print("(1) norm of 1 - zeta^c is 2^(N/ord) for all %d nonzero c at N = 256" % check_norms(256))

    ps = [q for q in range(33, 20000, 32) if isprime(q)][:12]
    withcoll = 0
    for q in ps:
        e, _, _, _ = enum_cert(32, q)
        _, _, z, _ = setup(32, q)
        b = brute(32, q, z)
        assert e == b, (q, len(e), len(b))
        withcoll += bool(b)
    assert withcoll >= 6, withcoll
    print("(4) N = 32: enumeration == brute force on the whole box at %d primes (%d with collisions)" % (len(ps), withcoll))

    q = next(q for q in ps if len(brute(32, q, setup(32, q)[2])) > 0)
    _, _, z, _ = setup(32, q)
    base = brute(32, q, z)
    zero_sum = [m for m in itertools.product(range(-2, 3), repeat=8) if any(m) and sum(m) == 0]
    hits = 0
    for c in range(1, 32, 2):
        zc = pow(z, c, q)
        for m in zero_sum:
            lhs = collides_B(m, zc, q, 32)
            assert lhs == (galois_image(m, c, 32) in base), (c, m)
            hits += lhs
    assert hits > 0
    print("(3) N = 32, p = %d: %d zero-sum vectors on B, all 16 odd c: collision at z^c iff the permuted vector collides at z (%d collisions)"
          % (q, len(zero_sum), hits))

    for tor, lidx, ghx in ((256, 246.857, 30.28), (512, 245.857, 29.95)):
        t1 = time.time()
        box, idx, n, gh = enum_cert(256, R_BLS, 7, tor)
        assert n == 63 and box == set(), (n, len(box))
        assert abs(math.log2(idx) - lidx) < 0.001, math.log2(idx)
        assert abs(gh - ghx) < 0.01 and abs(math.sqrt(4 * n) - 15.87) < 0.01, gh
        print("(2) N = 256, p above r, mu_%d: index 2^%.2f, dim %d, Gaussian radius %.2f vs box radius %.2f; nonzero box vectors: %d (%.0f s)"
              % (tor, math.log2(idx), n, gh, math.sqrt(4 * n), len(box), time.time() - t1))
    print("total %.0f s.  The prize is not proved." % (time.time() - t0))


if __name__ == "__main__":
    main()
