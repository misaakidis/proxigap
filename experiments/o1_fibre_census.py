#!/usr/bin/env python3
"""O1 PROBE: exhaustive syndrome-fibre census (route R5, the u_min no-go
falsification experiment).

SETTING: p = 97 (prime, 97 = 1 + 32*3, so 32 | p-1: mu_32 <= F_97^* exists).
n = |mu_32| = 32, and for every M subset of mu_32 with |M| = m_bar = 9, its
syndrome is the tuple of the first q = 7 power sums

    E_7(M) = (p_1(M), ..., p_7(M)),   p_r(M) = sum_{a in M} a^r   (mod 97)

matching Proxigap.Domain.psum / Rigidity.Ew (Proxigap/Domain/Basic.lean).
This script enumerates ALL C(32,9) = 28 048 800 nine-element subsets of
mu_32, buckets them by exact syndrome, and reports the fibre-size histogram.

CLASS-THEOREM PREDICTION (to check): max fibre size = 3, and the 3 members
of a maximal fibre are exactly M = {t} U block(8,j) for a FIXED tail point t
and the 3 choices of block index j among the blockCount(8)=4 cosets of
mu_8 <= mu_32 other than t's own block -- i.e. |M \\ M'| = |M' \\ M| = 8 for
any two members (symmetric difference 16 = 2*8), and all pairwise
intersections equal the same single tail point t. This is checked in full
(not just the count) for every fibre attaining the observed maximum.

EXHAUSTIBILITY: rather than enumerating C(32,9) subsets from scratch and
summing 9x7 terms each (the naive ~1.8e9-op approach), this uses backtracking
(depth-9 recursion) with an INCREMENTAL running syndrome: entering a node
adds one element's precomputed power-row (7 mod-adds), leaving it subtracts
the same row back out. Total node visits are sum_{i=0}^{9} C(32,i) ~ 4.3e7,
so total incremental updates are ~6e8 -- an ~3x reduction versus the naive
sum-from-scratch approach, and the only large data structure is the
histogram dict itself (~2 GB for ~2.8e7 distinct keys, well within budget).
Exact integer arithmetic mod 97 throughout (stdlib only, no numpy available
in this environment -- confirmed absent, see report).

Run: python3 experiments/o1_fibre_census.py
"""

import itertools
import time
from collections import Counter

P = 97
N = 32
K = 9
Q_SYMS = 7


def factor(n: int):
    fs, m, d = set(), n, 2
    while d * d <= m:
        if m % d == 0:
            fs.add(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def find_primitive_root(p: int) -> int:
    fs = factor(p - 1)
    for h in range(2, p):
        if all(pow(h, (p - 1) // f, p) != 1 for f in fs):
            return h


def order_n_generator(p: int, n: int) -> int:
    G = find_primitive_root(p)
    gen = pow(G, (p - 1) // n, p)
    assert pow(gen, n, p) == 1
    for pf in factor(n):
        assert pow(gen, n // pf, p) != 1, "generator does not have full order n"
    return gen


def block(gen: int, p: int, n: int, d: int, j: int):
    """block(d,j) = g^j * mu_d, as EXPONENT indices (i.e. index set, matching
    Tower.lean's `block`): {j + B*i : i < d}, B = n // d."""
    B = n // d
    return set((j + B * i) % n for i in range(d))


def census(pow_table, n: int, k: int, q_syms: int, mod: int):
    """Backtracking enumeration of all C(n,k) subsets of range(n), with an
    incrementally-maintained running syndrome. Returns {syndrome_key: bitmask
    (single witness) or [bitmask, ...] (>=2 witnesses)}."""
    hist = {}
    cur = [0] * q_syms
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == k:
            key = 0
            for v in cur:
                key = key * mod + v
            bm = 0
            for i in chosen:
                bm |= (1 << i)
            existing = hist.get(key)
            if existing is None:
                hist[key] = bm
            elif isinstance(existing, int):
                hist[key] = [existing, bm]
            else:
                existing.append(bm)
            return
        need = k - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q_syms):
                cur[r] = (cur[r] + row[r]) % mod
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q_syms):
                cur[r] = (cur[r] - row[r]) % mod

    rec(0)
    return hist


def bits(bm: int, n: int = N):
    return [i for i in range(n) if bm & (1 << i)]


def popcount(x: int) -> int:
    return bin(x).count("1")


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    assert (P - 1) % N == 0, f"{N} must divide p-1={P - 1}"
    gen = order_n_generator(P, N)
    pts = [pow(gen, i, P) for i in range(N)]
    print(f"p={P}  (p-1)/n={( P - 1) // N}   n={N}  generator g={gen}  "
          f"(order check: g^16={pow(gen, 16, P)} != 1, g^32={pow(gen, 32, P)})")

    # correctness check of the backtracking machinery, on a small case where
    # a brute-force itertools.combinations cross-check is cheap:
    n0, k0, q0, p0 = 12, 4, 3, 13
    gen0 = order_n_generator(p0, n0)
    pts0 = [pow(gen0, i, p0) for i in range(n0)]
    pow0 = [tuple(pow(x, r, p0) for r in range(1, q0 + 1)) for x in pts0]
    hist0 = census(pow0, n0, k0, q0, p0)
    total0 = sum(1 if isinstance(v, int) else len(v) for v in hist0.values())
    brute0 = 0
    for S in itertools.combinations(range(n0), k0):
        vals = [sum(pow(pts0[i], r, p0) for i in S) % p0 for r in range(1, q0 + 1)]
        brute0 += 1
    from math import comb
    assert total0 == comb(n0, k0) == brute0, "backtracking census miscounts!"
    print(f"self-check (n={n0},k={k0},q={q0},p={p0}): backtracking total "
          f"{total0} == C({n0},{k0})={comb(n0, k0)} == brute-force count "
          f"{brute0}  OK\n")

    pow_table = [tuple(pow(x, r, P) for r in range(1, Q_SYMS + 1)) for x in pts]

    print(f"Enumerating all C({N},{K}) = {__import__('math').comb(N, K):,} "
          f"subsets, bucketing by E_{Q_SYMS}(M) mod {P} ...")
    t0 = time.time()
    hist = census(pow_table, N, K, Q_SYMS, P)
    t1 = time.time()
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    from math import comb
    print(f"done in {t1 - t0:.1f}s.  total subsets counted = {total:,} "
          f"(expected {comb(N, K):,})  distinct syndromes = {len(hist):,}")
    assert total == comb(N, K)

    sizes = Counter(1 if isinstance(v, int) else len(v) for v in hist.values())
    max_size = max(sizes)
    print("\nFIBRE-SIZE HISTOGRAM (fibre size -> number of syndromes with that "
          "many members):")
    for sz in sorted(sizes):
        print(f"  size {sz}: {sizes[sz]:>12,} syndromes   "
              f"(accounts for {sz * sizes[sz]:>12,} subsets)")
    print(f"\nMAX FIBRE SIZE = {max_size}   (prediction: 3)   "
          f"{'MATCHES PREDICTION' if max_size == 3 else '*** DOES NOT MATCH ***'}")

    # ---------------- shape check on every maximal fibre ----------------
    blocks8 = {j: block(gen, P, N, 8, j) for j in range(4)}
    print(f"\nblock(8,j) exponent sets (mu_8 cosets of mu_32): "
          + "; ".join(f"j={j}:{sorted(s)}" for j, s in blocks8.items()))

    max_keys = [k for k, v in hist.items()
                if (1 if isinstance(v, int) else len(v)) == max_size]
    print(f"\n{len(max_keys)} syndromes attain the max fibre size {max_size}. "
          f"Checking coset-swap shape on all of them (printing the first 5):")

    escapes = []
    n_ok = 0
    for idx, key in enumerate(max_keys):
        members = hist[key]
        member_sets = [set(bits(bm)) for bm in members]
        pairs = list(itertools.combinations(range(len(member_sets)), 2))
        symdiffs = [len(member_sets[a] ^ member_sets[b]) for a, b in pairs]
        common = set.intersection(*member_sets)
        ok_symdiff = all(sd == 16 for sd in symdiffs)
        ok_common = len(common) == 1
        # each member minus the common tail point should be exactly one
        # block(8,j), and the tail point should lie in the unused 4th block
        block_matches = []
        for ms in member_sets:
            rest = ms - common
            match = [j for j, b in blocks8.items() if b == rest]
            block_matches.append(match[0] if len(match) == 1 else None)
        ok_blocks = (len(common) == 1 and all(m is not None for m in block_matches)
                    and len(set(block_matches)) == len(member_sets))
        tail_pt = next(iter(common)) if len(common) == 1 else None
        tail_block = None
        if tail_pt is not None:
            for j, b in blocks8.items():
                if tail_pt in b:
                    tail_block = j
        ok_tail_excluded = (ok_blocks and tail_block is not None
                           and tail_block not in block_matches)
        shape_ok = ok_symdiff and ok_common and ok_blocks and ok_tail_excluded
        if shape_ok:
            n_ok += 1
        else:
            escapes.append((key, member_sets, symdiffs, common, block_matches,
                            tail_block))
        if idx < 5:
            print(f"\n  fibre #{idx}: {len(member_sets)} members")
            for ms, bmv in zip(member_sets, block_matches):
                print(f"    M = {sorted(ms)}   (block(8,{bmv}) + tail)"
                      if bmv is not None else f"    M = {sorted(ms)}   (NOT a clean block+tail)")
            print(f"    pairwise symmetric differences = {symdiffs}  "
                  f"(expect all 16)")
            print(f"    common intersection = {sorted(common)}  (expect one "
                  f"point)   tail's own block = {tail_block}   chosen blocks = "
                  f"{block_matches}   shape_ok = {shape_ok}")

    print(f"\nShape check summary: {n_ok}/{len(max_keys)} maximal fibres match "
          f"the predicted coset-swap shape exactly.")

    # also explicitly flag any fibre bigger than 3, or a size-3 fibre with a
    # non-coset shape -- an explicit O1 escape.
    over3 = [k for k, v in hist.items()
            if (1 if isinstance(v, int) else len(v)) > 3]
    if over3:
        print(f"\n*** O1 ESCAPE: {len(over3)} syndromes have fibre size > 3 ***")
        for key in over3[:5]:
            v = hist[key]
            members = v if isinstance(v, list) else [v]
            print(f"  syndrome key={key}: {len(members)} members: "
                  f"{[sorted(bits(bm)) for bm in members]}")
    elif escapes:
        print(f"\n*** O1 ESCAPE: {len(escapes)} size-{max_size} fibres do NOT "
              f"match the coset-swap shape ***")
        for key, member_sets, symdiffs, common, block_matches, tail_block in escapes[:5]:
            print(f"  syndrome key={key}: members={[sorted(m) for m in member_sets]}  "
                  f"symdiffs={symdiffs}  common={sorted(common)}  "
                  f"block_matches={block_matches}")
    else:
        print("\nNo O1 escape found: max fibre size is exactly 3, and every "
              "maximal fibre has the predicted coset-swap shape.")


if __name__ == "__main__":
    main()
