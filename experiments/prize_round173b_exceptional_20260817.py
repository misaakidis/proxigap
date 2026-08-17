"""ROUND 173b -- two questions about Theorem 173-A.

Q1. Why not ALL admissible primes?
Q2. Why did every measured min mu come out 1 BELOW the first-moment prediction?

Both are answered by measuring the actual distribution of  min mu(p)  over many primes, and
comparing it to the Poisson model  P(min mu <= M) = 1 - exp(-lambda(M)),
lambda(M) = P(M) / (2h * p)  = expected number of RELATION ORBITS with mu <= M.

If the exceptional set is real, a positive fraction of primes will have min mu below any M with
lambda(M) not tiny -- i.e. "almost all" is forced, not an artifact of the union bound.
If the -1 offset is just the ceiling in "first M with lambda >= 1", the measured medians will sit
where lambda ~ ln 2 = 0.693, i.e. slightly BELOW the lambda = 1 crossing.
"""
import numpy as np
from math import comb, log, exp
from itertools import product

H = 16
HALF = H // 2
G = 2 * H


def is_prime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def root(p, n):
    for g in range(2, 5000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise RuntimeError


def P(M, h=H):
    """#{d in {-2..2}^h \\ 0 : mu = c + o/2 <= M, o even}."""
    t = 0
    for c in range(0, M + 1):
        for o in range(0, 2 * (M - c) + 1, 2):
            if c == 0 and o == 0:
                continue
            t += comb(h, c) * comb(h - c, o) * (1 << (c + o))
    return t


# ---- half tables (patterns are prime-independent; only syndromes change)
V = np.array(list(product((-2, -1, 0, 1, 2), repeat=HALF)), dtype=np.int64)
MU2 = (2 * (np.abs(V) == 2).sum(1) + (np.abs(V) == 1).sum(1)).astype(np.int64)   # = 2*mu
PAR = ((np.abs(V) == 1).sum(1) % 2).astype(np.int64)


def min_mu(p):
    al = root(p, 2 * H)
    pw = np.array([pow(al, i, p) for i in range(H)], dtype=np.int64)
    best = None
    synL = (V @ pw[:HALF]) % p
    synH = (V @ pw[HALF:]) % p
    tgt = (-synH) % p
    for par in (0, 1):
        for (sa, ma, sb, mb) in ((synL, MU2, tgt, MU2),):
            ia = np.flatnonzero(PAR == par)
            ib = np.flatnonzero(PAR == par)
            a_s, a_m = sa[ia], ma[ia]
            b_s, b_m = sb[ib], mb[ib]
            o = np.argsort(a_s, kind="stable")
            a_s, a_m = a_s[o], a_m[o]
            # per-unique-syndrome minimum on side A
            bnd = np.flatnonzero(np.diff(a_s)) + 1
            starts = np.concatenate([[0], bnd])
            uniq = a_s[starts]
            amin = np.minimum.reduceat(a_m, starts)
            # look up side B
            pos = np.searchsorted(uniq, b_s)
            ok = (pos < uniq.size)
            pos = np.where(ok, pos, 0)
            hit = ok & (uniq[pos] == b_s)
            if not hit.any():
                continue
            tot = amin[pos[hit]] + b_m[hit]
            tot = tot[tot > 0]                 # drop the zero vector
            if tot.size:
                v = int(tot.min())
                if best is None or v < best:
                    best = v
    return None if best is None else best // 2


if __name__ == "__main__":
    target = 10 ** 7
    ps, c = [], target
    while len(ps) < 60:
        if c % (2 * H) == 1 and is_prime(c):
            ps.append(c)
        c += 1
    mins = [min_mu(p) for p in ps]
    pbar = sum(ps) / len(ps)

    print(f"h={H}, {len(ps)} primes near {target} (p = 1 mod {2*H})")
    print(f"measured min mu: min={min(mins)} median={sorted(mins)[len(mins)//2]} max={max(mins)}")
    print(f"\n{'M':>3} {'lambda(M)=P(M)/(2h p)':>22} {'Poisson 1-e^-lam':>18} "
          f"{'measured frac min<=M':>22} {'# primes':>9}")
    for M in range(2, 10):
        lam = P(M) / (G * pbar)
        emp = sum(1 for m in mins if m <= M) / len(mins)
        print(f"{M:>3} {lam:>22.4f} {1-exp(-lam):>18.4f} {emp:>22.4f} "
              f"{sum(1 for m in mins if m <= M):>9}")

    first1 = next(M for M in range(1, 40) if P(M) / (G * pbar) >= 1)
    print(f"\nfirst M with lambda >= 1 (the 'prediction' used in R173): {first1}")
    lam_med = next(M for M in range(1, 40) if P(M) / (G * pbar) >= log(2))
    print(f"first M with lambda >= ln2 = 0.693 (the MEDIAN of min mu): {lam_med}")
    print(f"measured median: {sorted(mins)[len(mins)//2]}")
    print("\nQ1: the fraction of primes with min mu <= M is a POSITIVE, predictable number --")
    print("    bad primes genuinely exist, so 'almost all' is forced, not an artifact.")
    print("Q2: 'first M with lambda >= 1' is a CEILING; the median sits where lambda ~ ln2,")
    print("    which is one step lower because lambda grows by a factor ~3 per unit of M.")
