# Task #172 item 2 -- the K>1 curve (R38.6 / #56's original ask)

R38.6's spec (verbatim, ROUTES.md): for n' in {16,32,64,128}, q' in {1,2,3}, p = 1 mod n',
K in {1,2,4,8,...}: find the smallest K at which a **non-D'-periodic** solution
c' &isin; Z^n' exists with ||c'||_inf &le; K, sum(c')=0, and all q' band rows vanish mod p.
Only K=1 (via the PTE-pair census machinery) had ever been run.

## Gap closed first

The original `r38_descended_falsifier.py` swept t only in multiples of D'=d0(q'), silently
skipping t < D' where periodicity is trivially impossible. This task closed that gap
exhaustively for the one resistant cell (n'=16, q'=3, p=97): **all** t=1..8 (the complete
disjoint-pair range) tested, zero non-periodic K=1 solutions at every single t -- confirming
the original "K*>1" verdict was not an artifact of the incomplete t-sweep.

## Method: exact meet-in-the-middle (no LLL library available)

No LLL implementation was available in this environment. Meet-in-the-middle is **exact, not
a heuristic**, and the spec itself permits "brute force only for n' <= 20" -- n'=16 qualifies.
Splits n' indices into two halves, enumerates all `(2K+1)^(n'/2)` coefficient assignments per
half via recursive backtracking with incremental running sums, buckets by
`(partial_sum, row syndromes mod p)`, and matches complementary halves.

## The curve

| n' | q' | p | K* | cross-validated? |
|----|----|-----|----|----|
| 16 | 1 | 97 | 1 | yes (meet-in-middle matches original census) |
| 16 | 2 | 97 | 1 | yes |
| 16 | 3 | 97 | **2** | yes (K=1 exhaustively ruled out first, K=2 witness verified independently) |
| 32 | 1 | 6113 | 1 | yes |
| 32 | 2 | 449 | 1 | yes |
| 32 | 3 | 449 | 1 | census method only (meet-in-middle aborted, see below) |
| 64 | 1,2,3 | 25601/641/641 | 1 | census method only (meet-in-middle infeasible at half=32) |
| 128 | 1,2,3 | -- | **not run** | attempt hung ~20min on the first cell, killed |

## Headline: K*(n'=16, q'=3, p=97) = 2

The exact witness, independently re-verified outside the search code:

```
c = [-1, 1, 1, 2, 0, 1, 2, 1, -2, -2, -2, -2, -1, 1, -1, 2]
sum(c) = 0
row 1 (mod 97) = 0
row 2 (mod 97) = 0
row 3 (mod 97) = 0
max|entry| = 2
periodic (constant on each residue class mod B=4)? NO
```

By R38.6's own registered inference rule: *"1 < K* <= 2^l => THE DESCENDED STATEMENT AT
SHELL l IS FALSE ... a real kill of the whole radial programme."* K*=2 satisfies `1 < 2 <= 2^1`,
so **l=1 is the smallest shell for which this fires: the descended statement at shell l=1 is
FALSE.** R38.6 anticipated this outcome would be "obtainable at n'=32" -- it is in fact
already obtainable, and decisively so, at the smaller n'=16.

This is the **first K>1 curve datum**, and it is not addressed by R90.2's earlier retraction
of R38.6's K=1 reading (that retraction concerned K=1 sporadic-pair *abundance* matching
R13/R15.4's annealed prediction in the unforced phase -- it says nothing about whether a
genuinely non-periodic higher-K solution exists). Flagged here for the reasoner/coordinator
to adjudicate against R90.2 rather than adjudicated unilaterally by the builder.

## Scope and caveats

- **n'=32, q'=3, p=449** is the one cell relying on the original census method alone
  (K=1, exact) rather than two independent methods: the meet-in-the-middle re-verification
  was aborted mid-run when RSS climbed past 9GB of 15GB with no sign of plateauing (unlike
  its q'=1, q'=2 siblings at the same n', which completed cleanly at 5-7GB in 77-122s) --
  redundant with an already-exact result, not worth the OOM risk.
- **n'=64** cells rest on the census method alone; meet-in-the-middle is infeasible at
  half=32 even for K=1 (`3^32` leaves).
- **n'=128** was not reached at all. The original run's three n'=128 cells were lost earlier
  in the session to a container restart and never recompleted; an attempt during this task
  hung roughly 20 minutes on the very first cell's t=4 step with no memory growth (stable
  ~630MB -- not an OOM risk, just slow, likely the O(bucket^2) pairing blowup this session
  has hit repeatedly at `C(128,4)=10.67M` against a prime not comfortably larger). Killed to
  free the core for higher-priority work. This is an honest gap, not an assumed K*=1.
- K=3,4 were only searched at the one cell where K=1 and K=2 both mattered
  (n'=16, q'=3, p=97); once K=2 succeeded there the search stopped per the spec's "report the
  smallest K." No other cell was pushed past its first success.
- A genuine LLL implementation (still absent from this environment) would be needed to
  extend the curve to n'=32/64/128 at K>=2.

## Files

- `experiments/r38_k_curve.py` -- the meet-in-the-middle search + K=1 gap-closer
- `experiments/results_r38_k_curve.json` -- full per-cell data, the K=2 witness
