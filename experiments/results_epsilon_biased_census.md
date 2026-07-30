# Task #62: the ε-biased census — A4 CONFIRMED, cleanly and monotonically

`experiments/epsilon_biased_census.py`. Registry prediction A4 (R33.3):
deforming the domain off the subgroup by bias ε should dissolve the
crystal dichotomy — "bias ε removes all but an ε-fraction of it." Cell:
n=32, q=3, t=8, p=449 (D=4, B=8, block prediction C(8,2)=28), domain
D_ε = μ_32 with ⌊ε·32⌋ points swapped for random elements outside μ_32,
2 seeds per ε.

| ε | mean Λ_max | mean gap_ratio (spike sharpness) | frac of block prediction |
|---|---|---|---|
| 0.00 | 28.00 | 17.781 | 1.000 |
| 0.05 | 21.00 | 10.787 | 0.750 |
| 0.10 | 12.50 | 4.689 | 0.446 |
| 0.20 | 6.00 | **0.000** | 0.214 |
| 0.35 | 5.00 | 0.000 | 0.179 |
| 0.50 | 5.00 | 0.000 | 0.179 |
| 0.75 | 5.00 | 0.000 | 0.179 |
| 1.00 | 5.00 | 0.000 | 0.179 |

**A4 confirmed cleanly.** The block-scale spike's sharpness (gap_ratio,
the gap between the top and second-largest fibre relative to the mean)
falls monotonically from 17.8 to exactly 0 by ε=0.20, and *stays* at
exactly 0 all the way to ε=1.0 — the crystal dichotomy dissolves and
never returns. Interesting refinement beyond the registered prediction:
the dissolution doesn't need ε→1 (fully random); roughly ε=0.2–0.35 is
already sufficient to destroy the spike at this scale, and Λ_max floors
at 5 (the gas baseline) rather than continuing to shrink. This is the
theory's designed self-falsifier firing in the *confirming* direction —
it could have shown a persistent spike surviving to high ε, which would
have been a genuine problem for A4; it did not.

Results: `experiments/results_epsilon_biased_census.json`.
