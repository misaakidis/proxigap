# Wick-subtracted operator bootstrap in the band below p^{2/3}: does it cross? (2026-07-20)

*Round 6 job 1. Attempt the connected almost-orthogonality lemma via the Shkredov operator
bootstrap with WICK-SUBTRACTED input (exact `R_2` + per-class `κ_6 ≤ p^{5/2}`) in the band
`s∈(p^{2/3−δ},p^{2/3+ε})`, to see if the anchor extends even one dyadic step below `p^{2/3}`
unconditionally. Builds on `annulus_R3_extension.md`, `connected_lag_parseval.md`,
`osv_missing_input_II.md`. Adversarial: locate the exact step that breaks. Tags per discipline.*

## Setup and the quantitative target

`s=p^α`, `d=p^{1−α}`. From `connected_lag_parseval.md`: `excess = (1/d^6)Σ_{non-paired}κ_6`,
`|κ_6|≤C p^{5/2}` (per-class Layer-1), nonzero on `~d^5` configs (`ΣK≡ΣK'`). Triangle:
```
excess ≤ (1/d^6)·d^5·C p^{5/2} = C p^{5/2}/d = C p^{3/2+α},   target s³ = p^{3α}.
gap(α) = triangle/target = p^{3/2−2α}:   √p at α=½ (critical),  p^{1/6} at α=⅔,  1 at α=¾.
```
So to extend the anchor below `p^{2/3}` the operator method must beat triangle by
`gap(α)=p^{3/2−2α}>1` for `α<3/4`.

## The operator budget available (OSV)

OSV gives the max eigenvalue `M₂ ≪ s·p^{−1/54}`. A Shkredov-type bootstrap converts this into a
saving on the off-diagonal of at most a **fixed fractional power** of `p^{1/54}`: the sharpest
form (E_3 analogue) is a `M₂^{4/3}` dependence, i.e. a budget of `(4/3)·(1/54)=2/81 ≈ 0.025` in
the `p`-exponent. Even at the crossover `α=⅔` the gap is `p^{1/6}=p^{0.167}`:
```
needed saving 1/6 = 0.167    vs    OSV operator budget 2/81 ≈ 0.025    (≈ 7× too small).
```
> **Quantitative verdict: OSV's operator budget is `~7×` too small in the exponent to close even
> the crossover gap `p^{1/6}`, let alone anything below `p^{2/3}`. No dyadic step is crossed.**

## The two structural breaks (why no positive method works below p^{2/3})

**(Break 1 — positivity is destroyed by the Wick subtraction.)** The Shkredov bootstrap's power
is `Σ_λ r(λ)³ ≤ max(r)·Σ r(λ)²` with `r(λ)≥0`: it is a **positive Schatten-3** bound, tight
because there is no cancellation to lose. This is exactly why the *full* `R_3=(1/p²)Σ|P|^6`
(positive, eigenvalues `|P|²≥0`) admits the anchor `R_3=(1+o(1))N_3` for `s>p^{2/3}`. The moment
we **subtract the Wick main term** (`D_3`, the diagonal), the residual `excess` is a difference —
in the class basis `κ_6` is **indefinite and cancels ~30×** (`connected_lag_parseval.md §4`).
A Schatten/max bound on an indefinite array is just the triangle inequality; **it cannot see the
30× cancellation**. So the very step that made Shkredov gain (positivity of the summand) is
absent for the connected residual.

**(Break 2 — the M-term route needs `η=1/4`, not `1/54`.)** Keeping the full positive object but
demanding the *prize form* `excess ≤ Cs³` below `p^{2/3}` (where `N_3<D_3`) forces the connected
`M`-term itself below `s³`: `p^{1/3}M₂^{4/3}s^{5/3} ≤ s³ ⟺ M₂ ≤ s·p^{−1/4} ⟺ η ≥ 1/4` — full
**square-root cancellation**. OSV delivers `η=1/54`. Consistent with `osv_missing_input_II.md §1b`:
the `κ=3` face needs `η=1/4`, unreachable by OSV at any `s`.

**(Why `p^{2/3}` is a true floor.)** `p^{2/3}` is exactly where `N_3=s^6/p²` equals the diagonal
`s³`. Above it the positive main term dominates and Shkredov's positivity carries; below it the
answer is diagonal-plus-*signed-excess*, and the excess is irreducibly a cancellation object.
The floor is set by the `M`-INDEPENDENT crossover, so no amount of pointwise (OSV) input moves it.
Measured corroboration (`ladder_rung_census`, prior rounds): at `α≈0.61<⅔`, `exc/N_3≈1.1` but
`ρ_exc=exc/s³≈1.5` and rising — `N_3`-dominance is already gone, so the anchor asymptotic is
false there, independent of any bound.

## Band verdict

> **NO unconditional crossing below `p^{2/3}`, not even one dyadic step.** (i) The Wick subtraction
> removes the diagonal exactly but destroys the positivity that powers the Schatten bootstrap;
> the connected residual is a signed (30×-cancelling) array on which any Schatten/max bound is mere
> triangle. (ii) Forcing `excess≤Cs³` via the connected `M`-term needs `η=1/4` (SRC); OSV has
> `1/54`. (iii) Numerically the crossover gap `p^{1/6}` exceeds OSV's operator budget `~p^{2/81}`
> by `~7×` in the exponent. The `p^{2/3}` floor coincides with the loss of `N_3`-dominance and is
> `M`-independent.

**What the Wick split DID buy (kept honest):** at *critical* `s=√p` it banks **one** factor of `d`
(the Wick main term is now computed exactly, `n⁵→n⁴`), reducing the open ask from "two `d`'s of
cancellation" to "one `d`" — the connected almost-orthogonality lemma. That gain is real at every
`α`, but the *remaining* `gap(α)=p^{3/2−2α}` is still `>` OSV's budget for all `α<3/4`, so it does
not translate into an unconditional extension. The composition mechanism (unconditional anchor at
`p^{2/3+ε}` + ladder rungs below) stands, but **the rungs below `p^{2/3}` are genuinely the signed
connected large sieve — no positive/pointwise operator method supplies them.** That is precisely
the question for the Katz–Kowalski–Michel–Fresán circle (`katz_contact_letter.md`).
