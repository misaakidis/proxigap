/-
Proxigap: the self-inversive collapse — isolating exactly where `ℂ` is needed.

`notes/route1a_char0_theorem.md` §3 proves `R₃(ℂ)(s) = D₃(s) + [3∣s]·(4s²−12s)`
in two steps:

1. matching `p₁,p₂` ⟺ matching `e₁,e₂` (Newton);
2. `|aᵢ| = 1` gives `conj(e₁) = e₂/e₃` and `conj(e₂) = e₁/e₃`, and applying these
   to two triples with common `e₁,e₂` but different `e₃` forces `e₁ = e₂ = 0`.

Step 1 is already machine-checked and **characteristic-free**:
`Proxigap.esymm_eq_of_psum_eq_le` (`PowerSumRigidity.lean`) needs only that
`1,…,w` be invertible, so it holds in characteristic `p > w`.  Hence the whole
`p₁,p₂ ↔ e₁,e₂` reduction is available mod `p`, and **the entire mod-`p` excess is
attributable to step 2** (`notes/tower_induction_lemma.md` §9.4).

This module splits step 2 into its algebraic and its analytic halves, so the
boundary is explicit rather than argued:

* `e₁_inv`, `e₂_inv` — the self-inversive relations `e₁(A⁻¹) = e₂(A)/e₃(A)` and
  `e₂(A⁻¹) = e₁(A)/e₃(A)`.  **Pure field algebra, ANY field**, no `ℂ`, no
  characteristic hypothesis, no unit-circle hypothesis.
* `collapse` — if two triples share `e₁, e₂` while their `e₃` differ, and some map
  `c` sends each triple's `e₁` to that triple's *inverted* `e₁` (and likewise for
  `e₂`), then `e₁ = e₂ = 0`.  **Also pure algebra.**
* `collapse_of_conj` — the `ℂ`-flavoured packaging: the only extra input is that
  inversion agrees with a *fixed* map on both triples.

**Where `ℂ` actually enters.**  Nowhere above.  It enters only in supplying the
hypothesis of `collapse_of_conj`: for `|a| = 1` one has `a⁻¹ = conj a`, so
`e₁(A⁻¹) = conj (e₁ A)` with `conj` a single map independent of `A`.  Over `𝔽_p`
inversion on `μ_s` is still defined but is **not** induced by a field
automorphism, so no such common `c` exists — and that, precisely, is the gap the
excess lives in.

Standard axioms only.  Import-light; not root-wired.
-/
import Mathlib.Tactic

namespace Proxigap

variable {F : Type*} [Field F]

/-- `e₁` of a triple. -/
def e₁ (a : Fin 3 → F) : F := a 0 + a 1 + a 2

/-- `e₂` of a triple. -/
def e₂ (a : Fin 3 → F) : F := a 0 * a 1 + a 0 * a 2 + a 1 * a 2

/-- `e₃` of a triple. -/
def e₃ (a : Fin 3 → F) : F := a 0 * a 1 * a 2

/-- **Self-inversive relation, first.**  `e₁(A⁻¹) = e₂(A)/e₃(A)`.
Pure field algebra — no characteristic, ordering, or unit-circle hypothesis. -/
theorem e₁_inv (a : Fin 3 → F) (h0 : a 0 ≠ 0) (h1 : a 1 ≠ 0) (h2 : a 2 ≠ 0) :
    e₁ (fun i => (a i)⁻¹) = e₂ a / e₃ a := by
  unfold e₁ e₂ e₃
  field_simp
  ring

/-- **Self-inversive relation, second.**  `e₂(A⁻¹) = e₁(A)/e₃(A)`. -/
theorem e₂_inv (a : Fin 3 → F) (h0 : a 0 ≠ 0) (h1 : a 1 ≠ 0) (h2 : a 2 ≠ 0) :
    e₂ (fun i => (a i)⁻¹) = e₁ a / e₃ a := by
  unfold e₁ e₂ e₃
  field_simp
  ring

/-- **The collapse, as pure algebra.**  If `x/α = x/β` with `α ≠ β` and both
nonzero, then `x = 0`.  This is the engine of §3's argument. -/
theorem eq_zero_of_div_eq_div {x α β : F}
    (hα : α ≠ 0) (hβ : β ≠ 0) (hne : α ≠ β) (h : x / α = x / β) : x = 0 := by
  have h' : x * β = x * α := (div_eq_div_iff hα hβ).mp h
  have hz : x * (β - α) = 0 := by rw [mul_sub, h']; ring
  rcases mul_eq_zero.mp hz with hx | hba
  · exact hx
  · exact absurd (sub_eq_zero.mp hba).symm hne

/-- **The collapse.**  Two triples with a common `e₁ = u` and `e₂ = v`, whose `e₃`
differ, and for which a *single* map `c` computes the inverted `e₁` and `e₂` of
each — then `u = v = 0`.

Over `ℂ` with `|aᵢ| = 1` the map `c` is complex conjugation, since `a⁻¹ = conj a`;
that is the only place the unit circle is used.  Over `𝔽_p` inversion on `μ_s` is
defined but is not induced by a field automorphism, so no common `c` exists. -/
theorem collapse {u v : F} {α β : F} (c : F → F)
    (hα : α ≠ 0) (hβ : β ≠ 0) (hne : α ≠ β)
    (hcu_a : c u = v / α) (hcu_b : c u = v / β)
    (hcv_a : c v = u / α) (hcv_b : c v = u / β) :
    u = 0 ∧ v = 0 := by
  have hv : v = 0 := eq_zero_of_div_eq_div hα hβ hne (hcu_a.symm.trans hcu_b)
  have hu : u = 0 := eq_zero_of_div_eq_div hα hβ hne (hcv_a.symm.trans hcv_b)
  exact ⟨hu, hv⟩

/-- **Packaged form.**  Given two triples `a b` of nonzero entries with equal `e₁`
and equal `e₂` but distinct `e₃`, and a map `c` agreeing with inversion on both
(`c (e₁ x) = e₁ x⁻¹` and `c (e₂ x) = e₂ x⁻¹` for `x ∈ {a, b}`), the common
`e₁` and `e₂` both vanish — so the triples are cube-root triples. -/
theorem collapse_of_conj {a b : Fin 3 → F} (c : F → F)
    (ha0 : a 0 ≠ 0) (ha1 : a 1 ≠ 0) (ha2 : a 2 ≠ 0)
    (hb0 : b 0 ≠ 0) (hb1 : b 1 ≠ 0) (hb2 : b 2 ≠ 0)
    (h1 : e₁ a = e₁ b) (h2 : e₂ a = e₂ b) (h3 : e₃ a ≠ e₃ b)
    (hca1 : c (e₁ a) = e₁ (fun i => (a i)⁻¹))
    (hcb1 : c (e₁ b) = e₁ (fun i => (b i)⁻¹))
    (hca2 : c (e₂ a) = e₂ (fun i => (a i)⁻¹))
    (hcb2 : c (e₂ b) = e₂ (fun i => (b i)⁻¹)) :
    e₁ a = 0 ∧ e₂ a = 0 := by
  have hea : e₃ a ≠ 0 := by
    simp only [e₃]
    exact mul_ne_zero (mul_ne_zero ha0 ha1) ha2
  have heb : e₃ b ≠ 0 := by
    simp only [e₃]
    exact mul_ne_zero (mul_ne_zero hb0 hb1) hb2
  refine collapse c hea heb h3 ?_ ?_ ?_ ?_
  · rw [hca1, e₁_inv a ha0 ha1 ha2]
  · rw [h1, hcb1, e₁_inv b hb0 hb1 hb2, ← h2]
  · rw [hca2, e₂_inv a ha0 ha1 ha2]
  · rw [h2, hcb2, e₂_inv b hb0 hb1 hb2, ← h1]

end Proxigap
