#!/usr/bin/env python3
"""TASK #177 ITEM 3: THE COMPOSITE-n CENSUS -- an unprobed axis (checked
first, see blind_spot_check below), testing whether Z/(2^a 3^b)'s GRID
subgroup lattice admits TWO SEPARABLE transitions (one per prime),
unlike Z/2^k's CHAIN lattice which admits only one.

BLIND-SPOT CHECK (done before running anything new, per instruction):
searching experiments/*.py for actual domain sizes used (not loop
variables) finds composite n WAS already run in this repo -- but by a
DIFFERENT toolset asking a DIFFERENT question. experiments/
g1_mixed_radix_richer_forms.py, middle_m_sweep_part{A,B}.py,
tower_detector.py, c1_T2_census.py (and others) use Z[zeta_n] cyclotomic
reduction (not this session's F_p root-of-unity + pte_pair_census.py
machinery) at n in {12,20,24,28,30,40,44,48,56,80,88,96,112,...}, and
found: an odd prime factor q|n gives a Theta(n) syndrome-0 mu_q-coset
collision floor (the "GFA predictor"/no-glass conditional), vs O(1) for
a pure 2-power. THAT IS A REAL PRIOR RESULT, but it answers "does an odd
factor create MORE structure", not "do the 2-part and 3-part lose their
SEPARATE symmetries at DIFFERENT thresholds, with an intermediate phase
carrying only one". The latter has NOT been tested with the crystal/gas
census machinery (is_block_config/crystal_term) this whole session
(#56-#177) has built on -- that gap is real and this file closes it.

THE TEST: crystal_term(n,t,q) ALREADY sums over EVERY divisor E|n with
E>q and t%E==0 (not just 2-powers) -- so the corpus's own exact
combinatorial machinery is ALREADY general enough for composite n with
no modification. Two parts:
  (A) EXACT, closed-form: decompose crystal_term's sum by divisor E, to
      see exactly which E's are "alive" (E>q) as q sweeps -- cheap,
      exact, no census needed (pure combinatorics).
  (B) MEASURED: for n=2^a*3^b, pick a pure-2 divisor D_2 and a pure-3
      divisor D_3 with lcm(D_2,D_3) small enough to keep C(n,t)
      feasible at t=lcm(D_2,D_3). Run the EXACT census
      (census_with_witnesses, unchanged) and classify every disjoint
      syndrome-matching pair by (is_block_config(*,n,D_2),
      is_block_config(*,n,D_3)) into BOTH / ONLY_2 / ONLY_3 / NEITHER.
      A genuine "intermediate phase" shows ONLY_2 or ONLY_3 as the
      DOMINANT category in some q-window, not just a residual sliver.

MEMORY ESTIMATE (the OOM rule): D_2=2, D_3=3 (smallest nontrivial pure
divisors), t=lcm(2,3)=6 (smallest t testing both). C(n,6) for
n=12,24,36,48 is 924 / 134,596 / 1,947,792 / 12,271,512 -- all under
the 15M cap. n=72 needs C(72,6)=156,238,908, EXCEEDS the cap --
honest-skipped for part B (still included in part A, which is exact
combinatorics, not enumeration).

Exact integer arithmetic throughout. Checkpointed per (n,t,q) for part
B. House conventions.
Run: python3 experiments/composite_n_census.py
"""
import json
import os
import sys
import time
from math import comb, gcd

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, is_block_config, divisors)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "composite_n_census_CHECKPOINT.json")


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
# PART A: exact per-divisor crystal_term breakdown
# ============================================================

def crystal_term_breakdown(n, t, q):
    out = {}
    for E in divisors(n):
        if E <= q or n % E != 0 or t % E != 0:
            continue
        bc = n // E
        bn = t // E
        if bn == 0 or bn > bc:
            continue
        out[E] = comb(bc, bn) * comb(bc - bn, bn)
    return out


def part_a(n, t):
    print(f"--- PART A (exact): n={n} t={t}  divisors(n)={divisors(n)} ---")
    q_max = max(d for d in divisors(n) if t % d == 0)
    thresholds = {}
    for q in range(0, q_max + 1):
        bd = crystal_term_breakdown(n, t, q)
        active = sorted(bd.keys())
        print(f"  q={q}: active E = {active}")
        for E in active:
            thresholds.setdefault(E, []).append(q)
    # each E's own threshold (last q at which it is still active) is
    # exactly E-1, mechanically -- report it explicitly as the "trivial
    # per-divisor staircase", then separate 2-power vs 3-power vs mixed
    # divisors to see if the TWO PURE FAMILIES interleave with mixed
    # divisors or form two cleanly separated groups.
    twos = sorted(E for E in thresholds if E > 1 and all(p == 2 for p in _prime_factors(E)))
    threes = sorted(E for E in thresholds if E > 1 and all(p == 3 for p in _prime_factors(E)))
    mixed = sorted(E for E in thresholds if E > 1 and E not in twos and E not in threes)
    return dict(n=n, t=t, q_max=q_max, pure2_divisors=twos, pure3_divisors=threes,
                mixed_divisors=mixed,
                pure2_thresholds={E: E - 1 for E in twos},
                pure3_thresholds={E: E - 1 for E in threes},
                mixed_thresholds={E: E - 1 for E in mixed})


def _prime_factors(n):
    fs = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d)
            n //= d
        d += 1
    if n > 1:
        fs.add(n)
    return fs


# ============================================================
# PART B: measured two-symmetry classification
# ============================================================

def run_cell_b(n, t, q, D2, D3, state):
    key = f"n{n}_t{t}_q{q}_D2_{D2}_D3_{D3}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    # MID-RUN FIX (twice): the O(bucket^2) pairing cost at q=1 is
    # sum_buckets(L^2) ~ C(n,t)^2/p (num_buckets~p, avg bucket~C(n,t)/p).
    # A first fix targeting AVERAGE bucket ~2000 still left sum(L^2) at
    # 3.76 BILLION for n=36 (confirmed directly, would have taken
    # hours) -- averages hide the quadratic cost. Fixed properly by
    # targeting the SUM-OF-SQUARES itself (~10M, this session's
    # established safe pairing budget): p ~ C(n,t)^2 / 10^7.
    target_p = max(n + 1, comb(n, t) ** 2 // 10_000_000)
    p = target_p - (target_p % n) + 1
    while not (is_prime(p) and (p - 1) % n == 0):
        p += n
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    t0 = time.time()
    hist = census_with_witnesses(pow_table, n, t, q, p)
    dt = time.time() - t0
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"

    cats = dict(BOTH=0, ONLY_2=0, ONLY_3=0, NEITHER=0)
    for k, v in hist.items():
        if isinstance(v, int):
            continue
        L = len(v)
        for i in range(L):
            for j in range(L):
                if i == j:
                    continue
                if v[i] & v[j] != 0:
                    continue
                a2 = is_block_config(v[i], n, D2) and is_block_config(v[j], n, D2)
                a3 = is_block_config(v[i], n, D3) and is_block_config(v[j], n, D3)
                if a2 and a3:
                    cats["BOTH"] += 1
                elif a2:
                    cats["ONLY_2"] += 1
                elif a3:
                    cats["ONLY_3"] += 1
                else:
                    cats["NEITHER"] += 1
    tot = sum(cats.values())
    result = dict(n=n, t=t, q=q, p=p, D2=D2, D3=D3, total_pairs=tot, **cats, dt=dt)
    print(f"  n={n} t={t} q={q} p={p}: {cats}  total={tot}  [{dt:.2f}s]")
    state[key] = result
    save_checkpoint(state)
    return result


def part_b(n, t, D2, D3, q_list, state):
    print(f"\n--- PART B (measured): n={n} t={t} D2={D2} D3={D3} ---")
    results = []
    for q in q_list:
        results.append(run_cell_b(n, t, q, D2, D3, state))
    return results


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} part-B cells already done)\n")

    print("=" * 100)
    print("PART A: exact per-divisor crystal_term breakdown")
    print("=" * 100)
    a_results = {}
    for n, t in [(12, 6), (24, 12), (36, 18), (48, 24), (72, 36)]:
        r = part_a(n, t)
        a_results[f"n{n}_t{t}"] = r
        print(f"  pure-2 divisors={r['pure2_divisors']} (die at q=E-1: {r['pure2_thresholds']})")
        print(f"  pure-3 divisors={r['pure3_divisors']} (die at q=E-1: {r['pure3_thresholds']})")
        print(f"  mixed divisors={r['mixed_divisors']} (die at q=E-1: {r['mixed_thresholds']})")
        print()

    print("=" * 100)
    print("PART B: measured two-symmetry classification (D2=2, D3=3, t=6)")
    print("=" * 100)
    b_results = {}
    for n in [12, 24, 36, 48]:
        b_results[n] = part_b(n, 6, 2, 3, list(range(1, 7)), state)

    print("\n(headline comparison against the pure-2-power control to be assembled separately)")


if __name__ == "__main__":
    main()
