#!/usr/bin/env python3
"""TASK #62: the epsilon-biased census -- registry prediction A4, the
designed self-falsifier AND the glass-transition experiment (R33.3,
PREDICTIONS.md A4, DEEP.md "How does a black hole become glass?" 4).

R33's general definition: a code crystal at level H exists iff the band
R avoids H's annihilator (R cap H^perp = empty); the crystal ceiling is
C(B,j) (repaired law, task #57) exactly when the domain IS a union of
H-cosets. R33.3 predicts: deform the domain OFF the subgroup by bias eps
(replace an eps-fraction of mu_n's points with points NOT in mu_n) and
"bias eps removes all but an eps-fraction of [the crystal]" -- i.e. the
crystal dichotomy (fibres are either near the C(B,j) block scale or near
the generic/gas baseline, nothing between) should DISSOLVE into a smooth
continuum as eps grows from 0 (pure subgroup, sharp crystal) to 1 (fully
random domain, no crystal at all).

METHOD: same census machinery as experiments/pte_pair_census.py /
a1_repair_census.py (exact q-tuple power-sum syndrome, Horner-int-keyed
backtracking census), but the point SET is D_eps = mu_n with
floor(eps*n) of its points swapped for uniformly random elements of
F_p^* \\ mu_n (fixed |D_eps|=n throughout, so the swap is a genuine
domain deformation, not a size change). At eps=0, D_eps = mu_n exactly
(reproduces the ordinary, already-validated crystal ceiling). At eps=1,
every point is swapped (fully random n-point set, no residual structure
-- the eps-biased-set literature's "high bias" end).

READOUT (matching the self-falsifier framing honestly): for each eps,
report (i) Lambda_max, (ii) whether a SHARP block-scale peak persists
(the fraction of the n choose t subsets landing in the erstwhile
block-aligned residue bucket, compared to a "generic" bucket), and
(iii) the full histogram SHAPE (is it bimodal -- a spike at block scale
plus a gas floor -- or does it smooth into something unimodal as eps
grows?). CONFIRMS A4 if the sharp spike smooths away roughly
proportionally to eps (or faster); REFUTES/complicates A4 if a sharp
peak survives even at large eps (the theory's own self-falsifier firing).

MEMORY ESTIMATE (the OOM rule): n=16 (C(16,8)=12,870) and n=32
(C(32,8)=10,518,300) -- both well under the ~30M safe-exhaustive cap,
same Horner-int-keyed design, no witness-list storage needed (only
counts), so memory is dominated by the histogram dict itself: at most
~C(n,t) entries, i.e. a few MB even at n=32.

Exact integer arithmetic in every decision quantity (the RNG is only
used to CHOOSE which points to swap, seeded for reproducibility -- the
census itself, once the domain is fixed, is exact). Checkpointed per
(n, q, t, p, eps, seed). House conventions.
Run: python3 experiments/epsilon_biased_census.py
"""
import json
import os
import random
import sys
import time
from math import comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import is_prime, order_n_generator, d0  # noqa: E402

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "epsilon_biased_census_CHECKPOINT.json")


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


def build_biased_domain(n, p, eps, seed):
    """mu_n with floor(eps*n) points swapped for uniformly random elements
    of F_p^* \\ mu_n (fixed size n). Returns the point VALUES (mod p),
    plus which original mu_n-index positions were kept (for reporting)."""
    gen = order_n_generator(p, n)
    mu_n = [pow(gen, i, p) for i in range(n)]
    mu_n_set = set(mu_n)
    rng = random.Random(seed)
    n_swap = int(eps * n)
    swap_positions = sorted(rng.sample(range(n), n_swap)) if n_swap else []
    outside = [x for x in range(1, p) if x not in mu_n_set]
    replacements = rng.sample(outside, n_swap) if n_swap else []
    domain = list(mu_n)
    for pos, val in zip(swap_positions, replacements):
        domain[pos] = val
    return domain, swap_positions


def census_histogram(domain, t, q, p):
    """exact Horner-int-keyed backtracking census over the GIVEN point
    values (not necessarily mu_n) -- counts only, no witnesses (memory-
    minimal, matches this session's established design)."""
    n = len(domain)
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in domain]
    hist = {}
    cur = [0] * q
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == t:
            k = 0
            for v in cur:
                k = k * p + v
            hist[k] = hist.get(k, 0) + 1
            return
        need = t - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    total = sum(hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"
    return hist


def summarize_histogram(hist, block_pred):
    sizes = sorted(hist.values(), reverse=True)
    lam_max = sizes[0]
    mean_size = sum(sizes) / len(sizes)
    # crude bimodality probe: gap between the top bucket and the SECOND
    # bucket, relative to the mean -- a sharp crystal spike shows a large
    # top-vs-second gap; a smoothed-out histogram does not.
    second = sizes[1] if len(sizes) > 1 else 0
    gap_ratio = (lam_max - second) / mean_size if mean_size > 0 else 0.0
    frac_of_block_pred = lam_max / block_pred if block_pred else None
    return dict(lambda_max=lam_max, second_max=second, mean_size=mean_size,
                n_distinct=len(hist), gap_ratio=gap_ratio,
                frac_of_block_prediction=frac_of_block_pred)


def run_cell(n, q, t, p, eps, seed, state):
    key = f"n{n}_q{q}_t{t}_p{p}_eps{eps}_seed{seed}"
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
          f"2nd_max={summary['second_max']}  gap_ratio={summary['gap_ratio']:.3f}  "
          f"frac_of_block_pred={summary['frac_of_block_prediction']}  [{dt:.2f}s]")

    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    # a cell with a clean, large block prediction so the dissolution (or
    # survival) of the spike is easy to see: n=32, D=4 (q=3), t=8, j=2,
    # block_pred=C(8,2)=28. Prime chosen large enough (per a1_repair's
    # regime lesson) that the block term would dominate at eps=0.
    n, q, t, p = 32, 3, 8, 449
    eps_values = [0.0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0]
    seeds = [1, 2]  # two seeds per eps for a rough robustness check

    print(f"--- n={n} q={q} t={t} p={p} (D=d0(q)={d0(q)}, B={n//d0(q)}, "
          f"block_pred=C({n//d0(q)},{t//d0(q)})={comb(n//d0(q), t//d0(q))}) ---")
    for eps in eps_values:
        for seed in seeds:
            run_cell(n, q, t, p, eps, seed, state)

    print("\n" + "=" * 100)
    print("VERDICT")
    print("=" * 100)
    by_eps = {}
    for key, res in state.items():
        if res["n"] != n or res["q"] != q or res["t"] != t or res["p"] != p:
            continue
        by_eps.setdefault(res["eps"], []).append(res)
    print(f"{'eps':>6} {'mean Lambda_max':>16} {'mean gap_ratio':>16} {'mean frac_of_block':>20}")
    prev_gap = None
    dissolving = True
    for eps in sorted(by_eps):
        rs = by_eps[eps]
        mlam = sum(r["lambda_max"] for r in rs) / len(rs)
        mgap = sum(r["gap_ratio"] for r in rs) / len(rs)
        mfrac = sum(r["frac_of_block_prediction"] for r in rs) / len(rs)
        print(f"{eps:>6.2f} {mlam:>16.2f} {mgap:>16.3f} {mfrac:>20.3f}")
        if prev_gap is not None and mgap > prev_gap + 1e-9:
            dissolving = False
        prev_gap = mgap
    if dissolving:
        print("\n*** CONFIRMS A4: the block-scale spike (gap_ratio) monotonically "
              "dissolves as eps grows from 0 (pure subgroup) to 1 (random) -- the "
              "crystal dichotomy smooths into a continuum, matching the "
              "eps-biased-set prediction. ***")
    else:
        print("\n*** A4 NOT cleanly confirmed: gap_ratio does not monotonically "
              "decrease with eps -- the theory's own self-falsifier may be firing, "
              "or the effect is non-monotonic/noisy at this scale. Investigate "
              "before claiming either outcome. ***")


if __name__ == "__main__":
    main()
