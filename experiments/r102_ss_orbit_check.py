#!/usr/bin/env python3
"""R102 (task #165) -- the SS-absence check and the strong-orbit statement.

CONTEXT.  Task #161 established EXACTLY TWO full-wreath types of sporadic
(= not-both-full-blocks) syndrome-matching pairs at the antipodal cell
(q=1, D=2, t=2), at n=32 and n=64 and at two primes each: ALIGNED/ALIGNED
and ALIGNED/STRADDLING.  The third combinatorially conceivable type,
STRADDLING/STRADDLING, is ABSENT.

The reconciliation R102 inherits (settled, see notes/r102_handoff.md):
the RAW shape of a representative gives SIX classes at n=32/p=193, and
those six collapse to exactly TWO canonical types.  In particular 80 raw
pairs ARE raw-SS -- so the absence is NOT vacuous by construction; what
is empty is the set of ORBITS whose canonical (lex-min under AGL, then
block-relabelled) representative is SS-shaped.

THIS SCRIPT DOES TWO THINGS, both exact integer arithmetic:

  CHECK 1 (the pre-registered kill-test).  Enumerate ALL sporadic pairs
  at n=32, p=193, D=2, t=2 exhaustively; classify each side's RAW shape
  (BL = both points in one mu_2-block; AL = both points at the same
  block-offset, different blocks; ST = one point at each offset,
  different blocks); reproduce the six raw classes; then push EVERY
  raw-SS pair through the builder's canonical_full and assert the result
  is AL/AL or AL/ST.  A single counterexample changes R102's target.

  CHECK 2 (the strong orbit statement, verified constructively).  For
  every raw-SS pair, exhibit an explicit AGL element (x -> u*x + k mod n)
  carrying BOTH sides to AL shape simultaneously.  This is stronger than
  CHECK 1 (which only says the lex-min representative is not SS) and is
  the computational witness for the proof in ROUTES sec R102.

  CHECK 3 (scope-fence check, cheap at t=2/D=2).  Is "sporadic" (=
  not-both-full-blocks, the catalogue's domain) the same as R83's
  non-block-reachable?  At t=2 a 2-set is a full block or it is not, and
  a block move (adding/removing a full mu_D-block) changes cardinality by
  D=2, so it maps a 2-set to a 0-set or a 4-set: no block move connects
  two distinct 2-sets.  Verified here by direct enumeration of the block
  moves rather than asserted.

Run: python3 experiments/r102_ss_orbit_check.py
"""
import json
import sys
from math import comb, gcd

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, d0, is_block_config,
    block)
from experiments.critical_pairs_mod_symmetry import (  # noqa: E402
    agl_group, canonical_agl, canonical_full, bits, block_shape)

OUT_JSON = "/home/user/proxigap/experiments/results_r102_ss_orbit_check.json"


def raw_shape(bm, n, D):
    """RAW (representative-dependent) shape of a t=2 subset at D=2.
    BL: the two points form a full mu_D-block ({j, j+n/2}).
    AL: the two points are in different blocks at the SAME offset.
    ST: different blocks, DIFFERENT offsets."""
    B = n // D
    xs = bits(bm, n)
    assert len(xs) == 2
    b0, o0 = xs[0] % B, xs[0] // B
    b1, o1 = xs[1] % B, xs[1] // B
    if b0 == b1:
        return "BL"
    return "AL" if o0 == o1 else "ST"


def sporadic_pairs(n, t, q, p):
    """ALL disjoint syndrome-matching pairs that are not both full blocks,
    as UNORDERED pairs (frozenset of the two bitmasks), exhaustively."""
    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
    hist = census_with_witnesses(pow_table, n, t, q, p)
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"
    ordered = []
    unordered = set()
    n_block = 0
    for k, v in hist.items():
        if isinstance(v, int):
            continue
        L = len(v)
        for i in range(L):
            for j in range(L):
                if i == j or (v[i] & v[j]):
                    continue
                if is_block_config(v[i], n, D) and is_block_config(v[j], n, D):
                    n_block += 1
                else:
                    ordered.append((v[i], v[j]))
                    unordered.add(frozenset((v[i], v[j])))
    return D, ordered, sorted(tuple(sorted(f)) for f in unordered), n_block


def agl_to_aligned(bmA, bmB, n, D, group):
    """CHECK 2: search the AGL(1,Z/n) group for an element carrying BOTH
    sides of the pair to AL raw shape.  Returns (u,k) or None."""
    from experiments.critical_pairs_mod_symmetry import apply_affine
    for (u, k) in group:
        a2 = apply_affine(bmA, n, u, k)
        b2 = apply_affine(bmB, n, u, k)
        if raw_shape(a2, n, D) == "AL" and raw_shape(b2, n, D) == "AL":
            return (u, k)
    return None


def agl_shape_orbit(bm, n, D, group):
    """the SET of raw shapes attainable on the AGL orbit of one 2-set."""
    from experiments.critical_pairs_mod_symmetry import apply_affine
    return set(raw_shape(apply_affine(bm, n, u, k), n, D) for (u, k) in group)


def check_block_moves_at_t2(n, D):
    """CHECK 3: no block move connects two distinct 2-sets at D=2.
    A block move adds or removes a full mu_D-block; enumerate all of them
    on all C(n,2) 2-sets and confirm every image has size != 2."""
    B = n // D
    blocks = []
    for j in range(B):
        bm = 0
        for i in block(n, D, j):
            bm |= (1 << i)
        blocks.append(bm)
    bad = 0
    checked = 0
    for a in range(n):
        for b in range(a + 1, n):
            S = (1 << a) | (1 << b)
            for blk in blocks:
                for img in (S ^ blk,):          # symmetric-difference move
                    checked += 1
                    if bin(img).count("1") == 2 and img != S:
                        bad += 1
    return checked, bad


def main():
    n, t, q, p = 32, 2, 1, 193
    print(__doc__.split("Run:")[0].rstrip())
    print()
    print(f"CELL: n={n} t={t} q={q} p={p}")

    D, ordered, unordered, n_block = sporadic_pairs(n, t, q, p)
    B = n // D
    print(f"  D={D}  B={B}  block-pairs(ordered)={n_block}  "
          f"sporadic ordered={len(ordered)}  unordered={len(unordered)}")
    assert len(ordered) == 2 * len(unordered), "ordered/unordered factor"

    # ---- the six RAW classes -------------------------------------------
    raw_classes = {}
    for (a, b) in unordered:
        sa, sb = raw_shape(a, n, D), raw_shape(b, n, D)
        key = "/".join(sorted((sa, sb)))
        raw_classes[key] = raw_classes.get(key, 0) + 1
    print("\n  RAW classes (unordered):")
    for k in sorted(raw_classes, key=lambda z: -raw_classes[z]):
        print(f"    {k:<8} {raw_classes[k]}")

    # ---- CHECK 1: every raw-SS pair canonicalizes to AL/AL or AL/ST ----
    group = agl_group(n)
    shape_of_key = {((0,), (0,)): "AL", ((0,), (1,)): "ST", ((0, 1),): "BL"}
    ss_pairs = [(a, b) for (a, b) in unordered
                if raw_shape(a, n, D) == "ST" and raw_shape(b, n, D) == "ST"]
    print(f"\n  CHECK 1: pushing all {len(ss_pairs)} raw-SS pairs "
          f"through canonical_full ...")
    canon_hits = {}
    counterexamples = []
    for (a, b) in ss_pairs:
        cf = canonical_full(a, b, n, group, D)
        names = tuple(shape_of_key.get(s, str(s)) for s in cf)
        lab = "/".join(names)
        canon_hits[lab] = canon_hits.get(lab, 0) + 1
        if lab not in ("AL/AL", "AL/ST", "ST/AL"):
            counterexamples.append((bits(a, n), bits(b, n), lab))
    for k in sorted(canon_hits):
        print(f"    -> {k}: {canon_hits[k]}")
    print(f"    counterexamples: {len(counterexamples)}")
    if counterexamples:
        for c in counterexamples[:10]:
            print(f"      COUNTEREXAMPLE {c}")

    # ---- and the whole catalogue, for the record -----------------------
    full_types = {}
    for (a, b) in unordered:
        cf = canonical_full(a, b, n, group, D)
        lab = "/".join(shape_of_key.get(s, str(s)) for s in cf)
        full_types[lab] = full_types.get(lab, 0) + 1
    print("\n  CANONICAL types over ALL sporadic pairs (unordered):")
    for k in sorted(full_types):
        print(f"    {k:<8} {full_types[k]}")

    # ---- CHECK 2: exhibit an AGL element per raw-SS pair ---------------
    print(f"\n  CHECK 2: exhibiting an AGL element carrying each raw-SS "
          f"pair to AL/AL ...")
    witnesses = []
    failures = []
    for (a, b) in ss_pairs:
        w = agl_to_aligned(a, b, n, D, group)
        if w is None:
            failures.append((bits(a, n), bits(b, n)))
        else:
            witnesses.append((bits(a, n), bits(b, n), w))
    print(f"    witnessed {len(witnesses)}/{len(ss_pairs)}   "
          f"failures {len(failures)}")
    for wt in witnesses[:5]:
        print(f"      A={wt[0]} B={wt[1]}  ->  x -> {wt[2][0]}x + {wt[2][1]}")
    if failures:
        for f in failures[:10]:
            print(f"      NO AGL ELEMENT: {f}")

    # ---- the mechanism: single-set shape orbits ------------------------
    print("\n  MECHANISM (single 2-set AGL shape orbits, all C(n,2) sets):")
    orbit_profiles = {}
    for a in range(n):
        for b in range(a + 1, n):
            S = (1 << a) | (1 << b)
            prof = (raw_shape(S, n, D),
                    tuple(sorted(agl_shape_orbit(S, n, D, group))))
            orbit_profiles[prof] = orbit_profiles.get(prof, 0) + 1
    for k in sorted(orbit_profiles, key=str):
        print(f"    raw={k[0]:<3} attainable-shapes={k[1]}  count={orbit_profiles[k]}")

    # ---- CHECK 3: the scope fence -------------------------------------
    checked, bad = check_block_moves_at_t2(n, D)
    print(f"\n  CHECK 3 (scope fence): {checked} block-move images checked at "
          f"t=2; images that are a DIFFERENT 2-set: {bad}")

    out = dict(
        task="R102 / #165",
        cell=dict(n=n, t=t, q=q, p=p, D=D, B=B),
        counts=dict(sporadic_ordered=len(ordered),
                    sporadic_unordered=len(unordered),
                    block_pairs_ordered=n_block),
        raw_classes=raw_classes,
        raw_SS_count=len(ss_pairs),
        check1_canonical_images=canon_hits,
        check1_counterexamples=counterexamples,
        canonical_catalogue_all=full_types,
        check2_witnessed=len(witnesses),
        check2_failures=[list(f) for f in failures],
        check2_examples=[dict(A=w[0], B=w[1], u=w[2][0], k=w[2][1])
                         for w in witnesses[:10]],
        mechanism_shape_orbits={f"{k[0]}:{','.join(k[1])}": v
                                for k, v in orbit_profiles.items()},
        check3_block_moves=dict(images_checked=checked,
                                images_that_are_a_different_2set=bad),
    )
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")

    print("\n" + "=" * 72)
    ok = (not counterexamples) and (not failures) and bad == 0
    print("VERDICT:", "ALL CHECKS PASS" if ok else "SOMETHING FAILED -- READ ABOVE")
    print("=" * 72)


if __name__ == "__main__":
    main()
