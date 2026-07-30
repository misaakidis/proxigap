#!/usr/bin/env python3
"""TASK #163: the fine epsilon sweep -- locating eps_c and its approach
shape (registry A4 / R33.3, upgrading #62's coarse 8-point sweep).

#62 found the block-scale spike (gap_ratio) collapsing sharply between
eps=0.10 (gap_ratio=4.689) and eps=0.20 (gap_ratio=0.000), with a
suspected critical point eps_c ~ 0.15.

MID-TASK CORRECTION (important, changes the whole design): a first pass
at a literal eps-grid sweep (step 0.005 on eps directly) discovered that
eps only enters the domain construction through k = floor(eps*n), an
INTEGER swap count -- so at fixed n=32, eps=0.125, 0.130, ..., 0.155 are
all *exactly the same* k=4 and (for a fixed seed) produce byte-identical
results (verified directly: gap_ratio=3.7682 repeated exactly across
eps=0.125..0.145 at seed=1, and 0.0000 repeated exactly at seed=2 --
these are not close, they are IDENTICAL floats). A "step 0.005" sweep at
n=32 is therefore mostly re-measuring the same 7-8 discrete
configurations with cosmetic eps labels. Worse: at k=4 the two seeds gave
RADICALLY different answers (3.7682 vs 0.0000) -- i.e. whether the
crystal has already dissolved at a given swap count depends heavily on
WHICH k points get swapped, not just how many. So the right independent
variable is k (integer swap count), and the right way to resolve the
transition is many random seeds PER k (to get a mean +/- spread), not a
finer eps grid at fixed n. This file was rewritten mid-task to do that;
the discreteness finding itself is one of #163's headline results.

METHOD: same harness as experiments/epsilon_biased_census.py (domain
construction, census, summary all imported unchanged), but driven
directly by k = number of swapped points (not by eps) with MANY seeds
per k, densely sampled through the transition band and sparsely outside
it. eps is still reported (=k/n) for comparison with #62's framing.

GRID: primary instance n=32,q=3,t=8,p=449 (#62's own cell): dense band
k=0..8 (6 seeds each, spans and surrounds the transition seen in the
first pass), sparse tail k=9,10,12,16,24,32 (2 seeds each, confirms
saturation). SECOND, cheap instance for the universality check: n=16,
q=3,t=8,p=97 (block_pred=C(4,2)=6, C(16,8)=12,870): dense band k=0..8
(4 seeds each -- k ranges over ALL of Z/16 to Z/8 here, i.e. eps 0..0.5,
since n=16 needs a wider k-range to reach the same eps territory),
sparse tail k=10,12,16 (2 seeds each).

MEMORY ESTIMATE (the OOM rule): C(32,8)=10,518,300, C(16,8)=12,870, both
far under the 30M cap; only a histogram dict is held, a few MB at n=32.

Exact integer arithmetic in the census; RNG only selects which k points
to swap (seeded, one call per (n,k,seed)). Checkpointed per
(n,q,t,p,k,seed) -- restart-safe. House conventions.
Run: python3 experiments/eps_fine_sweep.py
"""
import json
import os
import random
import sys
import time
from math import comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.epsilon_biased_census import (  # noqa: E402
    census_histogram, summarize_histogram)
from experiments.pte_pair_census import is_prime, order_n_generator, d0  # noqa: E402

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "eps_fine_sweep_k_CHECKPOINT.json")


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


def build_biased_domain_k(n, p, k, seed):
    """mu_n with EXACTLY k points swapped for uniformly random elements of
    F_p^* \\ mu_n (fixed size n). k is the direct integer swap count --
    no eps/int(eps*n) rounding involved."""
    gen = order_n_generator(p, n)
    mu_n = [pow(gen, i, p) for i in range(n)]
    mu_n_set = set(mu_n)
    rng = random.Random(seed)
    swap_positions = sorted(rng.sample(range(n), k)) if k else []
    outside = [x for x in range(1, p) if x not in mu_n_set]
    replacements = rng.sample(outside, k) if k else []
    domain = list(mu_n)
    for pos, val in zip(swap_positions, replacements):
        domain[pos] = val
    return domain, swap_positions


def run_cell(n, q, t, p, k, seed, state):
    key = f"n{n}_q{q}_t{t}_p{p}_k{k}_seed{seed}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    B = n // D
    block_pred = comb(B, t // D) if t % D == 0 else None

    domain, swap_positions = build_biased_domain_k(n, p, k, seed)
    t0 = time.time()
    hist = census_histogram(domain, t, q, p)
    dt = time.time() - t0
    summary = summarize_histogram(hist, block_pred)

    result = dict(n=n, q=q, t=t, p=p, k=k, eps=k / n, seed=seed, D=D, B=B,
                  block_prediction=block_pred, n_swapped=len(swap_positions),
                  dt=dt, **summary)
    print(f"  {key} (eps={k/n:.4f}): block_pred={block_pred}  "
          f"Lambda_max={summary['lambda_max']}  gap_ratio={summary['gap_ratio']:.4f}  "
          f"frac_of_block_pred={summary['frac_of_block_prediction']}  [{dt:.2f}s]")

    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    # --- primary instance: n=32 (matches #62) ---
    n, q, t, p = 32, 3, 8, 449
    print(f"--- PRIMARY n={n} q={q} t={t} p={p} "
          f"(D={d0(q)}, B={n//d0(q)}, block_pred=C({n//d0(q)},{t//d0(q)})="
          f"{comb(n//d0(q), t//d0(q))}) ---")
    dense = list(range(0, 9))       # k=0..8, eps 0..0.25
    sparse = [9, 10, 12, 16, 24, 32]
    for k in dense:
        for seed in range(1, 7):    # 6 seeds
            run_cell(n, q, t, p, k, seed, state)
    for k in sparse:
        for seed in range(1, 3):    # 2 seeds
            run_cell(n, q, t, p, k, seed, state)

    # --- second, cheap instance: n=16 (universality check) ---
    n2, q2, t2, p2 = 16, 3, 8, 97
    print(f"\n--- SECOND INSTANCE n={n2} q={q2} t={t2} p={p2} "
          f"(D={d0(q2)}, B={n2//d0(q2)}, block_pred=C({n2//d0(q2)},{t2//d0(q2)})="
          f"{comb(n2//d0(q2), t2//d0(q2))}) ---")
    dense2 = list(range(0, 9))      # k=0..8, eps 0..0.5 (n=16 is smaller so this covers more eps range)
    sparse2 = [10, 12, 16]
    for k in dense2:
        for seed in range(1, 5):    # 4 seeds
            run_cell(n2, q2, t2, p2, k, seed, state)
    for k in sparse2:
        for seed in range(1, 3):
            run_cell(n2, q2, t2, p2, k, seed, state)

    print("\n" + "=" * 100)
    print("SWEEP TABLE (n=32 primary, grouped by k)")
    print("=" * 100)
    by_k = {}
    for key, res in state.items():
        if res["n"] != n or res["q"] != q or res["t"] != t or res["p"] != p:
            continue
        by_k.setdefault(res["k"], []).append(res)
    print(f"{'k':>4} {'eps':>7} {'#seeds':>7} {'mean Lam_max':>13} {'mean gap_ratio':>15} {'std gap_ratio':>14}")
    for k in sorted(by_k):
        rs = by_k[k]
        gaps = [r["gap_ratio"] for r in rs]
        mgap = sum(gaps) / len(gaps)
        var = sum((g - mgap) ** 2 for g in gaps) / len(gaps)
        mlam = sum(r["lambda_max"] for r in rs) / len(rs)
        print(f"{k:>4} {k/n:>7.4f} {len(rs):>7} {mlam:>13.2f} {mgap:>15.4f} {var**0.5:>14.4f}")


if __name__ == "__main__":
    main()
