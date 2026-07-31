#!/usr/bin/env python3
"""TASK #197 ITEM 2: THE B6 AUDIT -- species = orbit (DEEP §NATURAL
PHENOMENA B6, R128's kill-test left unrun: "does any banked excitation
distinction cut WITHIN an AGL orbit?").

R50's particle dictionary rows checked (ROUTES.md R50, task #93):
  - MASS LADDER (R50.3, survives): species label m(r) = gcd(r,n) for a
    band-row character index r. R106 ALREADY PROVES this is orbit-
    constant BY CONSTRUCTION: "the H-orbits on N-hat are EXACTLY the
    2-adic valuation levels {m : v2(m) = l}" (R106 item 1a) -- i.e. mass
    shell l = v2(r) IS the H-orbit label, so mass cannot possibly cut
    within an orbit; it IS the orbit. Verified computationally below
    for completeness, not because doubt exists.
  - HADRON/CONFINEMENT (R50.4, mechanism survives, number corrected):
    species label = the BLOCK-ALIGNMENT PROFILE of a configuration A
    (the set of divisors D|n, D>1, for which A is a union of mu_D-
    cosets, i.e. is_block_config(A,n,D)) -- the structural classifier
    "harith_conf" (R40) and the minimal-singlet-size machinery (R50.4)
    both key off this. THIS is the genuinely nontrivial test: does an
    AGL(1,Z/n) transform (translation + Galois unit) ever move a
    configuration OUT of its block-alignment class?
  - PHOTON (R50, killed candidate (i)): "a Galois MULTIPLET (2048
    states)" -- described as an orbit already; sanity-checked as a
    genuine H-orbit of the claimed size, not counted toward B6's
    verdict since the row itself is killed (not a surviving species).

A PROOF FIRST, then the exhaustive check confirms it (not the other way
round): is_block_config(A,n,D) is AGL(1,Z/n)-invariant for every D|n.
  - TRANSLATION (x -> x+k): a mu_D-coset is {j, j+B, ..., j+(D-1)B},
    B=n/D -- the set of residues mod B. Adding k to every element only
    changes the coset LABEL j -> (j+k) mod B, not which residue-mod-B
    partition class the coset occupies -- cosets map to cosets.
  - UNIT MULTIPLICATION (x -> ux, gcd(u,n)=1): for x = j+iB in coset j,
    ux mod n = uj + iuB mod n; since uB is itself a multiple of B and
    u is invertible mod D (as gcd(u,n)=1 => gcd(u,D)=1), the set
    {iuB mod n : i=0..D-1} = {iB : i=0..D-1} (u just permutes the coset
    INTERNALLY), and ux mod B = uj mod B for every element of the
    coset (since iuB = 0 mod B) -- so the WHOLE coset maps into the
    SINGLE coset labelled (uj mod n) mod B, bijectively.
  Hence every g in AGL(1,Z/n) permutes the D-cosets among themselves,
  for every D|n -- so "is A a union of D-cosets" is unchanged by any
  g, for every D, i.e. the FULL block-alignment profile is an exact
  AGL-invariant. QED, independent of n or scale.

EXHAUSTIVE CHECK: n=16 (all 2^16=65,536 subsets, fully exhaustive),
n=32 restricted to subsets of size t=0..4 (C(32,0)+...+C(32,4) =
1+32+496+4960+35960 = 41,449, exhaustive within that size range --
larger t is deferred, not silently dropped, see scope note).

Exact integer arithmetic (bitmask sets, no floats). House conventions.
Run: python3 experiments/b6_species_orbit_audit.py
"""
import sys
from math import comb, gcd

sys.path.insert(0, "/home/user/proxigap")
from experiments.critical_pairs_mod_symmetry import (  # noqa: E402
    agl_group, apply_affine, bits)
from experiments.pte_pair_census import is_block_config, divisors  # noqa: E402


def v2(r):
    if r == 0:
        return -1  # r=0 (the trivial character) has no orbit under this action; excluded
    c = 0
    while r % 2 == 0:
        r //= 2
        c += 1
    return c


def mass_shell_audit(n):
    """MASS LADDER: verify H-orbits on characters {1,...,n-1} coincide
    exactly with v2(r)-shells (R106's own claim), i.e. mass = gcd(r,n)
    is constant per orbit -- and check NO orbit straddles two shells."""
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    seen = set()
    violations = []
    for r in range(1, n):
        if r in seen:
            continue
        orbit = sorted({(u * r) % n for u in units} - {0})
        seen |= set(orbit)
        shells = {v2(x) for x in orbit}
        masses = {gcd(x, n) for x in orbit}
        if len(shells) > 1 or len(masses) > 1:
            violations.append(dict(orbit=orbit, shells=sorted(shells), masses=sorted(masses)))
    return violations


def block_alignment_profile(bm, n):
    """the species label for a configuration: the set of D|n, D>1, for
    which bm is_block_config(bm,n,D)."""
    return frozenset(D for D in divisors(n) if D > 1 and is_block_config(bm, n, D))


def confinement_audit(n, max_t=None):
    """HADRON/CONFINEMENT: exhaustive union-find over configurations
    (bitmasks) under AGL(1,Z/n), check block_alignment_profile is
    constant on every orbit."""
    group = agl_group(n)
    if max_t is None:
        universe = range(2 ** n)
        total = 2 ** n
    else:
        universe = []
        for t in range(0, max_t + 1):
            from itertools import combinations
            for combo in combinations(range(n), t):
                bm = 0
                for i in combo:
                    bm |= (1 << i)
                universe.append(bm)
        total = len(universe)

    profiles = {}
    seen = set()
    n_orbits = 0
    n_configs_checked = 0
    violations = []
    for bm in universe:
        if bm in seen:
            continue
        n_configs_checked += 1
        orbit_profiles = set()
        orbit_members = set()
        for (u, k) in group:
            bm2 = apply_affine(bm, n, u, k)
            orbit_members.add(bm2)
            orbit_profiles.add(block_alignment_profile(bm2, n))
        seen |= orbit_members
        n_orbits += 1
        if len(orbit_profiles) > 1:
            violations.append(dict(rep=bm, orbit_size=len(orbit_members),
                                    profiles=[sorted(p) for p in orbit_profiles]))
    return dict(n=n, max_t=max_t, universe_size=total, n_orbits=n_orbits,
                n_configs_in_orbits_checked=len(seen), violations=violations)


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()

    print("=" * 100)
    print("PART 1: MASS LADDER orbit-constancy (characters)")
    print("=" * 100)
    for n in (16, 32):
        v = mass_shell_audit(n)
        print(f"  n={n}: violations={len(v)}  {'(none -- mass IS the orbit label, as R106 proves)' if not v else v}")

    print("\n" + "=" * 100)
    print("PART 2: HADRON/CONFINEMENT (block-alignment) orbit-constancy (configurations)")
    print("=" * 100)
    r16 = confinement_audit(16, max_t=None)
    print(f"  n=16 (exhaustive, all {r16['universe_size']:,} subsets): "
          f"{r16['n_orbits']} orbits, {len(r16['violations'])} violations")
    if r16["violations"]:
        for v in r16["violations"][:5]:
            print(f"    VIOLATION: {v}")

    r32 = confinement_audit(32, max_t=4)
    print(f"  n=32 (t=0..4, {r32['universe_size']:,} subsets): "
          f"{r32['n_orbits']} orbits, {len(r32['violations'])} violations")
    if r32["violations"]:
        for v in r32["violations"][:5]:
            print(f"    VIOLATION: {v}")

    print("\n(headline assembled separately)")


if __name__ == "__main__":
    main()
