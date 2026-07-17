"""Birthday / support estimators for BCHKS admissibility (BabyBear + Goldilocks).

Outputs:
  - Monte Carlo collision counts with 95% CI on |G^{(+t)}| via U-statistic
  - Exact coverage for small (s,t) where C(s,t) is enumerable
  - Goldilocks: documents the p~2^64 barrier (E[coll]≪1 at feasible N)
"""
from __future__ import annotations

import itertools
import math
import time

import numpy as np

BB = 2**31 - 2**27 + 1
GL = 2**64 - 2**32 + 1
G_BB, G_GL = 31, 7


def subgroup(p: int, g: int, s: int) -> list[int]:
    w = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * w % p
    assert len(set(out)) == s
    return out


def poisson_upper(c: int, alpha: float = 0.05) -> float:
    """Garwood 95% upper CL on Poisson mean λ given observed count c.

    λ_hi = (1/2) χ²_{1-α}(2(c+1)). Numerically stable via scipy.
    """
    from scipy.stats import chi2

    if c < 0:
        raise ValueError(c)
    return 0.5 * float(chi2.ppf(1 - alpha, 2 * (c + 1)))


def support_ci(collisions: int, N: int, p: int, alpha: float = 0.05):
    """From collision count C among N samples, return (θ̂, θ_hi, S_lo, S_lo/p).

    θ = Σ_v π_v², estimated by θ̂ = 2C / (N(N-1)).
    Upper CL θ_hi from Poisson upper on λ = θ·N(N-1)/2.
    Then |supp| ≥ 1/θ by Cauchy–Schwarz, so S_lo = 1/θ_hi.
    """
    pairs = N * (N - 1) / 2
    theta_hat = collisions / pairs
    lam_hi = poisson_upper(collisions, alpha)
    theta_hi = lam_hi / pairs
    S_lo = 1.0 / theta_hi if theta_hi > 0 else float("inf")
    return theta_hat, theta_hi, S_lo, S_lo / p


def birthday(elems, t: int, N: int, p: int, seed: int = 7) -> tuple[int, int]:
    """Return (collision_pairs, n_distinct)."""
    rng = np.random.default_rng(seed)
    # object dtype for Goldilocks (p > 2^63-1 intermediate risk with int64)
    arr = np.array(elems, dtype=object)
    s = len(arr)
    sums = np.empty(N, dtype=object)
    B = 4096
    for off in range(0, N, B):
        b = min(B, N - off)
        idx = np.argsort(rng.random((b, s)), axis=1)[:, :t]
        batch = arr[idx]
        # row sums mod p
        row = batch[:, 0].copy()
        for j in range(1, t):
            row = (row + batch[:, j]) % p
        sums[off : off + b] = row
    # count collisions via sort
    ordered = sorted(sums.tolist())
    coll = 0
    distinct = 0
    i = 0
    n = len(ordered)
    while i < n:
        j = i + 1
        while j < n and ordered[j] == ordered[i]:
            j += 1
        c = j - i
        distinct += 1
        coll += c * (c - 1) // 2
        i = j
    return coll, distinct


def exact_coverage(elems, t: int, p: int) -> int:
    """Exact |{sum of t-subset}| by enumerating all C(s,t) combinations."""
    s = len(elems)
    assert math.comb(s, t) <= 50_000_000, f"too big: C({s},{t})={math.comb(s,t)}"
    seen: set[int] = set()
    for comb in itertools.combinations(elems, t):
        seen.add(sum(comb) % p)
    return len(seen)


def run_birthday_suite():
    N = 2_000_000
    print("=== birthday collision test + 95% support CI ===")
    print(f"N={N:,}\n")

    configs = [
        ("BabyBear", BB, G_BB, [(64, 32), (128, 64), (128, 32), (256, 64), (256, 128)]),
        ("Goldilocks", GL, G_GL, [(64, 32), (128, 64), (128, 32), (256, 64), (256, 128)]),
    ]

    rows = []
    for name, p, g, sts in configs:
        exp = N * (N - 1) / 2 / p
        print(f"--- {name} p≈2^{math.log2(p):.1f}  E_uniform[coll]={exp:.4g} ---")
        print(
            f"{'set':>10} {'t':>4} {'coll':>8} {'dist':>8} "
            f"{'ratio':>7} {'S_lo/p':>10} {'S_lo':>14}"
        )
        for s, t in sts:
            G = subgroup(p, g, s)
            t0 = time.time()
            coll, dist = birthday(G, t, N, p)
            dt = time.time() - t0
            theta_hat, theta_hi, S_lo, frac = support_ci(coll, N, p)
            ratio = coll / exp if exp > 0 else float("nan")
            print(
                f"mu_{s:<5} {t:>4} {coll:>8} {dist:>8} "
                f"{ratio:>7.4f} {frac:>10.6f} {S_lo:>14.4e}  ({dt:.1f}s)"
            )
            rows.append((name, s, t, coll, dist, exp, ratio, frac, S_lo))
        # controls on BabyBear only
        if name == "BabyBear":
            rng = np.random.default_rng(0)
            ctrl_rand = [int(x) + 1 for x in rng.choice(p - 1, size=128, replace=False)]
            coll, dist = birthday(ctrl_rand, 64, N, p, seed=11)
            _, _, S_lo, frac = support_ci(coll, N, p)
            print(
                f"{'rand128':>10} {64:>4} {coll:>8} {dist:>8} "
                f"{coll/exp:>7.4f} {frac:>10.6f} {S_lo:>14.4e}"
            )
            ctrl_ap = list(range(1, 129))
            coll, dist = birthday(ctrl_ap, 64, N, p, seed=13)
            print(
                f"{'AP1..128':>10} {64:>4} {coll:>8} {dist:>8} "
                f"{'(struct)':>7} {'n/a':>10}"
            )
        print()
    return rows


def run_exact_small():
    print("=== exact |μ_s^{(+t)}| for enumerable C(s,t) ===")
    for name, p, g in [("BabyBear", BB, G_BB), ("Goldilocks", GL, G_GL)]:
        for s, t in [(16, 8), (20, 10), (24, 12)]:
            G = subgroup(p, g, s)
            t0 = time.time()
            cov = exact_coverage(G, t, p)
            dt = time.time() - t0
            M = math.comb(s, t)
            print(
                f"{name:10} mu_{s} t={t}: coverage={cov:,}  "
                f"C(s,t)={M:,}  cov/min(p,C)={cov/min(p,M):.6f}  ({dt:.2f}s)"
            )
    print()


if __name__ == "__main__":
    run_exact_small()
    run_birthday_suite()
