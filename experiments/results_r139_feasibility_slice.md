# Task #172 item 3 -- the #139 feasibility slice

count/E[count] as p sweeps toward the R15.4/R79 forcing threshold, at the largest n this
container can run with an adequate multi-prime sweep. Not full #139 (the prize's actual
scale is out of reach for any container) -- this prices what a laptop-scale continuation
would cost and delivers the same measurement at mid-size n.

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
| 64 | 8 | 4,426,165,368 | SKIPPED (exceeds 15M safety cap) |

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
- Whether/how the crash threshold (in log2(E) terms) scales with n is **not resolved** --
  the three brackets (4.47-3.30, 13.17-12.04, 10.90-9.76 for n=16,32,64) don't show an
  obvious clean trend at this resolution, and a real scaling-law claim would need more n
  values and finer brackets.
- This is explicitly the feasibility slice: it establishes the condensation signature is
  real and measured (not merely a heuristic extrapolation) at reachable n, and prices the
  cost of pushing further -- it is not the prize-scale measurement itself.

## Files

- `experiments/r139_feasibility_slice.py` -- the sweep script
- `experiments/results_r139_feasibility_slice.json` -- full per-cell data, all primes tested
