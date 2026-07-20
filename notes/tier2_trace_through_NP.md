# Tracing tier-2 through NP: there is no tier-2 in NP — it was a conditioned-route artifact

*2026-07-20. "Trace the tier-2 aggregate through the full NP bookkeeping." **Outcome:
`NP` (the twist route, the one that defines Layer 2 and carries the proved Layer 1)
has NO tier-2 to trace — the `T_j` Gram is uniformly `p^{3/2}`, exactly, for every
pair and every field (A0(2)). The tier-2 obstruction was an artifact of the
*conditioned / `W(η,·)`* parametrization, and even there it cancels
(`tier2_H2c_aggregate.md`). Both routes reduce to the same Layer-2 coset mixing, with
no independent tier-2 wall in either. This corrects the obstruction table in
`layer2_what_we_know.md`.** Scratch: `notier2.py`, `tier2b.py`.*

## Two parametrizations of `R_3`, two different sheaf families

`R_3` is computed two ways in the corpus, and the tier structure and `NP` live in
*different* ones:

| route | sheaves | on | pairwise correlation | tier-2? |
|---|---|---|---|---|
| **twist** (`prove_B2_assemble`, defines `NP`) | `T_j(t)=\sum_a ρ^j(a)ψ(a+ta^2)` | `t`-line (`𝔾_m`) | `⟨T_j,T_{j'}⟩ = p·ρ^j(−1)ρ^{j'−j}(−2)g(ρ^{j−j'})`, `|·|=p^{3/2}` **exactly** | **no** |
| **conditioned** (`conditioned_Rk_route`, where tier-2 appeared) | `W(η,ν)=\sum_{r∈μ_n}e_p(ηr^2+νr)` | `ν`-line | `\sum_ν W(η,j_1ν)\overline{W(η,j_2ν)} = p·G(η(1−λ^2))`, `|·|∼p·\sqrt n` for `λ=j_1/j_2∈μ_n` | **yes** |

The `T_j` are pairwise non-isomorphic up to rank-1 twist (**A0(5)**, Katz–Tiep), so
their cross-correlations are *uniformly* `p^{3/2}` — the clean "tier-3" case
throughout, with the *only* structured coincidence being the `±1` conjugation. The
`W(η,·)` are **not** pairwise distinct: when `j_1/j_2∈μ_n` (tier 2) they are Salié /
Gauss-period-correlated. So the tier-2 phenomenon is a property of the `W`-family,
**not** of the `T_j`-family that defines `NP`.

## Verification: `NP` has no tier-2

`\max_{j≠j'} |⟨T_j,T_{j'}⟩|/p^{3/2}` over all pairs, five fields
(`(p,d)=(97,16),(193,16),(257,32),(577,24),(1153,32)`):

  **`= 1.000` in every case, `\min=\max=1.000`.**

There is *no* pair with a larger correlation — no tier-2, no spikes. A0(2)'s exact
formula makes this manifest: `|⟨T_j,T_{j'}⟩| = |p·g(ρ^{j−j'})| = p·\sqrt p = p^{3/2}`
for **all** `j≠j'`, independent of whether `j−j'` is "resonant". So:

> **`NP = \sum_{\rm non\text{-}paired}⟨T_J,T_{J'}⟩` is built from `T_j` sheaves whose
> Gram is uniformly `p^{3/2}`. There is no tier-2 sub-structure inside it.** Tracing
> tier-2 "into `NP`" returns nothing — the object it would trace into does not have
> the feature.

## So what happened to the tier-2 obstruction?

- **It is specific to the conditioned / `W(η,·)` route** — one attempted *direct*
  attack on Layer 2 via FKM on the fold's quadratic sums. There the subgroup makes
  `W(η,j_1·)`, `W(η,j_2·)` correlated for `j_1/j_2∈μ_n`, giving `H^2_c≠0` pairwise.
- **Even there it aggregates away** (`tier2_H2c_aggregate.md`): `\sum_{λ∈μ_n}
  G(η(1−λ^2)) ∼ n` (cancellation scale), not `n^{3/2}` (accumulation). The tier-2
  correlations `√`-cancel over the family.
- **The twist route never had it.** A0(5)'s distinctness is exactly the statement that
  the `T_j` avoid the tier-2 degeneracy the `W` suffer. So the proved Layer-1
  assembly (twist FKM) is clean, and `NP`/Layer-2 is the pure coset mixing.

## Correction to `layer2_what_we_know.md §4`

That note's obstruction table listed, for the **AG / monodromy face**, "`H^2_c≠0` in
tier 2 (subgroup symmetry = trivial quotient)". **That conflated the
conditioned-route attack with the twist-route AG face.** The correct statement:

> **The AG face of Layer 2 (twist route, `T_j` sheaves) has *no* tier-2 obstruction.**
> Its Layer-1 (per-class `H^2_c=0` for non-paired tuples) is *proved* via A0(5). Its
> only open content is the **Layer-2 coset mixing** — the joint independence of the
> `T_j` across the twist coset, uniform in `d`. Tier-2 belonged to a different
> (conditioned) parametrization and is not a wall.

Both faces of Layer 2 therefore reduce to the *same single* statement — the coset
mixing / density-genericity — with **no independent tier-2 obstruction** on either.
Removing tier-2 from the picture is a genuine simplification: the corpus's per-field
FKM pessimism (`conditioned_Rk §9.5`, "Goldilocks fails because `8∈μ_n`") does **not**
apply to the twist route at all, and applies to the conditioned route only before the
aggregate cancellation is taken.

## Status

| claim | status |
|---|---|
| `NP` (twist route) has uniform Gram `p^{3/2}`, no tier-2 | **[THEOREM]** (A0(2)) + verified `=1.000` |
| tier-2 is a conditioned-`W`-route artifact, absent from `NP` | **[THEOREM]** — different sheaf families |
| tier-2 (conditioned route) cancels in aggregate | **[MEASURED]** (`tier2_H2c_aggregate.md`) |
| Layer 2 has **no** independent tier-2 wall (either face) | **[DERIV]** — corrects `layer2_what_we_know §4` |
| the sole open content of Layer 2 | **coset mixing** (both faces), unchanged |
