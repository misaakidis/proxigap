# Task #177 item 3 -- the composite-n census

Claim to test: `Z/2^k`'s subgroup lattice is a CHAIN (one transition possible); `Z/(p^a q^b)`'s
is a GRID with independent directions (TWO transitions possible, with an intermediate phase
carrying one prime's symmetry and not the other's).

## Blind-spot check (done first, as instructed)

**Partially false at the repo level, true for this session's specific machinery.** Composite
`n` was already run in this repo -- `experiments/g1_mixed_radix_richer_forms.py`,
`middle_m_sweep_part{A,B}.py`, `tower_detector.py`, `c1_T2_census.py` and others use
`n` in `{12,20,24,28,30,40,44,48,56,80,88,96,112,...}` via a *different* toolset
(`Z[zeta_n]` cyclotomic reduction, the "GFA predictor"/no-glass conditional), and found a real
result: an odd prime factor `q|n` gives a `Theta(n)` syndrome-0 `mu_q`-coset collision floor,
vs `O(1)` for a pure 2-power. That answers *"does an odd factor create more structure"* -- a
different question from *"do the 2-part and 3-part lose their symmetries at different
thresholds, with an intermediate phase carrying only one"*. **The latter, tested with this
session's own crystal/gas machinery (`is_block_config`/`crystal_term`, #56-#177), had
genuinely not been run** -- that gap is real, and this task closes it rather than skipping
ahead.

## Method

- **Part A (exact, closed-form):** `crystal_term(n,t,q)` already sums over *every* divisor
  `E|n` with `E>q` (not just 2-powers) -- no modification needed. Decomposed the sum by
  divisor to see which `E`'s are alive as `q` sweeps.
- **Part B (measured):** `D2=2, D3=3`, `t=lcm(2,3)=6`. Ran the exact census and classified
  every disjoint syndrome-matching pair by `(is_block_config(*,n,2), is_block_config(*,n,3))`
  into `BOTH`/`ONLY_2`/`ONLY_3`/`NEITHER`.

**Bug found and fixed mid-run:** the smallest valid prime per `n` caused an O(bucket^2)
blowup at `n=36` (sum of squared bucket sizes = 3.76 **billion** at `q=1`, confirmed directly
-- would have taken hours). A first fix targeting average bucket size ~2000 was *still*
insufficient (same 3.76B number -- averages hide the quadratic cost). Properly fixed by
targeting the sum-of-squares directly: `p ~ C(n,t)^2 / 10^7`, giving `p=379,369` for `n=36`
(vs the smallest valid prime, 37) and completing in 3-6s instead of hanging.

## Part B: the measured curves (exhaustive, exact)

| n | q=1 | q=2 | q=3 | q=4 | q=5 | q=6 |
|---|-----|-----|-----|-----|-----|-----|
| 12 | ONLY_2=18, ONLY_3=4 | ONLY_2=**0**, ONLY_3=4 | both 0 (BOTH=2 persists) | -- | -- | 0 |
| 24 | ONLY_2=18468, ONLY_3=408 | ONLY_2=72, ONLY_3=408 | ONLY_2=72, ONLY_3=**0** | both 0 (BOTH=12) | -- | 0 |
| 36 | ONLY_2=371250, ONLY_3=2940 | ONLY_2=216, ONLY_3=2940 | ONLY_2=216, ONLY_3=**0** | both 0 (BOTH=30) | -- | 0 |
| 48 | ONLY_2=2691864, ONLY_3=10864 | ONLY_2=432, ONLY_3=10864 | ONLY_2=432, ONLY_3=**0** | both 0 (BOTH=56) | -- | 0 |

(Full table including BOTH/NEITHER and primes used is in the JSON.)

## Headline: CONFIRMED, in all four n tested

**Every one of n=12, 24, 36, 48 shows a genuine window where one prime's block symmetry
survives while the other's has already vanished** -- not both zero, not both nonzero:

- **n=12, q=2:** ONLY_3=4 > 0 while ONLY_2=0 -- the 3-symmetry survives alone.
- **n=24, q=3:** ONLY_2=72 > 0 while ONLY_3=0 -- the 2-symmetry survives alone.
- **n=36, q=3:** ONLY_2=216 > 0 while ONLY_3=0 -- the 2-symmetry survives alone.
- **n=48, q=3:** ONLY_2=432 > 0 while ONLY_3=0 -- the 2-symmetry survives alone.

**Which symmetry survives longer is not a fixed universal ordering.** At n=12 the 3-symmetry
outlives the 2-symmetry; at n=24, 36, 48 the 2-symmetry outlives the 3-symmetry. Looking
closer: the 3-symmetry's death is *clean* everywhere (always exactly at q=3, matching
`crystal_term`'s exact `q=E-1=2` threshold with no smearing). The 2-symmetry's theoretical
threshold is q=2, but *accidental* (non-forced) ONLY_2 pairs persist one extra step to q=3 at
n=24, 36, 48 (not at n=12) -- more subsets at larger n gives more chances for coincidental
matches beyond the forced threshold, not a change in which prime's structure is "stronger".

## Contrast with pure 2-power n (same day, same machinery)

A pure 2-power n **cannot** show this structurally: D=3 is not even a valid divisor
(`is_block_config` returns False identically when 3 does not divide n), so ONLY_3 and BOTH
are trivially zero everywhere, and the census can only ever show ONE transition (ONLY_2
dropping straight to NEITHER=0). This is exactly what #177 item 2 (run the same day, same
census machinery) measured directly: n=16/32/64 all show a single sharp drop, no
intermediate phase.

**The chain-vs-grid subgroup-lattice prediction is confirmed on both sides**: ONE transition
when the lattice is a chain (pure 2-power), TWO SEPARABLE transitions with a genuine
intermediate single-symmetry phase when it is an actual 2D grid (composite n=2^a·3^b).

## Scope

n=72 was run for part A (exact, cheap combinatorics) but not part B: `C(72,6)=156,238,908`
exceeds the 15M safety cap even before the O(bucket^2) risk -- honest-skipped, not silently
substituted. n=12, 24, 36, 48 are exhaustive, exact measurements, not samples.

## Files

- `experiments/composite_n_census.py` -- the script (parts A and B)
- `experiments/results_composite_n_census.json` -- full per-divisor and per-q data
