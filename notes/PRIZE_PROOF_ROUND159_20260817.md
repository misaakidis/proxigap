# THE PRIZE — ROUND 159: the algebra-fiber extension attempted — the r ≤ 13 candidate REFUTED as posed, the exact rank-r structure derived, and the prize proof's final map

**2026-08-17.** Asked to prove the algebra-fiber Prony extension to `r ≤ 13`. The rigorous
attempt *refutes the candidate as posed* — the more valuable outcome — and in doing so derives
the exact structure of every rank stratum, locates the front line precisely, and leaves the
prize-proof map in what appears to be its final form.

## 1. The refutation, and the exact structure

For a genuine rank-`r` word (`r ≥ a+1 = 4` at rung 3), the annihilator kernel at length `t = 125`
is `{A·g + B·G}` (`g` = the atom polynomial, `G` = the second generator, `deg B ≤ r−4`).
Membership of a support polynomial reduces mod `g` to:

> **the evaluation vector `(h_T(ξ_i))_{i≤r}` lies in the `(r−3)`-dimensional subspace
> `{(B(ξ_i)G(ξ_i))}` — codimension exactly `a = 3` in every stratum** (the rung is the
> codimension, stratum-independently — a clean invariant). Equivalently, three *twisted
> power-sum* functionals vanish; in multiplicative form, **three subset-product equations**
> ### `∏_{τ∈T} ρ_s(τ) = κ_s`, `ρ_s(τ) = (ξ_s−τ)/(ξ_r−τ)`, `s = 1,2,3`.

**The 156 §2c candidate dies here**: the values `ρ_s(τ)` are **Möbius transforms** of the torsion
points, and Möbius images of `μ_n` generate no small subgroup of `𝔽_p*` — the `(2n)^r` bound was
a conflation with R125's genuine top-coefficient mechanism (`∏T ∈ μ_n`, which *is*
torsion-valued because the top coefficient of a `μ`-split polynomial is a product of torsion
points; the mod-`g` products `∏(ξ−τ)` are not). The subset-product equations for general atoms
sit at the tiny-domain exponential-sum wall (R136's Gauss-period regime: Weil gives `√p ≫ n`,
BGK needs `|H| ≥ p^δ`), and no fiber-counting shortcut exists. **`r = a+1` is the front line,
not the first step of an extension** — the rank-`(a+1)` stratum contains the extremal words by
the availability law (R147), as it must.

## 2. The corrected stratification (measured)

The rank-`(a+1)` stratum splits by the atoms' position:

| sub-stratum | structure | status | measured (`n=16`, rung-3 analog) |
|---|---|---|---|
| **pole-degenerate** (atoms at/near `{0,∞}`) | the three conditions degenerate to pinned coefficients `e₁, e₂, e₃` — **multi-pinned classes**, the R140/141 machinery | conditionally closed (RSD margins ~60 bits, via the two-level Theorem B at three pins) | max agreement **9** over 200 trials |
| **general-position** (atoms generic) | the three Möbius-twisted subset-product equations; heuristic count `C(256,125)p^{−3}` — empty | **the wall**: heuristically empty, unprovably so today | max agreement **10** over 400 trials — below the threshold 11, consistent with empty |

One idea raised and scratched in-round: a 143-A-style first moment *over words within a stratum*
is trivially vacuous — the mean list is `2^{−258}`-tiny, so "almost all words are safe" is free
and useless; the prize's quantifier lives exactly on the measure-zero exceptional words. (Why
143-A worked: its average was over *fields*, where the exceptional object — the prime — is the
quantified one.)

## 3. The prize proof — the final map

After thirty-plus rounds of pruning, every route terminates at two statements, now in their
sharpest known forms:

> **(U) Upstairs / given field.** `ρ_{0.505}(ι(𝔭)∖0) ≤ 6.2147` for the given prime — via RSD
> (applicable by 132-A; margin 2.85 bits), or the shell form 140-A′, or the shell-resultant
> non-divisibilities. Proved: for all fields outside density `2^{−101.7}` (143-A).
>
> **(D) Downstairs / all words.** Sub-mean equidistribution, at one prime, of the three
> Möbius-twisted subset-products over the torsion domain, for general-position data — the
> general-position strata's emptiness. Proved slices: rank `≤ a` (151-A), coherent (153-A),
> pair-spread (155-A Kraft); positivity closed on both flanks (156-A + 158's limit
> infeasibility); pole-degenerate strata conditional on (U)'s machinery.
>
> Both are **one-point statements against proven averages** — the two chirality components of
> torsion rigidity (points/heights upstairs; varieties/cosets downstairs), as the geometric
> frame predicted. A complete prize paper today = the assembled unconditional ledger + the two
> statements as named conjectures + the conditional closure of everything else.

**Remaining elementary hopes, ranked:** (1) *effective Laurent for the general-position system*
— by general position the torsion-coset families are excluded from the solution variety, which
is exactly the regime where char-0 finiteness is strongest and effective counts could be far
below ESS's general bounds; (2) the symmetrization lemma (R152.3); (3) the Farkas certificate of
158's infeasibility, read as a *lower-bound* construction (what the dual ray builds may be an
attack-shaped object worth seeing); (4) quantitative forbidden flatness upstairs (R156 §4).

## 4. Fences

§1's derivation is complete linear algebra given the kernel structure (which follows from the
Hankel rank as in 151-A); the codimension-`= a` invariance is exact. The refutation is of the
*mechanism* (no small subgroup) — not a proof that the strata are large; the measured columns
support emptiness. §2's pole-degenerate closure inherits R140/141's conditional status and its
three-pin case was not re-verified end-to-end this round. §3 is a map, with each entry's fences
in its round note. **The prize is not proved. Its final form: two one-point-versus-average
statements, everything else theorem.**
