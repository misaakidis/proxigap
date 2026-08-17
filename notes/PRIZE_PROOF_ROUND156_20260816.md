# THE PRIZE — ROUND 156: how to prove the remaining — the positivity map completed (a no-go beyond Kraft), three routes priced, and the live one: Prony strata via fiber-counting in finite algebras

**2026-08-16.** The open set after R155: (downstairs) list elements with `n₂ ∈ [1,62]` doubled
pairs and `F ≤ 65`; (upstairs) the given-field residual. Brainstormed to verdicts.

## 1. The positivity framework is now COMPLETELY mapped — a no-go proposition

> **Proposition 156-A (corrected scope, R157: positivity with PRODUCT certificates proves
> exactly `n₂ = 0`).** Any *per-pair factorized* coset-domination bound must give the type-2
> symbol weight `C ≤ 2/p` (the code's `~p^{128}` full-type-2 bulk against the `2^{127}` budget),
> so factorized bounds discount every element by `p^{−n₂}` and count-conversion at slice `s`
> costs `p^{s}` — vacuous for `s ≥ 1`. **The Kraft certificate (155-A) is the entire reach of
> the *product* positivity method.**
>
> **Corrected (R157):** for **general** (profile-radial, non-product) certificates the argument
> does *not* apply: the ball profiles satisfy `n₂ ≤ n₀ − 3` while every nonzero-codeword profile
> satisfies `n₂ ≥ n₀ + 1` — **disjoint regions with a two-profile buffer** — so a general `f`
> may vanish on all code profiles while majorizing the weighted ball. Whether the PD cone admits
> such an `f` with small `f(0)` is exactly the weighted pair-LP question (run in R157).

(The one-parameter kernel family `(2q, q, t)` is PD for `0 ≤ t ≲ q`; product-form conversion
always pays `p^{n₂}`. The middle band needs either non-product positivity — testable — or
non-positivity mathematics.)

## 2. Three routes priced

**(a) Slice-and-shorten** (condition on the doubled-pair set `D` and the error's values there;
the shortened code even *improves* the key lemma, `n₂′ ≥ 1+s+n₀′`): the per-coset Kraft holds,
but the union over the `(p−1)^{2s}` value patterns is vacuous — the certificate cannot see that
almost all conditional cosets are empty. **Dead at the `π`-union.**

**(b) The cascade Kraft** (iterate 155-A down the tower: elements whose *folded* error is
pair-spread at level `ℓ` are counted by the level-`ℓ` certificate): valid, and the constants are
tiny (`≤ 2^{64}, 2^{32}, …` — the downstairs Kraft needs no agreement threshold at all), but the
coverage is thin: a folded middle-band error has weight `~60` on `128` coordinates, so downstairs
spreadness is *rare* — generic middle-band elements are doubled at every level. **Proves
slivers (`≤ 2^{65}` total); recorded.**

**(c) The live route — Prony strata via fiber-counting in finite algebras.** 151-A covered
genuine rank `r ≤ 3`. For `r ≥ 4` the annihilator space at length 125 is
`{A·g_r + c·g_{129−r}·…}`, and membership of a split support polynomial `h_T` is the condition
### `h_T mod g_r ∈ a fixed line of the algebra 𝔽_p[z]/(g_r)`,
i.e. `∏_{τ∈T}(z−τ) mod g_r` lies in a 1-dimensional subspace — **the exact generalization of
R125's `∏T ∈ μ_n` fiber mechanism, with the cyclic group replaced by the unit group of a
degree-`r` algebra**. The image of `μ_{256}` in each component of the algebra is a cyclic group
of order `≤ 2n = 512`, so the product `∏(z−τ)` ranges over a subgroup of size `≤ (2n)^r`, and
the structured excess per stratum should be `≤ (2n)^r`-bounded:
### candidate: stratum-`r` all-words count `≤ mean + (2n)^r·(orbit factors)` — nontrivial for `r ≲ 13` (`512^{13} = 2^{117}`).
This would extend 151-A from three ranks to ~thirteen by the same elementary mechanism
(window + algebra-fiber + Vandermonde), leaving `r ∈ [14, 64]` — which contains the crystal's
generic-rank zone — to the class/lattice side. **The concrete next theorem to attempt.**
(Caveats to resolve: non-split `g_r` components are extension fields — the image order is still
`≤` the torsion order dividing `p^{deg}−1` intersected with the `μ`-image, needing care;
repeated-root `g_r` gives confluent/unipotent parts where the fiber argument changes; and the
padding/essentiality bookkeeping must follow 151-A's.)

## 3. The transversality observation

The two stratifications of the open set — pair-profile `(n₀,n₁,n₂)` (Kraft's axis) and Prony
rank `r` (151-A's axis) — are **transverse**: neither refines the other, and the measured
extremal families sit at opposite corners (R125: rank-degenerate but pair-generic; crystal:
pair-structured but rank-generic). Combined coverage is therefore a *product* pinch: what
survives every proved slice is `{n₂ ≥ 1} ∩ {r ≥ 14} ∩ {F ≤ 65}` — pair-doubled, high-rank,
incoherent. That intersection is exactly the mean-field-looking population whose *classes* are
what Theorem B + RSD bound. The endgame equation writes itself: **prove that
pair-doubled-high-rank-incoherent words cannot beat their classes** — the precise residual form
of the "no third mechanism" principle (N3), now with every adjective a proved slice boundary.

## 4. Upstairs brainstorm (the given-field residual)

- **Quantitative forbidden flatness**: the AM–GM gap `g(m) = log m − (log p)/64` forces profile
  variance `≳ m²g(m)` on every shell vector (second-order log-concavity); Welch/frame sum rules
  (measured near-tight, R146) cap total variance; together: elementary shell-orbit bounds in the
  certificate window `[16, ~30]` **without units or class-group input** — an elementary-geometric
  replacement for R114/R115, worth writing. Still silent at the peak (`m ≈ 92`).
- The peak remains RSD's (or 140-A′'s shell form, or the non-divisibility list) — unchanged, and
  §3's endgame equation shows the downstairs residue *terminates at the same wall*: every route
  now ends at the two named statements.

## 5. The map after this round

| region | status |
|---|---|
| `n₂ = 0` (any coherence) | **PROVED** (155-A Kraft) |
| `F ≥ 66` | **PROVED** (153-A descent) |
| rank `≤ 3` | **PROVED** (151-A); candidate extension to `r ≲ 13` (§2c) |
| classes, almost all fields | **PROVED** (143-A) |
| *product* positivity beyond `n₂ = 0` | **impossible** (156-A); general PD open — the weighted pair-LP (R157) is the test |
| pair-doubled ∩ high-rank ∩ incoherent, given field | = the class zone: **RSD** (2.85 bits) — the irreducible core |

## 6. Fences

156-A's bulk count is exact (`p^{128}` full-type-2 codewords up to lower-order profiles); the
`O(1/p)` conclusion is forced by the budget and is robust. §2(a,b)'s deaths are computations
sketched at order-of-magnitude precision — recorded as closed with reasons, re-derivable. §2(c)
is a *candidate* with named caveats (non-split components, confluence, essentiality); its
`(2n)^r` heuristic is the subgroup-order bound, not yet a proof. §4's variance floor is a
second-order expansion claim, unverified numerically. **The prize is not proved; every route now
terminates at the same two named statements, which is itself the round's finding.**
