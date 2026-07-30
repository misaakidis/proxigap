# Task #161 -- exhaustive verification of #137's constant-2 result

Decisive upgrade of #137's sampled (<=20-witness) census: full, uncapped
enumeration of every disjoint syndrome-matching pair at the matched cells,
with exact type counts under both AGL(1,Z/n)-only and full-wreath
(AGL + block-relabeling S_{n/D}) symmetry.

## Headline verdict

**Constant-2 is EXACT, not a sampling artifact.**

At the antipodal cell (q=1, D=2, t=2), the full-wreath type count of
sporadic (non-block) critical pairs is **exactly 2** at all four matched
cells tested:

| n  | p   | total pairs | block | sporadic (EXHAUSTIVE) | types (AGL only) | types (FULL wreath) |
|----|-----|-------------|-------|------------------------|-------------------|----------------------|
| 32 | 193 | 496         | 240   | 832                    | 13                | **2**                |
| 32 | 97  | 496         | 240   | 1984                   | 31                | **2**                |
| 64 | 193 | 2016        | 992   | 18816                  | 146               | **2**                |
| 64 | 257 | 2016        | 992   | 13952                  | 108               | **2**                |

The raw sporadic count and the AGL-only type count both grow substantially
with n (and vary with p), but the full-wreath type count holds at exactly
2 across all four cells -- a genuinely n-independent, p-independent exact
invariant of the band interior at D=2, not an artifact of #137's sampling.

## Negative control: D=4 is NOT constant

The same matched-cell design applied to q=3, D=4, t=4 gives **no such
constancy**:

| n  | p   | total pairs | block | sporadic (EXHAUSTIVE) | types (AGL only) | types (FULL wreath) |
|----|-----|-------------|-------|------------------------|-------------------|----------------------|
| 32 | 97  | 35,960      | 56    | 736                    | 13                | 11                   |
| 32 | 193 | 35,960      | 56    | 64                     | 1                 | 1                    |
| 64 | 193 | 635,376     | 240   | 42,432                 | 338               | 138                  |
| 64 | 257 | 635,376     | 240   | 19,264                 | 156               | 82                   |

Full-wreath type counts of 11, 1, 138, 82 -- no constant, strong prime
dependence, strong n dependence. This is the necessary negative control:
it shows the D=2 constant-2 phenomenon is a genuine, D=2-specific
structural fact about the band interior, not a generic small-D artifact
that would show up for any small D.

## The two types, named exactly

At D=2 every block has exactly 2 elements (an antipodal pair {x, x+n/2}).
A non-block (sporadic) 2-subset can never have both its points in the same
block (that would make it a block, contradicting "sporadic"), so its two
points always sit in two *different* blocks. After AGL-canonicalization
(which already searches over the negation u = -1), every such 2-subset
reduces to exactly one of two block-shapes:

- **ALIGNED**: both points sit at block-offset 0 -- neither is the
  "antipodal partner" of the other. Canonical shape key `((0,),(0,))`.
- **STRADDLING**: one point at offset 0, one at offset 1, in two
  different blocks. Canonical shape key `((0,),(1,))`.

(A third conceivable shape, both-offset-1, is absorbed into ALIGNED by
the negation symmetry and never appears as a distinct canonical key.)

Since a critical pair is an ordered pair of 2-subsets (A, B), and each of
A, B independently has one of these two shapes, there are combinatorially
up to 3 unordered combinations. Only **2 actually occur**:

- **Type 1 -- ALIGNED / ALIGNED**: both A and B are aligned pairs.
  Representative (n=32, p=193): `A = {0,2}, B = {5,27}`.
  Also witnessed at n=64, p=193: `A = {0,1}, B = {5,11}`;
  and n=64, p=257: `A = {0,1}, B = {3,27}`.

- **Type 2 -- ALIGNED / STRADDLING**: A is aligned, B straddles a block.
  Representative (n=32, p=193): `A = {0,1}, B = {4,22}`.
  Also witnessed at n=64, p=193: `A = {0,1}, B = {16,46}`;
  and n=64, p=257: `A = {0,1}, B = {20,51}`.

**Type 3 -- STRADDLING / STRADDLING never occurs** in the exhaustive
enumeration at any of the 4 matched cells. Since both the sporadic-pair
enumeration and the type search here are exhaustive (no cap, no
sampling), this absence is a confirmed fact, not an artifact of
under-sampling.

These are the first exact, named catalogue entries of the band interior's
critical-pair structure.

## A computational note (for the record)

The n=64 cells were far more expensive than expected: `bits()` in
`critical_pairs_mod_symmetry.py` was an O(n) full bitmask scan, called
inside `apply_affine` for every one of the ~2048 AGL(1,Z/64) group
elements per canonicalization call, per sporadic pair (up to 42,432 of
them at the D=4/n=64 cells). Extrapolating from real n=32 timings put the
worst n=64 cell at 30+ minutes -- a real risk of losing an hour of
in-flight work to a container restart, since the script only checkpoints
*between* cells, not within one. It was rewritten to an O(popcount)
bit-trick extraction (equivalence-tested against the old scan over 2000
random trials first), cutting the whole 8-cell sweep from an estimated
70+ minutes to about 20 minutes wall-clock. This is a pure performance
fix; `bits()`'s output (ascending list of set-bit positions) is
unchanged, so no reported census/pair/type numbers are affected by it --
cell 1 (n32_t2_q1_p193) was computed with the *old* `bits()` before the
optimization and its numbers agree exactly with the rest of the pattern.

## Files

- `experiments/critical_pairs_exhaustive.py` -- the census/canonicalization script
- `experiments/critical_pairs_mod_symmetry.py` -- shared canonicalization machinery (`bits()` optimized here)
- `experiments/results_critical_pairs_exhaustive.json` -- full per-cell data, all representatives
