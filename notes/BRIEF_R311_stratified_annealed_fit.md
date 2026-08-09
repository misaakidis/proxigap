# BRIEF — R311: is the sporadic population exactly a stratified annealed count?

Committed BEFORE the round. Twelfth brief under R298's remedy.

## The candidate mechanism (MINE, UNBANKED)

R310 stratified the population at (64,8) by char-0 vanishing pattern. That stratification
suggests a mechanism, and the mechanism is fully determined with **zero free parameters**:

A configuration's char-0 vanishing pattern is a property of the configuration, fixed,
p-independent. Being *sporadic at p* means the remaining coordinates vanish mod p. So:

| char-0 pattern | accidents k | predicted count at p |
|---|---|---|
| (=0,=0) | 0 | `\|L₀₀\|`, **p-independent** |
| (=0,≠0) | 1 | `\|L₀₁\| / p` |
| (≠0,=0) | 1 | `\|L₁₀\| / p` |
| (≠0,≠0) | 2 | `\|L₁₁\| / p²` |

> **Sporadicity costs log p per ACCIDENT, not per condition.**

The three `L` are **characteristic-zero loci** — enumerable once, independent of p. So the
model has **no fitted parameters**: compute the loci, predict all 65 primes, compare.

## The test

1. **Enumerate the four char-0 loci exactly at (64,8).** These are algebraic conditions on
   subsets of μ₆₄ — no prime involved. `|L₀₀|` should come out 120 (R310 verified the
   crystalline family is exactly that at every prime, which is already the k=0 prediction
   confirmed — note it as such).
2. **Predict** counts at each of the 65 primes from the table above.
3. **Compare** against R310's exact measurements: 832 sets / 26 orbits at 14 primes for
   (=0,≠0); 11,648 / 182 at 41 primes for (≠0,=0); 250,432 / 3,913 at 40 primes for
   (≠0,≠0). Compare *occurrence counts* too — under a Poisson reading the number of primes
   where a pattern appears is `Σ_p (1 − e^{−λ_P(p)})`, which is a second independent check.
4. **Report the residual per stratum**, as a ratio, at every prime.

## THE OUTCOME I EXPECT, AND WHY IT IS THE INTERESTING ONE

**I expect the model to fail by a constant factor per stratum**, because the "probability
1/p" step assumes the syndrome value is equidistributed — which is exactly the annealed
assumption R284 measured wrong by **3,182×** (pair-to-value multiplicity). If so:

> **the residual IS the multiplicity, measured per stratum for the first time.**

R309 established that the only observed suppression is overcounting and priced it at zero for
the prize. A per-stratum measurement would say whether overcounting is uniform across species
or concentrated in one — and if it is concentrated, that is a structure nobody has seen.

## The three verdicts

- **Fits with no residual** — the sporadic population is *completely* explained by a
  stratified annealed count. Negative for the prize (still annealed, still priced at zero by
  R287/R288) but the **first complete account of what the sporadics are**, and it says the
  population contains no mechanism beyond counting. Bank it as such.
- **Fits up to a constant per stratum** — the constants are the per-stratum multiplicities.
  Report them; they are new measurements.
- **Does not fit** — the residual is the first thing this program has seen that is not
  finiteness, not multiplicity, and not the annealed count. That is **R309's registered
  successor question answered with data already in hand**, and it would be the most
  important outcome available.

## Bindings

- **NO FITTING.** The model has zero free parameters by construction. If you find yourself
  choosing a constant to make it work, that is verdict two and must be labelled as such.
- **R289** — re-derive R310's counts rather than inheriting; R310 re-derived R308's and R308
  re-derived R307's, and each time the independent route mattered.
- **R294 span** — one n, one m, one w. The result is a statement about (64,8).
- **R269** — a stratum predicted non-empty and measured empty is a result; say whether the
  prediction had power.
- Counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

Reporting "the model fits" from a comparison that could not have detected a factor of two.
State the discriminating power before stating the verdict.
