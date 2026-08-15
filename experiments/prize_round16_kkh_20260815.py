#!/usr/bin/env python3
"""PRIZE ROUND 16 -- instantiating the KKH near-capacity construction at the
prize's own parameters, and checking it exactly at small cells.

The construction is Krachun-Kazanin-Haboeck (ePrint 2026/782), Appendix A --
the "quotienting" proof, which needs no additive combinatorics and no
resultant/Linnik hypothesis, only a counting lemma over z in F_p.

  D = mu_n subset F_p^*   (smooth domain, p = 1 mod n)
  m | n a power of two, s = n/m, G = mu_s = { x^m : x in D }
  r an integer, C = RS[F_p, D, k]  (polynomials of degree < k)

  for S subset G, |S| = r:  v_S(Y) = prod_{y in S}(Y - y),  w_S(Y) = Y^r - v_S(Y)
  pick zeta not in G;      q_S(x) := (w_S(x^m) - w_S(zeta)) / (x^m - zeta)
                                     -- a polynomial of degree <= (r-2)m

  u_0(x) := x^{rm} / (x^m - zeta),   u_1(x) := 1 / (x^m - zeta)

  Then for lambda_S := -w_S(zeta):  u_0 + lambda_S u_1 - q_S = v_S(x^m)/(x^m - zeta),
  which vanishes on the r cosets of mu_m indexed by S -- so u_0 + lambda_S u_1
  agrees with the codeword q_S on rm points, i.e. is (S,delta)-close at
  t = n - rm.  And u_1 agrees with no codeword on more than (k-1) + m points,
  so u_1 is NOT close: every one of these slopes is MCA-bad (nothing to
  jointly explain).

  #bad slopes = #distinct lambda_S  ->  up to C(s,r).

Feasibility at a given (n,k):  q_S must lie in C, i.e. (r-2)m <= k-1, so the
largest usable r is r = floor((k-1)/m) + 2, and the attack's surplus is
sigma = rm - k = m when m | k.  So the KKH family reaches surplus exactly m
for every power of two m | k, with C(n/m, k/m + 1) slopes.

Run:  python3 experiments/prize_round16_kkh_20260815.py
"""

import itertools
import sys
import functools
from math import comb, lgamma, log2

print = functools.partial(print, flush=True)

sys.path.insert(0, "experiments")
from prize_round15_20260815 import Cell, left_nullspace, normalise_dir  # noqa: E402

LOG2E = 1.4426950408889634


def lg_binom(n, k):
    if k < 0 or k > n:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E


# --------------------------------------------------------------- the construction


def kkh_pair(cell, m, r, zeta):
    """(u0, u1) of the KKH Appendix-A construction, as vectors on mu_n."""
    q = cell.q
    u0, u1 = [], []
    for x in cell.dom:
        den = (pow(x, m, q) - zeta) % q
        assert den != 0, "zeta must not be an m-th power of a domain point"
        inv = pow(den, q - 2, q)
        u0.append(pow(x, r * m, q) * inv % q)
        u1.append(inv)
    return u0, u1


def predicted_slopes(cell, m, r, zeta):
    """The distinct lambda_S = -w_S(zeta) = v_S(zeta) - zeta^r over |S| = r."""
    q = cell.q
    s = cell.n // m
    G = sorted({pow(x, m, q) for x in cell.dom})
    assert len(G) == s, (len(G), s)
    vals = set()
    for S in itertools.combinations(G, r):
        v = 1
        for y in S:
            v = v * ((zeta - y) % q) % q
        vals.add((v - pow(zeta, r, q)) % q)
    return vals, G


def bad_slopes_at_size_t(cell, M):
    """Directions witnessed by a T of size exactly t with dim W(T) = 1.

    A lower bound on B (a T of size t with dim W(T) = 1 is a legitimate MCA
    witness), which is all this round needs: it is showing B is LARGE.
    """
    q, n, t = cell.q, cell.n, cell.t
    bad = set()
    for T in itertools.combinations(range(n), t):
        comp = [c for c in range(n) if c not in set(T)]
        sub = [[row[c] for c in comp] for row in M]
        ns = left_nullspace(sub, q)
        if len(ns) == 1:
            u = ns[0]
            bad.add(normalise_dir(u[-2] % q, u[-1] % q, q))
    return bad


def run_cell(p, n, k, m, r, label):
    """Exact check: build the KKH pair, count B with the round-15 engine."""
    t = n - r * m
    sigma = n - k - t
    cell = Cell(q=p, n=n, k=k, s=sigma)
    assert cell.t == t, (cell.t, t)
    G = {pow(x, m, p) for x in cell.dom}
    zeta = next(z for z in range(2, p) if z not in G)
    u0, u1 = kkh_pair(cell, m, r, zeta)
    vals, _ = predicted_slopes(cell, m, r, zeta)

    M = cell.extension(u0, u1)
    B = len(bad_slopes_at_size_t(cell, M))

    floor = comb(n, t) * p ** (1 - sigma)
    print(f"  {label}")
    print(f"    p={p} n={n} k={k} (deg<{k}) m={m} s={n//m} r={r} "
          f"t={t} surplus={sigma} zeta={zeta}")
    print(f"    C(s,r) = C({n//m},{r}) = {comb(n//m, r)};  distinct lambda_S = "
          f"{len(vals)};  measured B = {B}   (q+1 = {p+1})")
    print(f"    entropy floor q*mu = {floor:.4g};   B/floor = {B/floor:.4g}")
    print(f"    eps_mca >= B/q = 2^{log2(B/p):.1f}"
          if B else "    B = 0")
    return B, len(vals), floor, cell


def main():
    print("PRIZE ROUND 16 -- the KKH near-capacity construction, checked exactly")
    print()
    print("A. small-cell verification (exhaustive shortening-lattice engine)")
    ok = True
    # p = 1 mod n in every cell; q_S degree (r-2)m <= k-1 in every cell.
    cells = [
        # p,      n,  k, m, r, label
        (65537,  16,  6, 2, 4, "n=16 k=6 m=2 s=8 r=4   (t=8, surplus 2)"),
        (65537,  16, 10, 2, 6, "n=16 k=10 m=2 s=8 r=6  (t=4, surplus 2)"),
        (12289,  16,  6, 4, 3, "n=16 k=6 m=4 s=4 r=3   (t=4, surplus 6)"),
        (40961,  32, 26, 2, 14, "n=32 k=26 m=2 s=16 r=14 (t=4, surplus 2)"),
    ]
    for p, n, k, m, r, label in cells:
        assert (p - 1) % n == 0, f"need p = 1 mod n: {p} {n}"
        assert (r - 2) * m <= k - 1, f"q_S must lie in C: {(r-2)*m} > {k-1}"
        B, nvals, floor, cell = run_cell(p, n, k, m, r, label)
        # the construction predicts every distinct lambda_S is a bad slope
        if B < nvals:
            print(f"    MISMATCH: measured B={B} < predicted {nvals}")
            ok = False
        else:
            print(f"    OK: B >= #distinct lambda_S ({B} >= {nvals})")
        print()
    print(f"small-cell verification: {'ALL PASS' if ok else 'FAILURE'}")
    print()

    print("B. the same family at the prize instance (n = 2^20, b = 255)")
    print("   surplus reachable = m, count = C(n/m, k/m + 1) / 2 "
          "(Lemma 3 of KKH App. A)")
    print()
    n, b = 2 ** 20, 255
    banked = {"1/2": (n // 2, 4113, 520175), "1/4": (n // 4, 3358, 783074),
              "1/8": (n // 8, 2261, 915243), "1/16": (n // 16, 1409, 981631)}
    print("{:>5} {:>8} {:>7} {:>8} {:>7} {:>6} {:>7} {:>11} {:>11} {:>8}".format(
        "rate", "k", "s*", "t*", "m", "s=n/m", "r", "log2 C(s,r)",
        "log2 eps_mca", "verdict"))
    def attack(k, m):
        """(t_att, s, r, log2 C(s,r), log2 eps) for the surplus-m attack."""
        s = n // m
        r = (k - 1) // m + 2
        t_att = n - r * m
        lgC = lg_binom(s, r)
        cap = b - log2((r - 1) * m)  # Lemma 3: (1/2) min(C(s,r), p/((r-1)m))
        return t_att, s, r, lgC, min(lgC, cap) - 1 - b

    for rate, (k, s_star, t_star) in banked.items():
        m = 1
        while m < s_star:  # smallest power of two m >= s*: radius t = n-k-m <= t*
            m *= 2
        t_att, s, r, lgC, lg_eps = attack(k, m)
        assert n - k - t_att == m and t_att <= t_star
        verdict = "REFUTED" if lg_eps > -128 else "survives"
        print("{:>5} {:>8} {:>7} {:>8} {:>7} {:>6} {:>7} {:>11.1f} {:>11.1f} "
              "{:>8}".format(rate, k, s_star, t_star, m, s, r, lgC, lg_eps,
                             verdict))
        print(f"       attack radius t = n-k-m = {t_att}  "
              f"(t* = {t_star}, below by {t_star - t_att});  "
              f"u1 agreement <= k-1+m = {k - 1 + m} < n-t = {n - t_att}")
    print()

    print("C. the corrected upper bound on delta*: sweep every power of two m")
    print("   (largest unsafe m => every radius with surplus <= m is unsafe)")
    print()
    print("{:>5} {:>9} {:>9} {:>13} {:>12} {:>10}".format(
        "rate", "m_max", "s* claimed", "log2 eps@m_max", "t* claimed",
        "t* <= (new)"))
    for rate, (k, s_star, t_star) in banked.items():
        best = None
        m = 1
        while m <= k:
            _, _, _, _, lg_eps = attack(k, m)
            if lg_eps > -128:
                best = m
            m *= 2
        _, _, _, _, lg_eps = attack(k, best)
        print("{:>5} {:>9} {:>9} {:>13.1f} {:>12} {:>10}".format(
            rate, best, s_star, lg_eps, t_star, n - k - best - 1))
    print()
    print("A rate is REFUTED when the attack radius is <= t* and eps_mca > 2^-128:")
    print("monotonicity of eps_mca in delta then makes t* itself unsafe.")


if __name__ == "__main__":
    main()
