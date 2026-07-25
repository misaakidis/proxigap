#!/usr/bin/env python3
"""Memory-free orbit-representative enumeration for the (Z/n)^x action.

iter_orbit_reps in c1_chebotarev_oddpart.py memoizes every orbit representative in
a `seen` set -- ~1e9 entries at n=64, which OOMs. This replaces the memo with a
canonicity TEST: a pair is accepted iff it already equals its own orbit
representative, which no unit can improve. O(phi(n)) time, O(1) memory, and with
early exit the common case rejects after a couple of units.

Two entry points:
  iter_canonical(n)            -- exhaustive, same orbit set as iter_orbit_reps
  sample_canonical(n, rng)     -- uniform over ORBITS (each orbit has exactly one
                                  canonical pair, so uniform pair sampling +
                                  canonicity test is uniform over orbits;
                                  acceptance ~ 1/phi(n))

Validated against iter_orbit_reps at n=16 (see __main__).
"""
from __future__ import annotations
import itertools, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c1_chebotarev_char0_lib import units


def make_is_canonical(n):
    us = units(n)
    def _is_canon(ms, ms2):
        cur = sorted({ms, ms2})
        for c in us:
            if c == 1:
                continue
            a = tuple(sorted((c * x) % n for x in ms))
            b = tuple(sorted((c * x) % n for x in ms2))
            k = sorted({a, b})
            if k < cur:
                return False
        return True
    return _is_canon


def iter_canonical(n):
    """Exhaustive orbit reps; same set as iter_orbit_reps, no memoization."""
    is_canon = make_is_canonical(n)
    triples = list(itertools.combinations_with_replacement(range(n), 3))
    for i, ms in enumerate(triples):
        for ms2 in triples[i + 1:]:
            if is_canon(ms, ms2):
                yield ms, ms2


def sample_canonical(n, rng):
    """One uniform-over-orbits draw, or None if the draw was not canonical."""
    is_canon = getattr(sample_canonical, "_c", {}).get(n)
    if is_canon is None:
        is_canon = make_is_canonical(n)
        d = getattr(sample_canonical, "_c", {}); d[n] = is_canon
        sample_canonical._c = d
    ms = tuple(sorted(rng.randrange(n) for _ in range(3)))
    ms2 = tuple(sorted(rng.randrange(n) for _ in range(3)))
    if ms == ms2:
        return None
    if ms > ms2:
        ms, ms2 = ms2, ms
    return (ms, ms2) if is_canon(ms, ms2) else None


if __name__ == "__main__":
    from c1_chebotarev_oddpart import iter_orbit_reps
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    mine = {frozenset((a, b)) for a, b in iter_canonical(n)}
    theirs = {frozenset((a, b)) for a, b in iter_orbit_reps(n)}
    print(f"n={n}  canonical enumerator: {len(mine)}   iter_orbit_reps: {len(theirs)}")
    print(f"  identical orbit sets: {mine == theirs}")
    if mine != theirs:
        print(f"  only mine: {len(mine-theirs)}   only theirs: {len(theirs-mine)}")
