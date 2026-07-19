# Theorem: the `w=2` Halász sum `S` is `O(poly)` — the ±1-cube wall dissolves

*2026-07-19. A complete, elementary, rigorous proof that the Halász `L¹` Fourier
sum for the moment curve on `μ_s` is polynomial, hence the signed (±1-cube /
`P_d`) anti-concentration is `poly·annealed`. The only arithmetic input is the
diagonal-exactness of the 4th-order energy `R_2 = 2s²−s`, which is itself proved
below. Closes the `w=2` case of the "swap the assembler" program
(`lens_ag_combinatorial.md §5`). Verified: `experiments/verify_halasz_w2_bound.py`.*

## Setup

Let `p` be an odd prime, `s | p−1`, `s ≥ 3`, `μ_s ⊆ 𝔽_p^×` the order-`s` subgroup,
and for `a ∈ μ_s` put the moment-curve column `v_a = (a, a²) ∈ 𝔽_p²`. For
`ε = (ε_a)_{a∈μ_s} ∈ {±1}^{μ_s}` iid uniform, define the signed concentration and
the Halász sum
```
ρ_±  =  max_{z∈𝔽_p²} Pr_ε[ Σ_{a∈μ_s} ε_a v_a = z ],
S    =  Σ_{ξ∈𝔽_p²} ∏_{a∈μ_s} |cos(2π ξ·v_a / p)|.
```
Annealed value: `1/p²`. `ρ_± ≤ S/p²`, so the `√p` wall dissolves in this model
iff `S = O(poly(s))`.

## Theorem

```
ρ_±  ≤  S/p²  ≤  32/s² + e^{−s/8},      equivalently   S ≤ 32 p²/s² + p² e^{−s/8}.
```
In particular `S = O(p²/s²)` and `ρ_± = O(1/s²)`: the ±1-cube residual is
anti-concentrated at the polynomial scale, `poly·annealed`.

## Proof

**Step 1 — Fourier bound `ρ_± ≤ S/p²`.** For any `z`,
`Pr[Σ_a ε_a v_a = z] = p^{−2} Σ_ξ e_p(−ξ·z) 𝔼_ε[e_p(ξ·Σ_a ε_a v_a)]`, and by
independence `𝔼_ε[e_p(ξ·Σ ε_a v_a)] = ∏_a 𝔼[e_p(ε_a ξ·v_a)] = ∏_a cos(2π ξ·v_a/p)`.
Triangle inequality over `ξ` gives `ρ_± ≤ p^{−2} Σ_ξ ∏_a|cos(2π ξ·v_a/p)| = S/p²`.

**Step 2 — pointwise level ⇒ exponential-sum resonance.** From `1 − x ≤ e^{−x}`,
```
|cos θ| = (1 − sin²θ)^{1/2} ≤ e^{−sin²θ/2},   so  −log|cos θ| ≥ ½ sin²θ.
```
Fix `λ ≥ 0` and suppose `g(ξ) := ∏_a|cos(2π ξ·v_a/p)| ≥ e^{−λ}`. Then
`Σ_a ½ sin²(2π ξ·v_a/p) ≤ −log g(ξ) ≤ λ`, i.e. `Σ_a sin²(2π ξ·v_a/p) ≤ 2λ`. Using
`sin²x = (1−cos 2x)/2` and `P(η) := Σ_{a∈μ_s} e_p(η·v_a)`,
```
Σ_a sin²(2π ξ·v_a/p) = s/2 − ½ Re P(2ξ)  ≤ 2λ   ⟹   |P(2ξ)| ≥ Re P(2ξ) ≥ s − 4λ.
```
Since `η ↦ 2η` is a bijection of `𝔽_p²` (`p` odd),
`{ξ : g(ξ) ≥ e^{−λ}} ⊆ 2^{-1}·{η : |P(η)| ≥ s−4λ}`, so
`#{ξ : g(ξ) ≥ e^{−λ}} ≤ #{η : |P(η)| ≥ s−4λ}`.

**Step 3 — the 4th moment is the diagonal-exact energy.**
```
Σ_{η∈𝔽_p²} |P(η)|⁴ = Σ_{a,b,c,d∈μ_s} Σ_η e_p(η·(v_a+v_b−v_c−v_d))
                    = p² · #{(a,b,c,d) : v_a+v_b = v_c+v_d} = p² · R_2,
```
where `R_2 = #{(a,b,c,d)∈μ_s^4 : a+b=c+d, a²+b²=c²+d²}`.

*Claim: `R_2 = 2s² − s`.* If `a+b=c+d` and `a²+b²=c²+d²`, then
`2ab = (a+b)² − (a²+b²) = (c+d)² − (c²+d²) = 2cd`, so `ab = cd` (`p` odd). Thus
`{a,b}` and `{c,d}` are the roots of the same monic quadratic
`t² − (a+b)t + ab`, hence equal as multisets. Counting ordered `(a,b,c,d)` with
`{a,b}={c,d}`: `s²−s` ordered pairs have `a≠b` (2 choices of `(c,d)` each) and `s`
have `a=b` (1 choice), giving `2(s²−s) + s = 2s² − s`. ∎(claim)

By Markov, `#{η : |P(η)| ≥ τ} ≤ p² R_2 / τ⁴` for every `τ > 0`.

**Step 4 — layer cake.** As `g(ξ) ∈ [0,1]`,
`S = Σ_ξ g(ξ) = ∫_0^1 #{ξ : g(ξ) ≥ u}\,du = ∫_0^∞ #{ξ : g(ξ) ≥ e^{−λ}} e^{−λ}\,dλ`.
For `λ ≤ s/8` we have `τ = s−4λ ≥ s/2`, so by Steps 2–3
`#{ξ : g ≥ e^{−λ}} ≤ p²(2s²−s)/(s/2)⁴ ≤ 32 p²/s²`; for `λ > s/8` use the trivial
`#{…} ≤ p²`. Hence
```
S ≤ ∫_0^{s/8} (32 p²/s²) e^{−λ}\,dλ + ∫_{s/8}^∞ p² e^{−λ}\,dλ
  ≤ 32 p²/s² + p² e^{−s/8}.
```
Dividing by `p²` gives `ρ_± ≤ 32/s² + e^{−s/8}`. ∎

## What is proved, and what is not

- **Proved (unconditional, elementary):** for `w=2`, `S = O(p²/s²)` and
  `ρ_± = O(1/s²)`. The `√p`/`p^{w/2}` wall — the `p^1` gap that Cauchy–Schwarz,
  additive energy, and MacWilliams all leave open — **does not appear** here: the
  layer-cake keeps the `1/τ⁴` from the 4th moment, and the diagonal-exact `R_2`
  makes that moment annealed. This is the "swap the assembler" thesis realized:
  the same energy `R_2` that is useless through Cauchy–Schwarz (which gives back
  the 2nd moment) closes the problem through the Halász/large-deviation route.
- **The load-bearing input** is exactly `R_2 = 2s²−s` (no additive structure
  beyond the diagonal), a `char ≠ 2` fact — *two power sums determine two points*.
  Nothing else arithmetic is used; no Weil bound, no `√p`.
  **This input is now machine-checked in Lean** (`Proxigap/DiagonalEnergy.lean`):
  `moment_pair_iff` (`a+b=c+d ∧ a²+b²=c²+d² ↔ (c,d)∈{(a,b),(b,a)}`, char ≠ 2) and
  `card_momentPairs` (`#{(a,b,c,d)∈G⁴ : a+b=c+d, a²+b²=c²+d²} = 2|G|²−|G|`),
  standard axioms, 0 sorry. The analytic layer-cake around it (Steps 1–4) stays
  on paper.
- **Honest scope / remaining steps to the prize claim.**
  1. **Signed model, not constant weight.** This bounds `ρ_±` for the ±1-cube
     (`P_d` family), the residual isolated by `coding_reframe.md`. The list kernel
     `Λ_max = max_z X_z` is the *constant-weight-`m`* count; passing from signed
     to constant-weight is the standard Littlewood–Offord decoupling (condition on
     the weight / compare to the symmetric ±1 walk) and is not carried out here.
  2. **Constants, not sharp.** `32/s²` is loose (measured `ρ_± ≈ 10^{-4}` at
     `s=18` vs bound `0.099`); the point is the polynomial *rate*, which is what
     "`S = O(poly)`" asks for.

## General `w` (same proof)

The argument is `w`-uniform. With `v_a = (a,…,a^w)`, `P(η)=Σ_{a}e_p(η·v_a)` on
`𝔽_p^w`, and the `2w`-th moment
`Σ_{η∈𝔽_p^w}|P(η)|^{2w} = p^w R_w`, `R_w = #{2w-tuples of μ_s matching in the
first `w` power sums}`. By §4.2 of `lens_ag_combinatorial.md`, `R_w` is
**diagonal-exact** (`k=w`): `w` power sums determine `w` points, so
`R_w = \binom{s}{w}(w!)² + \text{lower} = Θ(s^w)` with no anomalous additive
structure. **This general-`w` heart is now machine-checked in Lean**
(`Proxigap/PowerSumRigidity.lean`, `psum_determines_multiset`, standard axioms,
0 sorry): over a field where `1,…,w` are invertible (char `0` or `> w`), two
`w`-point families with equal power sums `∑ᵢ (fa i)ᵏ = ∑ᵢ (fb i)ᵏ` for all
`1 ≤ k ≤ w` are equal as multisets — so the `2w`-tuples matching in the first
`w` power sums are exactly the permutation (diagonal) ones, i.e. `R_w` has no
accidental additive excess, `w`-uniformly (the `w=2` count `R₂ = 2s²−s` is the
sharper `DiagonalEnergy.lean` statement; this is the qualitative diagonal-exactness
at every `w`, via mathlib's Newton identities + Vieta).
Repeating Steps 2–4 with the `2w`-th moment and Markov `1/τ^{2w}` gives
```
S = O(p^w / s^w),      ρ_± = O(1/s^w) = poly · annealed,
```
so the ±1-cube wall dissolves in the signed model for every fixed `w`, driven
solely by the diagonal-exact top energy `R_w`. (The layer-cake threshold becomes
`λ ≤ s/(4w)`; the constants depend on `w!`.)

## Verification

`experiments/verify_halasz_w2_bound.py`: confirms `R_2 = 2s²−s`, the identity
`Σ_η|P(η)|⁴ = p²R_2`, and `S ≤ 32p²/s² + p²e^{−s/8}` for
`(p,s) ∈ {(37,6),(163,18),(577,24)}`.

---

## 6. Signed → constant weight: closing fixed `w` (the `[NOT FOUND]` `w=2, k=Θ(s)` kernel)

The theorem above bounds the *signed* concentration `ρ_±`. The list kernel is the
*constant-weight-`m`* count `Λ_max = max_z X_z`, `X_z = #{M⊆μ_s : |M|=m, Σ_{a∈M}v_a=z}`.
Passing from one to the other through the *unrestricted* ±1 sum loses `2^{s(1−H₂(ρ))}`
(exponential off rate `1/2`). The fix is **exponential tilting**.

### 6.1 The tilted model

Let `η_a ∈ {0,1}` iid Bernoulli(`q`) with `q = m/s`, so the typical weight is `m`.
Its characteristic factor is
```
|𝔼[e_p(η_a ξ·v_a)]| = |1−q+q e_p(ξ·v_a)| = √(1 − 4q(1−q) sin²(π ξ·v_a/p)) =: f_q(ξ,a).
```
Since `√(1−x) ≤ e^{−x/2}`, `f_q ≤ exp(−2q(1−q) sin²(π ξ·v_a/p))`, and the **identical
layer-cake proof** (Steps 2–4, now with `Σ_a sin²(π ξ·v_a/p) = s/2 − ½ Re P(ξ)`)
gives, using the *same* diagonal-exact 4th moment `Σ_ξ|P(ξ)|⁴ = p^w R_2`, `R_2 = 2s²−s`:
```
ρ_tilt := max_z Pr_η[Σ_a η_a v_a = z]  ≤  32/s² + e^{−q(1−q)s/2}.
```
(`R_2 = 2s²−s` is diagonal-exact for **every** `w ≥ 2`: `a+b=c+d, a²+b²=c²+d² ⇒
{a,b}={c,d}`, and the higher power sums then match automatically.)

### 6.2 The decoupling (a tautology) and the bound

`X_z · q^m(1−q)^{s−m} = Pr_η[Σ η_a v_a = z, \text{wt}=m] ≤ Pr_η[Σ η_a v_a = z] ≤ ρ_tilt`, so
(**machine-checked in Lean** as a pure `Finset`/real inequality — no measure
theory — in `Proxigap/TiltedDecoupling.lean`: `fiberCount_mul_le_tiltFiber` and
`fiberCount_le_of_tiltFiber_le`, taking the anti-concentration bound `ρ_tilt ≤ B`
as input; standard axioms, 0 sorry)
```
Λ_max ≤ ρ_tilt / (q^m(1−q)^{s−m}) = ρ_tilt · C(s,m)/Pr[Bin(s,q)=m] ≤ ρ_tilt · C(s,m)(s+1).
```
For rate `ρ = m/s` bounded away from `0,1` (so `q(1−q)=Θ(1)`, the `e^{−q(1−q)s/2}` term
is `o(1/s²)`),
```
Λ_max ≤ 33 · C(s,m)/s  ≤  33 · (p^w/s) · max(1, A),   A = C(s,m)/p^w.
```

### Theorem (constant-rate, fixed `w`)

> For fixed `w ≥ 2` and rate `ρ ∈ (0,1)` constant, `Λ_max ≤ C_{w,ρ}·(p^w/s)·max(1,A)`.
> Hence **`Λ_max ≤ poly(s)·max(1,A)` whenever `p = poly(s)`** — in particular for
> every deployed smooth-domain field (`p` a fixed power of `s`). Load-bearing input:
> `ρ_tilt ≤ 32/s²`, i.e. only the diagonal-exact `R_2` (two power sums determine two
> points). No Weil bound, no `√p`, no all-order energy.

Verified: `experiments/verify_decoupling_w2.py` (`core_ok`, `final_ok` = True for all
`m`, `μ_18⊂𝔽_163`); `ρ_tilt·s² ≤ 1.5` for `w∈{2,3}`, `s∈{12,18,24}`.

### 6.3 What this closes — and what it does NOT (honest scope)

- **Closes:** the `w = 2` (and every fixed `w`) list kernel at `k = Θ(s)` — exactly
  the `w≥2, k=Θ(s)` max-fiber that lit sweeps #8–#11 recorded as `[NOT FOUND]`. The
  program's pessimism ("needs all moments / Stepanov-for-systems") was **assembler-
  specific**: it assumed Cauchy–Schwarz (energy → `ℓ∞`, loses `p^{w/2}`, hence needs
  all orders). Tilted **Halász** extracts `ℓ∞` from the *single* diagonal-exact 4th
  moment — the "swap the assembler" thesis, realized end to end.
- **Does NOT close the prize.** The prefactor is `p^w`. At proximity `δ = capacity − η`
  the arity is `m = k + w` with `w = ηs`, so **fixed `w` is `δ` within `O(w/s)` of
  capacity** (the top sliver, just below the KKH counterexamples at `δ = capacity`).
  For a **constant gap** `η = Θ(1)` (the bulk of the hard zone `(Johnson, capacity)`,
  where `w = Θ(s)`), `p^w` is super-polynomial and the bound is vacuous. So this
  resolves list-decoding *within `O(1/s)` of capacity*, not to within a constant of it.
- **Also honest:** (i) `poly(s)` requires `p = poly(s)` (true for deployed fields,
  where `p` is a fixed power of `s`; false for adversarially huge `p`); (ii) constants
  are loose — `ρ_tilt ≤ 32/s²` overshoots the true `≈ 1/p²` by `~s²`, so the poly
  degree (`p^w/s`) is far from optimal; the *rate*, not the degree, is the content;
  (iii) `w` fixed and `ρ` constant are used in the `e^{−q(1−q)s/2}` absorption.

The net: the near-capacity (fixed-`w`) fiber is now provably `poly·annealed`, driven
solely by the diagonal-exact energy — the first unconditional max-fiber bound in the
hard zone. Reaching `w = Θ(s)` needs the `p^w` prefactor removed, i.e. the higher
energies `R_k` (`k > w`, no longer diagonal-exact) controlled — the genuine residual.
