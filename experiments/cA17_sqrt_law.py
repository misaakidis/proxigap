#!/usr/bin/env python3
r"""cA17 -- Conjecture A is the square root of the configuration space, and the characteristic-0 shadow of square-root cancellation
(section CA23 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 20 s.

Margin 2, rate 1/2: X = all t-subsets of mu_N (t = N/2 - 2), Z_0 = the zeros of the window D = e_j e_j' - e_{j-1} e_{j'+1} in Z[zeta_N].
For a degree-one prime P = (q, zeta - r) (q = 1 mod N, r a primitive N-th root of unity mod q) and the additive characters psi_c(v) = e(cv/q),
put S_c = sum_{T in X} psi_c(D(T) mod P).

Claims asserted:

 (1) [P] Square-root law: C(N/2, t/2)^2 / C(N, t) = (2/sqrt(pi N/2))(1 + o(1)) for t = N/2 - a, a fixed; so the antipodal family is
     |X|^{1/2} up to a factor N^{-1/4}.  Checked for N = 2^5 .. 2^14.
 (2) [P] Sieve identity and the two inequalities, for every degree-one P:
         |Z_0| <= |Z_P| = |X|/q + (1/q) sum_{c != 0} S_c,   hence  |Z_0| <= |X|/q + max_{c != 0} |S_c|    (square-root cancellation => A),
         max_{c != 0} |S_c| >= (q/(q-1)) (|Z_0| - |X|/q)                                                 (the zeros force large sums).
     Checked exactly at N = 16 on every margin-2 line with zeros, for the degree-one primes 97 .. 449.
 (3) [P] Frobenius dictionary: for an odd prime p, alpha^p = sigma_p(alpha) mod p on Z[zeta_N]; for p = -1 mod N this reads
     e_k(T)^p = e_{t-k}(T) / e_t(T) mod p (the e-sequence is p-adically reversed), the analogue of (m + n sqrt D)^p = m - n sqrt D in the
     Siegel-zero argument.  Checked on random T at N = 16, 32 for p = 31, 47, 79, 127 (p = -1 mod 16 or mod 32).

The prize is not proved.
"""
import cmath
import itertools
import os
import random
import sys
from math import comb, pi, sqrt

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402


def check_sqrt_law():
    rows = []
    for K in range(5, 15):
        N = 1 << K
        M = N // 2
        a = 2
        t = M - a
        ratio = comb(M, t // 2) ** 2 / comb(N, t)
        pred = 2 / sqrt(pi * N / 2)
        rows.append((N, ratio / pred))
    assert abs(rows[-1][1] - 1) < 0.01 and all(0.8 < r < 1.2 for _, r in rows)
    print("(1) C(N/2,t/2)^2 / C(N,t) divided by 2/sqrt(pi N/2):", [(n, round(r, 4)) for n, r in rows[::3]])


def prim_root(q, N):
    for g in range(2, q):
        r = pow(g, (q - 1) // N, q)
        if pow(r, N // 2, q) == q - 1:
            return r
    raise ValueError


def check_sieve():
    N, h, a = 16, 8, 2
    t = h - a
    sets = list(itertools.combinations(range(N), t))
    X = len(sets)
    EV = [evecs(T, N, t) for T in sets]
    primes = [q for q in range(97, 450) if all(q % d for d in range(2, int(q ** 0.5) + 1)) and q % N == 1]
    nchk = 0
    worst_ratio = 0
    for c1 in range(t + a):
        for c2 in range(c1 + 1, t + a):
            Z0 = sum(1 for P in EV if is_bad(P, N, t, a, c1, c2))
            if not Z0:
                continue
            j, jp = t + 1 - c2, t - c1
            for q in primes:
                r = prim_root(q, N)
                R = [pow(r, i, q) for i in range(N)]
                hist = np.zeros(q, dtype=np.int64)
                for T in sets:
                    e = [1] + [0] * t
                    for x in T:
                        for k in range(t, 0, -1):
                            e[k] = (e[k] + R[x] * e[k - 1]) % q
                    E = lambda k: e[k] if 0 <= k <= t else 0
                    hist[(E(j) * E(jp) - E(j - 1) * E(jp + 1)) % q] += 1
                S = np.fft.fft(hist)              # S[c] = sum_v hist[v] e(-cv/q); |S| is what matters
                ZP = int(hist[0])
                assert abs(ZP - (X + S[1:].sum().real) / q) < 1e-6 * X
                mx = float(np.abs(S[1:]).max())
                assert Z0 <= ZP and Z0 <= X / q + mx + 1e-9
                assert mx >= q / (q - 1) * (Z0 - X / q) - 1e-9
                worst_ratio = max(worst_ratio, mx / sqrt(X))
                nchk += 1
    print("(2) N = 16: sieve identity and both inequalities on %d (line, prime) pairs, primes %s; max_c |S_c| / sqrt|X| <= %.2f"
          % (nchk, primes, worst_ratio))


def check_frobenius():
    rng = random.Random(2)
    n = 0
    for N, ps in ((16, (31, 47, 79, 127)), (32, (31, 127))):
        h = N // 2
        for p in ps:
            assert p % N == N - 1
            for _ in range(20):
                t = rng.randrange(4, h + 4)
                T = rng.sample(range(N), t)
                E = evecs(T, N, t)
                # work in Z[zeta]/p: represent elements as integer vectors mod p, multiply with negacyclic convolution
                def mul(u, v):
                    w = [0] * h
                    for i, a_ in enumerate(u):
                        if a_:
                            for k, b_ in enumerate(v):
                                if b_:
                                    s = i + k
                                    if s >= h:
                                        w[s - h] = (w[s - h] - a_ * b_) % p
                                    else:
                                        w[s] = (w[s] + a_ * b_) % p
                    return w
                def power(u, e):
                    res = [1] + [0] * (h - 1)
                    base = [x % p for x in u]
                    while e:
                        if e & 1:
                            res = mul(res, base)
                        base = mul(base, base)
                        e >>= 1
                    return res
                # e_t is a root of unity zeta^m: invert by multiplying with zeta^{-m}
                et = E[t]
                m = next(i for i in range(N) if (et[i % h] == (1 if i < h else -1)) and all(et[k] == 0 for k in range(h) if k != i % h))
                inv = [0] * h
                mi = (-m) % N
                inv[mi % h] = 1 if mi < h else -1
                for k in range(t + 1):
                    lhs = power(E[k], p)
                    rhs = [x % p for x in mul([y % p for y in E[t - k]], [y % p for y in inv])]
                    assert lhs == rhs
                    n += 1
    print("(3) e_k(T)^p = e_{t-k}(T)/e_t(T) mod p for p = -1 mod N (Frobenius = complex conjugation = reversal): %d checks" % n)


if __name__ == "__main__":
    check_sqrt_law()
    check_sieve()
    check_frobenius()
    print("cA17: all claims hold.")
