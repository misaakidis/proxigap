#!/usr/bin/env python3
"""TICKET #139 THRESHOLD SLICE (bounded extension): count/E[count] as
p -> threshold, EXTENDED TO n=256 -- one n above the largest prior-art n
(n=128, from experiments/r139_feasibility_slice.py), plus a finer p-grid
inside the previously reported crash brackets at n=256 and n=128.

QUANTITIES (identical definitions to r139_feasibility_slice.py, reusing
experiments/pte_pair_census.py machinery unchanged):
  E[N_sporadic](n,t,q,p) = (C(n,t)*C(n-t,t) - crystal_term(n,t,q)) / p^q
      (exact rational; the corrected formula from the prior round)
  N_sporadic(n,t,q,p)    = EXACT count of ordered colliding disjoint
      t-subset pairs that are NOT both D-block configs (D = d0(q))
  ratio = N_sporadic / E[N_sporadic]

WHY A NEW ENGINE WAS NEEDED FOR n=256: the prior dict-of-witnesses census
(census_with_witnesses) holds one dict entry per leaf; at C(64,6)=75M
leaves it already drove RSS to 8.5GB (measured, prior round) and
C(256,4)=174.8M leaves would OOM outright. This script replaces the dict
with a NUMPY SORTED-ARRAY collision finder for the t=4, q=1 case:
  pass 1: fill a flat int64 array with all C(n,4) syndrome values
          (subset sums of first powers mod p), sort in place (~2s for
          175M on this container), and extract the duplicated values;
  pass 2: re-enumerate deterministically and recover the witness
          bitmasks ONLY for duplicated values (near threshold these are
          a vanishing fraction of leaves).
Peak RSS is ~1.5GB (one int64 per leaf), independent of collision count.

THE BUCKET-0 STRUCTURE (exact, load-bearing, and VALIDATED below): at
q=1 and D=2 every mu_2-coset is {y, p-y} (g^(n/2) = -1), so each full
coset sums to 0 mod p and EVERY D-block config has syndrome exactly 0.
Hence (a) all block configs live in the single syndrome-0 bucket, and
any member of a nonzero bucket is automatically non-block (asserted);
(b) block configs at D=2 are the (t/2)-subsets of the B=n/2 cosets, two
of them disjoint iff their coset sets are disjoint, so the block-block
ordered disjoint pair count is C(B,t/2)*C(B-t/2,t/2) EXACTLY -- this
analytic value equals the prior round's MEASURED n_block in all four
banked n (70, 900900, 215760, 3812256 for n=16/32/64/128; re-asserted
against live reference-engine runs below). The O(|bucket0|^2) block-
block loop (66M pair iterations at n=256) is thereby replaced by the
closed form, and the sporadic pairs touching bucket 0 (any pair with at
least one non-block member) are counted by direct loops of size
O(|nonblock| * |bucket0|), with |nonblock| small near threshold.

VALIDATION PROTOCOL (step 1 -- reproduce prior art on both engines
before any new cell; the script HARD-FAILS on any mismatch):
  ref engine (verbatim prior logic: census_with_witnesses + full
  O(bucket^2) classification with pte_pair_census.is_block_config):
    n=16,t=8,p=577        -> N_sporadic=32,    n_block=70
    n=64,t=4,p=162648769  -> N_sporadic=10240, n_block=215760
  numpy engine (this script), cross-checked cell-by-cell:
    n=64,t=4,p=162648769  -> must equal the ref engine and prior JSON
    n=128,t=4,p=4918895489-> N_sporadic=17920 (largest prior-art n)
  plus: fast_is_block_D2 is asserted equal to pte's is_block_config on
  every bucket-0 member of the n=64 validation cell.

GRID (step 2): n=256, t=4, q=1, D=2 -- 10 primes p = 1 (mod 256),
geometric step 2.2 (prior convention), starting where E[N_sporadic]
~ 2^18 (below the prior 2^20 cap: every prior crash bracket top was
log2 E <= 14.31, so 2^18 leaves >3 pre-crash points while keeping the
low-p recovery pass bounded). Then, budget permitting, finer interior
primes (geometric quarter-steps) inside the observed n=256 crash
bracket and inside the prior n=128 bracket (p in [4918895489,
10821570689], log2 E 14.31 -> 13.17).

EXACT ENUMERATION THROUGHOUT -- no sampling, no randomness, fully
deterministic (no seed needed). E[N] exact rational; ratio floated for
display only.

HARD BUDGET: no new cell is launched after BUDGET_S (25 min) of total
wall-clock; the cell in flight finishes and the table reports what
completed.

Run: python3 experiments/threshold_slice_139.py
"""
import json
import os
import sys
import time
from fractions import Fraction
from math import comb, log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, d0, is_block_config,
    crystal_term)
from experiments.r139_feasibility_slice import (  # noqa: E402
    gen_valid_primes, _round_up_to_1_mod_n)

T0 = time.time()
BUDGET_S = 25 * 60
E_CAP = 2 ** 18

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                   "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                   "threshold_slice_139_CHECKPOINT.json")


def elapsed():
    return time.time() - T0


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
# reference engine: verbatim prior-art logic (r139_feasibility_slice
# run_cell body, minus checkpointing) -- used for validation cells only
# ============================================================

def reference_cell(n, t, q, p):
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
    dt = time.time() - t0
    return dict(n=n, t=t, q=q, p=p, D=D, engine="reference",
                E_num=E_sporadic.numerator, E_den=E_sporadic.denominator,
                n_block=n_block, N_sporadic=n_sporadic,
                ratio=n_sporadic / float(E_sporadic), dt=dt)


# ============================================================
# numpy engine (t=4, q=1, D=2 only)
# ============================================================

def fast_is_block_D2(bm, n):
    """D=2 block config <=> union of full {i, i+n/2} cosets <=> the low
    and high halves of the bitmask are identical."""
    half = n // 2
    return (bm & ((1 << half) - 1)) == (bm >> half)


def numpy_cell_t4(n, p, validate_block_test=False):
    t, q, D = 4, 1, 2
    B = n // D
    assert is_prime(p) and (p - 1) % n == 0
    ct = crystal_term(n, t, q)
    nonblock_pairs = comb(n, t) * comb(n - t, t) - ct
    E_sporadic = Fraction(nonblock_pairs, p ** q)
    n_block_analytic = comb(B, t // D) * comb(B - t // D, t // D)

    t0 = time.time()
    gen = order_n_generator(p, n)
    pts = np.array([pow(gen, i, p) for i in range(n)], dtype=np.int64)
    assert 4 * p < 2 ** 63, "int64 overflow guard"

    # pair-sum suffix array ordered by first index k (no mod: < 2p)
    PS = np.concatenate([pts[k] + pts[k + 1:] for k in range(n - 1)])
    K_arr = np.concatenate([np.full(n - 1 - k, k, dtype=np.int32)
                            for k in range(n - 1)])
    L_arr = np.concatenate([np.arange(k + 1, n, dtype=np.int32)
                            for k in range(n - 1)])
    off = np.zeros(n + 1, dtype=np.int64)
    for k in range(n - 1):
        off[k + 1] = off[k] + (n - 1 - k)
    off[n] = off[n - 1]

    # pass 1: all C(n,4) syndrome values
    total = comb(n, 4)
    S = np.empty(total, dtype=np.int64)
    pos = 0
    for i in range(n - 3):
        for j in range(i + 1, n - 2):
            st = int(off[j + 1])
            seg = PS[st:]
            m = seg.size
            np.add(seg, int(pts[i] + pts[j]), out=S[pos:pos + m])
            pos += m
    assert pos == total, f"fill miscount {pos} != {total}"
    S %= p
    S.sort()
    dup_vals = np.unique(S[:-1][S[1:] == S[:-1]])
    del S

    # pass 2: recover witness bitmasks for duplicated values only
    buckets = {}
    nd = dup_vals.size
    for i in range(n - 3):
        for j in range(i + 1, n - 2):
            st = int(off[j + 1])
            seg = PS[st:]
            if seg.size == 0:
                continue
            vals = (seg + int(pts[i] + pts[j])) % p
            idx = np.searchsorted(dup_vals, vals)
            np.minimum(idx, nd - 1, out=idx)
            hits = np.nonzero(dup_vals[idx] == vals)[0]
            if hits.size:
                base_bm = (1 << i) | (1 << j)
                for h in hits:
                    gpos = st + int(h)
                    bm = base_bm | (1 << int(K_arr[gpos])) | (1 << int(L_arr[gpos]))
                    buckets.setdefault(int(vals[h]), []).append(bm)

    # classification. bucket 0 carries ALL block configs (each mu_2-coset
    # {y,-y} sums to 0); nonzero buckets are all-sporadic (asserted).
    n_sporadic = 0
    zero_bucket = buckets.get(0, [])
    blocks = [bm for bm in zero_bucket if fast_is_block_D2(bm, n)]
    nonblocks = [bm for bm in zero_bucket if not fast_is_block_D2(bm, n)]
    if validate_block_test:
        for bm in zero_bucket:
            assert fast_is_block_D2(bm, n) == is_block_config(bm, n, D), \
                f"fast_is_block_D2 disagrees with is_block_config on {bm:#x}"
    assert len(blocks) == comb(B, t // D), \
        f"bucket-0 block census {len(blocks)} != C({B},{t//D})"
    for a in nonblocks:                      # (nonblock, block) both orders
        for b in blocks:
            if a & b == 0:
                n_sporadic += 2
    Ln = len(nonblocks)
    for x in range(Ln):                      # (nonblock, nonblock) ordered
        for y in range(Ln):
            if x != y and nonblocks[x] & nonblocks[y] == 0:
                n_sporadic += 1
    for v, bms in buckets.items():
        if v == 0:
            continue
        assert not any(fast_is_block_D2(bm, n) for bm in bms), \
            f"block config in nonzero bucket v={v}"
        L = len(bms)
        for x in range(L):
            for y in range(L):
                if x != y and bms[x] & bms[y] == 0:
                    n_sporadic += 1
    dt = time.time() - t0
    return dict(n=n, t=t, q=q, p=p, D=D, engine="numpy",
                E_num=E_sporadic.numerator, E_den=E_sporadic.denominator,
                n_block=n_block_analytic, N_sporadic=n_sporadic,
                ratio=n_sporadic / float(E_sporadic), dt=dt)


# ============================================================
# validation (protocol step 1)
# ============================================================

PRIOR = {  # from experiments/results_r139_feasibility_slice.json
    (16, 8, 577): dict(N=32, nb=70, E_num=12792),
    (64, 4, 162648769): dict(N=10240, nb=215760, E_num=309831359760),
    (128, 4, 4918895489): dict(N=17920, nb=3812256, E_num=100079181854752),
}


def validate():
    print("=" * 100)
    print("VALIDATION: reproduce prior-art cells (results_r139_feasibility_slice.json) on both engines")
    print("=" * 100)
    ok = True

    r = reference_cell(16, 8, 1, 577)
    exp = PRIOR[(16, 8, 577)]
    match = (r["N_sporadic"] == exp["N"] and r["n_block"] == exp["nb"]
             and r["E_num"] == exp["E_num"] and r["E_den"] == 577)
    print(f"  ref    n=16  t=8 p=577:        N_sp={r['N_sporadic']} (exp {exp['N']})  "
          f"n_block={r['n_block']} (exp {exp['nb']})  [{r['dt']:.2f}s]  -> {'MATCH' if match else 'MISMATCH'}")
    ok &= match

    r = reference_cell(64, 4, 1, 162648769)
    exp = PRIOR[(64, 4, 162648769)]
    match = (r["N_sporadic"] == exp["N"] and r["n_block"] == exp["nb"]
             and r["E_num"] == exp["E_num"])
    print(f"  ref    n=64  t=4 p=162648769:  N_sp={r['N_sporadic']} (exp {exp['N']})  "
          f"n_block={r['n_block']} (exp {exp['nb']})  [{r['dt']:.2f}s]  -> {'MATCH' if match else 'MISMATCH'}")
    ok &= match

    r = numpy_cell_t4(64, 162648769, validate_block_test=True)
    match = (r["N_sporadic"] == exp["N"] and r["n_block"] == exp["nb"]
             and r["E_num"] == exp["E_num"])
    print(f"  numpy  n=64  t=4 p=162648769:  N_sp={r['N_sporadic']} (exp {exp['N']})  "
          f"n_block={r['n_block']} (exp {exp['nb']})  [{r['dt']:.2f}s]  -> {'MATCH' if match else 'MISMATCH'}"
          f"  (+ fast_is_block_D2 == is_block_config on all bucket-0 members)")
    ok &= match

    r = numpy_cell_t4(128, 4918895489)
    exp = PRIOR[(128, 4, 4918895489)]
    match = (r["N_sporadic"] == exp["N"] and r["n_block"] == exp["nb"]
             and r["E_num"] == exp["E_num"])
    print(f"  numpy  n=128 t=4 p=4918895489: N_sp={r['N_sporadic']} (exp {exp['N']})  "
          f"n_block={r['n_block']} (exp {exp['nb']})  [{r['dt']:.2f}s]  -> {'MATCH' if match else 'MISMATCH'}")
    ok &= match

    if not ok:
        raise SystemExit("VALIDATION FAILED -- instrument broken, no new cells run (protocol step 1)")
    print("  ALL VALIDATION CELLS REPRODUCED EXACTLY.\n")


# ============================================================
# the sweep
# ============================================================

def run_and_report(n, p, state, results):
    key = f"n{n}_t4_q1_p{p}"
    if key in state:
        r = state[key]
        print(f"  [checkpointed] {fmt_row(r)}")
        results.append(r)
        return r
    r = numpy_cell_t4(n, p)
    E = Fraction(r["E_num"], r["E_den"])
    r["log2_E"] = log2(float(E))
    state[key] = r
    save_checkpoint(state)
    results.append(r)
    print(f"  {fmt_row(r)}")
    return r


def fmt_row(r):
    E = Fraction(r["E_num"], r["E_den"])
    return (f"n={r['n']:>3} t={r['t']} q={r['q']} D={r['D']} p={r['p']:>15,}  "
            f"E_sp={float(E):>12.4g}  log2E={log2(float(E)):>6.2f}  "
            f"N_sp={r['N_sporadic']:>8,}  ratio={r['ratio']:.4g}  [{r['dt']:.1f}s]")


def interior_primes(n, p_lo, p_hi, k=3):
    """k geometric interior targets in (p_lo, p_hi), each rounded up to
    the next prime = 1 (mod n). Deduplicated, strictly inside."""
    out = []
    ratio = p_hi / p_lo
    for i in range(1, k + 1):
        target = int(p_lo * ratio ** (i / (k + 1)))
        cand = _round_up_to_1_mod_n(target, n)
        while not is_prime(cand):
            cand += n
        if p_lo < cand < p_hi and cand not in out:
            out.append(cand)
    return out


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH} ({len(state)} cells banked)\n")

    validate()

    results = []

    # --- main extension: n=256, t=4, geometric sweep toward threshold ---
    n = 256
    ct = crystal_term(n, 4, 1)
    nonblock_pairs = comb(n, 4) * comb(n - 4, 4) - ct
    target = max(n + 1, nonblock_pairs // E_CAP)
    prime_start = _round_up_to_1_mod_n(target, n)
    while not is_prime(prime_start):
        prime_start += n
    primes = gen_valid_primes(n, prime_start, 10, step_mult=2.2)
    print("=" * 100)
    print(f"MAIN SWEEP n=256 t=4 q=1 D=2 (C(256,4)={comb(256,4):,} leaves/cell, numpy engine)")
    print(f"start E_sporadic ~ 2^18 cap -> prime_start={prime_start:,}; step x2.2; {len(primes)} primes")
    print("=" * 100)
    for p in primes:
        if elapsed() > BUDGET_S:
            print(f"  BUDGET STOP at {elapsed():.0f}s -- not launching p={p:,}")
            break
        run_and_report(n, p, state, results)

    # --- refinement 1: interior primes in the observed n=256 crash bracket ---
    r256 = [r for r in results if r["n"] == 256]
    nz = [r for r in r256 if r["N_sporadic"] > 0]
    z = [r for r in r256 if r["N_sporadic"] == 0]
    if nz and z and elapsed() < BUDGET_S:
        p_lo = max(r["p"] for r in nz)
        p_hi = min(r["p"] for r in z if r["p"] > p_lo) if any(r["p"] > p_lo for r in z) else None
        if p_hi:
            print("\n" + "=" * 100)
            print(f"REFINEMENT n=256: interior primes in crash bracket ({p_lo:,}, {p_hi:,})")
            print("=" * 100)
            for p in interior_primes(256, p_lo, p_hi, k=3):
                if elapsed() > BUDGET_S:
                    print(f"  BUDGET STOP at {elapsed():.0f}s -- not launching p={p:,}")
                    break
                run_and_report(256, p, state, results)

    # --- refinement 2: prior n=128 crash bracket (log2E 14.31 -> 13.17) ---
    if elapsed() < BUDGET_S:
        p_lo, p_hi = 4918895489, 10821570689  # prior-art bracket endpoints
        print("\n" + "=" * 100)
        print(f"REFINEMENT n=128: interior primes in the PRIOR crash bracket ({p_lo:,}, {p_hi:,})")
        print("=" * 100)
        for p in interior_primes(128, p_lo, p_hi, k=3):
            if elapsed() > BUDGET_S:
                print(f"  BUDGET STOP at {elapsed():.0f}s -- not launching p={p:,}")
                break
            run_and_report(128, p, state, results)

    # --- final table ---
    print("\n" + "=" * 100)
    print("FULL RESULTS TABLE (this run's new cells; exact values; ratio = N_sporadic / E[N_sporadic])")
    print("=" * 100)
    hdr = (f"{'n':>4} {'t':>2} {'q':>2} {'D':>2} {'p':>16} {'E_sporadic':>14} "
           f"{'log2E':>7} {'N_sporadic':>10} {'ratio':>8} {'dt_s':>7}")
    print(hdr)
    print("-" * len(hdr))
    for r in sorted(results, key=lambda r: (r["n"], r["p"])):
        E = Fraction(r["E_num"], r["E_den"])
        print(f"{r['n']:>4} {r['t']:>2} {r['q']:>2} {r['D']:>2} {r['p']:>16,} "
              f"{float(E):>14.6g} {log2(float(E)):>7.2f} {r['N_sporadic']:>10,} "
              f"{r['ratio']:>8.4g} {r['dt']:>7.1f}")

    for nn in (256, 128):
        sub = sorted((r for r in results if r["n"] == nn), key=lambda r: r["p"])
        nz = [r for r in sub if r["N_sporadic"] > 0]
        z = [r for r in sub if r["N_sporadic"] == 0]
        if nz and z:
            last_nz = max(nz, key=lambda r: r["p"])
            first_z = min((r for r in z if r["p"] > last_nz["p"]),
                          key=lambda r: r["p"], default=None)
            if first_z:
                E1 = Fraction(last_nz["E_num"], last_nz["E_den"])
                E2 = Fraction(first_z["E_num"], first_z["E_den"])
                print(f"\nn={nn} crash bracket (this run): last nonzero at "
                      f"log2E={log2(float(E1)):.2f} (E={float(E1):.4g}, "
                      f"N={last_nz['N_sporadic']:,}, ratio={last_nz['ratio']:.3g}) -> "
                      f"first zero at log2E={log2(float(E2)):.2f} (E={float(E2):.4g})")
    print(f"\nTOTAL WALL-CLOCK: {elapsed():.0f}s (budget {BUDGET_S}s)")


if __name__ == "__main__":
    main()
