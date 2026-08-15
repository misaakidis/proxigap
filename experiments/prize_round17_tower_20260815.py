#!/usr/bin/env python3
"""PRIZE ROUND 17 -- the tower: pullback monotonicity, the two-currency law,
and the phase diagram of the prize threshold.

Three questions, in order of importance.

A. PULLBACK MONOTONICITY.  pi : mu_n -> mu_s, x |-> x^m  (n = sm) induces
   pi^* : F^{mu_s} -> F^{mu_n}, (pi^* g)(x) = g(x^m), which
     - preserves relative Hamming distance exactly (each fibre has m points), and
     - maps RS[mu_s, j] into RS[mu_n, jm]  (degree < j in Y=x^m  =>  degree < jm).
   So the length-s problem embeds in the length-n problem at the same rate and
   the same relative radius.  PREDICTION: B(pi^* f1, pi^* f2) >= B(f1, f2) for
   every base pair -- the smooth domain's eps_mca is monotone along its tower.

B. THE TWO-CURRENCY LAW.  At surplus sigma the adversary can pay in field
   entropy (generic witnesses: floor = C(n,t) q^{1-sigma}) or in tower entropy
   (coset-aligned witnesses at level m >= sigma: ~ C(n/m, k/m + 1), with NO
   power of q at all).  PREDICTION: max B ~ max(floor, max_m coset).

C. THE PHASE DIAGRAM at the prize instance: eta_GV = H2(delta)/b + lambda/(nb)
   against eta_KKH = H2(rho)/(b - lambda), their ratio b/(b-lambda), the
   crossover in eps*, and the effect of the tower's granularity (n = 2^20 has
   only powers of two as divisors).

Run:  python3 experiments/prize_round17_tower_20260815.py
"""

import functools
import itertools
import sys
from math import comb, lgamma, log2

print = functools.partial(print, flush=True)

sys.path.insert(0, "experiments")
from prize_round15_20260815 import Cell, left_nullspace, normalise_dir  # noqa: E402

LOG2E = 1.4426950408889634


def lg_binom(n, k):
    if k < 0 or k > n:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) * LOG2E


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def bad_at_size_t(cell, M):
    """Directions witnessed by some |T| = t with dim W(T) = 1 (a lower bound on B)."""
    q, n, t = cell.q, cell.n, cell.t
    bad = set()
    for T in itertools.combinations(range(n), t):
        keep = [c for c in range(n) if c not in set(T)]
        ns = left_nullspace([[row[c] for c in keep] for row in M], q)
        if len(ns) == 1:
            bad.add(normalise_dir(ns[0][-2] % q, ns[0][-1] % q, q))
    return bad


def pullback(base, lift, f):
    """(pi^* f)(x) = f(x^m):  index by the m-th power map mu_n -> mu_s."""
    q = lift.q
    idx = {y: i for i, y in enumerate(base.dom)}
    return [f[idx[pow(x, lift.n // base.n, q)]] for x in lift.dom]


def part_A(rng_seed=20260815):
    import random
    print("A. PULLBACK MONOTONICITY  (B_lift >= B_base ?)")
    print()
    cases = [
        # q, n_s, k_s, sigma_s, m   -> lifted cell (n_s*m, k_s*m, sigma_s*m)
        (97, 8, 2, 1, 2),
        (97, 8, 4, 1, 2),
        (97, 8, 2, 2, 2),
    ]
    allok = True
    for q, ns, ks, sig, m in cases:
        base = Cell(q=q, n=ns, k=ks, s=sig)
        lift = Cell(q=q, n=ns * m, k=ks * m, s=sig * m)
        print(f"  base (n={ns},k={ks},t={base.t},sigma={sig}) "
              f"-> lift (n={lift.n},k={lift.k},t={lift.t},sigma={sig*m}) "
              f"[rate {ks}/{ns}, delta {base.t}/{ns} = {lift.t}/{lift.n}]")
        assert base.t * m == lift.t and base.k * m == lift.k
        rnd = random.Random(rng_seed + ns + ks + sig)
        rows = []
        for trial in range(12):
            f1 = [rnd.randrange(q) for _ in range(ns)]
            f2 = [rnd.randrange(q) for _ in range(ns)]
            Bb = len(bad_at_size_t(base, base.extension(f1, f2)))
            g1, g2 = pullback(base, lift, f1), pullback(base, lift, f2)
            Bl = len(bad_at_size_t(lift, lift.extension(g1, g2)))
            rows.append((Bb, Bl))
            if Bl < Bb:
                allok = False
        lost = [r for r in rows if r[1] < r[0]]
        gained = [r for r in rows if r[1] > r[0]]
        print(f"    12 random base pairs: B_base {min(r[0] for r in rows)}"
              f"-{max(r[0] for r in rows)}, B_lift "
              f"{min(r[1] for r in rows)}-{max(r[1] for r in rows)};  "
              f"strictly gained {len(gained)}, LOST {len(lost)}")
        print(f"    pairs (B_base, B_lift): {rows}")
        print()
    print(f"  monotonicity: {'HOLDS on every pair' if allok else 'VIOLATED'}")
    print()
    return allok


def part_B():
    print("B. THE TWO-CURRENCY LAW at q=97, n=16, k=4  (rate 1/4)")
    print()
    import random
    q, n, k = 97, 16, 4
    print("{:>6} {:>4} {:>12} {:>14} {:>12} {:>10}".format(
        "sigma", "t", "floor", "coset ceiling", "max(model)", "measured"))
    for sigma in (2, 3, 4, 5):
        cell = Cell(q=q, n=n, k=k, s=sigma)
        t = cell.t
        floor = comb(n, t) * q ** (1 - sigma)
        # coset ceiling: levels m | n with m | k and m >= sigma
        coset = 0.0
        for m in (1, 2, 4):
            if m < sigma or k % m or n % m:
                continue
            r = k // m + 1
            if r <= n // m:
                coset = max(coset, comb(n // m, r) / 2.0)
        rnd = random.Random(4242 + sigma)
        best, best_kind = 0, "-"
        for trial in range(24):
            f1 = [rnd.randrange(q) for _ in range(n)]
            f2 = [rnd.randrange(q) for _ in range(n)]
            B = len(bad_at_size_t(cell, cell.extension(f1, f2)))
            if B > best:
                best, best_kind = B, "random"
        # the KKH pair at every admissible level
        for m in (2, 4):
            if k % m or m < sigma:
                continue
            r = k // m + 1
            if n - r * m != t:
                continue
            G = {pow(x, m, q) for x in cell.dom}
            zeta = next(z for z in range(2, q) if z not in G)
            u0, u1 = [], []
            for x in cell.dom:
                inv = pow((pow(x, m, q) - zeta) % q, q - 2, q)
                u0.append(pow(x, r * m, q) * inv % q)
                u1.append(inv)
            B = len(bad_at_size_t(cell, cell.extension(u0, u1)))
            if B > best:
                best, best_kind = B, f"KKH(m={m})"
        print("{:>6} {:>4} {:>12.4g} {:>14.4g} {:>12.4g} {:>10}".format(
            sigma, t, floor, coset, max(floor, coset), f"{best} [{best_kind}]"))
    print()


def part_C():
    print("C. THE PHASE DIAGRAM at the prize instance (n = 2^20, b = 255, "
          "lambda = 128)")
    print()
    n, b, lam = 2 ** 20, 255, 128
    print("   eta_GV  = H2(delta)/b + lambda/(n b)      [field entropy per field bit]")
    print("   eta_KKH = H2(rho)/(b - lambda)            [rate entropy per allowance bit]")
    print("   ratio   = b/(b-lambda) * H2(rho)/H2(delta) ~ 255/127 = "
          f"{b/(b-lam):.4f}")
    print()
    print("{:>5} {:>10} {:>10} {:>10} {:>10} {:>8} {:>9} {:>9}".format(
        "rate", "eta_GV*n", "s* banked", "eta_KKH*n", "m_max", "ratio",
        "H2(rho)", "H2(delta)"))
    for rate, k in (("1/2", n // 2), ("1/4", n // 4), ("1/8", n // 8),
                    ("1/16", n // 16)):
        rho = k / n
        # solve eta_GV self-consistently: delta = 1 - rho - eta
        eta = 1e-3
        for _ in range(60):
            delta = 1 - rho - eta
            eta = H2(delta) / b + lam / (n * b)
        gv = eta * n
        kkh = H2(rho) / (b - lam) * n
        m_max = 1
        while 2 * m_max <= k:
            m = 2 * m_max
            r = k // m + 1
            if lg_binom(n // m, r) - 1 > b - lam:
                m_max = m
            else:
                break
        print("{:>5} {:>10.1f} {:>10} {:>10.1f} {:>10} {:>8.4f} {:>9.5f} "
              "{:>9.5f}".format(rate, gv, "-", kkh, m_max, kkh / gv, H2(rho),
                                H2(1 - rho - eta)))
    print()
    print("   granularity: the attack needs a level m | n with "
          "C(n/m, k/m+1) >= 2^(b-lambda).")
    print("   n = 2^20 admits only powers of two, so eta_KKH is rounded DOWN to "
          "one:")
    for rate, k in (("1/2", n // 2), ("1/4", n // 4), ("1/8", n // 8),
                    ("1/16", n // 16)):
        ideal = H2(k / n) / (b - lam) * n
        m = 1
        while 2 * m <= k and lg_binom(n // (2 * m), k // (2 * m) + 1) - 1 > b - lam:
            m *= 2
        print(f"     rate {rate:>4}: ideal level {ideal:9.1f}  ->  usable "
              f"power of two {m:6d}   (loss factor {ideal/m:.2f})")
    print()
    print("   crossover: eps* at which the two mechanisms coincide "
          "(H2(rho)/(b-lam) = H2(delta)/b):")
    for rate, k in (("1/2", n // 2), ("1/4", n // 4), ("1/8", n // 8),
                    ("1/16", n // 16)):
        rho = k / n
        eta = 1e-3
        for _ in range(60):
            eta = H2(1 - rho - eta) / b + lam / (n * b)
        # b - lam_cross = b * H2(rho)/H2(delta)
        lam_cross = b - b * H2(rho) / H2(1 - rho - eta)
        print(f"     rate {rate:>4}: lambda_cross = {lam_cross:8.2f} bits "
              f"(prize uses {lam});  KKH dominates whenever lambda > "
              f"{lam_cross:.2f}")


def main():
    ok = part_A()
    part_B()
    part_C()
    print()
    print(f"DONE.  pullback monotonicity: {'HOLDS' if ok else 'VIOLATED'}")


if __name__ == "__main__":
    main()
