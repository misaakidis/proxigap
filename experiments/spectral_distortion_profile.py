#!/usr/bin/env python3
"""TASK #150: the spectral distortion profile D(l) (reconstructed spec --
TaskGet was not available as a tool in this environment; no formal P1-P4
ticket text was found anywhere in the committed repo (ROUTES.md, DEEP.md,
PREDICTIONS.md, corpus/ledger.json all searched). This is a builder
RECONSTRUCTION grounded directly in DEEP.md's "positivity skeleton"
brainstorm (item 2, the plateau/capacity prediction explicitly naming
#150) and the shell/v_2(r) framework established throughout DEEP.md
(the mass ladder, the 13-shell decomposition, "mode 12" as the single
top-shell row r=2^12 at the prize). Interpretive choices are flagged
throughout -- treat this as the best-effort computational realization
of the coordinator's summary, not a verified match to an inaccessible
formal spec.

THE SHELL STRUCTURE (grounded, not reconstructed): DEEP.md's band {1..q}
decomposes by v_2(r) (the 2-adic valuation of the row index) into shells
l = 0, 1, ..., L (q = 2^L here), with shell l containing rows
R_l = {r : v_2(r) = l}, multiplicity |R_l| ~ q/2^{l+1} (dyadic halving,
top shell a SINGLETON row r = q). GROUNDED FACT used to build a
shell-specific block size: for D = 2^{l+1}, D | r is IMPOSSIBLE for any
r in R_l (v_2(r) = l < l+1), so a full mu_D-coset vanishes identically
against EVERY row in shell l -- giving each shell l its own natural
crystal block size D_l = 2^{l+1}, independent of the others.

D(l) DEFINITION USED HERE ("per-shell excess mass", one of the three
candidates named in the coordinator's summary -- chosen because it
reuses this session's already-validated PTE-pair census machinery
exactly, unlike the other two which would need new machinery not
attempted given the time budget): run the ordinary PTE-pair census but
restricted to using ONLY shell l's rows R_l as the syndrome (a |R_l|-
dimensional constraint, not the full q-dimensional one), classify every
disjoint syndrome-matching pair as block (D_l-aligned) or sporadic, and
report
    D(l) := n_sporadic_pairs(l) / (n_sporadic_pairs(l) + n_block_pairs(l))
i.e. the sporadic MASS FRACTION at that shell (0 = fully crystal-
dominated / "plateau", 1 = fully gas / "cliff").

TESTS (interpreted from the coordinator's summary):
  P1 plateau:            D(l) ~ 0 for small l (the shallow/generic shells)
  P2 transition window:  a structured (non-monotonic-noise) rise near the
                          upper shells (rescaled analogue of "shells 11-12"
                          -- at our n this is near shell L-1, L)
  P3 divergence:         D(l) -> its max (full gas) at the TOP shell L
                          (the "mode 12" analogue: a SINGLE row, the most
                          information-starved constraint)
  P4 window-width scaling: repeat across n in {16,32,64} (q=n, i.e.
                          L=log2(n) -- the largest shell tower each n
                          admits), measure the transition WIDTH (number
                          of shells over which D(l) crosses from near-0
                          to near-max), compare against three candidate
                          laws: width ~ const (Slepian/log-width), width
                          ~ (1+log2 n)/2 (R88-daylight), width ~ n^{1/3}
                          (Airy/Tracy-Widom edge scaling)
  PLATEAU-COUNT = CAPACITY-COUNT (DEEP.md positivity-skeleton item 2):
                          count shells with D(l) below a plateau
                          threshold; compare to R71's capacity formula
                          (the number of admissible block sizes D | n
                          with D > 1, i.e. the number of levels the
                          crystal can occupy at this n -- the closest
                          literal reading of "capacity count" reachable
                          without the inaccessible formal definition).

MEMORY ESTIMATE (the OOM rule): t fixed at a small multiple of the
LARGEST D_l tested (D_L = n, so t = n/2 the finest feasible choice);
C(n,t) capped at n<=64 (C(64,32) infeasible -- capped smaller: t is
chosen so C(n,t) stays under 15M throughout, see per-n t choice below).

Exact integer arithmetic throughout. Checkpointed per (n,p,l).
House conventions (reconstruction caveat as above).
Run: python3 experiments/spectral_distortion_profile.py
"""
import json
import os
import sys
import time
from math import comb, log2

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, is_block_config)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "spectral_distortion_profile_CHECKPOINT.json")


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


def v2(r):
    c = 0
    while r % 2 == 0:
        r //= 2
        c += 1
    return c


def shell_rows(q, l):
    return [r for r in range(1, q + 1) if v2(r) == l]


# ------------------------------------------------------------------
# CORRECTED CONSTRUCTION (mid-run fix): rows sharing v_2(r)=l are
# GALOIS CONJUGATES of each other (for x in mu_n, x^r depends only on
# x^{2^l} raised to a UNIT power mod n/2^l when v_2(r)=l), so they are
# highly REDUNDANT as a joint constraint set -- confirmed directly: at
# n=16,t=8, shell l=1 (rows {2,6,10,14}, a nominally 4-dim syndrome)
# gave sporadic_frac=0.987, IDENTICAL at p=97 and p=4993, ruling out a
# small-prime artifact and pointing to genuine redundancy instead. The
# sensible "truncated recovery" reading is a CUMULATIVE band up to
# shell l (q_l = 2^{l+1}-1, the ordinary q-threshold this whole
# session's census machinery already uses), not a same-shell-only
# restriction. Reusing experiments/pte_pair_census.py's own
# crystal_term/d0/census machinery directly for this corrected version.
# ------------------------------------------------------------------
from experiments.pte_pair_census import crystal_term, d0 as d0_fn, census_with_witnesses as census_cumulative  # noqa: E402


def census_shell(n, t, p, rows):
    """LEGACY (same-shell-only) census -- kept for the record of the
    diagnosed redundancy above; NOT used by run_shell after the fix."""
    q_eff = len(rows)
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in rows) for x in pts]
    hist = {}
    cur = [0] * q_eff
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == t:
            k = 0
            for v in cur:
                k = k * p + v
            bm = 0
            for i in chosen:
                bm |= (1 << i)
            existing = hist.get(k)
            if existing is None:
                hist[k] = bm
            elif isinstance(existing, int):
                hist[k] = [existing, bm]
            else:
                existing.append(bm)
            return
        need = t - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q_eff):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q_eff):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"
    return hist


def run_shell(n, t, p, q, l, state):
    key = f"n{n}_t{t}_p{p}_q{q}_l{l}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    # CUMULATIVE band up to shell l: q_l = 2^(l+1) - 1 (the standard
    # q-threshold, capped at the requested q). D_l = d0(q_l), the
    # ordinary crystal block size for that band -- see the correction
    # note above census_shell.
    q_l = min(2 ** (l + 1) - 1, q)
    D_l = d0_fn(q_l)
    B_l = n // D_l if D_l <= n else None

    t0 = time.time()
    hist = census_cumulative(
        [tuple(pow(x, r, p) for r in range(1, q_l + 1))
         for x in [pow(order_n_generator(p, n), i, p) for i in range(n)]],
        n, t, q_l, p)
    dt = time.time() - t0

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
                if D_l <= n and is_block_config(v[i], n, D_l) and is_block_config(v[j], n, D_l):
                    n_block += 1
                else:
                    n_sporadic += 1
    total_pairs = n_block + n_sporadic
    D_of_l = n_sporadic / total_pairs if total_pairs else None

    result = dict(n=n, t=t, p=p, q=q, l=l, q_l=q_l, D_l=D_l, B_l=B_l,
                  n_block_pairs=n_block, n_sporadic_pairs=n_sporadic,
                  total_pairs=total_pairs, distortion=D_of_l, dt=dt)
    print(f"  {key}: q_l={q_l} D_l={D_l} B_l={B_l}  n_block={n_block} "
          f"n_sporadic={n_sporadic}  D(l)={D_of_l}  [{dt:.2f}s]")
    state[key] = result
    save_checkpoint(state)
    return result


def transition_width(profile, thresh_lo=0.1, thresh_hi=0.9):
    """number of shells over which D(l) crosses from below thresh_lo to
    above thresh_hi (a crude but exact-on-the-data width measure)."""
    ls = sorted(profile.keys())
    lo_l = None
    hi_l = None
    for l in ls:
        d = profile[l]
        if d is None:
            continue
        if d <= thresh_lo:
            lo_l = l
        if d >= thresh_hi and hi_l is None:
            hi_l = l
    if lo_l is None or hi_l is None or hi_l < lo_l:
        return None
    return hi_l - lo_l


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} shells already done)\n")

    # per-n choice: q = n (L = log2 n, the largest shell tower), t chosen
    # as the largest power of 2 <= n/2 (feasible: C(n,t) capped).
    plans = [
        dict(n=16, t=8, p=97),
        dict(n=32, t=16, p=193),
        dict(n=64, t=16, p=257),  # t=16 not 32: C(64,32) infeasible; C(64,16)=488B ALSO
                                    # infeasible -- capped further below
    ]
    # feasibility correction, computed not assumed:
    plans = [
        dict(n=16, t=8, p=97),
        dict(n=32, t=8, p=193),
        dict(n=64, t=8, p=257),
    ]
    for pl in plans:
        n, t, p = pl["n"], pl["t"], pl["p"]
        print(f"  feasibility: n={n} t={t}: C({n},{t})={comb(n,t):,}")
    print()

    profiles = {}
    for pl in plans:
        n, t, p = pl["n"], pl["t"], pl["p"]
        q = n
        L = int(log2(q))
        assert is_prime(p) and (p - 1) % n == 0
        print(f"--- n={n} t={t} p={p} q={q} (L={L} shells, l=0..{L}) ---")
        profile = {}
        for l in range(L + 1):
            res = run_shell(n, t, p, q, l, state)
            profile[l] = res["distortion"]
        profiles[n] = profile
        print()

    print("=" * 100)
    print("D(l) PROFILES")
    print("=" * 100)
    for n, profile in profiles.items():
        row = "  ".join(f"l={l}:{d:.4f}" if d is not None else f"l={l}:N/A"
                         for l, d in sorted(profile.items()))
        print(f"n={n}: {row}")

    print("\n" + "=" * 100)
    print("P1-P3: shape (plateau / transition / divergence)")
    print("=" * 100)
    for n, profile in profiles.items():
        ls = sorted(profile.keys())
        vals = [profile[l] for l in ls if profile[l] is not None]
        if not vals:
            continue
        low_shells = [profile[l] for l in ls[:len(ls) // 2] if profile[l] is not None]
        high_shells = [profile[l] for l in ls[len(ls) // 2:] if profile[l] is not None]
        p1 = (sum(low_shells) / len(low_shells) < 0.3) if low_shells else None
        p3 = (profile[ls[-1]] is not None and profile[ls[-1]] > 0.7)
        print(f"n={n}: P1(low-shell plateau, mean<0.3)={p1}  "
              f"P3(top-shell divergence, D(L)>0.7)={p3}")

    print("\n" + "=" * 100)
    print("P4: transition-width n-scaling")
    print("=" * 100)
    widths = {}
    for n, profile in profiles.items():
        w = transition_width(profile)
        widths[n] = w
        print(f"  n={n}: transition width = {w}")
    print(f"\n  candidate laws (n, log2n, (1+log2n)/2, n^(1/3)):")
    for n in sorted(widths):
        print(f"    n={n}: log2n={log2(n):.2f}  (1+log2n)/2={(1+log2(n))/2:.2f}  "
              f"n^(1/3)={n**(1/3):.2f}   measured width={widths[n]}")

    print("\n" + "=" * 100)
    print("PLATEAU-COUNT = CAPACITY-COUNT (DEEP.md positivity-skeleton item 2)")
    print("=" * 100)
    for n, profile in profiles.items():
        plateau_count = sum(1 for d in profile.values() if d is not None and d < 0.1)
        divisors_gt1 = [d for d in range(2, n + 1) if n % d == 0]
        capacity_count = len(divisors_gt1)
        print(f"  n={n}: plateau_count(D(l)<0.1)={plateau_count}  "
              f"capacity_count(#divisors>1 of n, this pass's reading of "
              f"'capacity count')={capacity_count}  "
              f"match={plateau_count == capacity_count}")

    print("\n(headline to be posted to task #150 separately)")


if __name__ == "__main__":
    main()
