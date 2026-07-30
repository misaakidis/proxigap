# Task #163 -- the fine epsilon sweep: locating eps_c and its approach shape

Upgrade of #62's 8-point coarse sweep (eps in {0,0.05,0.10,0.20,0.35,0.50,0.75,1.00}),
targeting the suspected eps_c ~ 0.15.

## Mid-task correction (load-bearing)

A first attempt swept eps directly at step 0.005. It was wrong and abandoned: eps only
enters the domain construction through `k = floor(eps*n)`, an integer swap count. At
n=32, most of a 0.005-spaced eps grid inside a fixed k-band produced **byte-identical**
results (verified directly -- not just close, identical floats), because the same seed
+ same k always samples the same swap positions. The real independent variable is `k`,
and the right way to resolve the transition is **many random seeds per k** (which
specific points get swapped), not finer eps spacing at fixed n. The script was rewritten
mid-task to sweep k directly: 6 seeds/k in the dense band at n=32, 4 seeds/k at n=16.
This discreteness is itself a finding worth keeping on record for any future eps-sweep
design at small n.

## n=32 primary instance (q=3, t=8, p=449, D=4, B=8, block_pred=C(8,2)=28)

| k | eps | seeds | mean gap_ratio | std | mean Lambda_max |
|---|------|-------|----------------|-----|------------------|
| 0 | 0.000 | 6 | 17.7812 | 0.000 | 28.00 |
| 1 | 0.031 | 6 | 11.2533 | 0.546 | 21.00 |
| 2 | 0.062 | 6 | 6.8917 | 0.447 | 15.00 |
| 3 | 0.094 | 6 | 3.9128 | 1.908 | 11.67 |
| 4 | 0.125 | 6 | 0.9421 | 1.439 | 7.50 |
| 5 | 0.156 | 6 | 0.6251 | 1.398 | 6.83 |
| 6 | 0.188 | 6 | 0.1563 | 0.350 | 5.83 |
| 7 | 0.219 | 6 | 0.3139 | 0.444 | 5.67 |
| 8 | 0.250 | 6 | 0.1569 | 0.351 | 5.33 |
| 9 | 0.281 | 2 | 0.4704 | 0.470 | 5.50 |
| 10 | 0.312 | 2 | 0.0000 | 0.000 | 5.00 |
| 12 | 0.375 | 2 | 0.0000 | 0.000 | 5.00 |
| 16 | 0.500 | 2 | 0.0000 | 0.000 | 5.00 |
| 24 | 0.750 | 2 | 0.0000 | 0.000 | 5.00 |
| 32 | 1.000 | 2 | 0.0000 | 0.000 | 5.00 |

k=3's 6 seeds: `[6.567, 2.811, 6.574, 2.822, 1.878, 2.824]` -- already visibly bimodal
(2 seeds near the k=2 level, 4 already collapsed). k=4's 6 seeds:
`[3.768, 0.0, 1.885, 0.0, 0.0, 0.0]` -- bimodal, skewed further toward collapse.

## Approach shape: exponential regime + an anomalous accelerated step, NOT a clean power law and NOT a sharp jump

Fitting `ln(mean gap_ratio) = intercept + slope*k` over the pre-bifurcation regime k=0..3:

- slope = -0.5032, decay ratio per step = **0.605** (i.e. gap_ratio shrinks by ~40% per
  additional swapped point), fitted g(0) = 18.23 vs observed 17.78 -- a clean single
  exponential describes k=0..3 well.
- Extrapolating that exponential to k=4 predicts g(4) = 2.44; the **observed** mean is
  0.942 -- about **2.6x below** the smooth extrapolation. A real excess collapse happens
  right at k=3->4, coincident with the onset of seed-to-seed bimodality.
- From k=6 on, the mean sits on a noisy floor (0.0 - 0.94, mean ~0.15-0.3) consistent
  with birthday-paradox extreme-value fluctuation in an unstructured syndrome histogram
  -- not exactly zero, no evidence of residual crystal structure.

**Verdict on shape: neither of the two named candidates cleanly fits.** It is a
finite-width smooth crossover (~6-8 k-steps wide, eps ~0.09-0.25, roughly a quarter of
the whole [0,1] range) made of an exponential decay plus one anomalous accelerated
single-step collapse, not a single clean exponent and not a discontinuity.

**This directly contradicts the "#150-style zero-width termination is the crystal's
universal transition shape" hypothesis.** #150's spectral-shell transition was
zero-width (sharp single-shell); this eps-bias dissolution transition is broad
(several k-steps / ~25% of the eps range). Terminating transitions are not a single
universal shape across observables.

## eps_c, two ways

- **Half-decay crossing** of the mean curve (from ~17.8 down to the ~0.2 floor,
  crossing the geometric midpoint in log space): interpolates to k* ~ 3.5, eps_c ~ 0.11.
- **Bifurcation onset** (first k where the 6 seeds split into distinct clusters rather
  than clustering tightly around one value): k=3, eps_c = 3/32 = **0.094**.

Both land the transition in **eps ~ 0.09-0.13**, sharper than #62's coarse bracket but
somewhat *lower* than the coordinator's suspected eps_c~0.15 -- 0.15 sits inside the
transition band but past its midpoint, closer to where the floor is already being
approached (k=5, mean gap_ratio=0.625) than to the actual half-decay point.

## Second instance: n=16 (q=3, t=8, p=97, D=4, B=4, block_pred=C(4,2)=6)

| k | eps | seeds | mean gap_ratio |
|---|------|-------|----------------|
| 0 | 0.000 | 4 | 3.8716 |
| 1 | 0.062 | 4 | 0.0000 |
| 2-16 | 0.125-1.0 | 4/2 | 0.0000 |

n=16 collapses to the floor **already at k=1** (eps=0.0625) -- much earlier in eps than
n=32's 0.09-0.13 band. **This comparison is confounded, not a clean universality
result**: n=16's cell keeps t=8 fixed (matching #62's own design choice), so
t/n = 0.5 at n=16 vs t/n = 0.25 at n=32. A single swapped point at n=16,t=8 already
touches C(15,7)/C(16,8) = 50% of all t-subsets, vs only 25% at n=32 -- the apparent
"eps_c shrinks with n" is at least partly (possibly entirely) this t/n mismatch, not a
genuine universality statement. A real universality check needs a second n with t/D, B,
j matched proportionally (e.g. n=64, q=3, t=16, D=4, B=16, j=4) -- not run here for
time; this is the honest next step, not a claim.

## Headline

1. **eps_c located to eps ~ 0.09-0.13** (n=32), roughly half a k-step to one k-step
   below the coordinator's suspected 0.15 -- inside the transition band but past its
   center.
2. **Approach shape is a finite-width smooth crossover** (exponential decay for k=0..3,
   decay ratio 0.605/step, plus an anomalous ~2.6x accelerated collapse exactly at
   k=3->4), NOT a clean single-exponent power law and NOT a sharp zero-width jump --
   directly contradicting a "terminating transitions are always zero-width" reading of
   #150.
3. **The transition is configuration-dependent, not purely eps-dependent**: at k=3-5
   the same swap COUNT gives bimodal outcomes depending on WHICH points are swapped.
4. **Universality (does eps_c move with n) is NOT cleanly answered** -- the n=16 second
   instance collapses far earlier, but the comparison is confounded by an unmatched t/n
   ratio; a properly matched second instance is the flagged next step.
5. **R100 reading**: upgrades the eps-criticality claim to a resolved, robust,
   configuration-averaged transition band, but does not supply a sharp critical point or
   clean beta exponent -- any argument requiring the latter is not supported by this data.

## Files

- `experiments/eps_fine_sweep.py` -- the k-driven sweep script (rewritten mid-task; see correction above)
- `experiments/results_eps_fine_sweep.json` -- full per-(n,k) data, all seed values, fit numbers
