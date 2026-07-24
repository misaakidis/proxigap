# L4 surrogate — fibre cumulants vs Poisson (dense liquid)

*2026-07-24. Script: `experiments/l4_fibre_cumulants.py`. Empirical face of
Lemma X / L4 (uniform sub-Poisson CGF of `G`). Not a proof. C1 [OPEN].*

---

## Claim under test

L4: for the fibre field `G` over nonzero syndromes,
`K_p(θ) ≤ K_Poisson(θ)` near the LD saddle, uniformly in p (off Exc), to depth
~log p. Surrogate: check raw cumulants `κ_j(G)` against Poisson (`κ_j=λ`) for
`j≤4` in the true-liquid regime (`dens=λ/(2log p)≳6`).

## Results

| (n,m,p) | dens | λ | κ₂/λ (Fano) | κ₃/λ | κ₄/λ | N̄/poisMax |
|---|---|---|---|---|---|---|
| (24,12,73) | 59.1 | 507 | **0.34** | −0.03 | 15.6 | **0.92** |
| (24,12,97) | 31.4 | 287 | **0.38** | 1.07 | 35.1 | **0.93** |
| (20,10,41) | 14.8 | 110 | **0.44** | 0.66 | 5.6 | **0.88** |
| (20,10,61) | 6.0 | 50 | **0.29** | 0.21 | 4.3 | **0.82** |
| (32,8,97) | 122 | 1118 | **0.76** | 3.10 | 745 | **0.99** |
| (32,8,193) | 26.8 | 282 | **0.52** | 0.49 | **−8.4** | **0.90** |
| (24,12,241) marg | 4.2 | 47 | 1.41 | 8.0 | 115 | 1.16 |
| (20,10,241) sparse | 0.29 | 3.2 | 1.70 | 4.4 | 16 | 1.47 |

Liquid summary: mean Fano **0.46**; all liquid cells `F<1` and `N̄≤1.05·poisMax`
(mean ratio **0.91**).

## Verdict — split

1. **j=2 (variance): SUPPORTIVE.** True liquid is stably sub-Poisson in κ₂; max sits
   at or below the Poisson/Gaussian LD prediction.
2. **j=4 (raw κ₄≤λ): NOT supported.** κ₄/λ is typically ≫1 (5–745), except one
   cell with κ₄<0. Sub-Poisson Fano does **not** imply Poisson-scale κ₄.
3. **Reconciliation:** `N̄≤poisMax` can still hold because the LD saddle for the
   max is controlled mainly by κ₂ when dens is large (Gaussian rate function); raw
   κ₄/λ≤1 is the **wrong literal reading** of L4. The right target is the CGF near
   the saddle `θ*~√(2 log N_z / λ)`, not every raw cumulant ratio.

## Corrected L4 statement

Prefer:

    K_p(θ) ≤ θ²λ/2 + o(θ²λ)   for |θ| ≤ Θ(√(log N_z / λ)),

i.e. a **quadratic / sub-Gaussian CGF bound in the LD window**, not
`κ_j≤λ ∀j`. The measured Fano + `N̄≤poisMax` support this windowed form in-range;
the raw κ₄ blow-up warns against the stronger “all cumulants Poisson-scale” claim.

## Status

| item | status |
|---|---|
| Liquid κ₂/λ<1 + N̄≤poisMax | **measured** |
| Raw κ₄/λ≤1 | **refuted** as L4 proxy |
| Windowed CGF / Lemma X | still **[OPEN]** |
| Next | prove or attack the **saddle-window** CGF bound; do not chase κ₄/λ≤1 |

C1 [OPEN].
