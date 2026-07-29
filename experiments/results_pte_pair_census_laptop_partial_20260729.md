# PTE pair census — laptop run, partial results (2026-07-29)

Provenance: user's laptop, `python3 experiments/pte_pair_census.py`, fresh run
(checkpoint not resumed; 30 planned instances v=5,6,7). Output pasted through
`v7_q1_t2` complete; `v7_q2_t4` in progress at time of capture. This file is
the verbatim capture; the structured JSON will land when the run finishes.

## Headline verdicts (orchestrator adjudication)

1. **Frenkel collapse confirmed exhaustively at n=32 (task #46 cross-check).**
   `v5_q7_t8` (q = t−1 = 7): sporadic_frac = **0.0** at BOTH primes
   (p=97: measured=12=crystal exactly, sporadic=0; p=193 same).
   The gas freezes out completely at q = t−1; the census pair count IS the
   crystal count. Contrast `v5_q4_t8` / `v5_q5_t8` (same t, smaller q):
   sporadic_frac 0.99+. This is the Frenkel-line item measured, not inferred.

2. **Largest Λ_max ratio yet: v6_q2_t4 p=193 — Λ_max=32 vs predicted C(15,1)=15,
   ratio 2.133, argmax fibre SPORADIC** (N_sp=800, j_M=0, defect touches blocks
   {0,1,5,15}, not block-confined; ties=64). Still inside the 2^4.83 = 28.4×
   slack by 3.7 bits. Sits squarely in the q ≤ 2 special regime where the
   R15 multiplicity law degenerates (R20.4 self-correction); the q ≥ 3 cells
   all have block-confined argmax with ratio ≤ 1.43. The anchored prediction's
   quantifier ("argmax fibre is anchored") is a q ≥ 3 phenomenon on this data.

3. **No candidate refutation in excess.** Positive excesses occur only at
   small-q cells and are small relative to measured:
   v5_q2_t4 p=97 +147.2 (on 78k), v5_q5_t8 +363.2 / +67.1 (q=5 anomalous cell,
   known), v6_q3_t4 p=257 +1011 (on 19.5k), v6_q2_t4 p=193 +7079 (on 8.3M,
   0.085%). All q ≥ 4 exhaustive cells with p large have measured <
   annealed_disj (negative excess). Annealed-disjoint remains the right
   yardstick; fluctuations at small q/small p are the whole story so far.

4. **R12 bound: 20/20 → now 26/26 measured cells pass** the
   Λ_max ≤ 2^4.83 · C(B−1, ⌊t/D⌋) check, including the new v6/v7 exhaustive
   cells (v6_q1, v6_q2, v6_q3, v7_q1). Block-confined argmax (j_M=1, one full
   block, defect empty) in every cell except the two q=2 sporadic-argmax cells
   (v5_q2_t4 p=97 N_sp=62; v6_q2_t4 both primes N_sp=800/310) and v5_q4_t8
   p=97 (N_sp=2, ties=209 — degenerate near-tie).

5. **Sporadic fraction of |Pi_t| → 1 with n at fixed small q** (0.89 → 0.95 →
   0.98 for q=1 across v=5,6,7) yet the crystal keeps the argmax: gas is
   almost all of the space and still loses the fibre maximum wherever q ≥ 3.
   This is the counting-frame point (P) in miniature.

## Verbatim capture

```
checkpoint: (fresh; 0 instances already completed)
planned instances: 30 (v=5,6,7 ladder as in pte_pair_census.py)

--- v5_q1_t2 ---
    p=97: annealed_loose=2536 annealed_disj=2224 crystal=240 measured=2224 excess=-240.3
      R12: D=2 B=16 Lambda_max=16 predicted=C(15,1)=15 ratio=1.067 (<=2^4.83=28.4 ? True)
      argmax fiber: N_sp(M)=0 N_block(M)=240 ties=1 block_profile={'j_M': 1, 'full_blocks': [0], 'defect_touches_blocks': [], 'confined_to_one_block': True}
      |Pi_t| split: block=240 sporadic=1984 sporadic_frac=0.892 Sum_z N^3=17056
    p=193: annealed_loose=1275 annealed_disj=1118 crystal=240 measured=1072 excess=-285.9
      R12: ratio=1.067 True; argmax block-confined; sporadic_frac=0.776 Sum_z N^3=8032
--- v5_q2_t4 ---
    p=97: annealed_loose=1.374e+05 annealed_disj=7.825e+04 crystal=56 measured=78456 excess=+147.2
      R12: D=4 B=8 Lambda_max=10 predicted=C(7,1)=7 ratio=1.429 True
      argmax fiber: N_sp(M)=62 N_block(M)=0 ties=64 block_profile={'j_M': 0, 'defect_touches_blocks': [0,1,4,5], 'confined': False}
      sporadic_frac=0.9993 Sum_z N^3=854192
    p=193: annealed_disj=1.977e+04 measured=19320 excess=-502.5
      R12: Lambda_max=8 ratio=1.143 True; argmax block-confined; sporadic_frac=0.9971 Sum_z N^3=155408
--- v5_q3_t4 ---
    p=97: annealed_disj=806.7 measured=792 excess=-70.73; Lambda_max=8 ratio=1.143 True; block-confined; sporadic_frac=0.929
    p=193: annealed_disj=102.4 measured=120 excess=-38.42 (vs loose); Lambda_max=8 ratio=1.143 True; block-confined; sporadic_frac=0.533
--- v5_q4_t8 ---
    p=97: annealed_disj=8.738e+04 measured=87132 excess=-262.4; Lambda_max=4 ratio=1.333 True
      argmax fiber: N_sp(M)=2 N_block(M)=0 ties=209 (degenerate near-tie); sporadic_frac=0.99986 Sum_z N^3=14114808
    p=193: annealed_disj=5575 measured=4556 excess=-1031; Lambda_max=4 ratio=1.333 True; block-confined; sporadic_frac=0.9974
--- v5_q5_t8 ---
    p=97: annealed_disj=900.8 measured=1276 excess=+363.2; Lambda_max=4 ratio=1.333 True; block-confined; sporadic_frac=0.9906
    p=193: annealed_disj=28.89 measured=108 excess=+67.11; Lambda_max=4 ratio=1.333 True; block-confined; sporadic_frac=0.889
--- v5_q7_t8 ---  (q = t-1: FRENKEL COLLAPSE)
    p=97:  annealed_disj=0.0957 crystal=12 measured=12 sporadic_frac=0.0  Sum_z N^3=10518360
    p=193: annealed_disj=0.00078 crystal=12 measured=12 sporadic_frac=0.0 Sum_z N^3=10518360
--- v5_q8_t16 / v5_q15_t16 --- crystal-only cells (crystal=2), annealed_disj 7.7e-08 .. 3.1e-26
--- v6_q1_t2 ---
    p=193: annealed_disj=1.975e+04 measured=19808 excess=-936.6; Lambda_max=32 predicted=31 ratio=1.032 True; block-confined; sporadic_frac=0.950
    p=257: annealed_disj=1.483e+04 measured=14944 excess=-881.7; ratio=1.032 True; block-confined; sporadic_frac=0.934
--- v6_q2_t4 ---
    p=193: annealed_disj=8.318e+06 measured=8325168 excess=+7079 (0.085% rel)
      R12: D=4 B=16 Lambda_max=32 predicted=C(15,1)=15 ratio=2.133 (<=28.4 True)  <-- LARGEST RATIO SEEN
      argmax fiber: N_sp(M)=800 N_block(M)=0 ties=64 SPORADIC, defect touches {0,1,5,15}
      sporadic_frac=0.99997 Sum_z N^3=209086944
    p=257: annealed_disj=4.691e+06 measured=4681776 excess=-9399
      Lambda_max=20 ratio=1.333 True; argmax SPORADIC N_sp=310; sporadic_frac=0.99995
--- v6_q3_t4 ---
    p=193: annealed_disj=4.31e+04 measured=42672 excess=-665.7; Lambda_max=16 ratio=1.067 True; block-confined
    p=257: annealed_disj=1.825e+04 measured=19504 excess=+1011; Lambda_max=16 ratio=1.067 True; block-confined
--- v6_q4..q31, v5_q8/q15 --- crystal-only (no measured fibres); annealed envelopes recorded in checkpoint
--- v7_q1_t2 ---
    p=257: annealed_disj=2.491e+05 measured=250048 excess=-3042; Lambda_max=64 predicted=63 ratio=1.016 True; block-confined; sporadic_frac=0.984
    p=641: annealed_disj=9.986e+04 measured=100288 excess=-3600; ratio=1.016 True; block-confined; sporadic_frac=0.960
--- v7_q2_t4 --- (in progress at capture)
```

## Follow-ups

- When the run completes, commit the JSON checkpoint/results as
  `experiments/results_pte_pair_census_v7.json` and re-adjudicate v7_q2/q3
  (the cells that died twice in-container).
- Open question for the ledger: state the anchored-argmax claim with its
  honest quantifier — "for q ≥ 3, exhaustive cells have block-confined argmax
  fibre" (currently 0 counterexamples); q ≤ 2 is the known degenerate regime.
