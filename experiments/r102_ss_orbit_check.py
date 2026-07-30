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

  CHECK 3 (scope fence) LIVES IN experiments/r102_orbit_theory.py (item
  T4), where the R83 block move is modelled correctly as a WEIGHT-
  PRESERVING move (remove a full block contained in M, add a full block
  disjoint from M).  The naive "symmetric difference with one block" is
  NOT an R83 move -- it changes the weight unless it happens to swap one
  point, and that made an earlier version of this script report 960
  spurious 2-set-to-2-set moves.  Corrected there, not here.

  ALSO REPORTED HERE (the generator dependence).  The RAW class table is
  a function of WHICH generator g of order n is chosen: the builder's
  order_n_generator(193,32) = 185 and the naive smallest choice g = 8
  differ by 8 = 185^17, i.e. by the exponent map i -> 17 i = (1 + n/2) i,
  which is precisely the unit that flips the offset of every ODD point
  and fixes every even one.  So the raw six-class table is not even
  well-defined without naming the generator -- the sharpest possible form
  of "shape of a representative is not an invariant".

Run: python3 experiments/r102_ss_orbit_check.py
"""
import json
import sys
from itertools import combinations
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


def raw_shape4(S, n):
    """the FOUR raw shapes, matching block_shape's four possible keys:
    BL (a full block), A0 (both points in [0,n/2)), A1 (both in
    [n/2,n)), ST (one of each)."""
    m = n // 2
    x, y = S
    if (x - y) % m == 0:
        return "BL"
    o = (x // m, y // m)
    return "A0" if o == (0, 0) else ("A1" if o == (1, 1) else "ST")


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


def generator_dependence(n, p):
    """the raw class table under TWO different generators of order n."""
    from experiments.pte_pair_census import order_n_generator
    out = {}
    gs = {}
    g_builder = order_n_generator(p, n)
    g_small = next(x for x in range(2, p)
                   if pow(x, n, p) == 1 and pow(x, n // 2, p) != 1)
    for name, g in (("order_n_generator", g_builder), ("smallest", g_small)):
        pts = [pow(g, i, p) for i in range(n)]
        syn = {}
        for x in range(n):
            for y in range(x + 1, n):
                syn.setdefault((pts[x] + pts[y]) % p, []).append((x, y))
        cls = {}
        for _, v in syn.items():
            for i in range(len(v)):
                for j in range(i + 1, len(v)):
                    A, Bs = v[i], v[j]
                    if set(A) & set(Bs):
                        continue
                    sa = raw_shape4(A, n)
                    sb = raw_shape4(Bs, n)
                    if sa == "BL" and sb == "BL":
                        continue
                    k = "/".join(sorted((sa, sb)))
                    cls[k] = cls.get(k, 0) + 1
        out[name] = cls
        gs[name] = g
    return gs, out


def checks_for_generator(n, p, g, group):
    """CHECK 1 + CHECK 2 + the full canonical catalogue, with the domain
    labelled by a NAMED generator g of order n (the labelling that the raw
    shape depends on)."""
    from experiments.critical_pairs_mod_symmetry import apply_affine
    shape_of_key = {((0,), (0,)): "AL", ((0,), (1,)): "ST",
                    ((1,), (1,)): "A1", ((0, 1),): "BL"}
    pts = [pow(g, i, p) for i in range(n)]
    syn = {}
    for S in combinations(range(n), 2):
        syn.setdefault((pts[S[0]] + pts[S[1]]) % p, []).append(S)
    ss, allp = [], []
    for _, v in syn.items():
        for A, B in combinations(v, 2):
            if set(A) & set(B):
                continue
            sa, sb = raw_shape4(A, n), raw_shape4(B, n)
            if sa == "BL" and sb == "BL":
                continue
            allp.append((A, B))
            if sa == "ST" and sb == "ST":
                ss.append((A, B))
    canon, cat = {}, {}
    ce, wit, fail = 0, 0, 0
    for A, B in allp:
        bmA = (1 << A[0]) | (1 << A[1])
        bmB = (1 << B[0]) | (1 << B[1])
        lab = "/".join(shape_of_key.get(s, str(s))
                       for s in canonical_full(bmA, bmB, n, group, 2))
        cat[lab] = cat.get(lab, 0) + 1
    for A, B in ss:
        bmA = (1 << A[0]) | (1 << A[1])
        bmB = (1 << B[0]) | (1 << B[1])
        lab = "/".join(shape_of_key.get(s, str(s))
                       for s in canonical_full(bmA, bmB, n, group, 2))
        canon[lab] = canon.get(lab, 0) + 1
        if lab not in ("AL/AL", "AL/ST"):
            ce += 1
        got = None
        for (u, k) in group:
            if raw_shape(apply_affine(bmA, n, u, k), n, 2) == "AL" and \
               raw_shape(apply_affine(bmB, n, u, k), n, 2) == "AL":
                got = (u, k)
                break
        if got is None:
            fail += 1
        else:
            wit += 1
    return dict(generator=g, sporadic_unordered=len(allp), raw_SS=len(ss),
                canonical_images=canon, counterexamples=ce,
                witnessed=wit, failures=fail, catalogue=cat)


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

    # ---- CHECK 3 moved to r102_orbit_theory.py (T4) --------------------
    # ---- generator dependence of the RAW table -------------------------
    gs, gd = generator_dependence(n, p)
    print("\n  GENERATOR DEPENDENCE of the RAW class table "
          f"(g_builder={gs['order_n_generator']}, g_small={gs['smallest']}):")
    for name in gd:
        print(f"    {name:<18} {dict(sorted(gd[name].items()))}")
    same = (gd["order_n_generator"] == gd["smallest"])
    print(f"    identical under the two generators: {same}  "
          f"(both total {sum(gd['order_n_generator'].values())} = "
          f"{sum(gd['smallest'].values())})")

    # ---- CHECKS 1+2 RERUN UNDER THE OTHER GENERATOR --------------------
    # under g = 8 the raw-SS class has 80 members (the handoff's number);
    # under the builder's g = 185 it has 112.  Both must pass, and the
    # CANONICAL catalogue must be identical.
    print("\n  CHECKS 1+2 UNDER g = 8 (the 80-pair form of the check):")
    r2 = checks_for_generator(n, p, gs["smallest"], group)
    print(f"    raw-SS pairs = {r2['raw_SS']}   canonical images = "
          f"{r2['canonical_images']}   counterexamples = "
          f"{r2['counterexamples']}")
    print(f"    AGL-to-AL/AL witnessed = {r2['witnessed']}/{r2['raw_SS']}   "
          f"failures = {r2['failures']}")
    print(f"    full canonical catalogue = {r2['catalogue']}   "
          f"(matches g=185 catalogue: {r2['catalogue'] == full_types})")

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
        generators=gs,
        raw_table_per_generator=gd,
        raw_table_generator_independent=same,
        checks_under_g8=r2,
    )
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")

    print("\n" + "=" * 72)
    ok = (not counterexamples) and (not failures)
    print("VERDICT:", "ALL CHECKS PASS" if ok else "SOMETHING FAILED -- READ ABOVE")
    print("=" * 72)


if __name__ == "__main__":
    main()
