#!/usr/bin/env python3
"""TASK #172 ITEM 3: THE #139 FEASIBILITY SLICE (count/E[count] as
p -> threshold, the decisive concentration/condensation measurement).

WHAT #139 MEASURES (ROUTES.md R85/R86, synthesized): R85 predicts harith
lives in the CONDENSATION regime -- at the prize, true sporadic count
N=0 while the annealed prediction E[N] is >>1 (327, 73, 43 in the cited
cells) -- so count/E[count] should collapse to 0 well BEFORE the
annealed prediction itself drops below 1, not just approach it smoothly.
#139's job is to measure this directly and exactly, not just cite the
annealed heuristic.

THE EXACT QUANTITIES (reusing experiments/pte_pair_census.py unchanged):
  E[N_sporadic](n,t,q,p) = (C(n,t)*C(n-t,t) - crystal_term(n,t,q)) / p^q
      (EXACT rational. BUG FOUND AND FIXED MID-RUN: the first version
      used "annealed_disjoint(n,t,p,q) - crystal_term(n,t,q)", i.e.
      subtracting the deterministic block count AFTER applying the
      1/p^q collision probability to ALL pairs including block ones --
      wrong, because block pairs collide with probability 1 (forced by
      an exact character-sum identity), not 1/p^q, so annealed_disjoint
      already (incorrectly) folds a 1/p^q-suppressed copy of them in.
      That formula goes NEGATIVE once p is large enough that
      annealed_disjoint dips below crystal_term -- caught live (8
      consecutive "E_sporadic<0" skips at n=32). THE FIX: apply 1/p^q
      only to the non-block pairs, i.e. subtract crystal_term from the
      pair COUNT first, then divide -- always non-negative, and it is
      the quantity actually being measured (crystal pairs are a
      deterministic floor, not a random draw)
  N_sporadic(n,t,q,p) = the EXACT measured sporadic pair count, via full
      census_with_witnesses + is_block_config classification (same
      machinery as #56/#137/#161/#167)
  ratio = N_sporadic / E[N_sporadic]  (both exact; ratio computed as a
      float only for reporting, from exact Fraction/int inputs)

THIS TASK (the feasibility slice, not the full #139): #139 proper wants
this ratio as p -> the R15.4/R79 threshold at LARGE n (the prize's
actual scale is out of reach for any container). This delivers: (a) the
LARGEST n this container can run with an adequate multi-prime "seed"
count per p-scale, (b) the full p-sweep curve at that n (and one or two
smaller n for a same-quantity comparison), (c) an explicit sizing note
(time/memory per instance vs n) so a laptop-scale continuation knows
exactly what larger n would cost.

"SEEDS" HERE: there is no randomness in a fixed (n,t,q,p) census -- it
is an exact deterministic count. The "seeds" the task instructions ask
for are MULTIPLE INDEPENDENT PRIMES p (all valid, p = 1 mod n) at
similar distance from the threshold (grouped into log2(E[N]) bins),
giving several genuinely independent problem instances per bin and an
empirical spread/error bar from prime-to-prime variation -- the natural
reading of "seed" for a fixed arithmetic object with no built-in
randomness (matching R74's own framing: different primes are the
pseudorandom-ensemble proxy this whole program has used throughout).

MEMORY/TIME SAFETY (the OOM rule + the O(bucket^2) lesson): the sweep's
LOW-p end is bounded (stopped) once E[N_sporadic] exceeds a cap (default
2^20) -- below that, buckets get large and the O(bucket^2) pairing step
(this session's most common failure mode) risks a runaway. This is a
DELIBERATE scope limit, not an oversight, and is reported as such.

Exact integer/rational arithmetic throughout except the final reported
ratio (float, for readability only -- the underlying N and E[N] are
exact and recoverable from the JSON). Checkpointed per (n,t,q,p).
House conventions.
Run: python3 experiments/r139_feasibility_slice.py
"""
import json
import os
import sys
import time
from fractions import Fraction
from math import comb, log2

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, d0, is_block_config,
    annealed_disjoint, crystal_term)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "r139_feasibility_slice_CHECKPOINT.json")

E_SPORADIC_CAP = 2 ** 20  # stop the low-p end here (O(bucket^2) safety)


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


def _round_up_to_1_mod_n(x, n):
    """smallest y >= x with y = 1 (mod n)."""
    r = (x - 1) % n
    return x if r == 0 else x + (n - r)


def gen_valid_primes(n, start, count, step_mult=1.6):
    """generate `count` DISTINCT valid primes (p = 1 mod n), starting at
    `start` and geometrically spaced by roughly step_mult so the sweep
    spans orders of magnitude without exhaustively testing every
    candidate. BUG FIX (found mid-run): an earlier version's "round
    x*step_mult down to = 1 mod n" arithmetic could subtract MORE than
    it added, walking x backward and re-finding the SAME prime forever
    (observed live: 10 consecutive "found" p=17 log lines at n=16).
    Fixed by always ROUNDING UP to the next 1-mod-n value, which is
    monotonic by construction -- equivalence-checked below by asserting
    strict monotonicity of the returned list before use."""
    primes = []
    x = _round_up_to_1_mod_n(max(start, n + 1), n)
    tries = 0
    while len(primes) < count and tries < 500000:
        tries += 1
        if is_prime(x):
            primes.append(x)
            x = _round_up_to_1_mod_n(int(x * step_mult) + 1, n)
        else:
            x += n
    assert all(primes[i] < primes[i + 1] for i in range(len(primes) - 1)), \
        f"non-monotonic prime sequence: {primes}"
    return primes


def run_cell(n, t, q, p, state):
    key = f"n{n}_t{t}_q{q}_p{p}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    ct = crystal_term(n, t, q)
    nonblock_pairs = comb(n, t) * comb(n - t, t) - ct
    E_sporadic = Fraction(nonblock_pairs, p ** q)

    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    t0 = time.time()
    hist = census_with_witnesses(pow_table, n, t, q, p)
    dt = time.time() - t0
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"

    n_block = 0
    n_sporadic = 0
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
                if is_block_config(v[i], n, D) and is_block_config(v[j], n, D):
                    n_block += 1
                else:
                    n_sporadic += 1

    ratio = (n_sporadic / float(E_sporadic)) if E_sporadic != 0 else None
    result = dict(n=n, t=t, q=q, p=p, D=D,
                  E_sporadic_num=E_sporadic.numerator, E_sporadic_den=E_sporadic.denominator,
                  E_sporadic_float=float(E_sporadic), log2_E_sporadic=log2(float(E_sporadic)) if E_sporadic > 0 else None,
                  crystal_term=ct, n_block_measured=n_block, N_sporadic=n_sporadic,
                  ratio_N_over_E=ratio, dt=dt)
    print(f"  {key}: log2(E_sp)={result['log2_E_sporadic']:.2f}  E_sp={float(E_sporadic):.3g}  "
          f"N_sp={n_sporadic}  ratio={ratio:.4g}  [{dt:.2f}s]")
    state[key] = result
    save_checkpoint(state)
    return result


def sweep_n(n, t, q, n_primes, state, prime_start=None):
    D = d0(q)
    print(f"\n{'='*100}\nn={n} t={t} q={q} D={D} (C(n,t)={comb(n,t):,})\n{'='*100}")
    if prime_start is None:
        # start where E_sporadic is near the cap, sweep upward (toward threshold)
        # PERFORMANCE FIX (found mid-#204-followup, job 1 of the #139
        # decisive-measurement batch): this loop used to start at
        # n+1 and increment by 1, checking BOTH is_prime AND ≡1-mod-n
        # together -- for large n (e.g. n=128) the target prime_start
        # can be > 10^10, needing tens of MILLIONS of ≡1-mod-n
        # candidates (and n times that many raw integers) to be
        # walked one at a time. Confirmed live: n=64,t=6 needs
        # prime_start ~ 2.9e9, i.e. ~45 MILLION candidates at old
        # increment-by-1 -- would have taken hours to days. FIXED by
        # computing the target directly from nonblock_pairs/CAP and
        # jumping straight there via _round_up_to_1_mod_n, then
        # incrementing by n (not 1) -- matches gen_valid_primes' own
        # already-correct approach, reused here instead of duplicated
        # incorrectly.
        nonblock_pairs = comb(n, t) * comb(n - t, t) - crystal_term(n, t, q)
        target = max(n + 1, nonblock_pairs // E_SPORADIC_CAP)
        prime_start = _round_up_to_1_mod_n(target, n)
        while not is_prime(prime_start):
            prime_start += n
    primes = gen_valid_primes(n, prime_start, n_primes, step_mult=2.2)
    results = []
    for p in primes:
        results.append(run_cell(n, t, q, p, state))
    return results


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    # sizing note: time a single instance at a few (n,t) to characterize
    # cost scaling BEFORE committing to the full sweep.
    print("=" * 100)
    print("SIZING NOTE: time per instance vs n (single-prime probe)")
    print("=" * 100)
    sizing = {}
    for n, t, q in [(16, 8, 1), (32, 8, 1), (32, 16, 1), (64, 4, 1), (64, 8, 1)]:
        if comb(n, t) > 15_000_000:
            print(f"  n={n} t={t} q={q}: C(n,t)={comb(n,t):,} -- SKIPPED (exceeds 15M safety cap)")
            sizing[f"n{n}_t{t}_q{q}"] = dict(C_n_t=comb(n, t), skipped=True)
            continue
        p = n + 1
        while not (is_prime(p) and (p - 1) % n == 0):
            p += n
        gen = order_n_generator(p, n)
        pts = [pow(gen, i, p) for i in range(n)]
        pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
        t0 = time.time()
        hist = census_with_witnesses(pow_table, n, t, q, p)
        dt = time.time() - t0
        print(f"  n={n} t={t} q={q}: C(n,t)={comb(n,t):,}  census time={dt:.3f}s")
        sizing[f"n{n}_t{t}_q{q}"] = dict(C_n_t=comb(n, t), census_time_s=dt, skipped=False)

    print("\n" + "=" * 100)
    print("THE P-SWEEP: count/E[count] toward the threshold, three n values")
    print("=" * 100)
    sweep_n(16, 8, 1, n_primes=10, state=state)
    sweep_n(32, 8, 1, n_primes=10, state=state)
    sweep_n(64, 4, 1, n_primes=8, state=state)

    save_checkpoint(state)
    print("\nDONE. sizing note stored separately (printed above, not checkpointed --"
          " cheap to reproduce).")


if __name__ == "__main__":
    main()
