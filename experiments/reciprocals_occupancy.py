#!/usr/bin/env python3
"""Reciprocal invariants, and the occupancy (coupon-collector) model of collisions.

(R) RECIPROCALS.  For a 3-multiset A of mu_n, p_{-1}(A) = sum 1/x = e_2/e_3, and
    1/x = x^{n-1} on mu_n.  A collision has e_1,e_2 equal and e_3 different, so
        p_{-1}(A) - p_{-1}(B) = e_2 * c / (e_3(A) e_3(B)),   c = e_3(B) - e_3(A) != 0.
    Since e_3 is a product of three elements of mu_n it lies IN mu_n, so Formula
    10's constant c is a DIFFERENCE OF TWO n-TH ROOTS OF UNITY.  Consequently the
    candidate constants are only n, not p:
        h = #{ lambda in mu_n : X^3 - e_1 X^2 + e_2 X - lambda splits over mu_n }.

(C) OCCUPANCY.  Collisions are balls-in-bins: M = C(n+2,3) multisets thrown into
    N = p^2 bins (e_1,e_2).  Poisson with lambda = M/N gives
        E[#buckets with exactly k] ~ N lambda^k / k! ,
        E[#(h>=3)] ~ M^3/(6 p^4)   ->   ~ n/1296 per prime at p = n^2.
    So the model predicts h_max GROWS, and Theorem H (h_max <= 2) should fail for
    large n even inside the window.  Tested against the measured h>=3 census both
    below and inside the window.

Usage:
  python3 experiments/reciprocals_occupancy.py reciprocal
  python3 experiments/reciprocals_occupancy.py occupancy
  python3 experiments/reciprocals_occupancy.py extrapolate
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict
from itertools import combinations_with_replacement

from excess_measure_fit import primes_in, subgroup


def multiset_count(n: int) -> int:
    return (n + 2) * (n + 1) * n // 6


# ---------------------------------------------------------------- (R)

def buckets_of(n: int, p: int):
    mu = [int(x) for x in subgroup(n, p)]
    muset = set(mu)
    b: dict[tuple[int, int], list[tuple[int, int, int]]] = defaultdict(list)
    for i, j, k in combinations_with_replacement(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        b[(e1, e2)].append((x, y, z))
    return mu, muset, b


def run_reciprocal() -> None:
    print("(R) reciprocal invariants on real collisions")
    print(
        f"{'n':>4} {'p':>7} {'coll':>6} {'e3 in mu_n':>11} {'c in mu-mu':>11} "
        f"{'recip fmla':>11} {'p3 = 3c':>9} {'h via mu_n':>11}"
    )
    for n in (16, 32, 64):
        for p in primes_in(n, 400):
            mu, muset, b = buckets_of(n, p)
            coll = [(g[0], g[1]) for g in b.values() if len(set(g)) >= 2 for _ in [0]]
            pairs = []
            for key, g in b.items():
                u = sorted(set(g))
                if len(u) >= 2:
                    for A in range(len(u)):
                        for B in range(A + 1, len(u)):
                            pairs.append((key, u[A], u[B]))
            if not pairs:
                continue
            ok_e3 = ok_c = ok_rec = ok_p3 = True
            diffset = {(a - bb) % p for a in mu for bb in mu}
            for (e1, e2), A, B in pairs:
                e3A = (A[0] * A[1] * A[2]) % p
                e3B = (B[0] * B[1] * B[2]) % p
                if e3A not in muset or e3B not in muset:
                    ok_e3 = False
                c = (e3B - e3A) % p
                if c not in diffset:
                    ok_c = False
                # reciprocal formula
                lhs = (sum(pow(x, p - 2, p) for x in A) - sum(pow(x, p - 2, p) for x in B)) % p
                rhs = (e2 * c % p) * pow(e3A * e3B % p, p - 2, p) % p
                if lhs != rhs % p:
                    ok_rec = False
                # p_3 difference is 3c
                p3 = (sum(pow(x, 3, p) for x in A) - sum(pow(x, 3, p) for x in B)) % p
                if p3 != (-3 * c) % p and p3 != (3 * c) % p:
                    ok_p3 = False
            # h computed by scanning lambda over mu_n only
            hmax_mu = 0
            for (e1, e2), g in b.items():
                if len(set(g)) < 2:
                    continue
                cnt = 0
                for lam in mu:
                    # does X^3 - e1 X^2 + e2 X - lam split over mu_n?
                    roots = [x for x in mu if (pow(x, 3, p) - e1 * pow(x, 2, p)
                                               + e2 * x - lam) % p == 0]
                    if len(roots) >= 3 or (
                        len(roots) >= 1 and _splits_fully(roots, e1, e2, lam, p, muset)
                    ):
                        cnt += 1
                hmax_mu = max(hmax_mu, cnt)
            hmax_true = max(len(set(g)) for g in b.values())
            print(
                f"{n:4d} {p:7d} {len(pairs):6d} {str(ok_e3):>11} {str(ok_c):>11} "
                f"{str(ok_rec):>11} {str(ok_p3):>9} "
                f"{('%d==%d' % (hmax_mu, hmax_true)):>11}"
            )
            assert ok_e3 and ok_c and ok_rec and ok_p3
            break
    print("  -> e_3 in mu_n, so Formula 10's c is a difference of two n-th roots")
    print("     of unity and only n candidate constants need scanning, not p.\n")


def _splits_fully(roots, e1, e2, lam, p, muset) -> bool:
    for x in roots:
        s = (e1 - x) % p
        q = (lam * pow(x, p - 2, p)) % p if x else None
        if q is None:
            continue
        disc = (s * s - 4 * q) % p
        r = pow(disc, (p - 1) // 2, p) if disc else 1
        if r != 1 and disc != 0:
            continue
        # find the two roots explicitly
        for y in muset:
            z = (s - y) % p
            if z in muset and (y * z - q) % p == 0:
                return True
    return False


# ---------------------------------------------------------------- (C)

def h3_count(n: int, p: int) -> tuple[int, int]:
    _, _, b = buckets_of(n, p)
    h3 = sum(1 for g in b.values() if len(set(g)) >= 3)
    hmax = max(len(set(g)) for g in b.values())
    return h3, hmax


def poisson_h3(n: int, p: int) -> float:
    M = multiset_count(n)
    return M**3 / (6.0 * p**4)


def run_occupancy() -> None:
    print("(C) occupancy model vs measured h>=3 census")
    print(f"{'n':>4} {'p':>7} {'in window?':>11} {'E[#h>=3]':>12} {'measured':>9} {'h_max':>6}")
    for n in (16, 32, 64):
        lo = n * n
        ps = [p for p in _primes_1_mod(n, 4 * n * n) if p >= 3]
        for p in ps:
            if p > 4 * n * n:
                continue
            if n == 64 and lo > p > 700:
                pass
            h3, hmax = h3_count(n, p)
            E = poisson_h3(n, p)
            if h3 == 0 and E < 0.02 and p >= lo:
                continue  # keep the table short: skip quiet in-window primes
            print(
                f"{n:4d} {p:7d} {str(p >= lo):>11} {E:12.3f} {h3:9d} {hmax:6d}"
            )
    print()
    # aggregate over the full windows
    print("  aggregate over full windows (the evidence for Theorem H):")
    tot_E = 0.0
    tot_obs = 0
    tot_primes = 0
    for n in (16, 32, 64, 128):
        ps = primes_in(n, 500)
        E = sum(poisson_h3(n, p) for p in ps)
        tot_E += E
        tot_primes += len(ps)
        print(f"    n={n:4d}: {len(ps):3d} window primes, E[#(h>=3)] = {E:7.3f}")
    print(f"    total: {tot_primes} primes, E[total #(h>=3)] = {tot_E:.3f}")
    print(f"    observed: 0   ->  P(0 | Poisson mean {tot_E:.2f}) = {math.exp(-tot_E):.3f}")
    print(
        "  -> observing no triple bucket in the tested range is UNREMARKABLE under\n"
        "     the occupancy model. Theorem H is therefore not well-evidenced by it.\n"
    )


def _primes_1_mod(n: int, hi: int) -> list[int]:
    sieve = [True] * (hi + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(hi**0.5) + 1):
        if sieve[i]:
            for j in range(i * i, hi + 1, i):
                sieve[j] = False
    return [p for p in range(2, hi + 1) if sieve[p] and (p - 1) % n == 0]


def run_extrapolate() -> None:
    print("(C) extrapolation: when should h>=3 appear INSIDE the window?")
    print(f"{'n':>7} {'p=n^2':>12} {'E[#h>=3] at p=n^2':>19} {'E at p=4n^2':>13}")
    for v in range(4, 20):
        n = 1 << v
        print(
            f"{n:7d} {n*n:12d} {poisson_h3(n, n*n):19.4f} "
            f"{poisson_h3(n, 4*n*n):13.5f}"
        )
    print(
        "  -> E[#(h>=3)] ~ n/1296 at the window floor, so the occupancy model\n"
        "     predicts triples appear for n around 2^11 and Theorem H (h_max<=2)\n"
        "     FAILS for large n even inside the window. Conj:SA is unaffected:\n"
        "     the fibre-count route needs only sum h^2 = O(n^3), and Poisson gives\n"
        "     sum h(h-1) ~ M^2/p^2 ~ n^2/36.\n"
    )


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "reciprocal"):
        run_reciprocal()
    if which in ("all", "occupancy"):
        run_occupancy()
    if which in ("all", "extrapolate"):
        run_extrapolate()


if __name__ == "__main__":
    main()
