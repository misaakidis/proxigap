#!/usr/bin/env python3
"""o026zt -- two-kinds census: zeros of e_j(S) at a split prime are char-0 zeros plus noise.

Harness for notes/INDEPENDENT_TWO_KINDS_CENSUS_20261116.md.  Runtime about 90 seconds
(numpy only).  S ranges over subsets of mu_N, N a power of two, e_j(S) the elementary
symmetric functions, computed exactly in Z[x]/(x^(N/2)+1) (part A, B) or modulo split
primes p = 1 mod N (parts A, C).

Claims encoded by the asserts.

A. [T] N = 16, all 65 536 subsets, all 92 split primes below 6000.
   A1. 458 753 pairs (S, j) with 1 <= j <= |S|-1; 4 741 of them are zeros in characteristic 0.
   A2. Zeros modulo p that are not characteristic-0 zeros: 35 744 single zeros in total against
       64 558.8 at density 1/p; windows of two consecutive j: 784, all of them at p = 17;
       none at any split prime 97 <= p < 6000 (409.95 expected at density p^-2 for p > 200);
       windows of three: none.
   A3. v_pi(e_j(S)) > 0 exactly when C(|S|, j) is even (the digital congruence, all 454 012
       nonzero pairs), and the norm N(e_j(S)) = 2^v * odd has mean v = 1.95 bits and mean
       log2(odd) = 4.3 bits: the suppression in A2 is a size effect (a prime >= 97 costs 6.6 bits).
B. [T] arcs and odd-step progressions have pure 2-power norm at N = 16, 32, 64 (Gaussian
   binomials); [M] for random half-density S the bits paid at 2 stay near 2.3 while the odd
   part grows 4.8 -> 30 -> 132 bits (seeded samples; bands asserted).
C. [M] N = 32, |S| = 16, stratified by the number q of antipodal pairs (seeded samples,
   characteristic-0 zeros detected at two 31-bit split primes).
   q = 2, 4, 6: single mod-p-only zeros at density 1/p (ratio within 5% of 1).
   q = 0 (full transversal): excess, because E(z)E(-z) = 1 - z^32 gives e_2 = e_1^2/2 and
       e_4 = e_1(e_3 - e_1^3/8) (both asserted modulo p), so one accident forces others.
   q = 7 (two singles): no window of two or three, the level-16 suppression of part A inherited.
   The longer scratch run named in the note (300 000 sets per stratum, 32 primes below 4000)
   gives the window-two and window-three ratios.

D. [P]/[T] Second moment.  For 0 <= j <= s < N (any N),
       sum over s-subsets E of mu_N of |e_j(E)|^2
         = sum_{k=0}^{min(j, s-j)} (-1)^k N/(N-k) C(N-k, k) C(N-2k, s-2k) C(s-2k, j-k),
   checked against brute force for N = 6, 8, 9, 12 and all (s, j); at N = 256, s = 126, j = 63
   the mean of |e_j|^2 is 2^91.88 against C(126, 63) = 2^122.18.

The prize is not proved by any of this.
"""
import math
import random
import sys

import numpy as np


def isprime(p):
    return p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))


def root(p, N):
    for g in range(2, p):
        r = pow(g, (p - 1) // N, p)
        if pow(r, N // 2, p) == p - 1:
            return r
    raise ValueError(p)


def relnorm(v):
    """v in Z[x]/(x^d+1)  ->  v(x) v(-x) as an element of Z[y]/(y^(d/2)+1), y = x^2."""
    d = len(v)
    out = [0] * (d // 2)
    for i in range(d):
        if v[i] == 0:
            continue
        for k in range(i % 2, d, 2):
            t = i + k
            out[(t % d) // 2] += (-1 if t >= d else 1) * (-1) ** k * v[i] * v[k]
    return out


def norm(v):
    v = [int(x) for x in v]
    while len(v) > 1:
        v = relnorm(v)
    return abs(v[0])


# ---------------------------------------------------------------- part A: N = 16 exhaustive
def part_a():
    N, H = 16, 8
    A = np.zeros((1, N + 1, H), dtype=np.int64)
    A[0, 0, 0] = 1
    for a in range(N):
        B = np.zeros_like(A)
        for c in range(H):
            t = (c + a) % N
            B[..., t % H] += A[..., c] * (-1 if t >= H else 1)
        new = A.copy()
        new[:, 1:, :] += B[:, :-1, :]
        A = np.concatenate([A, new])
    M = 1 << N
    size = np.array([bin(s).count("1") for s in range(M)])
    jj = np.arange(N + 1)[None, :]
    valid = (jj >= 1) & (jj < size[:, None])
    Z0 = (A == 0).all(axis=2) & valid
    assert valid.sum() == 458753 and Z0.sum() == 4741, (valid.sum(), Z0.sum())

    def win(Z, l):
        W = np.ones((M, N + 2 - l), dtype=bool)
        for i in range(l):
            W &= Z[:, i:N + 2 - l + i]
        return W

    def cnt(X, l):
        C = np.zeros((M, N + 2 - l), dtype=np.int64)
        for i in range(l):
            C += X[:, i:N + 2 - l + i]
        return C

    primes = [p for p in range(17, 6000, 16) if isprime(p)]
    assert len(primes) == 92
    obs = {1: 0, 2: 0, 3: 0}
    exp = {1: 0.0, 2: 0.0, 3: 0.0}
    obs2_by_p, exp2_big = {}, 0.0
    for p in primes:
        r = root(p, N)
        pw = np.array([pow(r, c, p) for c in range(H)], dtype=np.int64)
        Zp = (((A % p) @ pw) % p == 0) & valid
        for l in (1, 2, 3):
            vw = win(valid, l)
            new = win(Zp, l) & ~win(Z0, l)
            k = l - cnt(Z0, l)
            e = (float(p) ** (-k[vw & (k > 0)].astype(float))).sum()
            obs[l] += int(new.sum())
            exp[l] += e
            if l == 2:
                obs2_by_p[p] = int(new.sum())
                if p > 200:
                    exp2_big += e
    assert obs[1] == 35744 and abs(exp[1] - 64558.8) < 0.1, (obs[1], exp[1])
    assert obs[2] == 784 and obs2_by_p[17] == 784 and obs[3] == 0, (obs, obs2_by_p[17])
    assert all(v == 0 for p, v in obs2_by_p.items() if p >= 97)
    assert abs(exp2_big - 409.95) < 0.05, exp2_big
    print(f"A  N=16: single zeros {obs[1]} vs {exp[1]:.1f} at density 1/p; "
          f"window-2 {obs[2]} (all at p=17), 0 for 97<=p<6000 vs {exp2_big:.1f} expected (p>200)")

    idx = np.nonzero(valid & ~Z0)
    uniq, inv = np.unique(A[idx], axis=0, return_inverse=True)
    norms = [norm(u) for u in uniq]
    v2u = np.array([(n & -n).bit_length() - 1 for n in norms])
    oddu = np.array([math.log2(n >> int(t)) for n, t in zip(norms, v2u)])
    v2, odd = v2u[inv.ravel()], oddu[inv.ravel()]
    par = np.array([math.comb(int(a), int(b)) % 2 for a, b in zip(size[idx[0]], idx[1])])
    assert len(v2) == 454012 and np.array_equal(v2 > 0, par == 0)
    assert abs(v2.mean() - 1.95) < 0.01 and abs(odd.mean() - 4.3) < 0.05, (v2.mean(), odd.mean())
    pure = int((odd == 0).sum())
    print(f"A  norm budget: mean bits at 2 = {v2.mean():.2f}, mean odd bits = {odd.mean():.2f}, "
          f"pure 2-power {pure} of {len(v2)}")


# ---------------------------------------------------------------- part B: budget scaling
def esym_exact(S, N):
    H = N // 2
    E = [[0] * H for _ in range(len(S) + 1)]
    E[0][0] = 1
    for n, a in enumerate(S):
        for j in range(n + 1, 0, -1):
            src, dst = E[j - 1], E[j]
            for c in range(H):
                if src[c]:
                    t = (c + a) % N
                    dst[t % H] += -src[c] if t >= H else src[c]
    return E


def part_b():
    rnd = random.Random(1)
    prev = 0.0
    for N, trials, lo, hi in ((16, 300, 3.5, 6.5), (32, 150, 26.0, 34.0), (64, 40, 120.0, 145.0)):
        s = N // 2
        js = (s // 2, s // 2 + 1)
        for S in [[(a + st * i) % N for i in range(s)] for a in range(4) for st in (1, 3)]:
            E = esym_exact(S, N)
            for j in js:
                nm = norm(E[j])
                assert nm > 0 and nm & (nm - 1) == 0, (N, S, j, nm)
        t2 = to = 0.0
        n = 0
        for _ in range(trials):
            E = esym_exact(rnd.sample(range(N), s), N)
            for j in js:
                nm = norm(E[j])
                if nm == 0:
                    continue
                v = (nm & -nm).bit_length() - 1
                t2 += v
                to += math.log2(nm >> v)
                n += 1
        assert 1.5 < t2 / n < 3.5 and lo < to / n < hi and to / n > prev, (N, t2 / n, to / n)
        prev = to / n
        print(f"B  N={N}: arcs and step-3 progressions pure 2-power; random half-density: "
              f"{t2 / n:.2f} bits at 2, {to / n:.1f} odd bits")


# ---------------------------------------------------------------- part C: N = 32 stratified
def part_c(n=60000, pmax=1300):
    N, s = 32, 16
    big = [p for p in range(2 ** 31 - 1, 2 ** 31 - 400000, -2) if p % N == 1 and isprime(p)][:2]
    primes = [p for p in range(97, pmax, N) if isprime(p)]

    def esym(sets, p):
        r = root(p, N)
        pw = np.array([pow(r, a, p) for a in range(N)], dtype=np.int64)
        X = pw[sets]
        E = np.zeros((len(sets), s + 1), dtype=np.int64)
        E[:, 0] = 1
        for i in range(s):
            E[:, 1:i + 2] = (E[:, 1:i + 2] + E[:, 0:i + 1] * X[:, i:i + 1]) % p
        return E[:, 1:s]

    for q in (0, 2, 4, 6, 7):
        rng = np.random.default_rng(11 + q)
        perm = np.argsort(rng.random((n, 16)), axis=1)
        side = rng.integers(0, 2, (n, 16 - 2 * q)) * 16
        sets = np.concatenate([perm[:, :q], perm[:, :q] + 16, perm[:, q:16 - q] + side], axis=1)
        Z0 = (esym(sets, big[0]) == 0) & (esym(sets, big[1]) == 0)
        T = {l: [0, 0.0] for l in (1, 2, 3)}
        for p in primes:
            Z = esym(sets, p) == 0
            for l in (1, 2, 3):
                m = s - l
                W = np.ones((n, m), bool)
                W0 = np.ones((n, m), bool)
                k = np.zeros((n, m))
                for i in range(l):
                    W &= Z[:, i:i + m]
                    W0 &= Z0[:, i:i + m]
                    k += ~Z0[:, i:i + m]
                T[l][0] += int((W & ~W0).sum())
                T[l][1] += float((p ** -k[k > 0]).sum())
        r1 = T[1][0] / T[1][1]
        if q == 0:      # full transversal: E(z)E(-z) = 1 - z^32 ties the e_j together
            p = primes[0]
            E = esym(sets, p)
            e1, e2, e3, e4 = (E[:, i] for i in range(4))
            i2, i8 = pow(2, -1, p), pow(8, -1, p)
            assert ((e2 - e1 * e1 % p * i2) % p == 0).all()
            assert ((e4 - e1 * e3 + e1 * e1 % p * e1 % p * e1 % p * i8) % p == 0).all()
            assert 1.1 < r1 < 1.35 and T[2][0] > 10 * T[2][1], (r1, T[2])
        elif q == 7:    # two singles: every window descends to a 7-subset of mu_16
            assert 0.4 < r1 < 0.7 and T[2][0] == 0 and T[3][0] == 0, (r1, T[2], T[3])
        else:
            assert abs(r1 - 1) < 0.05, (q, r1)
        print(f"C  N=32 pairs={q}: char-0 zeros {int(Z0.sum())}; mod-p-only obs/exp  "
              + "  ".join(f"l={l}: {T[l][0]}/{T[l][1]:.1f}" for l in (1, 2, 3)))


def second_moment(N, s, j):
    from fractions import Fraction
    return sum(Fraction((-1) ** k * N, N - k) * math.comb(N - k, k) * math.comb(N - 2 * k, s - 2 * k)
               * math.comb(s - 2 * k, j - k) for k in range(min(j, s - j) + 1))


def part_d():
    import cmath
    import itertools
    for N in (6, 8, 9, 12):
        z = [cmath.exp(2j * math.pi * a / N) for a in range(N)]
        for s in range(1, N):
            for j in range(s + 1):
                tot = 0.0
                for E in itertools.combinations(range(N), s):
                    e = [1] + [0] * j
                    for a in E:
                        for i in range(j, 0, -1):
                            e[i] += z[a] * e[i - 1]
                    tot += abs(e[j]) ** 2
                c = second_moment(N, s, j)
                assert c.denominator == 1 and abs(tot - c) < 1e-6 * max(1, c), (N, s, j)
    m2 = math.log2(second_moment(256, 126, 63) / math.comb(256, 126))
    assert abs(m2 - 91.88) < 0.01 and abs(math.log2(math.comb(126, 63)) - 122.18) < 0.01
    print(f"D  second-moment closed form: OK; N=256, s=126, j=63: mean |e_j|^2 = 2^{m2:.2f}")


if __name__ == "__main__":
    part_d()
    part_a()
    part_b()
    part_c()
    print("PASS")
    sys.exit(0)
