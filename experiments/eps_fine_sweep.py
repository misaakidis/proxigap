#!/usr/bin/env python3
"""TASK #163: the fine epsilon sweep -- locating eps_c and its approach
shape (registry A4 / R33.3, upgrading #62's coarse 8-point sweep).

#62 found the block-scale spike (gap_ratio) collapsing sharply between
eps=0.10 (gap_ratio=4.689) and eps=0.20 (gap_ratio=0.000), with a
suspected critical point eps_c ~ 0.15. This task locates eps_c to sweep
resolution and determines the APPROACH SHAPE: a power law
A*(eps_c-eps)^beta (with beta fit from many points), a sharp single-eps
jump (cf #150's zero-width shell transition -- would make "terminating
transitions" a universal crystal shape), or something else. A second,
independent (smaller) instance size is run too, cheaply, to check
eps_c/beta universality (does the transition point/shape move with n).

METHOD: identical harness to experiments/epsilon_biased_census.py
(imported directly, unchanged) -- exact q-tuple power-sum syndrome
census over the eps-biased domain D_eps = mu_n with floor(eps*n) points
swapped for uniform random elements of F_p^* \\ mu_n, same seed
convention. Readout is gap_ratio (top-vs-second bucket gap over mean
bucket size) exactly as #62 defined it.

GRID: primary instance n=32,q=3,t=8,p=449 (#62's own cell, so eps=0/0.05/
0.10/0.20 are direct cross-checks of #62's numbers): left arm eps in
{0.00,0.02,0.04,0.06,0.08} (below the suspected transition, for the fit's
low-eps anchor), then eps in [0.10,0.20] step 0.005 (which subsumes both
"step 0.01" and "finer 0.005 near eps_c~0.15" from the spec -- 0.005
throughout is a superset of 0.01, and is exactly the requested finer
resolution near eps_c). One seed per eps for the sweep; a second seed is
re-run at every eps in [0.12,0.18] (the region actually needed for the
beta fit) as a robustness check.

SECOND INSTANCE (cheap): n=16, q=3, t=8, D=4, B=4, j=2, block_pred=
C(4,2)=6, C(16,8)=12,870 total (matches the OOM-safe estimate already
on record in #62's own docstring) -- same eps grid, single seed
(the n=32 pass already carries the seed-robustness check).

MEMORY ESTIMATE (the OOM rule): C(32,8)=10,518,300 and C(16,8)=12,870,
both far under the 30M safe-exhaustive cap; histogram dict is the only
structure held in memory, a few MB at n=32.

Exact integer arithmetic in the census; RNG only selects which points to
swap (seeded). Checkpointed per (n,q,t,p,eps,seed) -- restart-safe.
House conventions.
Run: python3 experiments/eps_fine_sweep.py
"""
import json
import os
import sys
import time

sys.path.insert(0, "/home/user/proxigap")
from experiments.epsilon_biased_census import (  # noqa: E402
    build_biased_domain, census_histogram, summarize_histogram)
from experiments.pte_pair_census import is_prime, d0  # noqa: E402
from math import comb  # noqa: E402

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "eps_fine_sweep_CHECKPOINT.json")


def load_checkpoint():
    if os.path.exists(CHECKPOINT_PATH):
        with open(CHECKPOINT_PATH) as f:
            return json.load(f)
    return {}


def save_checkpoint(state):
    os.makedirs(os.path.dirname(CHECKPOINT_PATH), exist_ok=True)
    tmp = CHECKPOINT_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, CHECKPOINT_PATH)


def run_cell(n, q, t, p, eps, seed, state):
    key = f"n{n}_q{q}_t{t}_p{p}_eps{eps:.3f}_seed{seed}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    B = n // D
    block_pred = comb(B, t // D) if t % D == 0 else None

    domain, swap_positions = build_biased_domain(n, p, eps, seed)
    t0 = time.time()
    hist = census_histogram(domain, t, q, p)
    dt = time.time() - t0
    summary = summarize_histogram(hist, block_pred)

    result = dict(n=n, q=q, t=t, p=p, eps=eps, seed=seed, D=D, B=B,
                  block_prediction=block_pred, n_swapped=len(swap_positions),
                  dt=dt, **summary)
    print(f"  {key}: block_pred={block_pred}  Lambda_max={summary['lambda_max']}  "
          f"gap_ratio={summary['gap_ratio']:.4f}  "
          f"frac_of_block_pred={summary['frac_of_block_prediction']}  [{dt:.2f}s]")

    state[key] = result
    save_checkpoint(state)
    return result


def build_eps_grid():
    left_arm = [0.00, 0.02, 0.04, 0.06, 0.08]
    main = [round(0.10 + 0.005 * i, 3) for i in range(21)]  # 0.10..0.20 step .005
    return left_arm + main


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    eps_grid = build_eps_grid()
    robust_band = [e for e in eps_grid if 0.12 - 1e-9 <= e <= 0.18 + 1e-9]

    # --- primary instance: n=32 (matches #62 exactly) ---
    n, q, t, p = 32, 3, 8, 449
    print(f"--- PRIMARY n={n} q={q} t={t} p={p} "
          f"(D={d0(q)}, B={n//d0(q)}, block_pred=C({n//d0(q)},{t//d0(q)})="
          f"{comb(n//d0(q), t//d0(q))}) ---")
    for eps in eps_grid:
        run_cell(n, q, t, p, eps, 1, state)
        if eps in robust_band:
            run_cell(n, q, t, p, eps, 2, state)

    # --- second, cheap instance: n=16 ---
    n2, q2, t2, p2 = 16, 3, 8, 97
    print(f"\n--- SECOND INSTANCE n={n2} q={q2} t={t2} p={p2} "
          f"(D={d0(q2)}, B={n2//d0(q2)}, block_pred=C({n2//d0(q2)},{t2//d0(q2)})="
          f"{comb(n2//d0(q2), t2//d0(q2))}) ---")
    for eps in eps_grid:
        run_cell(n2, q2, t2, p2, eps, 1, state)

    print("\n" + "=" * 100)
    print("SWEEP TABLE (n=32 primary)")
    print("=" * 100)
    by_eps = {}
    for key, res in state.items():
        if res["n"] != n or res["q"] != q or res["t"] != t or res["p"] != p:
            continue
        by_eps.setdefault(res["eps"], []).append(res)
    print(f"{'eps':>7} {'mean Lambda_max':>16} {'mean gap_ratio':>16} {'mean frac_of_block':>20}")
    for eps in sorted(by_eps):
        rs = by_eps[eps]
        mlam = sum(r["lambda_max"] for r in rs) / len(rs)
        mgap = sum(r["gap_ratio"] for r in rs) / len(rs)
        mfrac = sum(r["frac_of_block_prediction"] for r in rs) / len(rs)
        print(f"{eps:>7.3f} {mlam:>16.2f} {mgap:>16.4f} {mfrac:>20.4f}")


if __name__ == "__main__":
    main()
