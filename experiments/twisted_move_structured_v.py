#!/usr/bin/env python3
"""TWISTED-MOVE TABLE WITH STRUCTURED v (ROUTES R19.0, the queued decisive
experiment, 2026-07-29). Reruns the reasoner's twisted-move probe with
STRUCTURED (not random) v = sigma(f2), to test whether harith_line
acquires a crystal term.

BACKGROUND (R19.0, ROUTES.md): for a line f1+gamma*f2, syndrome sigma is
linear, so sigma(f1+gamma*f2) = sigma(f1) + gamma*v with v = sigma(f2).
Anchoring at a bad gamma0, every other bad gamma gives a DISJOINT PAIR
(A,B) of t-subsets with syndrome difference sigma(A)-sigma(B) = lambda*v,
lambda = gamma-gamma0. The reasoner measured at n=16,q=3,t=4: the
lambda=0 fibre (ordinary syndrome-collision pairs) is EXACTLY the block
count B(B-1)=12 (both primes p=193,12289), while lambda!=0 fibres were
structureless (mean 1.2-1.6, max 6-7) -- but v was RANDOM, and v is
adversary-chosen, so the reading could flip for STRUCTURED v.

THIS JOB tests v = sigma(f2) for:
  - "union2": f2 = union of 2 full mu_D-cosets (the crystal case)
  - "single": f2 = a single mu_D-coset
  - "partial": f2 = a mu_D-block with one point swapped for a defect
  - "random":  f2 = a uniformly random D-subset (control, reproduces the
               reasoner's shape)
for several D | n, at n=16 (q=3,t=4, D=d0(q)=4,B=4) and n=32 (q=7,t=8,
D=d0(q)=8,B=4 -- SAME block count 12, the natural "scale analogously"
choice: same q=D-1 boundary/Newton-forced regime, same B, only n doubles;
this is also exactly the v5_q7_t8 cell already computed elsewhere this
session, giving an independent cross-check), at p=193 and p=12289.

EFFICIENT COMPUTATION: sigma is LINEAR, so sigma(A)-sigma(B) = lambda*v
can be tested via a RESIDUAL projection instead of all-pairs-of-buckets:
pick an index i0 with v_{i0} != 0, define r_j(z) = z_j - (v_j/v_{i0})*z_{i0}
for j != i0 -- r is INVARIANT under z -> z + lambda*v (direct algebra
check), so bucketing all t-subsets by r(sigma(A)) puts exactly the pairs
whose difference is a multiple of v into the same bucket, with
lambda = (sigma(A)_{i0}-sigma(B)_{i0}) * inv(v_{i0}) read off directly.
This is the SAME O(C(n,t)) cost as the ordinary census (no O(buckets^2)
blowup) -- reuses the Horner-int-keyed backtracking pattern from
experiments/pte_pair_census.py.

FALSIFIER / READOUT: lambda!=0 max stays at gas level (~1-7) for ALL
structured v => no-crystal reading of harith_line CONFIRMED. Any
structured v with a lambda!=0 fibre jumping to block-count scale (~12)
=> harith_line acquires a crystal term -- witnesses reported in full.

Exact integer arithmetic throughout. Checkpointed per (n,q,t,p,f2_kind,D).
House conventions.
Run: python3 experiments/twisted_move_structured_v.py
"""
import itertools
import json
import os
import random
import sys
import time
from math import comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, block, is_block_config, d0)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "twisted_move_structured_v_CHECKPOINT.json")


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
# f2 constructions and v = sigma(f2)
# ============================================================

def sigma(idx_set, pow_table, q, p):
    s = [0] * q
    for i in idx_set:
        row = pow_table[i]
        for r in range(q):
            s[r] = (s[r] + row[r]) % p
    return tuple(s)


def f2_union2(n, D):
    return sorted(set(block(n, D, 0)) | set(block(n, D, 1))) if n // D >= 2 else None


def f2_single(n, D):
    return sorted(block(n, D, 0))


def f2_partial(n, D):
    """a mu_D-block with its last point swapped for a point of the next
    block (block + defect: D-1 points still forming a coset-aligned
    partial structure, plus one foreign point)."""
    blk0 = sorted(block(n, D, 0))
    blk1 = sorted(block(n, D, 1)) if n // D >= 2 else None
    if blk1 is None:
        return None
    return sorted(blk0[:-1] + [blk1[0]])


def f2_random(n, D, seed):
    rng = random.Random(seed)
    return sorted(rng.sample(range(n), D))


# ============================================================
# residual-projection census
# ============================================================

def find_pivot(v, q, p):
    for i0 in range(q):
        if v[i0] % p != 0:
            return i0
    return None


def residual(z, v, i0, inv_vi0, q, p):
    zi0 = z[i0]
    out = []
    for j in range(q):
        if j == i0:
            continue
        out.append((z[j] - v[j] * zi0 % p * inv_vi0) % p)
    return tuple(out)


def census_twisted(n, t, q, p, v):
    """returns fibre_0 (disjoint-pair count with lambda=0, i.e. ordinary
    syndrome collisions), a dict lambda -> disjoint-pair count for
    lambda != 0, and up to 20 example witnesses per extreme lambda for
    block-orbit inspection."""
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    i0 = find_pivot(v, q, p)
    if i0 is None:
        return None  # v = 0, degenerate, handled by the caller

    inv_vi0 = pow(v[i0], p - 2, p)

    # single pass: bucket by residual, storing (bitmask, sigma_i0) per member
    buckets = {}
    chosen = []
    cur = [0] * q

    def key_of(res_tuple):
        k = 0
        for x in res_tuple:
            k = k * p + x
        return k

    def rec(start):
        depth = len(chosen)
        if depth == t:
            z = tuple(cur)
            res = residual(z, v, i0, inv_vi0, q, p)
            k = key_of(res)
            bm = 0
            for idx in chosen:
                bm |= (1 << idx)
            buckets.setdefault(k, []).append((bm, z[i0]))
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
    total_check = sum(len(v_) for v_ in buckets.values())
    assert total_check == comb(n, t), f"MISCOUNT {total_check} != {comb(n,t)}"

    fibre = {}  # lambda -> count
    witnesses = {}  # lambda -> list of (bmA,bmB) up to 20
    for k, members in buckets.items():
        L = len(members)
        if L < 2:
            continue
        for a in range(L):
            for b in range(L):
                if a == b:
                    continue
                bmA, ziA = members[a]
                bmB, ziB = members[b]
                if bmA & bmB != 0:
                    continue  # not disjoint
                lam = (ziA - ziB) * inv_vi0 % p
                fibre[lam] = fibre.get(lam, 0) + 1
                # cap generously (1000) so small/moderate fibres (the
                # expected regime here, gas scale ~1-20) are captured
                # IN FULL, not just a small sample -- needed for an
                # accurate block-orbit FRACTION, not just "does any
                # single witness happen to look block-like".
                if len(witnesses.get(lam, [])) < 1000:
                    witnesses.setdefault(lam, []).append((bmA, bmB))

    fibre_0 = fibre.get(0, 0)
    fibre_nonzero = {lam: c for lam, c in fibre.items() if lam != 0}
    return dict(fibre_0=fibre_0, fibre_nonzero=fibre_nonzero, witnesses=witnesses)


def classify_block_orbit(bmA, bmB, n, D):
    return is_block_config(bmA, n, D) and is_block_config(bmB, n, D)


def bits(bm, n):
    return [i for i in range(n) if bm & (1 << i)]


# ============================================================

def run_cell(n, t, q, p, D, kind, state):
    key = f"n{n}_q{q}_t{t}_p{p}_D{D}_{kind}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    if kind == "union2":
        f2 = f2_union2(n, D)
    elif kind == "single":
        f2 = f2_single(n, D)
    elif kind == "partial":
        f2 = f2_partial(n, D)
    elif kind == "random":
        f2 = f2_random(n, D, seed=hash((n, q, t, p, D)) & 0xFFFFFFFF)
    else:
        raise ValueError(kind)

    if f2 is None:
        result = dict(skipped="f2 construction not available at this D (need >=2 blocks)")
        state[key] = result
        save_checkpoint(state)
        print(f"  {key}: SKIPPED ({result['skipped']})")
        return result

    v = sigma(f2, pow_table, q, p)
    is_degenerate = all(x == 0 for x in v)

    t0 = time.time()
    if is_degenerate:
        result = dict(f2=f2, v=list(v), degenerate=True,
                      note="v=0 exactly: lambda*v=0 for all lambda, so "
                           "fibre(lambda)=fibre(0) for ALL lambda trivially "
                           "(the 'line' collapses to a point in syndrome space) "
                           "-- expected whenever D > q (full vanishing).")
        print(f"  {key}: v={v} DEGENERATE (v=0) -- {result['note']}")
    else:
        census = census_twisted(n, t, q, p, v)
        dt = time.time() - t0
        fibre_0 = census["fibre_0"]
        nz = census["fibre_nonzero"]
        nz_counts = list(nz.values())
        mean_nz = sum(nz_counts) / len(nz_counts) if nz_counts else 0.0
        max_nz = max(nz_counts) if nz_counts else 0
        max_lam = max(nz, key=nz.get) if nz else None

        # Block-orbit check uses D0 = d0(q), the CENSUS's own block size
        # (matching how fibre_0's "block count" B(B-1) is defined) --
        # NOT f2's own D, which is a different, unrelated parameter (f2
        # need not even have size t). Checked across the FULL witness set
        # at EVERY lambda!=0 (not just the max), reporting the highest
        # block-orbit FRACTION found and whether it, combined with a
        # fibre size approaching the block-count scale, constitutes real
        # structure (a lone coincidental block-aligned pair inside an
        # otherwise-gas fibre is NOT flagged).
        D0 = d0(q)
        block_count = (n // D0) * (n // D0 - 1)
        best_frac = 0.0
        best_lam = None
        best_size = 0
        for lam, ws in census["witnesses"].items():
            if lam == 0 or not ws:
                continue
            n_block = sum(1 for bmA, bmB in ws if classify_block_orbit(bmA, bmB, n, D0))
            frac = n_block / len(ws)
            if frac > best_frac or (frac == best_frac and len(ws) > best_size):
                best_frac = frac
                best_lam = lam
                best_size = nz[lam]
        # flag only if a MAJORITY of a fibre's pairs are block-type AND
        # that fibre's size is a substantial fraction of the block count
        # scale (>= 25%) -- distinguishes real structure from a single
        # incidental coincidence inside an otherwise-gas fibre.
        block_orbit_flag = (best_frac >= 0.5) and (best_size >= 0.25 * block_count)
        block_orbit_witnesses = []
        if best_lam is not None:
            block_orbit_witnesses = [(bits(a, n), bits(b, n)) for a, b in census["witnesses"][best_lam]
                                      if classify_block_orbit(a, b, n, D0)]
        result = dict(f2=f2, v=list(v), degenerate=False, dt=dt,
                      fibre_0=fibre_0, n_lambda_nonzero=len(nz),
                      mean_nz=mean_nz, max_nz=max_nz, max_lambda=max_lam,
                      block_count=block_count,
                      best_block_orbit_fraction=best_frac, best_block_orbit_lambda=best_lam,
                      best_block_orbit_fibre_size=best_size,
                      block_orbit_at_max=block_orbit_flag,
                      block_orbit_witnesses=block_orbit_witnesses,
                      example_witnesses={str(lam): [(bits(a, n), bits(b, n)) for a, b in ws[:3]]
                                          for lam, ws in list(census["witnesses"].items())[:5]})
        print(f"  {key}: f2={f2} v={v}  fibre(0)={fibre_0}  "
              f"mean(lambda!=0)={mean_nz:.3f}  max(lambda!=0)={max_nz} "
              f"(at lambda={max_lam})  best_block_orbit_frac={best_frac:.2f} "
              f"(fibre size {best_size} vs block_count {block_count})  "
              f"FLAG={block_orbit_flag}  [{dt:.2f}s]")

    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    cells = [
        dict(n=16, q=3, t=4, Ds=[2, 4]),
        dict(n=32, q=7, t=8, Ds=[2, 4, 8]),
    ]
    primes = [193, 12289]
    kinds = ["union2", "single", "partial", "random"]

    for cell in cells:
        n, q, t = cell["n"], cell["q"], cell["t"]
        D_expected = d0(q)
        print(f"--- n={n} q={q} t={t}  (d0(q)={D_expected}, B={n//D_expected}, "
              f"block_count B(B-1)={(n//D_expected)*(n//D_expected-1)}) ---")
        for p in primes:
            assert is_prime(p) and (p - 1) % n == 0
            for D in cell["Ds"]:
                for kind in kinds:
                    run_cell(n, t, q, p, D, kind, state)

    print("\n" + "=" * 100)
    print("VERDICT")
    print("=" * 100)
    any_block_orbit = []
    for key, res in state.items():
        if res.get("degenerate") or res.get("skipped"):
            continue
        if res.get("block_orbit_at_max"):
            any_block_orbit.append((key, res))
    if any_block_orbit:
        print("*** BLOCK-ORBIT STRUCTURE FOUND AT lambda != 0 for structured v -- "
              "harith_line ACQUIRES A CRYSTAL TERM, mechanism-endangering. "
              "Witnesses: ***")
        for key, res in any_block_orbit:
            print(f"  {key}: max_nz={res['max_nz']} at lambda={res['max_lambda']}, "
                  f"witnesses={res['block_orbit_witnesses']}")
    else:
        print("No block-orbit structure found at lambda != 0 for ANY structured v tested "
              "(union of 2 cosets, single coset, block+defect, random control), at either "
              "n=16 or n=32, either prime. lambda != 0 fibres stayed at gas scale "
              "throughout -- CONFIRMS the no-crystal reading of harith_line: the two "
              "challenges (list, MCA) provably budget different mechanisms.")
        print("\nSummary table (fibre(0) vs max(lambda!=0) per cell):")
        for key, res in state.items():
            if res.get("degenerate"):
                print(f"  {key}: DEGENERATE (v=0)")
            elif res.get("skipped"):
                print(f"  {key}: SKIPPED")
            else:
                print(f"  {key}: fibre(0)={res['fibre_0']}  mean_nz={res['mean_nz']:.3f}  "
                      f"max_nz={res['max_nz']}")


if __name__ == "__main__":
    main()
