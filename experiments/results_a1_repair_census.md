# Task #57 (reframed): A1-repair census — 7/10 exact, 3/10 small excess (never below)

`experiments/a1_repair_census.py`. Fresh cells at t/D ≥ 2 (D=d0(q)), the
slice R71.5 identified as the one the old 26/26 census never touched.

**7/10 cells match the repaired law C(B, ⌊t/D⌋) exactly**, with zero
sporadic excess: n32_q1_t4 (both primes), n32_q3_t8 (both primes),
n64_q1_t4 (both primes), n128_q1_t4 (one of two primes).

**3/10 show measured Λ_max slightly ABOVE the repaired prediction**
(never below — the falsifier-discipline assertion `measured ≥ predicted`
held throughout): n32_q1_t8 at both tested primes (1884, 1852 vs
predicted 1820), and n128_q1_t4 at one prime (2144 vs predicted 2016).
All three are at q=1 — the weakest possible constraint — where residual
sporadic collisions can still ride on top of the block/crystal term even
at large primes once t/D grows. This is consistent with, not a
refutation of, the crystal+sporadic decomposition established
throughout this session; it is the same "arithmetic vs dense regime"
distinction that first surfaced when q=1 at small primes gave measured
Λ_max = 408 against a naive prediction of 120 (a regime bug in cell
selection, caught and fixed before finalizing the cell list — the prime
had to be raised until the block term actually dominated the background;
see the script's docstring for the corrected primes and the diagnostic
trail).

**0/10 cells match the old (falsified) A1 formula** `C(B−1,⌊t/D⌋)+1` —
expected, since every cell here has t/D ≥ 2, exactly where R71.5 proved
the two formulas must differ.

Results: `experiments/results_a1_repair_census.json` (full per-cell data).
