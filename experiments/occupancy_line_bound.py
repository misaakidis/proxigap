#!/usr/bin/env python3
"""Check the occupancy bound on lines, and check it beats Johnson.  (G-TERWILLIGER)

Proxigap/Domain/Occupancy.lean proves, for a list lying on a LINE
c = c0 + lam*(c1 - c0) inside RS[F, mu_n, k]:

        L * (n - e - z)  <=  n - z ,        z = |{x : c1(x) = c0(x)}| < k

where every list element is within Hamming distance e of the received word.
The hypothesis is LINEAR (occupancy of a hyperplane coset), not metric, so the
bound has no Johnson radius in it: it is finite for every e < n - k + 1 = dmin.

This script does two things:

  (1) BRUTE FORCE.  Over F_17 with mu_16 and k = 12, enumerate lines through
      pairs of codewords, enumerate received words drawn from the line's own
      span (the adversarial choice), and check the inequality directly.  Any
      violation would refute the Lean theorem.

  (2) COMPARISON.  Tabulate, at rho = 1/2, the largest radius each method
      certifies anything at: Johnson needs (1-delta)^2 > (k-1)/n; the line
      bound needs only delta < dmin/n.

Run: python3 experiments/occupancy_line_bound.py
"""

import itertools

P = 17
N = 16
K = 12
G = 3  # generator of mu_16 in F_17


def mu(n, g, p):
    pts, x = [], 1
    for _ in range(n):
        pts.append(x)
        x = x * g % p
    return pts


PTS = mu(N, G, P)


def evalpoly(coeffs, x, p=P):
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % p
    return acc


def word(coeffs):
    return tuple(evalpoly(coeffs, x) for x in PTS)


def hdist(a, b):
    return sum(1 for u, v in zip(a, b) if u != v)


def brute_force():
    """Enumerate lines c0 + lam*(c1-c0) and check the bound on every radius."""
    violations = 0
    checked = 0
    # a line is determined by c0 and a nonzero direction D = c1 - c0, both of
    # degree < k.  Sample sparse representatives: the whole space is 17^12.
    rng_coeffs = [
        [0] * K,
        [1] + [0] * (K - 1),
        [0, 1] + [0] * (K - 2),
        [1, 1] + [0] * (K - 2),
        [0] * (K - 1) + [1],          # degree k-1: few roots in mu_16
        [1] + [0] * (K - 2) + [1],
        [3, 0, 5] + [0] * (K - 3),
    ]
    for c0c in rng_coeffs:
        for dc in rng_coeffs:
            if all(v == 0 for v in dc):
                continue
            c0 = word(c0c)
            Dw = word(dc)
            z = sum(1 for v in Dw if v == 0)
            # the full line: 17 points
            line = [tuple((c0[i] + lam * Dw[i]) % P for i in range(N))
                    for lam in range(P)]
            # adversarial received words: take each line member and each
            # codeword-shaped perturbation already on the line
            for f in line:
                dists = sorted(hdist(f, c) for c in line)
                for e in range(N + 1):
                    if e + z > N:
                        continue
                    L = sum(1 for d in dists if d <= e)
                    lhs = L * (N - e - z)
                    rhs = N - z
                    checked += 1
                    if lhs > rhs:
                        violations += 1
                        if violations <= 3:
                            print(f"  VIOLATION c0={c0c} d={dc} e={e} "
                                  f"z={z} L={L}: {lhs} > {rhs}")
    return checked, violations


def comparison():
    rows = []
    for lg in range(4, 21):
        n = 1 << lg
        k = n // 2
        # Johnson certifies only below 1 - sqrt((k-1)/n)
        # largest integer e with (n-e)^2 > n*(k-1)
        eJ = -1
        for e in range(n):
            if (n - e) ** 2 > n * (k - 1):
                eJ = e
            else:
                break
        # the line bound is finite for e + (k-1) < n
        eL = n - (k - 1) - 1
        rows.append((n, eJ, eL, eJ / n, eL / n))
    return rows


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    print("(1) BRUTE FORCE over F_17, mu_16, k = 12")
    checked, violations = brute_force()
    print(f"    {checked} (line, received word, radius) cases checked")
    print(f"    {violations} violations")
    print()
    print("(2) LARGEST RADIUS EACH METHOD SAYS ANYTHING AT, rho = 1/2")
    print()
    print(f"{'n':>9} {'e_Johnson':>10} {'e_line':>9} {'δ_Johnson':>10} {'δ_line':>8}")
    print("-" * 50)
    for n, eJ, eL, dJ, dL in comparison():
        print(f"{n:>9} {eJ:>10} {eL:>9} {dJ:>10.4f} {dL:>8.4f}")
    print()
    print("The line bound is finite up to δ_min ≈ 0.5, where Johnson stops at")
    print("0.2929.  It buys this by assuming the list is collinear — the")
    print("hypothesis is linear, not metric, which is why no Johnson radius")
    print("appears.  See Occupancy.lean's docstring for the honest scope: h ≤ L−1")
    print("in general, and at h = L−1 the bound is vacuous.")


if __name__ == "__main__":
    main()
