#!/usr/bin/env python3
"""R102 (task #165) -- the ORBIT THEORY behind #161's exact 2-type
catalogue, verified exhaustively and independently of any syndrome.

Setting: n = 2m even, D = 2, t = 2.  Blocks are the antipodal pairs
{j, j+m} (= the mu_2-cosets).  For x in [0,n) put

    offset(x) = 0 if x < m, 1 if x >= m      (which half of [0,n))
    block(x)  = x mod m

A 2-set S = {x,y} with block(x) != block(y) (i.e. S is NOT a full block)
is
    ALIGNED (AL)     if offset(x) == offset(y)
    STRADDLING (ST)  if offset(x) != offset(y).

THE GROUP is AGL(1, Z/n) = {x -> u x + k : u a unit, k in Z/n}; blocks
map to blocks (u*m = m for u odd), so AL/ST is a well-defined 2-colouring
of the non-block 2-sets, permuted by the group.

CLAIM CHECKED HERE (exhaustive, exact, no syndrome used):

 (T1) THE CHORD LEMMA.  For a non-block 2-set S let w(S) be its CIRCULAR
      DISTANCE min(d, n-d), 1 <= w <= m-1.  Then over the n rotations
      x -> x + k, S is STRADDLING for EXACTLY 2*w(S) of them, and the
      set of bad k is, mod m, a single cyclic INTERVAL of length w(S).

 (T2) THE STRONG ORBIT STATEMENT.  Every ST/ST pair of non-block 2-sets
      admits an AGL element carrying BOTH sides to AL -- so no orbit has
      an ST/ST representative that cannot be un-straddled, and in
      particular no orbit's lex-min representative is ST/ST.

 (T3) THE CATALOGUE IS EXACTLY TWO, and it is an orbit invariant:
      the attainable-shape profile of a pair takes exactly two values,
      {AL/AL, AL/ST, ST/ST} (call it AL/AL) and {AL/ST, ST/ST} (call it
      AL/ST).  Checked against the builder's canonical_full key.

 (T4) THE SCOPE FENCE, discharged at t=2/D=2.  A block move is
      WEIGHT-PRESERVING (R83: configurations of fixed weight connected by
      whole-block moves): remove a full block contained in M, add a full
      block disjoint from M.  At t=2 that requires M to BE a block, so
      the block-move classes are {all m blocks} together, plus every
      non-block 2-set as a SINGLETON.  Hence at this cell
      "not-both-full-blocks" (the catalogue's domain) coincides exactly
      with R83's "same fibre, not block-reachable".  Verified by direct
      enumeration.

Run: python3 experiments/r102_orbit_theory.py
"""
import json
import sys
from itertools import combinations
from math import gcd

sys.path.insert(0, "/home/user/proxigap")
from experiments.critical_pairs_mod_symmetry import (  # noqa: E402
    agl_group, canonical_full, bits)

OUT_JSON = "/home/user/proxigap/experiments/results_r102_orbit_theory.json"


def units(n):
    return [u for u in range(1, n) if gcd(u, n) == 1]


def shape(x, y, m):
    """AL / ST / BL for the 2-set {x,y}."""
    if (x - y) % m == 0:
        return "BL"
    return "AL" if (x // m) == (y // m) else "ST"


def circ(d, n):
    d %= n
    return min(d, n - d)


# ---------------------------------------------------------------- T1 ----
def check_chord_lemma(n):
    m = n // 2
    bad = []
    for x, y in combinations(range(n), 2):
        if shape(x, y, m) == "BL":
            continue
        w = circ(y - x, n)
        kbad = [k for k in range(n)
                if shape((x + k) % n, (y + k) % n, m) == "ST"]
        if len(kbad) != 2 * w:
            bad.append((x, y, w, len(kbad)))
            continue
        # and mod m it is one cyclic interval of length w
        red = sorted(set(k % m for k in kbad))
        if len(red) != w:
            bad.append((x, y, w, "modm-size", len(red)))
            continue
        # cyclic-interval test
        gaps = [(red[(i + 1) % len(red)] - red[i]) % m for i in range(len(red))]
        if sorted(gaps)[:-1] != [1] * (len(red) - 1):
            bad.append((x, y, w, "not-interval", red))
    return bad


# ---------------------------------------------------------------- T2/T3 -
def al_masks(n):
    """mask[S][u] = bitfield over k in [0,n) of 'u*S + k is ALIGNED'."""
    m = n // 2
    U = units(n)
    out = {}
    for x, y in combinations(range(n), 2):
        if shape(x, y, m) == "BL":
            continue
        row = []
        for u in U:
            ux, uy = (u * x) % n, (u * y) % n
            bm = 0
            for k in range(n):
                if shape((ux + k) % n, (uy + k) % n, m) == "AL":
                    bm |= (1 << k)
            row.append(bm)
        out[(x, y)] = row
    return U, out


def profiles(n, disjoint_only=True, verbose=True):
    """For every pair of non-block 2-sets (A normalized to {0,w} by
    translation-invariance of the question), compute the ATTAINABLE set of
    unordered shape-pairs over the whole AGL group."""
    m = n // 2
    U, M = al_masks(n)
    FULL = (1 << n) - 1
    reps = [(0, w) for w in range(1, n) if w != m]
    prof_count = {}
    ss_no_alal = []
    examples = {}
    for A in reps:
        mA = M[A]
        for B in M:
            if disjoint_only and (set(A) & set(B)):
                continue
            if B == A:
                continue
            mB = M[B]
            att = set()
            for i in range(len(U)):
                a, b = mA[i], mB[i]
                na, nb = FULL ^ a, FULL ^ b
                if a & b:
                    att.add("AL/AL")
                if (a & nb) or (na & b):
                    att.add("AL/ST")
                if na & nb:
                    att.add("ST/ST")
            key = "|".join(sorted(att))
            prof_count[key] = prof_count.get(key, 0) + 1
            examples.setdefault(key, (A, B))
            # T2: an ST/ST pair that cannot be un-straddled to AL/AL
            if shape(A[0], A[1], m) == "ST" and shape(B[0], B[1], m) == "ST" \
                    and "AL/AL" not in att:
                ss_no_alal.append((A, B))
    if verbose:
        print(f"  n={n}: attainable-shape profiles over "
              f"{sum(prof_count.values())} ordered-A-normalized pairs:")
        for k in sorted(prof_count):
            print(f"    {k:<24} {prof_count[k]:>8}   example "
                  f"A={list(examples[k][0])} B={list(examples[k][1])}")
        print(f"    ST/ST pairs with NO AL/AL in the orbit: {len(ss_no_alal)}")
    return prof_count, ss_no_alal, examples


def profile_vs_canonical(n):
    """T3: does the attainable-shape profile agree with the builder's
    canonical_full key?  (Complete over A-normalized pairs.)"""
    m = n // 2
    U, M = al_masks(n)
    FULL = (1 << n) - 1
    group = agl_group(n)
    shape_of_key = {((0,), (0,)): "AL", ((0,), (1,)): "ST",
                    ((1,), (1,)): "A1", ((0, 1),): "BL"}
    agree = {}
    reps = [(0, w) for w in range(1, n) if w != m]
    for A in reps:
        mA = M[A]
        bmA = (1 << A[0]) | (1 << A[1])
        for B in M:
            if set(A) & set(B):
                continue
            mB = M[B]
            att = set()
            for i in range(len(U)):
                a, b = mA[i], mB[i]
                na, nb = FULL ^ a, FULL ^ b
                if a & b:
                    att.add("AL/AL")
                if (a & nb) or (na & b):
                    att.add("AL/ST")
                if na & nb:
                    att.add("ST/ST")
            bmB = (1 << B[0]) | (1 << B[1])
            cf = canonical_full(bmA, bmB, n, group, 2)
            ck = "/".join(shape_of_key.get(s, str(s)) for s in cf)
            key = ("|".join(sorted(att)), ck)
            agree[key] = agree.get(key, 0) + 1
    return agree


# ---------------------------------------------------------------- T4 ----
def block_move_classes(n, D=2, t=2):
    """R83 block moves are WEIGHT-PRESERVING: M -> (M \\ blk1) U blk2 with
    blk1 a full block inside M and blk2 a full block disjoint from M.
    Enumerate the classes on t-subsets."""
    B = n // D
    blocks = []
    for j in range(B):
        bm = 0
        for i in range(D):
            bm |= (1 << ((j + B * i) % n))
        blocks.append(bm)
    sets = [(1 << a) | (1 << b) for a, b in combinations(range(n), 2)]
    parent = {s: s for s in sets}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    n_moves = 0
    for S in sets:
        for b1 in blocks:
            if S & b1 != b1:
                continue
            for b2 in blocks:
                if b2 == b1 or (S ^ b1) & b2:
                    continue
                T = (S ^ b1) | b2
                if bin(T).count("1") != t:
                    continue
                n_moves += 1
                union(S, T)
    classes = {}
    for s in sets:
        classes.setdefault(find(s), []).append(s)
    sizes = sorted((len(v) for v in classes.values()), reverse=True)
    n_singleton = sum(1 for v in classes.values() if len(v) == 1)
    return dict(n_2sets=len(sets), n_moves=n_moves, n_classes=len(classes),
                largest_class=sizes[0], n_singleton_classes=n_singleton)


def check_A1_is_sigma(n, sample=None, seed=1):
    """T5: the third canonical key AL/A1 occurs EXACTLY on the sigma-
    antipodal pairs B = A + n/2.  (Proved in ROUTES sec R102 -- this is the
    machine check of the proof.)"""
    import random
    m = n // 2
    group = agl_group(n)
    shape_of_key = {((0,), (0,)): "AL", ((0,), (1,)): "ST",
                    ((1,), (1,)): "A1", ((0, 1),): "BL"}
    sets = [(x, y) for x, y in combinations(range(n), 2)
            if (x - y) % m != 0]
    pairs = []
    for A in sets:
        Bsig = tuple(sorted(((A[0] + m) % n, (A[1] + m) % n)))
        pairs.append((A, Bsig, True))
    others = [(A, B, False) for A in sets for B in sets
              if not (set(A) & set(B)) and B != tuple(sorted(
                  ((A[0] + m) % n, (A[1] + m) % n)))]
    if sample is not None and len(others) > sample:
        others = random.Random(seed).sample(others, sample)
    pairs += others
    bad = []
    n_sigma_A1 = 0
    for A, B, is_sigma in pairs:
        bmA = (1 << A[0]) | (1 << A[1])
        bmB = (1 << B[0]) | (1 << B[1])
        cf = canonical_full(bmA, bmB, n, group, 2)
        lab = "/".join(shape_of_key.get(s, str(s)) for s in cf)
        if (lab == "AL/A1") != is_sigma:
            bad.append((list(A), list(B), lab, is_sigma))
        if is_sigma:
            n_sigma_A1 += 1
    return dict(n=n, n_sigma_pairs=n_sigma_A1,
                n_other_pairs_tested=len(others),
                exhaustive=(sample is None), violations=len(bad),
                examples=bad[:5])


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    out = {}

    print("T1 -- THE CHORD LEMMA (straddling count = 2 * circular distance)")
    t1 = {}
    for n in (8, 16, 32, 64):
        bad = check_chord_lemma(n)
        t1[n] = len(bad)
        print(f"  n={n:>3}: violations = {len(bad)}"
              + ("" if not bad else f"   {bad[:3]}"))
    out["T1_chord_lemma_violations"] = t1

    print("\nT2/T3 -- ATTAINABLE-SHAPE PROFILES over ALL pairs of non-block")
    print("         2-sets (A normalized to {0,w}; NO syndrome condition)")
    t23 = {}
    for n in (8, 16, 32, 64):
        pc, ss, ex = profiles(n)
        t23[n] = dict(profiles=pc, ss_without_ALAL=len(ss),
                      ss_examples=[[list(a), list(b)] for a, b in ss[:5]])
    out["T2_T3_profiles"] = t23

    print("\nT3 -- profile vs the builder's canonical_full key")
    t3 = {}
    for n in (8, 16, 32):
        ag = profile_vs_canonical(n)
        t3[n] = {f"{k[0]} <-> {k[1]}": v for k, v in ag.items()}
        print(f"  n={n}:")
        for k in sorted(ag, key=str):
            print(f"    attainable={k[0]:<24} canonical_full={k[1]:<8} {ag[k]:>8}")
    out["T3_profile_vs_canonical"] = t3

    print("\nT5 -- the excluded third key AL/A1 is EXACTLY B = A + n/2")
    t5 = {}
    for n, samp in ((8, None), (16, None), (32, 4000), (64, 1500)):
        r = check_A1_is_sigma(n, sample=samp)
        t5[n] = r
        print(f"  n={n:>3}: sigma-pairs={r['n_sigma_pairs']} "
              f"others tested={r['n_other_pairs_tested']} "
              f"(exhaustive={r['exhaustive']})  VIOLATIONS={r['violations']}"
              + ("" if not r["examples"] else f"  {r['examples']}"))
    out["T5_AL_A1_is_sigma"] = t5

    print("\nT4 -- SCOPE FENCE: R83 weight-preserving block-move classes at t=2")
    t4 = {}
    for n in (16, 32, 64):
        r = block_move_classes(n)
        t4[n] = r
        print(f"  n={n:>3}: {r}")
        assert r["largest_class"] == n // 2, "the m blocks should form ONE class"
        assert r["n_classes"] == 1 + (r["n_2sets"] - n // 2), \
            "every non-block 2-set should be a singleton class"
    out["T4_block_move_classes"] = t4
    print("  => at t=2, D=2 the block-move classes are: ONE class containing")
    print("     all m blocks, plus every non-block 2-set as a SINGLETON.")
    print("     Hence not-both-full-blocks == same-fibre-and-not-block-reachable")
    print("     EXACTLY, at this cell.  Scope fence DISCHARGED (not assumed).")

    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
