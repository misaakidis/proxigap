#!/usr/bin/env python3
"""TASK #172 ITEM 1: THE BIMODALITY HISTOGRAM (R103.4 Duty 3's
registered follow-up, highest priority).

ROUTES.md R103.4 Duty 3 (verbatim): "at fixed k the outcome depends on
WHICH points are swapped ... near the floor the observable is
EFFECTIVELY INTEGER-VALUED. The realised levels are 0, 0.9377-0.9422,
1.8845, 2.8115-2.8244, 3.7506-3.7682, 6.5632-6.5918 -- i.e.
approximately 0.94*m for m=0,1,2,3,4,7 ... WITH SIX SEEDS AND ROUGHLY
FIVE ACHIEVABLE LEVELS, APPARENT CLUSTERING IS EXACTLY WHAT AN
UNSTRUCTURED DISCRETE OBSERVABLE PRODUCES. THE DECISIVE TEST,
REGISTERED AND CHEAP: run ~200 seeds at k=3,4,5 and histogram the
INTEGER numerator m, not the ratio. GENUINE TWO-BRANCH STRUCTURE shows
a depleted middle at a level that IS achievable (e.g. mass at m=0 and
m=4 with a hole at m=2). MERE DISCRETENESS shows a unimodal quantised
histogram."

THE INTEGER NUMERATOR: gap_ratio = (lambda_max - second_max)/mean_size,
and mean_size is the seed-dependent normaliser that makes the ratio
drift by <0.5% between seeds at the same m. So the exact integer to
histogram is m = lambda_max - second_max directly (confirmed against
#163's own 6-seed data: k=3 gives m in {7,3,7,3,2,3}, k=4/5 give
m in {4,0,2,0,0,0} and {4,0,0,0,0,0} -- exactly the levels quoted
above, m=7 included).

CELL: same as #163/R103.4, n=32, q=3, t=8, p=449, D=4, B=8 (matches
so the histogram is directly comparable to the banked 6-seed data).

METHOD: reuses the harness unchanged (build_biased_domain_k from
experiments/eps_fine_sweep.py, census_histogram from
experiments/epsilon_biased_census.py). Run per k as a SEPARATE process
(CLI arg) so k=3,4,5 run in parallel on separate cores; each writes its
OWN checkpoint file (avoids concurrent-write races on a shared file).
~200 seeds/k (seeds 1..200, continuing #163's seed numbering so seeds
1-6 are literally the SAME runs already banked -- reused via checkpoint
lookup rather than recomputed).

MEMORY ESTIMATE (the OOM rule): identical per-seed cost to #163
(C(32,8)=10,518,300, well under the 30M safe-exhaustive cap; only a
histogram dict is held, freed after each seed).

Exact integer arithmetic in the census; RNG only selects which k points
to swap (seeded). Checkpointed per (k, seed) -- restart-safe.
House conventions.
Run: python3 experiments/r103_bimodality_histogram.py <k>
"""
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, "/home/user/proxigap")
from experiments.eps_fine_sweep import build_biased_domain_k  # noqa: E402
from experiments.epsilon_biased_census import census_histogram  # noqa: E402
from experiments.pte_pair_census import is_prime, d0  # noqa: E402

N, Q, T, P = 32, 3, 8, 449
N_SEEDS = 200

# MEMORY FIX (found mid-run): running ~200 sequential census_histogram
# calls (each building a ~9.8M-entry dict) IN ONE LONG-LIVED PROCESS
# leaked RSS far faster than freed-hist-dict accounting predicts -- 3
# parallel workers hit 4.2/4.2/3.9GB RSS after only 15/13/13 seeds
# (container had 15GB total, headroom dropped to 1.9GB before this was
# caught and the workers killed). Root cause not fully isolated
# (candidate: the recursive closure in census_histogram forms a
# reference cycle that needs the cyclic GC, not refcounting, to
# reclaim each ~1.5GB hist dict, and cyclic-GC passes were not keeping
# up with the allocation rate). FIX: run EACH seed's census as its own
# fully separate OS subprocess -- guarantees the OS reclaims all memory
# on process exit regardless of the leak's actual cause. Slightly
# slower (subprocess startup overhead, ~0.1-0.3s/seed) but eliminates
# the OOM risk entirely; equivalence-tested against the in-process
# results already checkpointed for seeds 1-16 before relying on it.
_SUBPROC_WORKER = """
import sys, json
sys.path.insert(0, "/home/user/proxigap")
from experiments.eps_fine_sweep import build_biased_domain_k
from experiments.epsilon_biased_census import census_histogram
k, seed = int(sys.argv[1]), int(sys.argv[2])
domain, _ = build_biased_domain_k(32, 449, k, seed)
hist = census_histogram(domain, 8, 3, 449)
sizes = sorted(hist.values(), reverse=True)
lam_max = sizes[0]
second = sizes[1] if len(sizes) > 1 else 0
print(json.dumps(dict(lambda_max=lam_max, second_max=second, m=lam_max - second)))
"""


def run_seed_subprocess(k, seed):
    t0 = time.time()
    proc = subprocess.run(
        [sys.executable, "-c", _SUBPROC_WORKER, str(k), str(seed)],
        capture_output=True, text=True, check=True, timeout=120)
    dt = time.time() - t0
    r = json.loads(proc.stdout.strip().splitlines()[-1])
    r.update(k=k, seed=seed, dt=dt)
    return r


def checkpoint_path(k):
    return ("/tmp/claude-0/-home-user-proxigap/"
            "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
            f"r103_bimodality_k{k}_CHECKPOINT.json")


def load_checkpoint(k):
    p = checkpoint_path(k)
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f)
    return {}


def save_checkpoint(k, state):
    p = checkpoint_path(k)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, p)


def run_seed(k, seed, state):
    key = str(seed)
    if key in state:
        return state[key]
    assert is_prime(P) and (P - 1) % N == 0
    result = run_seed_subprocess(k, seed)
    state[key] = result
    save_checkpoint(k, state)
    return result


def main():
    if len(sys.argv) < 2:
        print("usage: r103_bimodality_histogram.py <k> [n_seeds]")
        sys.exit(1)
    k = int(sys.argv[1])
    n_seeds = int(sys.argv[2]) if len(sys.argv) > 2 else N_SEEDS
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint(k)
    print(f"k={k}: checkpoint has {len(state)}/{n_seeds} seeds already done\n")
    for seed in range(1, n_seeds + 1):
        r = run_seed(k, seed, state)
        if seed % 10 == 0 or seed <= 6:
            print(f"  k={k} seed={seed}: m={r['m']}  "
                  f"(lambda_max={r['lambda_max']}, second={r['second_max']})  [{r['dt']:.2f}s]")

    from collections import Counter
    hist_m = Counter(state[str(s)]["m"] for s in range(1, n_seeds + 1))
    print(f"\n{'='*80}\nk={k}: histogram of m over {n_seeds} seeds\n{'='*80}")
    for m in sorted(hist_m):
        print(f"  m={m}: count={hist_m[m]}  {'#'*hist_m[m]}")


if __name__ == "__main__":
    main()
