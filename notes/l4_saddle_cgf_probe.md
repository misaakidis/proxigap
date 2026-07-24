# L4 saddle-window CGF — measured in the LD window

*2026-07-24. Script: `experiments/l4_saddle_cgf.py`. Follows the corrected L4
from `l4_fibre_cumulants_probe.md`. C1 [OPEN].*

---

## Claim under test

For centred fibre field `Ĝ = G−λ`, with LD saddle `θ* = √(2 log N_z / λ)`,

    K(θ) := log E_z[e^{θ Ĝ}]  ≤  θ² λ / 2     on [0, θ*]

(Poisson-Gaussian envelope — the windowed form of L4 / Lemma X). Also compare to
`θ² κ₂/2` (true-variance Gaussian) and to the exact centred Poisson CGF
`λ(e^θ−1−θ)`.

## Results

| (n,m,p) | dens | Fano | θ* | K/(θ²λ/2) | K/(θ²κ₂/2) | K/K_pois | N̄/pois | L4-win |
|---|---|---|---|---|---|---|---|---|
| (24,12,73) | 59 | 0.34 | 0.18 | **0.37** | 1.09 | 0.35 | 0.92 | **YES** |
| (24,12,97) | 31 | 0.38 | 0.25 | **0.63** | 1.63 | 0.58 | 0.93 | **YES** |
| (20,10,41) | 15 | 0.44 | 0.37 | **0.57** | 1.29 | 0.52 | 0.89 | **YES** |
| (20,10,61) | 6 | 0.29 | 0.58 | **0.44** | 1.52 | 0.36 | 0.82 | **YES** |
| (32,8,193) | 27 | 0.52 | 0.27 | **0.53** | 1.02 | 0.52 | 0.90 | **YES** |
| (32,8,97) | 122 | 0.76 | 0.13 | 1.37 | 1.81 | 1.34 | 0.99 | soft |
| (24,12,241) marg | 4.2 | 1.41 | 0.69 | 2.97 | 2.10 | 2.69 | 1.16 | no |
| (20,10,241) sparse | 0.29 | 1.70 | 2.63 | 4.01 | 2.36 | 2.90 | 1.47 | no |

## Verdict

1. **Windowed L4 vs Poisson-Gaussian (var λ): supportive in true liquid.**
   5/6 liquid cells have `K ≤ 0.63 · (θ²λ/2)` on the full LD window; one ultra-dense
   n=32 cell soft-exceeds (1.37). Marginal/sparse fail hard (2–4×) — correctly
   outside the C1 regime.

2. **Mechanism:** Fano `F=κ₂/λ < 1` supplies the headroom. The field is typically
   **mildly super-Gaussian at its own variance** (`K/(θ²κ₂/2) ∈ [1.0, 1.8]`), but
   still sits under the **Poisson envelope** `θ²λ/2` because variance is reduced.
   So L4-as-stated is a **sub-Poisson envelope** bound, not strict sub-Gaussianity
   at κ₂.

3. **Matches the max:** liquid `N̄/poisMax ∈ [0.82, 0.99]` tracks the same windowed
   story; marginal exceeds.

4. **Does not prove uniformity in p** or the asymptotic dense corner — in-range
   evidence for the corrected L4 shape only.

## Sharpened theorem statement (bank this)

    Lemma X / L4 (windowed): for dens ≳ 6 and p ∉ Exc,
      K_p(θ) ≤ θ² λ / 2    for all θ ∈ [0, √(2 log N_z / λ)].
    Equivalently: the fibre field is dominated by a Poisson/Gaussian envelope
    in the LD window that controls N̄; reduced Fano is the observed mechanism.

Raw `κ₄/λ≤1` remains the wrong proxy (`l4_fibre_cumulants_probe.md`).

## Next

Prove the windowed bound from the sheaf/cumulant expansion (R1 annealed bias +
Deligne error in the θ-window), or produce a counterexample liquid cell with
`K/(θ²λ/2)≫1` at larger n. Empiric shape is now fixed.

C1 [OPEN].
