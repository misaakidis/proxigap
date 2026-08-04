#!/usr/bin/env python3
"""R244-COSTED FOLLOW-UP: REPLICATES AT FIXED log2 E, n=128 -- the wiggle
question.  R244's adjudication of the #139 threshold slice (commit 4ae01e9)
found that every log2E point had ONE PRIME, while neighbouring counts swing
by 12x, so "arithmetic sensitivity to the individual prime" vs "structure
in E" was not decidable from those data.  This script supplies the missing
replicates: at n=128, t=4, q=1, D=2, three fixed log2E targets spanning the
crash bracket (14.0, 13.5, 13.0), and for EACH target 8-12 DISTINCT primes
p = 1 (mod 128) whose exact E lands within +/-0.05 of the target.  For every
prime: exact N_sporadic, exact E, ratio, and the count's divisibility
structure (gcd within target; divisibility by n, by 2n, and by the per-cell
quanta R244 measured).  The table answers: at FIXED E, how much does N vary
across primes -- large spread including zeros next to large counts
(prime-arithmetic wiggle) or small spread (N approximately a function of E)?

ENGINE: the numpy sorted-array collision finder of
experiments/threshold_slice_139.py, reused for the t=4, q=1, D=2 case
(pass 1: sort all C(n,4) syndrome values, extract duplicates; pass 2:
recover witness bitmasks for duplicated values only; bucket-0 carries all
block configs since every mu_2-coset {y, p-y} sums to 0 mod p).

HYGIENE FIX CARRIED IN -- THIS ACTIONS R112's TWICE-UNACTIONED FLAG.
R112 found (and R244 re-registered after it went unactioned a second time
in threshold_slice_139.py) that crystal_term(n,t,q) double-counts E-block
configs: at n=2^v an E-block configuration is counted once per admissible
E, so at n=128, t=4, q=1 crystal_term = 3,813,248 while the true D=2 block
pair count is 3,812,256 (the difference, 992 = C(32,1)*C(31,1), is the E=4
family recounted).  The standing recommendation on record is "use
n_block_measured, which the run already computes exactly".  DONE HERE:
this script MEASURES n_block per cell (direct pairwise-disjointness count
over the bucket-0 block configs), ASSERTS the closed form
C(B,t/2)*C(B-t/2,t/2) equals the measurement, and uses the MEASURED value
in E's crystal term:
    E[N_sporadic] = (C(n,t)*C(n-t,t) - n_block_measured) / p^q
The old (crystal_term) E is also computed for the validation comparison
against the banked JSON; the correction is +992 on a ~1.0008e14 numerator
(~1e-11 relative) and changes no reported digit of any ratio.

VALIDATION (protocol step 1, hard-fail on mismatch): reproduce the banked
n=128 t=4 q=1 D=2 cell at p=4,918,895,489 -> N_sporadic=17,920,
n_block=3,812,256, old-formula E_num=100,079,181,854,752 (from
experiments/results_r139_feasibility_slice.json).

ALSO: the prior-JSON self-contradiction R244 flagged (its section 4) is
diagnosed at the end -- results_r139_feasibility_slice.json's
crash_windows["16"] and headline.four_n_table give DIFFERENT brackets for
the same n=16 cell; both entries are printed verbatim (the JSON is NOT
edited -- report only).

EXACT ENUMERATION THROUGHOUT -- deterministic, no sampling, no seed.
E exact rational; floats for display only.  HARD BUDGET ~20 min: no new
cell is launched after BUDGET_S of wall-clock.

Run: python3 experiments/replicates_fixed_E_128.py
"""
import json
import os
import sys
import time
from fractions import Fraction
from functools import reduce
from math import comb, gcd, log2

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, crystal_term)
from experiments.r139_feasibility_slice import _round_up_to_1_mod_n  # noqa: E402

T0 = time.time()
BUDGET_S = 20 * 60

N_ = 128          # the whole script is the n=128, t=4, q=1, D=2 cell family
T_, Q_, D_ = 4, 1, 2
B_ = N_ // D_

TOTAL_PAIRS = comb(N_, T_) * comb(N_ - T_, T_)          # C(128,4)*C(124,4)
NBLOCK_CLOSED = comb(B_, T_ // D_) * comb(B_ - T_ // D_, T_ // D_)  # 3812256
CT_OLD = crystal_term(N_, T_, Q_)                        # 3813248 (overcounts)
M_CORR = TOTAL_PAIRS - NBLOCK_CLOSED   # corrected E numerator (hygiene fix)
M_OLD = TOTAL_PAIRS - CT_OLD           # old-formula E numerator (banked)

TARGETS = [14.0, 13.5, 13.0]
TOL = 0.05
PRIMES_PER_TARGET = 10   # within the mission's 8-12 band

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIOR_JSON_PATH = os.path.join(REPO, "experiments",
                               "results_r139_feasibility_slice.json")


def elapsed():
    return time.time() - T0


def fast_is_block_D2(bm, n):
    """D=2 block config <=> low and high halves of the bitmask identical
    (threshold_slice_139.py convention, validated there against
    pte_pair_census.is_block_config on every bucket-0 member)."""
    half = n // 2
    return (bm & ((1 << half) - 1)) == (bm >> half)


def cell_128(p):
    """One n=128, t=4, q=1, D=2 cell: exact N_sporadic and MEASURED n_block.
    Engine identical to threshold_slice_139.numpy_cell_t4 except that the
    block-block ordered disjoint pair count is MEASURED (pairwise
    disjointness over the bucket-0 block configs, via uint64 half-masks --
    a D=2 block mask has identical halves, so full-mask disjointness is
    half-mask disjointness) and E uses that measurement (hygiene fix)."""
    n, t = N_, T_
    assert is_prime(p) and (p - 1) % n == 0
    t0 = time.time()
    gen = order_n_generator(p, n)
    pts = np.array([pow(gen, i, p) for i in range(n)], dtype=np.int64)
    assert 4 * p < 2 ** 63, "int64 overflow guard"

    PS = np.concatenate([pts[k] + pts[k + 1:] for k in range(n - 1)])
    K_arr = np.concatenate([np.full(n - 1 - k, k, dtype=np.int32)
                            for k in range(n - 1)])
    L_arr = np.concatenate([np.arange(k + 1, n, dtype=np.int32)
                            for k in range(n - 1)])
    off = np.zeros(n + 1, dtype=np.int64)
    for k in range(n - 1):
        off[k + 1] = off[k] + (n - 1 - k)
    off[n] = off[n - 1]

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

    zero_bucket = buckets.get(0, [])
    blocks = [bm for bm in zero_bucket if fast_is_block_D2(bm, n)]
    nonblocks = [bm for bm in zero_bucket if not fast_is_block_D2(bm, n)]
    assert len(blocks) == comb(B_, T_ // D_), \
        f"bucket-0 block census {len(blocks)} != C({B_},{T_//D_})"

    # HYGIENE FIX: MEASURE the block-block ordered disjoint pair count.
    # Each D=2 block mask has identical 64-bit halves; disjointness of two
    # full masks <=> disjointness of their low halves (uint64, numpy).
    halves = np.array([bm & ((1 << (n // 2)) - 1) for bm in blocks],
                      dtype=np.uint64)
    n_block_measured = int(np.count_nonzero(
        (halves[:, None] & halves[None, :]) == 0))  # diagonal self-AND != 0
    assert n_block_measured == NBLOCK_CLOSED, \
        f"measured n_block {n_block_measured} != closed form {NBLOCK_CLOSED}"

    n_sporadic = 0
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

    E_corr = Fraction(TOTAL_PAIRS - n_block_measured, p)   # hygiene-fixed E
    E_old = Fraction(M_OLD, p)                             # banked formula
    dt = time.time() - t0
    return dict(p=p, N_sporadic=n_sporadic, n_block_measured=n_block_measured,
                E_corr=E_corr, E_old=E_old,
                ratio=n_sporadic / float(E_corr), dt=dt)


# ============================================================
# prime enumeration at fixed log2E targets
# ============================================================

def primes_at_target(tau, count):
    """`count` distinct primes p = 1 (mod 128) with
    |log2(M_CORR/p) - tau| <= TOL, evenly spread across the admissible
    window (deterministic: linspace seeds in log2 p, rounded up to the
    next valid prime)."""
    p_lo = M_CORR / 2 ** (tau + TOL)     # smaller p <-> larger E
    p_hi = M_CORR / 2 ** (tau - TOL)
    out = []
    n_seeds = count + 4                  # headroom for dedupe/edge losses
    for s in range(n_seeds):
        lg = log2(p_lo) + (s + 0.5) / n_seeds * (log2(p_hi) - log2(p_lo))
        cand = _round_up_to_1_mod_n(int(2 ** lg), N_)
        while not is_prime(cand):
            cand += N_
        if p_lo <= cand <= p_hi and cand not in out:
            l2E = log2(M_CORR / cand)
            assert abs(l2E - tau) <= TOL + 1e-9
            out.append(cand)
        if len(out) == count:
            break
    return out


# ============================================================
# main
# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    print(f"constants: n={N_} t={T_} q={Q_} D={D_} B={B_}")
    print(f"  total ordered disjoint pairs C(128,4)*C(124,4) = {TOTAL_PAIRS:,}")
    print(f"  n_block closed form C(64,2)*C(62,2)            = {NBLOCK_CLOSED:,}")
    print(f"  crystal_term(128,4,1) (OLD, overcounts)        = {CT_OLD:,}"
          f"   (overcount = E=4 family = C(32,1)*C(31,1) = {CT_OLD - NBLOCK_CLOSED})")
    print(f"  E numerator, hygiene-fixed  M_corr = {M_CORR:,}")
    print(f"  E numerator, old formula    M_old  = {M_OLD:,}"
          f"   (M_corr - M_old = {M_CORR - M_OLD})")
    print()

    # ---- prior quanta (R244 section 3), recomputed from the banked JSON ----
    PRIOR = json.load(open(PRIOR_JSON_PATH))
    banked_128 = [r["N_sporadic"] for r in PRIOR["per_n_data"]["128"]
                  if r["N_sporadic"]]
    Q_banked = reduce(gcd, banked_128)
    # the three n=128 refinement cells of threshold_slice_139_out.txt
    # (commit 4ae01e9): N = 14080, 8960, 8960 -- R244's "new run" quantum
    newrun_128 = [14080, 8960, 8960]
    Q_newrun = reduce(gcd, newrun_128)
    print(f"R244-measured quanta for n=128 (recomputed here):")
    print(f"  gcd of banked nonzero counts {banked_128} = {Q_banked}"
          f"  (= 2n: {Q_banked == 2 * N_})")
    print(f"  gcd of 4ae01e9-run counts    {newrun_128} = {Q_newrun}")
    print()

    # ================= validation (protocol step 1) =================
    print("=" * 100)
    print("VALIDATION: reproduce the banked n=128 t=4 q=1 D=2 cell at "
          "p=4,918,895,489")
    print("=" * 100)
    v = cell_128(4918895489)
    exp_rows = [r for r in PRIOR["per_n_data"]["128"] if r["p"] == 4918895489]
    assert len(exp_rows) == 1
    er = exp_rows[0]
    okN = v["N_sporadic"] == er["N_sporadic"] == 17920
    oknb = v["n_block_measured"] == er["n_block_measured"] == 3812256
    okE = (v["E_old"].numerator == er["E_sporadic_num"] == 100079181854752
           and v["E_old"].denominator == er["E_sporadic_den"])
    print(f"  N_sporadic       = {v['N_sporadic']:,} (banked {er['N_sporadic']:,})"
          f"  -> {'MATCH' if okN else 'MISMATCH'}")
    print(f"  n_block MEASURED = {v['n_block_measured']:,} "
          f"(banked {er['n_block_measured']:,}, closed form {NBLOCK_CLOSED:,})"
          f"  -> {'MATCH' if oknb else 'MISMATCH'}")
    print(f"  E_old            = {v['E_old'].numerator:,}/{v['E_old'].denominator:,} "
          f"(banked {er['E_sporadic_num']:,}/{er['E_sporadic_den']:,})"
          f"  -> {'MATCH' if okE else 'MISMATCH'}")
    print(f"  E_corr (hygiene-fixed) = {float(v['E_corr']):.6g} "
          f"(log2 {log2(float(v['E_corr'])):.6f}); "
          f"E_corr - E_old = {float(v['E_corr'] - v['E_old']):.3e}"
          f"   [{v['dt']:.1f}s]")
    if not (okN and oknb and okE):
        raise SystemExit("VALIDATION FAILED -- instrument broken, no "
                         "replicates run (protocol step 1)")
    print("  VALIDATION CELL REPRODUCED EXACTLY.\n")

    # ================= replicates at fixed log2E =================
    all_rows = {}
    for tau in TARGETS:
        primes = primes_at_target(tau, PRIMES_PER_TARGET)
        print("=" * 100)
        print(f"TARGET log2E = {tau}  (window +/-{TOL}: "
              f"p in [{M_CORR / 2**(tau+TOL):,.0f}, {M_CORR / 2**(tau-TOL):,.0f}], "
              f"{len(primes)} primes)")
        print("=" * 100)
        rows = []
        for p in primes:
            if elapsed() > BUDGET_S:
                print(f"  BUDGET STOP at {elapsed():.0f}s -- not launching "
                      f"p={p:,}")
                break
            r = cell_128(p)
            rows.append(r)
            E = float(r["E_corr"])
            N = r["N_sporadic"]
            print(f"  p={p:>13,}  E={E:>9.1f}  log2E={log2(E):>7.4f}  "
                  f"N={N:>7,}  ratio={r['ratio']:.4f}  "
                  f"N/n={N/N_:>6.1f}  N/(2n)={N/(2*N_):>6.1f}  [{r['dt']:.1f}s]")
        all_rows[tau] = rows
        print()

    # ================= full table + per-target statistics =================
    print("=" * 100)
    print("FULL REPLICATES TABLE (exact; E = (C(128,4)*C(124,4) - "
          "n_block_measured)/p, the hygiene-fixed formula)")
    print("=" * 100)
    hdr = (f"{'target':>7} {'p':>14} {'E':>10} {'log2E':>8} {'N_sporadic':>11} "
           f"{'ratio':>7} {'orbits':>7} {'N%n':>5} {'N%2n':>5} "
           f"{'N%'+str(Q_banked):>6} {'N%'+str(Q_newrun):>7}")
    print(hdr)
    print("-" * len(hdr))
    for tau in TARGETS:
        for r in all_rows[tau]:
            E = float(r["E_corr"])
            N = r["N_sporadic"]
            print(f"{tau:>7.1f} {r['p']:>14,} {E:>10.1f} {log2(E):>8.4f} "
                  f"{N:>11,} {r['ratio']:>7.4f} {N // (2*N_):>7} "
                  f"{N % N_:>5} {N % (2*N_):>5} "
                  f"{N % Q_banked:>6} {N % Q_newrun:>7}")

    print()
    print("=" * 100)
    print("PER-TARGET SPREAD STATISTICS")
    print("=" * 100)
    grand_nonzero = []
    for tau in TARGETS:
        rows = all_rows[tau]
        Ns = [r["N_sporadic"] for r in rows]
        nz = [N for N in Ns if N]
        zeros = sum(1 for N in Ns if N == 0)
        ratios = [r["ratio"] for r in rows]
        g = reduce(gcd, nz) if nz else 0
        grand_nonzero += nz
        print(f"target log2E={tau}: {len(rows)} primes, {zeros} zeros")
        if not nz:
            print("  N:      all zero")
        else:
            mm = ("inf (zero present)" if min(Ns) == 0
                  else f"{max(Ns)/min(Ns):.2f}")
            print(f"  N:      min={min(Ns):,}  max={max(Ns):,}  "
                  f"max/min={mm}  "
                  f"(nonzero: min={min(nz):,}  max={max(nz):,}  "
                  f"max/min={max(nz)/min(nz):.2f})")
            print(f"  ratio:  min={min(ratios):.4f}  max={max(ratios):.4f}  "
                  f"range={max(ratios)-min(ratios):.4f}")
            print(f"  gcd of nonzero N within target = {g:,}  "
                  f"(g/n={g//N_ if g % N_ == 0 else g/N_}, "
                  f"g%2n={'0' if g % (2*N_) == 0 else g % (2*N_)})")
            print(f"  orbit counts (N/2n): "
                  f"{sorted(N // (2*N_) for N in Ns)}")
        print()
    if grand_nonzero:
        G = reduce(gcd, grand_nonzero)
        print(f"gcd of ALL nonzero N this run = {G:,}  (= n? {G == N_}; "
              f"= 2n? {G == 2*N_}; divisible by 2n? {G % (2*N_) == 0})")
        print(f"every nonzero N divisible by n={N_}: "
              f"{all(N % N_ == 0 for N in grand_nonzero)}")
        print(f"every nonzero N divisible by 2n={2*N_}: "
              f"{all(N % (2*N_) == 0 for N in grand_nonzero)}")
        print(f"every nonzero N divisible by Q_banked={Q_banked}: "
              f"{all(N % Q_banked == 0 for N in grand_nonzero)}")
        print(f"every nonzero N divisible by Q_newrun={Q_newrun}: "
              f"{all(N % Q_newrun == 0 for N in grand_nonzero)}")

    # ================= JSON self-contradiction diagnosis =================
    print()
    print("=" * 100)
    print("DIAGNOSIS OF THE PRIOR-JSON SELF-CONTRADICTION R244 FLAGGED "
          "(report only -- the JSON is not edited)")
    print("=" * 100)
    print(f"file: {PRIOR_JSON_PATH}")
    print()
    print("The two entries that contradict on n=16's crash bracket:")
    print()
    print("ENTRY 1 -- crash_windows['16'], verbatim:")
    print(json.dumps(PRIOR["crash_windows"]["16"], indent=2))
    print()
    print("ENTRY 2 -- headline.four_n_table, verbatim:")
    print(json.dumps(PRIOR["headline"]["four_n_table"], indent=2))
    print()
    print("ENTRY 1 places the n=16 bracket at log2E 7.04 -> 5.73 (last "
          "nonzero p=97, N=128; first zero p=241).")
    print("ENTRY 2's n=16 clause says 'crashes between E~22 and E~10 (log2 E "
          "4.47->3.30)' (last nonzero p=577, N=32; first zero p=1297).")
    print("(headline.n_dependence_note repeats ENTRY 2's numbers: brackets "
          "'4.47-3.30, ...'.)")
    print()
    print("The four per_n_data['16'] rows that generate the ambiguity, "
          "verbatim (N is non-monotone in p: 128 -> 0 -> 32 -> 0, so 'last "
          "nonzero'/'first zero' picks different pairs depending on scan "
          "direction):")
    for p in (97, 241, 577, 1297):
        row = [r for r in PRIOR["per_n_data"]["16"] if r["p"] == p][0]
        print(json.dumps(row, indent=1))

    print()
    print(f"TOTAL WALL-CLOCK: {elapsed():.0f}s (budget {BUDGET_S}s)")


if __name__ == "__main__":
    main()
