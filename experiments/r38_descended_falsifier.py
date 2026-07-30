#!/usr/bin/env python3
"""NEW (cheap): the R38.6 descended-category falsifier -- K=1 SPECIAL
CASE (spec verbatim in ROUTES.md R38.6; full LLL-based K>1 curve
EXPLICITLY DEFERRED, see the honest-scope note at the bottom of this
docstring).

R38.6's spec: for n' in {16,32,64,128}, q' in {1,2,3}, p = 1 mod n',
K in {1,2,4,...}: enumerate c' in Z^n' with ||c'||_inf <= K, sum(c')=0,
sum_x c'(x)*g^(rx) = 0 mod p for all r <= q'; report the smallest K
at which a NON-D'-periodic solution appears (D' = d0(q')).

THE K=1 REDUCTION (why it needs no LLL): a K=1 vector with sum=0 and
entries in {-1,0,1} is EXACTLY c = 1_A - 1_B for disjoint A, B subset
mu_n' with |A|=|B|=t (t = number of +1 entries = number of -1 entries),
and "sum_x c(x)*g^(rx) = 0 mod p for r<=q'" is EXACTLY the PTE_q' syndrome
match sigma(A) = sigma(B) -- the OBJECT THIS WHOLE SESSION'S CENSUS
MACHINERY ALREADY MEASURES (experiments/pte_pair_census.py). So
"does a K=1 non-periodic solution exist" = "does a sporadic (non-block)
PTE_q' pair exist at this (n',q',p)", searched over ALL t (not one
fixed t, since K=1 solutions can have any support size).

METHOD: for each (n',q',p), sweep t = D', 2D', 3D', ... (the sizes
where a genuine PTE_q' pair test makes sense) up to the feasibility cap,
using the exact census (Horner-int-keyed, no witness-list unless a
sporadic hit is found, matching this session's memory-safe pattern),
classify every disjoint syndrome-matching pair as block/periodic
(both A and B are D'-block unions) or SPORADIC (K=1, non-periodic) --
reusing is_block_config from pte_pair_census.py. Report K*=1 the moment
ANY sporadic pair is found at ANY tested t; if none found across all
feasible t, report "K* > 1 within this feasibility scope" (NOT a proof
that K*>1 in general -- infeasible t values are explicitly listed as
unsearched).

MEMORY ESTIMATE (the OOM rule): capped at C(n',t) <= 15,000,000 per
cell (half this session's established ~30M safe-exhaustive cap, extra
margin since this script does a SWEEP over several t per cell).

Exact integer arithmetic throughout. Checkpointed per (n',q',p,t).

HONEST SCOPE NOTE: the FULL spec (K in {2,4,8,...} via LLL lattice
reduction on the (q'+1)-row constraint lattice) is NOT implemented here
-- LLL was not available as a library in this environment and a from-
scratch implementation was not attempted given the remaining time
budget for this round. This delivers ONLY the K=1 checkpoint (the
cheapest, and per R38.6's own framing the most informative single
value: "K*=1 for all cells would refute harith's small-n analogue
outright, the strongest possible outcome"). The K>1 curve remains open
and should be the explicit next step if this task is revisited.

Run: python3 experiments/r38_descended_falsifier.py
"""
import json
import os
import sys
import time
from math import comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, d0, is_block_config)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "r38_descended_falsifier_CHECKPOINT.json")

FEASIBILITY_CAP = 15_000_000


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


def check_t(n, t, q, p, D):
    """returns (found_sporadic, n_block_pairs, n_sporadic_pairs,
    example_sporadic_witness_or_None)."""
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
    hist = census_with_witnesses(pow_table, n, t, q, p)
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"
    n_block = 0
    n_sporadic = 0
    sporadic_witness = None
    for key, v in hist.items():
        if isinstance(v, int):
            continue
        L = len(v)
        for i in range(L):
            for j in range(L):
                if i == j:
                    continue
                if v[i] & v[j] != 0:
                    continue
                is_block = is_block_config(v[i], n, D) and is_block_config(v[j], n, D)
                if is_block:
                    n_block += 1
                else:
                    n_sporadic += 1
                    if sporadic_witness is None:
                        sporadic_witness = (v[i], v[j])
    return (n_sporadic > 0), n_block, n_sporadic, sporadic_witness


def bits(bm, n):
    return [i for i in range(n) if bm & (1 << i)]


def run_cell(n, q, p, state):
    key = f"n{n}_q{q}_p{p}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    print(f"--- n'={n} q'={q} p={p} (D'={D}) ---")
    t = D
    tested = []
    k_star_1_found = False
    witness_info = None
    while t <= n - D:
        if comb(n, t) > FEASIBILITY_CAP:
            print(f"    t={t}: C({n},{t})={comb(n,t):,} exceeds feasibility cap "
                  f"({FEASIBILITY_CAP:,}) -- skipping (and all larger t, monotone growth)")
            break
        t0 = time.time()
        found, n_block, n_sporadic, witness = check_t(n, t, q, p, D)
        dt = time.time() - t0
        tested.append(t)
        print(f"    t={t}: n_block_pairs={n_block}  n_sporadic_pairs={n_sporadic}  "
              f"K=1_non-periodic_found={found}  [{dt:.2f}s]")
        if found and not k_star_1_found:
            k_star_1_found = True
            witness_info = dict(t=t, A=bits(witness[0], n), B=bits(witness[1], n))
            print(f"    K*=1 already established at t={t} -- stopping this cell's "
                  f"sweep early (further t cannot change this cell's verdict, and "
                  f"sporadic-pair COUNTS explode with t at weak q, risking an "
                  f"unbounded pairing-step runtime for no additional information)")
            break
        t += D

    result = dict(n=n, q=q, p=p, D=D, t_values_tested=tested,
                  K_star_1_found=k_star_1_found, witness=witness_info,
                  scope_note="K=1 only; t values beyond the feasibility cap unsearched")
    verdict = ("K*=1 (a sporadic/non-periodic pair EXISTS at this cell)"
               if k_star_1_found else
               f"K* > 1 within tested t in {tested} (no sporadic pair found there)")
    print(f"  VERDICT for {key}: {verdict}\n")
    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    # (n', q', p): p chosen LARGE (arithmetic-regime, per the a1_repair
    # lesson this session: small q and small p give trivially abundant
    # gas, which is NOT the interesting K*=1 question -- we want to know
    # if K=1 solutions persist even where the block/crystal term should
    # dominate).
    cells = [
        (16, 1, 97), (16, 2, 97), (16, 3, 97),
        (32, 1, 6113), (32, 2, 449), (32, 3, 449),
        (64, 1, 25601), (64, 2, 641), (64, 3, 641),
        (128, 1, 106753), (128, 2, 769), (128, 3, 769),
    ]
    for n, q, p in cells:
        run_cell(n, q, p, state)

    print("=" * 100)
    print("VERDICT")
    print("=" * 100)
    n_kstar1 = sum(1 for r in state.values() if r["K_star_1_found"])
    print(f"{n_kstar1}/{len(state)} cells found a K*=1 (sporadic, non-periodic) solution.")
    if n_kstar1 == 0:
        print("K* > 1 at EVERY tested cell (within feasibility scope): the descended-"
              "category statement survives the K=1 checkpoint everywhere reachable. "
              "This does NOT prove K*>1 (unsearched t and all K>=2 remain open, and "
              "the FULL curve needs the LLL-based K>1 search this pass did not "
              "implement) but it is evidence AGAINST the 'K*=1 refutes harith's "
              "small-n analogue outright' outcome.")
    else:
        print("At least one cell has K*=1 -- report the witness(es) above in full; "
              "per R38.6 this would need adjudication against whether it sits at a "
              "shell where the descended statement's failure actually matters (see "
              "ROUTES R38.6's 1 < K* <= 2^l discussion).")


if __name__ == "__main__":
    main()
