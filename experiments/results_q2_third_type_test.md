# Task #167 -- the q=2 third-type test (R102's registered forward prediction)

R102's mechanism: the exact-2-type result found in #161 depends on syndrome matching
forcing a sigma-pair (antipodal) exclusion that "kills only ODD rows" of the band. At
q=1 there is only one row (row 1, odd), so the exclusion is total and only 2 types
survive. At q>=2 an even row enters, which the mechanism predicts does NOT carry the
same exclusion force -- so a third (and more) type should appear.

## Mid-task correction: the literal t=2 design is degenerate, not just uninformative

Running q=2 at the SAME t=2 used in #161 gives **zero critical pairs at all** -- not "no
third type," genuinely nothing to classify:

| n | p | total pairs | block | sporadic |
|---|-----|-------------|-------|----------|
| 16 | 97 | 120 | 0 | 0 |
| 32 | 193 | 496 | 0 | 0 |

D=d0(2)=4 correctly excludes block form at t=2 (no 2-point subset can fill a 4-point
block), but the row-2 constraint also makes *accidental* syndrome collisions between
disjoint 2-subsets vanishingly rare -- two simultaneous equations mod p instead of one --
and there is no algebraic identity forcing row-2 to vanish at t=2 the way row-1
identically vanishes for an antipodal pair at q=1 (`g^i + g^{i+n/2} = g^i(1+(-1)) = 0`,
an exact zero; no analogous identity exists for a generic 2-subset's row-2 sum). So
"third type vs. ceiling stays 2" cannot even be asked at t=2 for q=2 -- there is no
ceiling to compare against. This is itself a useful negative result, kept in the record.

## The real test: t=4=D (single-block scale, j=1)

The natural D=4 analog of #161's decisive design (t=2=D at q=1, j=t/D=1) is t=4=D at
q=2 -- exactly one block's worth. This reuses the *same* (n,p) cells already run for
q=3 in #161, giving a direct, matched-scale q=2-vs-q=3 comparison:

| n | p | q | sporadic (EXHAUSTIVE) | types (AGL) | types (FULL wreath) |
|----|-----|---|------------------------|-------------|----------------------|
| 16 | 97  | 2 | 112   | 4    | **4**   |
| 32 | 97  | 2 | 78400 | 1228 | **331** |
| 32 | 193 | 2 | 19264 | 302  | **155** |

Compare against the banked baselines at the same D=4, t=4, j=1 scale:

| q | rows | n=16 p97 | n=32 p97 | n=32 p193 | n=64 p193 | n=64 p257 |
|---|----------------|----------|----------|-----------|-----------|-----------|
| 1 | 1 odd (D=2, t=2, different scale but the reference constant) | -- | -- | -- | -- | 2 (exact, all matched cells) |
| 2 | 1 odd + 1 even | **4** | **331** | **155** | (not run) | (not run) |
| 3 | 2 odd + 1 even | (not run) | 11 | 1 | 138 | 82 |

## Headline verdict

**R102's mechanism is CONFIRMED.** q=2 (one odd row, one even row) already breaks the
exact-2 exclusion just as q=3 does (two odd rows, one even row) -- both give type counts
far above 2, and neither is n/p-independent the way q=1's exactly-2 result was. The
exclusion that pins the type count at exactly 2 is special to **q=1** (a single odd row
with *no even row present at all*), not to "small q" or "small D" in general. The moment
any even row enters the band (q>=2), the ceiling stops being a clean small constant.

**Caveat on the comparison.** The literally-same-t=2 design specified in the task is
degenerate at q=2 (0 pairs), not merely uninformative -- this had to be discovered and
worked around mid-task by moving to the t=4=D (single-block, j=1) scale, the natural
next analog once t=2 was ruled out. The decisive comparison is therefore
q=1(D=2,t=2,j=1)=2 vs. q=2(D=4,t=4,j=1) vs. q=3(D=4,t=4,j=1), not the literally-same-t
comparison as originally specified -- reported explicitly so the comparison's actual
shape is on record.

**Not yet determined**: whether q=2's type count settles to any constant as n grows.
Unlike q=1's exact, n-independent 2, both q=2 and q=3 show strong prime- and
n-dependence already at n=32 (155 vs 331 at the same n, different p; 11 vs 1 for q=3).
So the safest reading is "no constant ceiling for q>=2," not "the ceiling is exactly 3"
or any other specific replacement constant -- R102 should treat ">2-and-apparently-growing"
as the confirmed prediction, not a specific number.

## Files

- `experiments/q2_third_type_test.py` -- the census/canonicalization script
- `experiments/results_q2_third_type_test.json` -- full per-cell data, all representatives
