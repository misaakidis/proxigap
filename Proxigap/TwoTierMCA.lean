/-
Proxigap: B9⁺ composite — the harmless-product / `list ⟹ MCA`-off-kernel step
for value-structured (base-valued) lines.

On a line `{f₁ + γ·f₂}` with base-valued generators `f₁, f₂ : ι → 𝔹` and an
*extension* challenge `γ = ∑ⱼ gⱼ·basⱼ ∈ 𝔽 = 𝔹[bas]` (some `gⱼ ≠ 0`, `j ≠ 0`),
a codeword agreement of the line on a set `S` upgrades to a PAIR agreement of
`(f₁, f₂)` on the *same* `S` — **no proximity loss**.  This is the value case of
the harmless-product lemma (`lines_above_johnson.md §7.7`,
`notes/verify_harmless_product.py`): the `Λ̄²` product clusters do not inflate
`ε_mca`, so value-structured lines contribute `mcaBadFrac = 0`.

Mechanism (`twotier_components`, B9 core): componentwise on `S`, `cⱼ = gⱼ·f₂`
for `j ≠ 0` and `c₀ = f₁ + g₀·f₂`.  Pick any `j₀ ≠ 0` with `g_{j₀} ≠ 0`; then
`v := g_{j₀}⁻¹·c_{j₀}` is a base codeword equal to `f₂` on all of `S`, and
`c₀ − g₀·v` is a base codeword equal to `f₁` on all of `S`.  The pair witness
`(c₀ − g₀·v, v)` is exactly the `(c₀ − γ₀v, v)` of the harmless-product lemma.

The hypothesis `hagr` is the componentwise form of `AgreesOn` on the line; the
codeword-level `RS[𝔽,ℒ,k] = ⊕ⱼ basⱼ·RS[𝔹,ℒ,k]` decomposition that produces the
components `cⱼ ∈ RS[𝔹]` from an `𝔽`-codeword is the standard base-extension
splitting (B9 remark), not reproved here.

Standard axioms only.  Isolated module (imports `TwoTier` + `Basic`), not wired
into the root.
-/
import Proxigap.Basic
import Proxigap.TwoTier

namespace Proxigap

open Finset Module

variable {ι B F : Type*} [Field B] [CommRing F] [Algebra B F]

/-- **B9⁺ (harmless product, value-structured).**  A base-valued line at an
extension challenge: a codeword agreement of `f₁ + γ·f₂` on `S`, split
componentwise (`cⱼ ∈ C` a `𝔹`-submodule, `c = ∑ⱼ cⱼ·basⱼ`), yields a pair
agreement of `(f₁, f₂)` with the base codewords `(c₀ − g₀·v, v)` on the SAME
`S` — no loss — where `v = g_{j₀}⁻¹·c_{j₀}` for any higher component with
`g_{j₀} ≠ 0`.  Hence value-structured lines are MCA-harmless at fixed δ. -/
theorem twotier_pairAgrees {n : ℕ} (bas : Basis (Fin (n + 1)) B F) (hb0 : bas 0 = 1)
    (C : Submodule B (ι → B)) {f₁ f₂ : ι → B} {γ : Fin (n + 1) → B}
    {c : Fin (n + 1) → (ι → B)} (hc : ∀ j, c j ∈ C)
    {j₀ : Fin (n + 1)} (hj₀ : j₀ ≠ 0) (hγ : γ j₀ ≠ 0) {S : Finset ι}
    (hagr : ∀ x ∈ S, (∑ j, c j x • bas j)
        = algebraMap B F (f₁ x) + (∑ j, γ j • bas j) * algebraMap B F (f₂ x)) :
    PairAgreesOn (C : Set (ι → B)) S f₁ f₂ := by
  classical
  set v : ι → B := (γ j₀)⁻¹ • c j₀ with hv_def
  set u₁ : ι → B := c 0 - γ 0 • v with hu_def
  have hvC : v ∈ C := C.smul_mem _ (hc j₀)
  have hu₁C : u₁ ∈ C := C.sub_mem (hc 0) (C.smul_mem _ hvC)
  refine ⟨u₁, hu₁C, v, hvC, fun x hx => ?_⟩
  obtain ⟨h1, h2⟩ :=
    twotier_components bas hb0 (f₁ x) (f₂ x) γ (fun j => c j x) (hagr x hx)
  have hf₂ : f₂ x = v x := by
    have hcj : c j₀ x = γ j₀ * f₂ x := h1 j₀ hj₀
    rw [hv_def]
    simp only [Pi.smul_apply, smul_eq_mul, hcj]
    rw [← mul_assoc, inv_mul_cancel₀ hγ, one_mul]
  have hf₁ : f₁ x = u₁ x := by
    have hux : u₁ x = c 0 x - γ 0 * v x := by
      rw [hu_def]; simp [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    rw [hux, h2, ← hf₂]; ring
  exact ⟨hf₁, hf₂⟩

end Proxigap
