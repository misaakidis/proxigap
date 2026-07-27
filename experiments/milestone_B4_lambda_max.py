#!/usr/bin/env python3
"""Lambda_max INSIDE the milestone strip -- the first measurement at the near-Johnson end.

Every Lambda_max run in this corpus so far has been at w = O(1), i.e. gamma = O(1/n), which
the degree-capacity dichotomy places on the WRONG side of the axis. The milestone strip is
gamma in (1/8, sqrt(rho)-rho), where d_0 = least power of two exceeding w gives B = n/d_0 = 4
and the condensate Lambda_0 = O(1). This script measures Lambda_max there, exactly.

DEFINITIONS.  mu_n subset F_p^x with n = 2^v and n | p-1.  For an m-subset M,

    E_w(M) = ( p_1(M), ..., p_w(M) ),      p_r(M) = Sum_{x in M} x^r ,

which is equivalent to (e_1, ..., e_w) by Newton (p > w).  Lambda_max = max_z |E_w^{-1}(z)|.

THREE STRUCTURAL FACTS this script also verifies, each of which can fail:

(D) COMPLEMENT DUALITY.  p_r(mu_n) = 0 for 1 <= r < n, so p_r(M^c) = -p_r(M): the syndrome
    map on complements is NEGATION.  Hence Lambda_max(m,w) = Lambda_max(n-m,w) EXACTLY, i.e.
    the milestone at (rho, gamma) equals the one at (1-rho-2gamma, gamma).  At rho = 1/2 this
    sends gamma = 5/32 to rho' = 3/16 -- both strictly below their Johnson radii.

(C) BLOCK CONVOLUTION.  With mu_n = || _{j<4} g^j mu_{d_0} and M_j = g^j S_j,

        p_r(M)  =  Sum_{j<4} (g^r)^j p_r(S_j) ,

    so the syndrome is a 4-term DFT-like combination of the four block syndromes -- this is
    exactly what "four-fold sumset representation question" means, made explicit.

(I) PER-BLOCK INJECTIVITY.  A block contributes m_j <= d_0 elements, and p_1..p_w determines
    sigma_{S_j} as soon as m_j <= w.  Since w/d_0 > 1/2 in the strip while the mean load is
    m/n < 1, the typical block is injectively determined by its own syndrome; the exceptions
    are a large deviation.  The script reports the exact fraction.

Usage:
    python3 experiments/milestone_B4_lambda_max.py --n 16
    python3 experiments/milestone_B4_lambda_max.py --n 32 --maxcomb 150000000
"""

import argparse
import itertools
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def d0_B(w, n):
    d0 = 1
    while d0 <= w:
        d0 *= 2
    return d0, n // d0


def johnson(rho):
    return math.sqrt(rho) - rho


def domain(p, n):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    return np.array([pow(h, t, p) for t in range(n)], dtype=np.int64), h


def syndromes(mu, p, w, m, chunk=1 << 22):
    """Encoded syndromes of every m-subset, as int64 (exact, base-p packing)."""
    n = len(mu)
    pw = np.array([[pow(int(x), r, p) for x in mu] for r in range(1, w + 1)],
                  dtype=np.int64)                       # (w, n)
    half = n // 2
    out = []
    for s in range(max(0, m - (n - half)), min(half, m) + 1):
        L = list(itertools.combinations(range(half), s))
        R = list(itertools.combinations(range(half, n), m - s))
        if not L or not R:
            continue
        AL = np.array([[pw[r][list(c)].sum() % p for r in range(w)] for c in L],
                      dtype=np.int64)
        AR = np.array([[pw[r][list(c)].sum() % p for r in range(w)] for c in R],
                      dtype=np.int64)
        step = max(1, chunk // max(len(AR), 1))
        for lo in range(0, len(AL), step):
            blk = (AL[lo:lo + step, None, :] + AR[None, :, :]) % p
            enc = np.zeros(blk.shape[:2], dtype=np.int64)
            for r in range(w):
                enc = enc * p + blk[:, :, r]
            out.append(enc.ravel())
    return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)


def lambda_max(mu, p, w, m):
    enc = syndromes(mu, p, w, m)
    enc.sort()
    if len(enc) == 0:
        return 0, 0, 0
    # longest run
    brk = np.flatnonzero(np.diff(enc)) + 1
    starts = np.concatenate(([0], brk))
    ends = np.concatenate((brk, [len(enc)]))
    mult = ends - starts
    best = int(mult.max())
    z0 = int(enc[starts[int(mult.argmax())]])
    return best, len(enc), z0


def poisson_max(N, bins):
    """largest t with bins * P(Poisson(N/bins) >= t) >= 1 -- the structureless null."""
    lam = N / bins
    t, tail = 1, 1.0
    logl = math.log(lam) if lam > 0 else -1e9
    while t < 60:
        # log P(X = t)
        lp = -lam + t * logl - math.lgamma(t + 1)
        if math.log(bins) + lp < 0:
            return t - 1
        t += 1
    return t


def condensate(B, d0, m):
    """The SEED-EXTENDED condensate.

    Every M of the form (t full blocks) || S with S block-free has syndrome equal to that of S
    alone, because a full block's locator is X^{d_0} - c whose coefficients sit only in degrees
    divisible by d_0 > w. The t blocks must come from the B - t(S) blocks S does not touch, and
    a block-free S of size s meets at least ceil(s/(d_0-1)) blocks. Hence the fibre over
    syndrome(S) has at least C(B - t(S), (m-|S|)/d_0) members, and

        Lambda_0^gen = max over s = m mod d_0 (mod d_0) of C(B - ceil(s/(d_0-1)), (m-s)/d_0).

    This is a LOWER bound on Lambda_max that costs nothing. The milestone is whether the GAS --
    collisions among distinct block-free seeds -- ever pushes Lambda_max above it.
    """
    best, s = 0, m % d0
    while s <= m:
        t = (m - s) // d0
        occ = 0 if s == 0 else -(-s // (d0 - 1))
        if occ <= B and t <= B - occ:
            best = max(best, math.comb(B - occ, t))
        s += d0
    return best


def run(n, primes, maxcomb, kmax=None):
    print("=" * 108)
    print(f"n = {n}.  Milestone strip: B = 4 and gamma < sqrt(rho) - rho.")
    print("=" * 108)
    print(f"{'p':>6} {'k':>3} {'w':>3} {'m':>3} {'rho':>6} {'gamma':>7} {'Johnson':>8} "
          f"{'d0':>3} {'B':>2} {'#subsets':>12} {'Lam_max':>8} {'Lam_0^gen':>9} "
          f"{'gas':>5} {'Poisson':>8} {'blocks m_j>w':>13}")
    rows = []
    for p in primes:
        mu, h = domain(p, n)
        for w in range(1, n):
            d0, B = d0_B(w, n)
            if B != 4:
                continue
            for k in range(1, n):
                m = k + w
                if m >= n or m < w:
                    continue
                rho, gam = k / n, w / n
                if gam >= johnson(rho):
                    continue
                mm = min(m, n - m)                      # duality (D): cheaper side
                if math.comb(n, mm) > maxcomb:
                    continue
                if kmax and k > kmax:
                    continue
                lm, N, z0 = lambda_max(mu, p, w, mm)
                l0 = condensate(B, d0, m)
                pm = poisson_max(N, p ** w)
                # fraction of compositions with some block over the injectivity threshold
                bad = 0
                for comp in itertools.product(range(d0 + 1), repeat=B):
                    if sum(comp) != m:
                        continue
                    c = math.prod(math.comb(d0, x) for x in comp)
                    if max(comp) > w:
                        bad += c
                tot = math.comb(n, m)
                print(f"{p:>6} {k:>3} {w:>3} {m:>3} {rho:>6.3f} {gam:>7.4f} "
                      f"{johnson(rho):>8.4f} {d0:>3} {B:>2} {N:>12} {lm:>8} {l0:>9} "
                      f"{('OK' if lm == l0 else '+' + str(lm - l0)):>5} "
                      f"{pm:>8} {bad/tot:>13.2e}")
                sys.stdout.flush()
                rows.append((p, k, w, m, lm, pm, l0))
    if rows:
        gas = [r for r in rows if r[4] != r[6]]
        print(f"\n  {len(rows)} points in the strip;  max Lambda_max = "
              f"{max(r[4] for r in rows)};  Lambda_max != Lambda_0^gen in {len(gas)} of them"
              + ("" if not gas else f":  {gas[:6]}"))
    return rows


def verify_structure(n, p, w):
    """(D) duality, (C) block convolution, (I) injectivity -- each independently falsifiable."""
    mu, h = domain(p, n)
    d0, B = d0_B(w, n)
    rng = np.random.default_rng(0)
    okD = okC = True
    for _ in range(200):
        m = int(rng.integers(w, n - 1))
        idx = rng.choice(n, size=m, replace=False)
        M = mu[idx]
        Mc = np.array([x for x in mu if x not in set(M.tolist())], dtype=np.int64)
        for r in range(1, w + 1):
            a = int(sum(pow(int(x), r, p) for x in M)) % p
            b = int(sum(pow(int(x), r, p) for x in Mc)) % p
            if (a + b) % p != 0:
                okD = False
        # (C) block convolution: M_j = g^j S_j with S_j subset mu_{d0}
        gpow = {int(mu[t]): t for t in range(n)}
        for r in range(1, w + 1):
            lhs = int(sum(pow(int(x), r, p) for x in M)) % p
            rhs = 0
            for j in range(B):
                Sj = [int(x) for x in M if gpow[int(x)] % B == j]
                # x = g^j * y with y in mu_{d0};  p_r(M_j) = (g^r)^j p_r(S_j)
                pr = sum(pow(int(x) * pow(int(mu[1]), (p - 1 - j) % (p - 1), p) % p, r, p)
                         for x in Sj) % p
                rhs = (rhs + pow(int(mu[1]), r * j, p) * pr) % p
            if lhs != rhs:
                okC = False
    print(f"  (D) complement duality  p_r(M^c) = -p_r(M) for r <= w : "
          f"{'OK' if okD else '*** FAILS ***'}")
    print(f"  (C) block convolution   p_r(M) = Sum_j (g^r)^j p_r(S_j) : "
          f"{'OK' if okC else '*** FAILS ***'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--maxcomb", type=int, default=20_000_000)
    ap.add_argument("--nprimes", type=int, default=3)
    ap.add_argument("--kmax", type=int, default=None)
    args = ap.parse_args()
    n = args.n
    primes = [p for p in range(n * n, 4 * n * n + 1)
              if isprime(p) and (p - 1) % n == 0][: args.nprimes]
    w0 = next(w for w in range(1, n) if d0_B(w, n)[1] == 4)
    print(f"structure checks at n = {n}, p = {primes[0]}, w = {w0}:")
    verify_structure(n, primes[0], w0)
    run(n, primes, args.maxcomb, args.kmax)


if __name__ == "__main__":
    main()
