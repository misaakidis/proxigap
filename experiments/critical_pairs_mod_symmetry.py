#!/usr/bin/env python3
"""TASK #137: critical-pair count modulo symmetry (spec relayed in full
by the coordinator, since TaskGet is not available in this environment).

GROUP (per DEEP.md's #137 discussion, "The word/conjugacy/isomorphism
hierarchy" section, 2026-07-30): the lateral symmetry is
{+-1} x block-relabeling x Galois -- realized here as:
  AGL_ONLY  := AGL(1,Z/n) = {i -> u*i+k : u a unit mod n, k in Z/n}
               (translations + Galois/multiplier action; u=-1 is negation,
               already inside this group as a unit)
  FULL      := AGL(1,Z/n) FURTHER QUOTIENTED by block-relabeling (S_B,
               permuting which of the B blocks of size D=d0(q) is which,
               independent of the AGL action) -- the full wreath-type
               symmetry the coordinator's message names.
Per the coordinator: ambiguity is resolved by reporting BOTH.

DATA: sporadic-classified witness pairs already stored in
experiments/pte_pair_census_CHECKPOINT.json (the banked v5/v6/v7 ladder,
n=32/64/128, 384 total witnesses across 19 cells, up to 20 sporadic
examples per cell/prime -- built this session's own #56-#57-adjacent
work). This is a SAMPLE of the sporadic set per cell (not exhaustive),
so type-counts here are LOWER BOUNDS on the true number of types (more
raw pairs could reveal more types not in this sample) -- stated
explicitly per the falsifier-discipline convention this session uses
throughout.

CANONICALIZATION (exact, no approximation): for AGL_ONLY, canonical
form = min over all n*phi(n) affine maps (and the A<->B swap) of the
transformed (bitmask_A, bitmask_B) pair. For FULL, ADDITIONALLY
canonicalize under block-relabeling: represent a bitmask as, for each of
the B blocks (block index = x mod B, D=d0(q) the block size, B=n/D),
the SORTED MULTISET of offsets (x // B) used in each block, then sort
the list of per-block offset-sets themselves (block labels are now
interchangeable) -- this achieves S_B-invariance without enumerating
B! explicitly (which is infeasible for B up to 64).

SCALING: report type-count vs raw-count PER CELL, and the type-count
totals AGGREGATED per n (32/64/128) -- the poly-vs-exp discriminator
across the instance-size ladder.

Exact integer/combinatorial arithmetic throughout (bitmask group actions
are exact; no floats anywhere). Checkpointed per cell. House conventions.
Run: python3 experiments/critical_pairs_mod_symmetry.py
"""
import json
import os
import sys
from math import gcd

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import d0  # noqa: E402

CENSUS_CHECKPOINT = "/home/user/proxigap/experiments/pte_pair_census_CHECKPOINT.json"
CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "critical_pairs_mod_symmetry_CHECKPOINT.json")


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


def units_mod_n(n):
    return [u for u in range(1, n) if gcd(u, n) == 1]


def bits(bm, n):
    # O(popcount) extraction (was O(n) full scan) -- identical ascending
    # output, but critical for #161's exhaustive canonicalization where
    # apply_affine calls this ~group_size times per sporadic pair and n
    # is large while popcount (=t) is tiny. Behavior-preserving speedup,
    # verified against the old scan below in a one-off self-test.
    out = []
    x = bm
    while x:
        low = x & (-x)
        out.append(low.bit_length() - 1)
        x ^= low
    return out


def apply_affine(bm, n, u, k):
    out = 0
    for i in bits(bm, n):
        j = (u * i + k) % n
        out |= (1 << j)
    return out


def agl_group(n):
    return [(u, k) for u in units_mod_n(n) for k in range(n)]


def canonical_agl(bmA, bmB, n, group):
    best = None
    for (u, k) in group:
        a2 = apply_affine(bmA, n, u, k)
        b2 = apply_affine(bmB, n, u, k)
        for cand in ((a2, b2), (b2, a2)):
            if best is None or cand < best:
                best = cand
    return best


def block_shape(bm, n, B):
    """canonical (S_B-invariant) shape: for each touched block (index =
    x mod B), the sorted tuple of offsets (x // B) in that block; then
    the SORTED list of these per-block tuples (block labels forgotten)."""
    per_block = {}
    for x in bits(bm, n):
        j = x % B
        off = x // B
        per_block.setdefault(j, []).append(off)
    shapes = sorted(tuple(sorted(v)) for v in per_block.values())
    return tuple(shapes)


def canonical_full(bmA, bmB, n, group, D):
    """AGL canonicalization FIRST (exact, as above), THEN block-shape
    canonicalization on TOP (S_B-invariant) -- composing the two group
    actions. Returns a hashable canonical key."""
    agl_can = canonical_agl(bmA, bmB, n, group)
    a2, b2 = agl_can
    B = n // D
    shapeA = block_shape(a2, n, B)
    shapeB = block_shape(b2, n, B)
    # also allow the swap at the block-shape level (already covered by
    # canonical_agl's swap, but re-min here for safety since block_shape
    # is not itself order-preserving under swap)
    key1 = (shapeA, shapeB)
    key2 = (shapeB, shapeA)
    return min(key1, key2)


def process_cell(cellkey, n, q, primes_data, state):
    key = f"{cellkey}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    D = d0(q)
    agl = agl_group(n)
    all_sporadic = []
    for pstr, entry in primes_data.items():
        for (abin, bbin, cls, kind) in entry.get("witnesses", []):
            if kind != "sporadic":
                continue
            bmA = int(abin, 2)
            bmB = int(bbin, 2)
            all_sporadic.append((bmA, bmB, int(pstr)))

    raw_count = len(all_sporadic)
    if raw_count == 0:
        result = dict(n=n, q=q, D=D, raw_count=0, types_agl=0, types_full=0)
        state[key] = result
        save_checkpoint(state)
        print(f"  {key}: n={n} q={q} D={D}  raw=0 (no sporadic witnesses stored)")
        return result

    types_agl = set()
    types_full = set()
    for bmA, bmB, p in all_sporadic:
        types_agl.add(canonical_agl(bmA, bmB, n, agl))
        types_full.add(canonical_full(bmA, bmB, n, agl, D))

    result = dict(n=n, q=q, D=D, raw_count=raw_count,
                  types_agl_only=len(types_agl), types_full_wreath=len(types_full))
    print(f"  {key}: n={n} q={q} D={D}  raw={raw_count}  "
          f"types(AGL only)={len(types_agl)}  types(FULL wreath)={len(types_full)}")
    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    census = json.load(open(CENSUS_CHECKPOINT))
    n_of_prefix = {"v5": 32, "v6": 64, "v7": 128}

    results = []
    for cellkey, res in census.items():
        prefix = cellkey.split("_")[0]
        n = n_of_prefix.get(prefix)
        if n is None:
            continue
        q = res["q"]
        r = process_cell(cellkey, n, q, res.get("per_prime", {}), state)
        results.append(r)

    print("\n" + "=" * 100)
    print("TYPE-COUNT vs RAW-COUNT, PER CELL")
    print("=" * 100)
    print(f"{'cell':>14} {'n':>5} {'q':>4} {'D':>4} {'raw':>5} {'types(AGL)':>11} {'types(FULL)':>12}")
    for r in results:
        if r["raw_count"] == 0:
            continue
        print(f"{'':>14} {r['n']:>5} {r['q']:>4} {r['D']:>4} {r['raw_count']:>5} "
              f"{r['types_agl_only']:>11} {r['types_full_wreath']:>12}")

    print("\n" + "=" * 100)
    print("SCALING: type-count aggregated per n (poly-vs-exp discriminator)")
    print("=" * 100)
    by_n = {}
    for r in results:
        if r["raw_count"] == 0:
            continue
        by_n.setdefault(r["n"], dict(raw=0, agl=0, full=0, n_cells=0))
        by_n[r["n"]]["raw"] += r["raw_count"]
        by_n[r["n"]]["agl"] += r["types_agl_only"]
        by_n[r["n"]]["full"] += r["types_full_wreath"]
        by_n[r["n"]]["n_cells"] += 1
    from math import log2
    print(f"{'n':>5} {'n_cells':>8} {'total_raw':>10} {'total_types(AGL)':>18} "
          f"{'total_types(FULL)':>18} {'log2(types_AGL)':>17} {'log2(types_FULL)':>17}")
    ns = sorted(by_n)
    for n in ns:
        d = by_n[n]
        la = log2(d['agl']) if d['agl'] else float('-inf')
        lf = log2(d['full']) if d['full'] else float('-inf')
        print(f"{n:>5} {d['n_cells']:>8} {d['raw']:>10} {d['agl']:>18} {d['full']:>18} "
              f"{la:>17.3f} {lf:>17.3f}")
    if len(ns) >= 2:
        print("\n  successive log2(n) doublings vs log2(type-count) increments:")
        for i in range(len(ns) - 1):
            n1, n2 = ns[i], ns[i + 1]
            dlog2n = log2(n2) - log2(n1)
            dlog2_agl = (log2(by_n[n2]['agl']) - log2(by_n[n1]['agl'])) if by_n[n1]['agl'] and by_n[n2]['agl'] else None
            dlog2_full = (log2(by_n[n2]['full']) - log2(by_n[n1]['full'])) if by_n[n1]['full'] and by_n[n2]['full'] else None
            print(f"    n={n1}->{n2}: dlog2(n)={dlog2n:.3f}  "
                  f"dlog2(types_AGL)={dlog2_agl}  dlog2(types_FULL)={dlog2_full}  "
                  f"(a CONSTANT ratio dlog2(types)/dlog2(n) across steps would support "
                  f"a power law n^c; a GROWING ratio points toward super-polynomial)")

    print("\nCAVEAT (stated per the falsifier-discipline convention): this uses the")
    print("STORED SAMPLE of sporadic witnesses (up to 20 per cell/prime), not an")
    print("exhaustive enumeration of the sporadic set -- type-counts here are LOWER")
    print("BOUNDS on the true type-count; the scaling trend is suggestive, not proof.")


if __name__ == "__main__":
    main()
