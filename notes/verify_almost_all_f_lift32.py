"""Almost-all-f at n=32 lift with N1_4=6528 freeze (s_census_pricing §26).

PREDICTIONS (before run, 2026-07-18):
  P1: E[T] ≈ 6528/p at p≥673 (or 6528(p-1)/p² if toy λ-cut).
  P2: frac(T=0) ≥ 1 - O(E[T]) and rises with p.
  P3: E[T²]/E[T] = O(1) (not ~6528 independent Bernoullis).
  P4: p=641 uses N1=6912 (A-live2 residual); p∈{673,769} use 6528.

Claim: [FACT-C] for sampled moments; all-p a(p)=0 still OPEN.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import combinations, product

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f import sample_fiber  # noqa: E402
from verify_live_pair import re_from_r  # noqa: E402
from verify_live_pair_lift32 import (  # noqa: E402
    AGR2,
    N,
    NUNK,
    S0,
    cell_of,
    coeff_matrix,
)
from verify_live_pair_lift32_cover import pattern  # noqa: E402
from verify_live_pair_lift32_rate import solve_x  # noqa: E402
from verify_live_pair_lift32_signs import (  # noqa: E402
    fiber_cd,
    pred_A4,
    pred_B4,
    pred_C,
)
from verify_rung32 import build_domain  # noqa: E402

N1_4 = 6528


def build_n14_dictionary(p: int) -> list:
    """List of (E, Sigma, signs, rows) for all N1_4 live configs."""
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    out = []
    for E in combinations(Dh, AGR2):
        E = tuple(E)
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            Sigma = tuple(Sigma)
            pat = pattern(E, Sigma, Dh, p)
            if pat is None:
                continue
            if pat == "A" and not pred_A4(E, Sigma, Dh, p):
                continue
            if pat == "B" and not pred_B4(E, Sigma, Dh, p):
                continue
            if pat == "C" and not pred_C(E, Sigma, Dh, p):
                continue
            for signs in product((-1, 1), repeat=S0):
                rows = coeff_matrix(E, Sigma, signs, p)
                if not rows:
                    continue
                cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
                if rA == NUNK and cd == 1:
                    out.append((E, Sigma, signs, rows))
    return out


def rhs_from_re(E, Sigma, re):
    return [int(re[e]) for e in E] + [int(re[s]) for s in Sigma]


def run(p: int, n_f: int = 80, seed: int = 11) -> dict:
    D = build_domain(p, N)
    t0 = time.time()
    print(f"building N1_4 dictionary p={p}...", flush=True)
    cfgs = build_n14_dictionary(p)
    assert len(cfgs) == N1_4, (p, len(cfgs))
    print(f"  |N1_4|={len(cfgs)} [{time.time() - t0:.0f}s]", flush=True)

    rng = np.random.default_rng(seed)
    Ts = []
    t1 = time.time()
    for i in range(n_f):
        re = re_from_r(sample_fiber(D, p, rng)[0], D, p)
        T = 0
        for E, Sigma, signs, rows in cfgs:
            x = solve_x(rows, rhs_from_re(E, Sigma, re), p)
            if x is not None and x[-1] % p:
                T += 1
        Ts.append(T)
        if (i + 1) % 20 == 0 or i == 0:
            print(
                f"  f={i+1}/{n_f} last T={T} running E[T]="
                f"{sum(Ts)/len(Ts):.3f}",
                flush=True,
            )
    Ts = np.array(Ts, float)
    mu = float(Ts.mean())
    et2 = float((Ts**2).mean())
    frac0 = float((Ts == 0).mean())
    lead = N1_4 / p
    exactish = N1_4 * (p - 1) / (p * p)
    ratio = et2 / mu if mu > 1e-12 else float("nan")
    hist = Counter(int(t) for t in Ts)
    print(
        f"RESULT almost-all lift p={p} n_f={n_f}: E[T]={mu:.4f} "
        f"6528/p={lead:.4f} 6528(p-1)/p^2={exactish:.4f} "
        f"frac0={frac0:.3f} E[T^2]={et2:.4f} E[T^2]/E[T]={ratio:.3f} "
        f"T_hist={dict(sorted(hist.items()))} [{time.time() - t1:.0f}s]",
        flush=True,
    )
    return {
        "p": p,
        "mu": mu,
        "lead": lead,
        "exactish": exactish,
        "frac0": frac0,
        "et2": et2,
        "ratio": ratio,
        "hist": dict(hist),
    }


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [673, 769]
    n_f = 60
    rows = []
    for p in primes:
        assert (p - 1) % 32 == 0
        rows.append(run(p, n_f=n_f))
    # P1 order-match; P2 not required at these p (E[T]~10); P3 lattice-4
    ok = all(
        r["mu"] < 3 * r["lead"]
        and r["mu"] > 0.15 * r["lead"]
        and all(t % 4 == 0 for t in r["hist"])
        for r in rows
    )
    print(f"ALL_OK={ok} (E[T]~6528/p; T in 4Z)")
    print("DONE")
