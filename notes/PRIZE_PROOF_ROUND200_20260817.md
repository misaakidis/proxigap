# THE PRIZE — ROUND 200 (analytic): **correction to 199-B** (the constraint is quadratic — the pole factor was a shift error; boundary-hiding lives in the boundary strata, where it always did), **Theorem 200-A** (per-pair balance is a **conserved quantity of the fold**), **Theorem 200-B** (one unbalanced pair kills the whole antipodal family) — the residue collapses to a dichotomy plus one assembly sum

**2026-08-17.** Working the per-pair residue of R199 §3. The first thing the careful setup
produced was an error in R199 itself; the correction simplifies the picture, and two theorems
then close most of the residue.

## 0. Correction to 199-B — the band has no `x`, the constraint is quadratic

R199 wrote the crystal band as `(x−y₀)·x·h(x²)`. The `x` was an artifact of the `+1` index shift
in R172's pairing (`⟨f,g⟩ = Σ f g x` — the shift *is* the `x`, already absorbed in
`M(x^j) := W_{j+1}`). The correct band is

`M((x−y₀)·h(x²)) = 0` — `(x−y₀)` times **even** polynomials —

and 199-B's degeneracy constraint is the **quadratic** `(ρ − y₀′)·H(ρ²) = 0`: each node is the
marked point or a member of a `±`-pair. **The pole factor `ρ = 0` disappears from the main
stratum.** The mechanism table stands corrected: in the main stratum the *only* excess mechanism
is **cover-pulling**; **boundary-hiding** (nodes at `{0, ∞}`) lives where the campaign always had
it — the boundary strata (confluent generators, unbalanced splits, the projective
top-coefficient degeneration; R147's dictionary, 151-A's low-rank collapse). 199-B's proof is
otherwise unchanged; 198-A is unaffected (its computation never used the extra `x`).

A consistency dividend of the correction: on the `±`-node variety the two per-pair conditions
that R199 §3 listed as *different* — "annihilates the band" and "kills every antipodal-marked
`P_T`" — become **the same condition**:

> ### `α_j·(ρ_j − y₀) = β_j·(ρ_j + y₀)` — the pair is *balanced through the marked point*,

as they must (R172 proved the band-annihilator counts exactly the antipodal family).

## 1. Theorem 200-A (proved) — balance is a conserved quantity of the fold

An antipodal `P⁺ = Q⁺(x²)` satisfies `P⁺(ρ) = P⁺(−ρ) = Q⁺(ρ²)`. By the reweighting lemma
(199-A), the transfer multiplies **both weights of a pair by the same factor**:

> `(α_j, β_j) ↦ (Q⁺(ρ_j²)·α_j, Q⁺(ρ_j²)·β_j)` — hence the balance ratio
> `α_j(ρ_j−y₀)/β_j(ρ_j+y₀)` is **invariant under the aligned transfer, at every level of the
> tower.** ∎

**An unbalanced pair can never become balanced by folding.** The residue's extremization is
therefore not an optimization at all — it is a **dichotomy propagated by a conserved quantity**:
either every pair is balanced (the crystal, with its Vandermonde fixed-point count, 198-A), or
some pair's unbalance descends intact to the base of the tower, where the count question is
finite. This is the downstairs twin of R150's β-sweep/β-freeze dichotomy, now exact and located.

## 2. Theorem 200-B (proved) — one unbalanced pair kills the antipodal family

For `M` on the `±`-node variety and an antipodal-marked `T` (`P_T = (x−y₀)Q(x²)`):

`M(P_T) = Σ_j Q(ρ_j²)·[α_j(ρ_j−y₀) − β_j(ρ_j+y₀)]`.

If pair `j₀` is unbalanced, an antipodal `T` satisfies the criterion only if `Q(ρ_{j₀}²) = 0` —
but `Q = ∏(x² − y_i²)` with `y_i ∈ μ_n`, so its roots are in `μ_n²`, while a **generic** node has
`ρ_{j₀}² ∉ μ_n²`. Hence:

> ### one unbalanced pair (generic node) ⟹ **zero** antipodal-marked survivors. ∎

(The non-generic case `ρ_{j₀} ∈ ±μ_n` is the split/impure locus — 177-C's territory, already
collapsed to list ≤ 1.) Combined with 200-A: unbalance costs the *entire* crystal-sized family at
the top and stays unbalanced forever — such `M` must build their count from non-antipodal `T`
exclusively.

## 3. What is left, exactly: the assembly sum

The downstairs half now has a single quantitative item:

> **The assembly sum.** For non-crystal `M`, bound `Σ_{P⁺ unaligned} count_{v−1}(u(P⁺))` — the
> total incidence routed through generically-pushed forms — by strictly less than the crystal
> count. The tools in place: 198-B (each unaligned inner count sits behind a codim-`a/2`
> constraint), 199-A (pushes are explicit reweightings), 200-A (unbalance descends), and the
> **bilinear symmetry** (the same total fibres over `P⁻` — one sum, two fibrations, and any bound
> on either side constrains both). Measured shape (R192): thousands of unaligned `P⁺`, almost all
> with inner count **zero**.

This is no longer a classification, an extremization, or a stability statement — it is one sum
whose terms are individually collapsed and whose total has two independent fibrations to be
played against each other. It is the last open object downstairs.

## 4. Status after round 200

```
UPSTAIRS:    nine proved links → Reg(ℚ(ζ_256)) ≥ 2^{230} (grade)          [one number]
DOWNSTAIRS:  172 → 192-A → 198-A → 198-B → 199-A/B (corrected) →
             200-A (conserved balance) → 200-B (dichotomy) →
             [the assembly sum] → 183 → 174-A′                            [one sum]
```

Two hundred rounds in: each half of the prize is one named, effective, non-fluctuating object —
a regulator bound and an assembly sum.

## Fences

§0's correction is definitive (the index-shift check is three lines; R199's note stands amended
by this one — the classification's *content* survives with the pole mechanism relocated, and
nothing downstream of R199 used the pole factor). 200-A is immediate from 199-A plus evenness;
its "at every level" rider uses 198-A's fixed-point structure. 200-B is complete for generic
nodes and correctly defers the non-generic case to 177-C. §3's assembly sum is **open**; the
"almost all zero" is R192's measurement, cited as shape, not proof. **No bound moved. The prize
is not proved — one number upstairs, one sum downstairs.**
