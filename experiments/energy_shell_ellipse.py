#!/usr/bin/env python3
"""The energy shell as a circle: the definite-form identity and what it proves.

Exact identity (any commutative ring, 3 elements x1,x2,x3):

    (3x_k - e1)^2 + 3(x_i - x_j)^2  =  4(e1^2 - 3e2)  =  2 * sum_{i<j}(x_i-x_j)^2

so with X_k = 3x_k - e1 and m = 4(e1^2 - 3e2):
  * (X_k, x_i - x_j) is a representation of m by the form X^2 + 3Y^2, one per k;
  * sum_k X_k = 0 and sum_k X_k^2 = 3m/2, i.e. the configuration lies on the
    circle (plane sum X = 0) cap (sphere sum X^2 = 3m/2);
  * m = 6 I with I the moment of inertia about the centre of mass.

Over Z (or any ordered field) m >= 0 by Newton/AM-GM, the form is POSITIVE
DEFINITE, and the divisor bound gives O(m^eps) representations, hence
O(N^eps) triples per (e1,e2) and R_3 = O(N^{3+eps}) -- Conj:SA's shape,
unconditionally, in the archimedean model.

Over F_p positivity is gone: the shell is a 1-dimensional torus with
p - chi(-3) points, split iff p = 1 mod 3.

Usage:
  python3 experiments/energy_shell_ellipse.py            # all sections
  python3 experiments/energy_shell_ellipse.py identity
  python3 experiments/energy_shell_ellipse.py interval
  python3 experiments/energy_shell_ellipse.py shell
  python3 experiments/energy_shell_ellipse.py mod3
"""
from __future__ import annotations

import math
import random
import sys
from collections import defaultdict
from itertools import combinations

from excess_measure_fit import R3_excess, primes_in, subgroup


def sym(x1: int, x2: int, x3: int) -> tuple[int, int, int]:
    e1 = x1 + x2 + x3
    e2 = x1 * x2 + x1 * x3 + x2 * x3
    p2 = x1 * x1 + x2 * x2 + x3 * x3
    return e1, e2, p2


def verify_identity(trials: int = 20000, seed: int = 0) -> None:
    """(3x_k - e1)^2 + 3(x_i - x_j)^2 = 4(e1^2 - 3e2), over Z and mod p."""
    random.seed(seed)
    bad = 0
    for _ in range(trials):
        x = [random.randint(-10**6, 10**6) for _ in range(3)]
        e1, e2, p2 = sym(*x)
        m = 4 * (e1 * e1 - 3 * e2)
        # three representations, one per distinguished element
        for k in range(3):
            i, j = [t for t in range(3) if t != k]
            lhs = (3 * x[k] - e1) ** 2 + 3 * (x[i] - x[j]) ** 2
            if lhs != m:
                bad += 1
        # m = 2 * sum of squared gaps = 6 * (moment of inertia about CoM) * 1
        gaps = 2 * sum((x[a] - x[b]) ** 2 for a, b in combinations(range(3), 2))
        if gaps != m:
            bad += 1
        # shell: sum X = 0 and sum X^2 = 3m/2
        X = [3 * v - e1 for v in x]
        if sum(X) != 0 or 2 * sum(v * v for v in X) != 3 * m:
            bad += 1
        # m = 6I with I = p2 - e1^2/3, i.e. 3m = 18 p2 - 6 e1^2
        if 3 * m != 6 * (3 * p2 - e1 * e1):
            bad += 1
    print(f"identity over Z: {trials} random triples, failures={bad}")
    assert bad == 0

    # same identity mod p on mu_n
    for n, p in [(16, 337), (32, 1217), (64, 4481)]:
        mu = [int(v) for v in subgroup(n, p)]
        fails = 0
        for _ in range(2000):
            x = [random.choice(mu) for _ in range(3)]
            e1, e2, _ = sym(*x)
            m = 4 * (e1 * e1 - 3 * e2) % p
            for k in range(3):
                i, j = [t for t in range(3) if t != k]
                lhs = ((3 * x[k] - e1) ** 2 + 3 * (x[i] - x[j]) ** 2) % p
                if lhs != m:
                    fails += 1
        print(f"  mod p (n={n}, p={p}): failures={fails}")
        assert fails == 0


def reps_X2_3Y2(m: int) -> list[tuple[int, int]]:
    """All (X, Y) in Z^2 with X^2 + 3Y^2 = m."""
    if m < 0:
        return []
    out = []
    ymax = int(math.isqrt(m // 3)) if m >= 3 else 0
    for y in range(-ymax, ymax + 1):
        r = m - 3 * y * y
        if r < 0:
            continue
        x = math.isqrt(r)
        if x * x == r:
            out.append((x, y))
            if x:
                out.append((-x, y))
    return out


def interval_census(N: int) -> dict:
    """Over the interval [1,N]: fibre sizes, R_3, and the divisor-bound cap."""
    buckets: dict[tuple[int, int], list[tuple[int, int, int]]] = defaultdict(list)
    for t in combinations(range(1, N + 1), 3):
        e1, e2, _ = sym(*t)
        buckets[(e1, e2)].append(t)

    h_max = max(len(v) for v in buckets.values())
    # R_3 over ORDERED triples with repeats allowed would need multisets; the
    # distinct-element part is what the shell argument controls.
    r3_distinct = sum((6 * len(v)) ** 2 for v in buckets.values())

    # verify 3h <= #distinct signed X with a representation of m
    cap_ok = True
    worst = None
    max_reps = 0
    for (e1, e2), trips in buckets.items():
        h = len(trips)
        m = 4 * (e1 * e1 - 3 * e2)
        assert m >= 0, (e1, e2, m)
        xs = {X for X, _ in reps_X2_3Y2(m)}
        max_reps = max(max_reps, len(xs))
        if 3 * h > len(xs):
            cap_ok = False
            worst = ((e1, e2), h, len(xs))
    return dict(
        N=N,
        buckets=len(buckets),
        h_max=h_max,
        r3_distinct=r3_distinct,
        r3_over_N3=r3_distinct / N**3,
        cap_ok=cap_ok,
        worst=worst,
        max_distinct_X=max_reps,
    )


def run_interval() -> None:
    print("interval census (archimedean model):")
    print(
        f"{'N':>5} {'h_max':>6} {'R3d/N^3':>9} {'/(N^3 lnN)':>11} "
        f"{'maxX':>6} {'3h<=#X':>7}"
    )
    for N in (20, 30, 40, 60, 80, 100, 140):
        r = interval_census(N)
        print(
            f"{r['N']:5d} {r['h_max']:6d} {r['r3_over_N3']:9.3f} "
            f"{r['r3_over_N3']/math.log(N):11.3f} "
            f"{r['max_distinct_X']:6d} {str(r['cap_ok']):>7}"
        )
        assert r["cap_ok"], r["worst"]
    print(
        "  -> R_3 on an interval is ~ C N^3 log N (C ~ 2.1): the archimedean\n"
        "     model proves Conj:SA's SHAPE up to one log, and its fibres h_max\n"
        "     GROW, unlike the subgroup window where h_max = 2."
    )


def shell_size(m: int, p: int) -> int:
    """#{(X,Y) in F_p^2 : X^2 + 3Y^2 = m}."""
    sq = defaultdict(int)
    for t in range(p):
        sq[t * t % p] += 1
    tot = 0
    for y in range(p):
        tot += sq[(m - 3 * y * y) % p]
    return tot


def run_shell() -> None:
    """The mod-p shell is a torus of order p - chi(-3): no smallness."""
    print("mod-p shell size vs p (theory: p - chi(-3), chi(-3)=+1 iff p=1 mod 3):")
    for p in (337, 353, 401, 1217, 1249):
        chi = 1 if p % 3 == 1 else -1
        for m in (1, 5, 7):
            sz = shell_size(m % p, p)
            print(
                f"  p={p:5d} (p mod 3={p%3}) m={m}: |shell|={sz:5d} "
                f"p-chi={p - chi:5d} match={sz == p - chi}"
            )
        print(
            f"    -> archimedean cap would be O(m^eps); here it is ~p = "
            f"{p}, i.e. the whole curve"
        )


def run_mod3() -> None:
    """Does the split/non-split shell type correlate with Exc?"""
    print("Exc vs p mod 3 on full windows:")
    for n in (16, 32):
        rows = []
        for p in primes_in(n, 500):
            exc = R3_excess(n, p)
            rows.append((p, p % 3, exc))
        hot1 = [e for _, r, e in rows if r == 1 and e > 0]
        hot2 = [e for _, r, e in rows if r == 2 and e > 0]
        all1 = [e for _, r, e in rows if r == 1]
        all2 = [e for _, r, e in rows if r == 2]
        print(
            f"  n={n}: p=1 mod 3: {len(hot1)}/{len(all1)} hot, "
            f"max Exc={max(all1, default=0)}"
        )
        print(
            f"        p=2 mod 3: {len(hot2)}/{len(all2)} hot, "
            f"max Exc={max(all2, default=0)}"
        )
        for p, r, e in rows:
            if e:
                print(f"        hot p={p} (p mod 3={r}) Exc={e}")


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "identity"):
        verify_identity()
        print()
    if which in ("all", "interval"):
        run_interval()
        print()
    if which in ("all", "shell"):
        run_shell()
        print()
    if which in ("all", "mod3"):
        run_mod3()


if __name__ == "__main__":
    main()
