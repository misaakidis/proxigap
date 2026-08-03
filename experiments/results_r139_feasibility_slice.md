# Job 1 of the #139 batch -- the decisive measurement, EXTENDED to n=128

count/E[count] as p sweeps toward the R15.4/R79 forcing threshold, at the largest n this
container can run with an adequate multi-prime sweep. Not full #139 (the prize's actual
scale is out of reach for any container) -- this prices what a laptop-scale continuation
would cost and delivers the same measurement at mid-size n.

**This is the post-#56 spec deliverable named in the coordinator's brief.** The script and
this results file already existed (originally delivered as #172 item 3, reaching n=16-64).
This round follows that same spec and pushes it further, to n=128 -- no spec was
reconstructed. See "THE EXTENSION TO n=128" below for what changed this round; the original
n=16/32/64 sections are kept below it, unedited in substance.

## THE EXTENSION TO n=128 (this round)

**Verdict line: condensation confirmed, not concentration, at n=128 too.** The true
sporadic count crashes to exactly 0 between E~20,346 and E~9,248 (log2 E from 14.31 to
13.17) while the annealed prediction is still five figures -- the same qualitative
collapse already found at n=16/32/64, now confirmed at a fourth, larger n. R85/R86's I(0)>0
condensation prediction holds; the count does not track its first-moment expectation as p
approaches the threshold, it collapses well before reaching it.

**A genuine bug found and fixed this round**: the search for the sweep's starting prime
(`prime_start`, the smallest valid prime with `E_sporadic <= 2^20`) incremented candidate
values by 1 from `n+1`, checking primality and the `p=1 (mod n)` condition together. Fine
for small n, but for n=128 the target is `~9.5*10^7` (745,000 candidates to walk one at a
time) and for the also-attempted n=64,t=6 it is `~2.9*10^9` (**45 million** candidates) --
confirmed live: n=128's search alone took ~9 minutes before any real computation started.
Fixed to jump directly to the target via `_round_up_to_1_mod_n` then increment by `n`
(matching `gen_valid_primes`' own already-correct approach, which simply hadn't been reused
for this specific search -- an oversight in the original round). Equivalence-tested against
the three already-banked `prime_start` values (n=16→17, n=32→7,377,569, n=64→295,553)
before trusting it: exact match in all three.

**n=64 with t=6 (C(64,6)=74,974,368) was attempted and abandoned** -- not silently dropped.
The census itself is feasible (~87.5s measured in isolation), but the histogram dict at
that leaf count drove RSS to 8.5GB of the container's 15GB on the very first (largest-
bucket) prime, with the pairing/classification step still unfinished after 9.5 minutes.
Killed as a memory-risk and time-budget call (two more jobs pending in the same batch), not
because it is impossible in principle. This gives a genuinely **measured** sizing fact
rather than the original round's pure extrapolation: `is_block_config`'s own per-call cost
scales with `B=n/D`, so cost grows with `n` independently of `C(n,t)` -- doubling n roughly
doubles the classification cost per pair even at matched leaf counts.

**The crash threshold does not scale monotonically with n** -- and n=128 makes this a
four-point, not a three-point, finding. Brackets (log2 E): n=16: 4.47→3.30; n=32:
13.17→12.04; n=64: 10.90→9.76; **n=128: 14.31→13.17** -- n=128's bracket sits *higher* than
both n=32's and n=64's, breaking any naive "crash threshold shrinks with n" story outright.
This was flagged as unresolved with 3 points; with 4 it is now a real, open, non-monotone
finding, not sampling noise.

**The prime-to-prime noise persists at n=128 too** (ratios 0.91, 1.31, 0.98, 0.40, 0.88,
then 0 -- no monotone trend into the crash), extending the configuration-dependence finding
(also seen independently in #172 item 1's bimodality histogram) to a fourth n.

## The original n=16/32/64 delivery (unchanged, kept for record)

## Bug found and fixed mid-run

The first version of `E[N_sporadic]` used `annealed_disjoint(n,t,p,q) - crystal_term(n,t,q)`
-- applying the `1/p^q` collision probability to *all* pairs including the deterministic
block/crystal ones, then subtracting the block count as a correction. This goes **negative**
once p is large enough (caught live: 8 consecutive `E_sporadic<0` skips at n=32). Block pairs
collide with probability 1 (an exact character-sum identity, not chance), so the fix applies
`1/p^q` only to the actual random-collision candidates:

```
E[N_sporadic] = (C(n,t)*C(n-t,t) - crystal_term(n,t,q)) / p^q
```

Exact rational, always non-negative, reusing `annealed`/`crystal_term` machinery from
`experiments/pte_pair_census.py` unchanged apart from this formula fix.

## Sizing note (time/memory vs n)

| n | t | C(n,t) | time/instance |
|---|---|--------|----------------|
| 16 | 8 | 12,870 | 0.03s |
| 32 | 8 | 10,518,300 | 15-29s |
| 32 | 16 | 601,080,390 | SKIPPED (exceeds 15M safety cap) |
| 64 | 4 | 635,376 | 0.7-2.3s |
| 64 | 6 | 74,974,368 | ATTEMPTED, ABANDONED -- 8.5GB RSS, >9.5min on one cell's pairing step |
| 64 | 8 | 4,426,165,368 | SKIPPED (exceeds 15M safety cap) |
| 128 | 4 | 10,668,000 | 14-21s (census+pairing; the pairing step alone dominates at large B=n/D) |

Cost scales essentially linearly in C(n,t) (~1.4-2.9 microseconds/leaf on this container).
**For a laptop continuation**: at C(n,t) ~ 10^8 (e.g. n=48,t=12 or n=64,t=8, both past this
run's 15M cap), extrapolate to ~150-300s/instance; a 20-prime sweep at that scale is order
1-2 hours on comparable hardware. Memory is dominated by the histogram dict (at most
min(C(n,t), p^q) entries) -- this run deliberately capped `E_sporadic <= 2^20` at the sweep's
low-p end specifically to keep that bounded regardless of n.

## The sweep: condensation confirmed at n=16, 32, 64

"Seeds" here are multiple independent valid primes (p = 1 mod n) at geometrically-spaced
distances from the threshold -- a fixed (n,t,q,p) census has no randomness, so different
primes are the natural independent-instance proxy this whole program has used throughout.

| n | t | last nonzero (log2 E, E, ratio) | first crash-to-zero (log2 E, E) |
|---|---|----------------------------------|-----------------------------------|
| 16 | 8 | log2E=4.47, E=22.2, ratio=1.44 | log2E=3.30, E=9.86 |
| 32 | 8 | log2E=13.17, E=9250, ratio=0.31 | log2E=12.04, E=4200 |
| 64 | 4 | log2E=10.90, E=1900, ratio=5.38 | log2E=9.76, E=866 |
| 128 | 4 | log2E=14.31, E=20346, ratio=0.88 | log2E=13.17, E=9248 |

**At all three n, the true sporadic count crashes to EXACTLY 0 while the annealed
prediction is still in the hundreds to low thousands** -- not just approaching 1. This is
the direct measurement R85/R86 registered #139 to make, and it matches the magnitude R85
cited from elsewhere in the corpus (E[N]=327, 73, 43 with true N=0 at elimination): the
crash is not "the annealed estimate finally drops near 1", it is a real condensation well
before that point.

## A genuine, independent echo of item 1's finding

The ratio is **not** a smooth monotone decay into the crash -- it is noisy prime-to-prime:
n=64 shows ratio=5.38 immediately before crashing to 0 at the very next (larger) prime;
n=32 oscillates 1.33 / 0.31 / 0.42 / 0.12 / 0.31 across successive primes with no monotone
trend. This is the same qualitative shape as item 1's bimodality finding (configuration-
dependence at fixed "distance from threshold") showing up **independently in a completely
different measurement** -- both the eps-bias transition and this p-sweep show real
instance-to-instance variance right up to a sharp collapse, not a clean deterministic curve.

## Honest scope

- The crash threshold is only **bracketed**, not precisely located -- this sweep's
  geometric spacing (~factor 2.2 in p per step) brackets each n's crash to within that
  factor, not finer. A follow-up sweep with finer spacing right around each bracket would
  pin the threshold precisely; not delivered here for time.
- Whether/how the crash threshold (in log2(E) terms) scales with n is **not resolved, and
  is now a confirmed non-monotone finding rather than a 3-point ambiguity** -- the four
  brackets (4.47-3.30, 13.17-12.04, 10.90-9.76, 14.31-13.17 for n=16,32,64,128) show no
  clean trend; n=128 sits above both n=32 and n=64. A real scaling-law claim would need
  more n values, finer brackets, and likely a different (non-geometric) sampling design.
- This is explicitly the feasibility slice: it establishes the condensation signature is
  real and measured (not merely a heuristic extrapolation) at reachable n, and prices the
  cost of pushing further -- it is not the prize-scale measurement itself.

## Files

- `experiments/r139_feasibility_slice.py` -- the sweep script
- `experiments/results_r139_feasibility_slice.json` -- full per-cell data, all primes tested
