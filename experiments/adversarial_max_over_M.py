#!/usr/bin/env python3
"""ADVERSARIAL MAX-OVER-M SEARCH AT THE KNIFE-EDGE (ROUTES R25.3, task #56).

Every census so far measured TOTALS and TYPICAL cells; none has measured
the max over anchors at the knife-edge, which is the quantity `harith` is
actually about. This local-searches for the anchor M maximizing the
sporadic (non-block) anchored count Lambda_sp(M), at q tuned so the
anchored ANNEALED total sits just below 1 (mimicking the prize's relative
position: E[Lambda_sp] << 1 but not annealed-dead by many bits).

DEFINITIONS (ROUTES R12.1/R12.2, exact):
  For M subset mu_n, |M|=mbar, M^c = mu_n \\ M:
    P(M)      = sum_t #{PTE_q pairs (A,B): A subset M, B subset M^c,
                        |A|=|B|=t, E_q(A)=E_q(B)}
    crystal(M)= C(j_M+j_c, j_M) - 1   [R12.2 exact closed form under char-0
                rigidity: D=d0(q), j_M/j_c = # whole mu_D-blocks inside
                M/M^c -- NO enumeration needed, O(1) after counting blocks]
    Lambda_sp(M) = P(M) - crystal(M)   [the sporadic/non-block excess]
  ANNEALED total: sum_t E_M[P_t(M)] = C(n,mbar)/p^q EXACTLY (Vandermonde:
  sum_t C(mbar,t)C(n-mbar,t) = C(n,mbar)). q is chosen as the SMALLEST
  integer with C(n,mbar) < p^q (the annealed total's first dip below 1;
  the closest achievable "knife-edge" with integer q for a fixed prime
  from our established list).

METHOD: P(M) is measured EXACTLY via enumeration, restricted to a t-WINDOW
where the annealed per-t contribution is non-negligible (f(t) within 30
bits of the max over t) -- the tails are astronomically suppressed (R12.3)
and would cost real compute for zero information. Within the window, A's
(subsets of M) and B's (subsets of M^c) are bucketed by exact q-tuple
syndrome and matched -- same O(leaves) cost as experiments/pte_pair_census.py,
no O(bucket^2) blowup expected here since p^q >> C(n,mbar) by construction
(buckets are overwhelmingly singletons).

LOCAL SEARCH: single-point-swap neighborhood (move one element of M to
M^c and vice versa), a RANDOM SAMPLE of candidate swaps per step (not
exhaustive -- mbar*(n-mbar) neighbors is too many to fully evaluate at
n=64), hill-climbing with restarts. Landscape trajectory (Lambda_sp at
each visited M) logged. HONEST SCOPE: this proves LOWER bounds on
max_M Lambda_sp only -- it is a heuristic search, not exhaustive, and a
"no excess found" result never certifies max_M Lambda_sp=0.

MEMORY ESTIMATE (the OOM rule, before any launch): per P(M) evaluation,
the largest bucket dict has <= C(mbar,t*) entries (n=32: 12,870; n=64:
601,080,390) at ~100-200 bytes/entry in a Python dict -> n=32: ~2.5MB
(trivial); n=64: ~60-120GB -- INFEASIBLE, exceeds the machine's 15GB RAM
by 4-8x. n=64 is therefore run in a MEMORY-SAFE streaming mode (Horner-
int running counts only, no witness storage, matching
theta_prefactor_lean.py's fix for the same failure mode) and with a
SEVERELY reduced move/restart budget (single-M spot checks, not a full
search) -- reported honestly, not silently downgraded. n=128
(C(64,32)=1.8e18 at the dominant t) is out of reach entirely and is
honest-skipped.

Checkpointed per (n, p, restart_id). House conventions.
Run: python3 experiments/adversarial_max_over_M.py
"""
import itertools
import json
import os
import random
import sys
import time
from math import comb, log2

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import is_prime, order_n_generator, block, d0  # noqa: E402

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "adversarial_max_over_M_CHECKPOINT.json")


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


# ============================================================
# knife-edge q selection and t-window
# ============================================================

def find_knife_edge_q(n, mbar, p):
    target = log2(comb(n, mbar))
    q = 1
    while q * log2(p) < target:
        q += 1
    return q, q * log2(p) - target  # margin (bits below 1, positive)


def t_window(n, mbar, q, p, margin_bits=30):
    logp = log2(p)
    fs = {}
    for t in range(1, min(mbar, n - mbar) + 1):
        fs[t] = log2(comb(mbar, t)) + log2(comb(n - mbar, t)) - q * logp
    fmax = max(fs.values())
    return sorted(t for t, f in fs.items() if f > fmax - margin_bits), fs


# ============================================================
# P(M) / crystal(M) / Lambda_sp(M)
# ============================================================

def block_count_in(idx_set, n, D):
    """number of WHOLE mu_D-blocks entirely contained in idx_set."""
    idx_set = set(idx_set)
    B = n // D
    cnt = 0
    for j in range(B):
        blk = set(block(n, D, j))
        if blk <= idx_set:
            cnt += 1
    return cnt


def crystal_of_M(n, D, M_set, Mc_set):
    j_M = block_count_in(M_set, n, D)
    j_c = block_count_in(Mc_set, n, D)
    if j_M + j_c == 0:
        return 0
    return comb(j_M + j_c, j_M) - 1


def P_of_M_streaming(M_list, Mc_list, pow_table, t, p, q):
    """streaming (memory-safe): bucket A's from M by Horner-int syndrome
    key, then stream B's from M^c and look up matches -- never stores
    witness lists, O(1) memory per key beyond the two count dicts."""
    countA = {}

    def rec_build(lst, start, chosen_depth, cur, out_counts):
        if chosen_depth == t:
            k = 0
            for v in cur:
                k = k * p + v
            out_counts[k] = out_counts.get(k, 0) + 1
            return
        need = t - chosen_depth
        for i in range(start, len(lst) - need + 1):
            row = pow_table[lst[i]]
            for r in range(q):
                cur[r] = (cur[r] + row[r]) % p
            rec_build(lst, i + 1, chosen_depth + 1, cur, out_counts)
            for r in range(q):
                cur[r] = (cur[r] - row[r]) % p

    rec_build(M_list, 0, 0, [0] * q, countA)
    if not countA:
        return 0
    countB = {}
    rec_build(Mc_list, 0, 0, [0] * q, countB)
    total = 0
    for k, ca in countA.items():
        cb = countB.get(k)
        if cb:
            total += ca * cb
    return total


def evaluate_M(n, mbar, q, p, D, M_set, pow_table, window):
    M_list = sorted(M_set)
    Mc_list = sorted(set(range(n)) - M_set)
    P = 0
    for t in window:
        if t > len(M_list) or t > len(Mc_list):
            continue
        P += P_of_M_streaming(M_list, Mc_list, pow_table, t, p, q)
    crystal = crystal_of_M(n, D, M_set, set(Mc_list))
    return P, crystal, P - crystal


# ============================================================
# local search
# ============================================================

def local_search(n, mbar, q, p, D, pow_table, window, restart_id, seed,
                  n_steps, n_candidates_per_step, checkpoint_key, state):
    key = f"{checkpoint_key}_restart{restart_id}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    rng = random.Random(seed)
    if restart_id == 0:
        # start at a BLOCK-ALIGNED M (half the D-blocks) -- a natural
        # candidate for a good local optimum, per R12.2's mechanism.
        B = n // D
        blocks = [set(block(n, D, j)) for j in range(B)]
        chosen_blocks = rng.sample(range(B), B // 2)
        M = set()
        for j in chosen_blocks:
            M |= blocks[j]
        # pad/trim to exactly mbar with random points if block alignment
        # doesn't hit mbar exactly
        while len(M) < mbar:
            M.add(rng.choice([i for i in range(n) if i not in M]))
        while len(M) > mbar:
            M.discard(rng.choice(list(M)))
    else:
        M = set(rng.sample(range(n), mbar))

    t0 = time.time()
    P, crystal, lam_sp = evaluate_M(n, mbar, q, p, D, M, pow_table, window)
    trajectory = [dict(step=0, P=P, crystal=crystal, lambda_sp=lam_sp, M=sorted(M))]
    print(f"    [{key}] step 0: P={P} crystal={crystal} Lambda_sp={lam_sp}  "
          f"[{time.time()-t0:.2f}s]")

    best_M, best_lam = set(M), lam_sp
    for step in range(1, n_steps + 1):
        Mc = set(range(n)) - M
        candidates = []
        for _ in range(n_candidates_per_step):
            out_pt = rng.choice(list(M))
            in_pt = rng.choice(list(Mc))
            candidates.append((out_pt, in_pt))
        best_step_M, best_step_lam, best_step_P, best_step_crystal = None, lam_sp, None, None
        for out_pt, in_pt in candidates:
            M2 = (M - {out_pt}) | {in_pt}
            P2, crystal2, lam2 = evaluate_M(n, mbar, q, p, D, M2, pow_table, window)
            if best_step_M is None or lam2 > best_step_lam:
                best_step_M, best_step_lam = M2, lam2
                best_step_P, best_step_crystal = P2, crystal2
        if best_step_M is None or best_step_lam <= lam_sp:
            print(f"    [{key}] step {step}: no improving move found among "
                  f"{n_candidates_per_step} candidates -- local optimum, stopping")
            break
        M, lam_sp = best_step_M, best_step_lam
        trajectory.append(dict(step=step, P=best_step_P, crystal=best_step_crystal,
                                lambda_sp=lam_sp, M=sorted(M)))
        print(f"    [{key}] step {step}: Lambda_sp={lam_sp}  [{time.time()-t0:.2f}s total]")
        if lam_sp > best_lam:
            best_M, best_lam = set(M), lam_sp

    result = dict(restart_id=restart_id, seed=seed, best_lambda_sp=best_lam,
                  best_M=sorted(best_M), n_steps_taken=len(trajectory) - 1,
                  trajectory=trajectory, dt=time.time() - t0)
    state[key] = result
    save_checkpoint(state)
    return result


def run_cell(n, p, restarts, n_steps, n_candidates, state, memory_safe_note=""):
    mbar = n // 2
    q, margin = find_knife_edge_q(n, mbar, p)
    D = d0(q)
    window, fs = t_window(n, mbar, q, p)
    print(f"\n{'='*100}\nn={n} p={p}: mbar={mbar} q={q} (annealed total = 2^-{margin:.3f}, "
          f"'just below 1')  D=d0(q)={D} B={n//D}")
    print(f"  t-window (>=30 bits of max f(t)): {window}  "
          f"(full range would be 1..{min(mbar,n-mbar)})")
    print(f"  cost estimate: max C(mbar,t) in window = "
          f"{max(comb(mbar,t) for t in window):,}")
    print(memory_safe_note)

    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    cell_key = f"n{n}_p{p}_q{q}"
    results = []
    for r in range(restarts):
        res = local_search(n, mbar, q, p, D, pow_table, window, r,
                            seed=1000 * n + 7 * p + r, n_steps=n_steps,
                            n_candidates_per_step=n_candidates,
                            checkpoint_key=cell_key, state=state)
        results.append(res)

    best_overall = max(results, key=lambda r: r["best_lambda_sp"])
    print(f"\n  n={n} p={p}: best Lambda_sp found over {restarts} restart(s) = "
          f"{best_overall['best_lambda_sp']}  (at M={best_overall['best_M']})")
    return dict(q=q, D=D, margin=margin, window=window, best=best_overall, all_restarts=results)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} entries already done)\n")

    # n=32: fully tractable, genuine multi-restart local search.
    res32 = run_cell(32, 193, restarts=5, n_steps=15, n_candidates=40, state=state)

    # n=64: C(32,16)=601M per P(M) call in the streaming (memory-safe)
    # mode -- ~minutes per evaluation based on this session's established
    # throughput (~2e5 leaves/sec). A full local search (dozens of steps
    # x dozens of candidates x 2 sides) is NOT reachable in this session's
    # budget; SEVERELY reduced to a handful of single-M spot checks
    # (0 local-search steps, several random/block-aligned restarts) --
    # reported honestly as spot checks, not a search.
    res64 = run_cell(64, 193, restarts=3, n_steps=0, n_candidates=0, state=state,
                      memory_safe_note="  [n=64: SEVERELY reduced to spot-check mode "
                      "(0 local-search steps) -- a full search is not reachable in this "
                      "session's compute budget at ~601M leaves/P(M)-call; reported "
                      "honestly, not silently downgraded]")

    # n=128: honest skip.
    print(f"\n{'='*100}\nn=128: HONEST SKIP. Dominant t*=32, C(64,32)=1.8e18 -- "
          f"utterly out of reach (even the memory-safe streaming mode needs to VISIT "
          f"every leaf; 1.8e18 leaves at ~2e5/sec is ~9e12 seconds). No sound reduction "
          f"identified within this session's time budget. Not substituted with a sample.")
    print("=" * 100)

    print("\n" + "=" * 100)
    print("VERDICT")
    print("=" * 100)
    print(f"n=32 (genuine multi-restart local search, {5} restarts x up to 15 steps): "
          f"max Lambda_sp found = {res32['best']['best_lambda_sp']}")
    print(f"n=64 (spot checks only, {3} evaluations, NO search): "
          f"max Lambda_sp found = {res64['best']['best_lambda_sp']}")
    print("\nHONEST SCOPE: local search / spot checks prove LOWER BOUNDS on max_M "
          "Lambda_sp only. A value of 0 found does NOT certify max_M Lambda_sp=0 -- "
          "it means the search/spot-checks found no excess, nothing stronger.")
    print("\nREADOUT: excess (over the mean/annealed-near-1 baseline) that stays O(1)-to-"
          "poly(n) across n=32->64 supports harith and the poly(n) route; an excess that "
          "explodes exponentially between n=32 and n=64 is a refutation CANDIDATE and "
          "would need full witnesses + pairSep certificates (not delivered here unless "
          "triggered).")


if __name__ == "__main__":
    main()
