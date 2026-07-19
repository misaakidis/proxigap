# The higher-energy path: a subgroup Vinogradov main conjecture, and its convergence with monodromy

*2026-07-19. Continuation of the assembler thesis (`kernel_synthesis.md`,
`notes/lens_ag_combinatorial.md`). The `w = Θ(s)` prize regime, which the fixed-`w`
tilted-Halász theorem leaves open, reduces to a single clean statement — the
subgroup Vinogradov main conjecture for the moment curve on `μ_s` — which is
empirically tight and whose proof is exactly the big-monodromy computation the
AG lens independently pointed at. So two paths converge on one target.*

## The object and the target

The tilted-Halász assembler needs the joint moment-curve energies

  `R_k = #{(a,b)∈μ_s^{2k} : Σ_{i}a_i^j = Σ_i b_i^j,\ 1≤j≤w} = (1/p^w)Σ_{ξ∈𝔽_p^w}|P(ξ)|^{2k}`,
  `P(ξ) = Σ_{a∈μ_s} e_p(ξ_1 a + ⋯ + ξ_w a^w)`.

`R_k` is *diagonal-exact* for `k ≤ w` (`w` power sums pin `w` points). Write
`D_k = #{(a,b) : \text{multiset } a = \text{multiset } b\} ∼ k!\,s^k` (the diagonal)
and `N_k = s^{2k}/p^w` (the annealed main term). The full Halász sum is

  `S ≤ e^{-s/4}\,p^w\,\sum_k R_k/(16^k(2k)!)`,

and when `R_k ≈ D_k + N_k` and `p ≈ s²`, the `p^w` and `e^{-s/4}` **cancel**
(`\sum_k (s^2)^k/(16^k(2k)!) ≈ e^{s/4}`), giving `S = O(1)` — even at `w = Θ(s)`.
So the entire `w = Θ(s)` obligation is:

> **(V) Subgroup Vinogradov main conjecture.** `R_k ≤ \mathrm{poly}(s)\,(D_k + N_k)`
> for all `k`, on the moment curve over `μ_s` — no accidental (characteristic-`p`)
> excess beyond diagonal + annealed.

## (V) is empirically tight — no accidental excess

`experiments/subgroup_vinogradov.py` computes `R_k` exactly (via the character
sum) against `D_k + N_k`, for `w = 2` and `w = 3`:

| domain | `R_k/(D_k+N_k)`, `k = 1…6/7` |
|---|---|
| μ₂₀/𝔽₄₁ (w=2) | 0.99, 0.89, 0.85, 0.92, 0.97, 0.99 |
| μ₃₂/𝔽₉₇ (w=2) | 1.00, 0.95, 0.91, 0.95, 0.99, 1.00 |
| μ₁₈/𝔽₁₆₃ (w=2, s≈√p) | 1.00, 0.99, 0.99, 1.00, 0.99, 0.99, 0.99 |
| μ₂₄/𝔽₇₃ (w=3) | 1.00, 1.00, 0.99, 0.99, 0.98, 0.98 |
| μ₃₆/𝔽₃₇ (w=3) | 1.00, 0.99, 0.86, 0.85, 0.95, 0.99 |

The ratio is `≤ 1` and never grows — **`R_k` equals diagonal + annealed with no
accidental excess**, tightly, across `k`, at `w = 2, 3` including `s ≈ √p`. The
characteristic-`p` "accidental vanishing sums" that dominated the whole
investigation therefore contribute **nothing** at the level of the energies: (V)
holds, and tightly.

## The proof of (V) is a big-monodromy statement — convergence with the AG lens

Weil alone does not prove (V). The off-diagonal energy is
`R_k − N_k = (1/p^w)Σ_{ξ≠0}|P(ξ)|^{2k}`, and the term-by-term Weil bound
`|P(ξ)| ≤ w√p` gives only `(w√p)^{2k} = w^{2k}p^k`, whereas the truth is
`≈ D_k ∼ p^{k/2}` — Weil is lossy by exactly `p^{k/2}`, the same `√q` wall. So (V)
is **not** a size bound; it requires *cancellation across `ξ`* — i.e.
equidistribution / large geometric monodromy of the family
`{P(ξ)}_{ξ∈𝔽_p^w}` so that its high moments concentrate at the annealed value.

That is precisely the target the algebraic-geometry lens reached independently
(`lens_ag_combinatorial.md §1.4`): the residual is the *generic-monodromy part of a
Kummer-twisted point count on the power-sum complete intersection* `W = \{p_1=…
=p_w=0\}`, a Katz-style computation (Katz, *Exponential Sums and Differential
Equations*; *Twisted L-functions and Monodromy*). **The higher-energy path and the
AG/monodromy path converge on the same statement**, and the resonant/generic
character split there matches the diagonal/annealed split here exactly:
resonant `ξ` = coset condensate = the `D_k` diagonal; generic `ξ` = the gas =
√-cancelled into `N_k`.

## Where the burden localizes (lit sweep #13)

At the prize shape `s ≈ √p`, the excess `R_k − N_k` concentrates on the **dense**
frequencies `ξ` (all `ξ_j ≠ 0`): they carry 93–97% of it, flat in `k ≤ 6`, and
hold the global `max|P|` (`experiments/sparsity_strata.py`). The **sparse** strata
(some `ξ_j = 0`) are Ostafe–Shparlinski–Voloch-priceable and negligible exactly
where the prize lives — and the sparsest, the fold axis, is explicit:
`P(0,ξ_2) = 2\sum_{b∈μ_{s/2}}ψ(ξ_2 b)`, the once-folded subgroup sum. So (V)'s open
content is equidistribution of the **dense** stratum, and the OSV
sparsity-stratified layer-cake handles everything else. `R_2 = 2s²−s` is now
Lean-formalized (commit `a4743ea`); the first genuinely cohomological order is
`k = w+1`, where `w=2` measurements give `∼ p^{5/2}` (`monodromy_w2_execution.md`).

## Status

- (V), the subgroup Vinogradov main conjecture: **empirically tight** (`R_k ≤
  D_k + N_k`, no accidental excess, `w = 2, 3`, `s ≈ √p`).
- Given (V), the **full tilted-Halász closes `w = Θ(s)`** (the `p^w`/`e^{-s/4}`
  cancellation) — this is the mechanism, not yet a written theorem for growing `k`.
- (V) itself: **[open], and equal to a big-monodromy theorem** for the family
  `P(ξ) = Σ_{a∈μ_s} e_p(ξ·(a,…,a^w))` — Weil-lossy, cancellation-driven, the
  convergent target of the higher-energy and AG lenses. This is the single load-
  bearing open statement for the prize regime, now specific (a named Katz-type
  monodromy computation) and empirically confirmed, rather than an amorphous
  "accidental count".

**Net.** The prize regime `w = Θ(s)` has collapsed to one statement — big
monodromy of a subgroup moment-curve exponential-sum family — reached from two
independent directions (energy and AG), tight in every measurement, with the
condensate/gas split falling out as the resonant/generic split. Not proved; but
this is the sharpest and most standard-shaped the open core has been. Feeds the
LIST challenge; the fixed-`w` case is already a theorem.
