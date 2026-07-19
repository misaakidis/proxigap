/-
Proxigap: `R₃ ≤ 2s⁴` — the sharp elementary bound at the prize point.

`notes/targetE_proofs.md` Theorem 3.  With
`R₃ = #{(a,b) ∈ μ_s³ × μ_s³ : Σa = Σb, Σa² = Σb²}`:

> Fix `(a₃, b₁, b₂, b₃)` — `s⁴` choices.  Then `σ := a₁+a₂` and `q := a₁²+a₂²`
> are determined, so `a₁a₂ = (σ²−q)/2` and `a₁, a₂` are the two roots of a fixed
> quadratic: **at most 2** ordered completions.  Hence `R₃ ≤ 2s⁴`.

**Why this one.**  The same note's remark places this bound *one factor of
`s = d` above the truth* `R₃ ≈ D₃ = 6s³`, and `6s³` is the leading term of
`D₃ = 6s³ − 9s² + 4s`, proved unconditionally in `Proxigap/D3Assembly.lean`.
So the two together put **both sides of the `d`-wall at the prize point** under
machine check: the truth from below, the sharp elementary bound from above.
`ba7d1d9` establishes that no method beats that factor of `d` at `s ≈ √p`.

**Generality.**  The proof uses nothing about roots of unity — only that the
entries come from a finite set and that `2 ≠ 0`.  It is stated here for an
arbitrary `S : Finset F`, which is strictly stronger than the note's `μ_s`
version and costs nothing.

**Scope.**  This is an upper bound on `R₃`.  It does **not** prove Target E,
which needs `R₃ ≪ s^{4−ε}`; Theorem 3 is precisely the barrier that is *not*
beaten.  Formalising it pins the wall, it does not move it.

**Status.**  Builds; zero `sorry`.
-/
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

open scoped Classical in
/-- Ordered pairs of triples from `S` agreeing in the first two power sums. -/
noncomputable def Sol (S : Finset F) : Finset ((Fin 3 → F) × (Fin 3 → F)) :=
  univ.filter (fun q => (∀ i, q.1 i ∈ S) ∧ (∀ i, q.2 i ∈ S) ∧
    (∑ i, q.1 i = ∑ i, q.2 i) ∧ (∑ i, (q.1 i) ^ 2 = ∑ i, (q.2 i) ^ 2))

/-- The data that is *fixed*: `a₃` together with all of `b`. -/
noncomputable def fixData (q : (Fin 3 → F) × (Fin 3 → F)) : F × (Fin 3 → F) :=
  (q.1 2, q.2)

open scoped Classical in
/-- **At most two completions.**  Once `(a₃, b)` is fixed, `a₁` satisfies a
quadratic whose coefficients are determined, so the fibre has at most `2`
elements.  `2 ≠ 0` is where the characteristic enters. -/
theorem card_fibre_le_two (S : Finset F) (h2 : (2 : F) ≠ 0)
    (c : F × (Fin 3 → F)) :
    (((Sol S).filter (fun q => fixData q = c)).card) ≤ 2 := by
  classical
  set T := (Sol S).filter (fun q => fixData q = c) with hT
  rcases T.eq_empty_or_nonempty with hemp | ⟨q₀, hq₀⟩
  · simp [hemp]
  -- the two determined quantities
  have key : ∀ q ∈ T, q.1 0 + q.1 1 = (∑ i, c.2 i) - c.1
      ∧ (q.1 0) ^ 2 + (q.1 1) ^ 2 = (∑ i, (c.2 i) ^ 2) - c.1 ^ 2 := by
    intro q hq
    rw [hT, mem_filter] at hq
    obtain ⟨hsol, hfix⟩ := hq
    rw [Sol, mem_filter] at hsol
    obtain ⟨-, -, -, h1, h2'⟩ := hsol
    have hb : q.2 = c.2 := congrArg Prod.snd hfix
    have ha3 : q.1 2 = c.1 := congrArg Prod.fst hfix
    simp only [Fin.sum_univ_three] at h1 h2' ⊢
    rw [hb] at h1 h2'
    exact ⟨by linear_combination h1 - ha3,
      by linear_combination h2' - (q.1 2 + c.1) * ha3⟩
  set σ : F := (∑ i, c.2 i) - c.1 with hσ
  -- every member's first coordinate is one of two values
  have hdich : ∀ q ∈ T, q.1 0 = q₀.1 0 ∨ q.1 0 = σ - q₀.1 0 := by
    intro q hq
    obtain ⟨hs, hq2⟩ := key q hq
    obtain ⟨hs0, hq20⟩ := key q₀ hq₀
    have e1 : q.1 1 = σ - q.1 0 := by rw [← hs]; ring
    have e2 : q₀.1 1 = σ - q₀.1 0 := by rw [← hs0]; ring
    rw [e1] at hq2
    rw [e2] at hq20
    have hdiff : (2 : F) * (q.1 0 - q₀.1 0) * (q.1 0 + q₀.1 0 - σ) = 0 := by
      linear_combination hq2 - hq20
    rcases mul_eq_zero.mp hdiff with h | h
    · rcases mul_eq_zero.mp h with h' | h'
      · exact absurd h' h2
      · exact Or.inl (sub_eq_zero.mp h')
    · exact Or.inr (by linear_combination h)
  -- the first coordinate determines the whole tuple
  have hinj : Set.InjOn (fun q : (Fin 3 → F) × (Fin 3 → F) => q.1 0) T := by
    intro q hq q' hq' hval
    simp only [Set.mem_setOf_eq] at hval
    have hqT : q ∈ T := Finset.mem_coe.mp hq
    have hqT' : q' ∈ T := Finset.mem_coe.mp hq'
    have hqm := hqT; have hqm' := hqT'
    rw [hT, mem_filter] at hqm hqm'
    have hb : q.2 = c.2 := congrArg Prod.snd hqm.2
    have hb' : q'.2 = c.2 := congrArg Prod.snd hqm'.2
    have ha3 : q.1 2 = c.1 := congrArg Prod.fst hqm.2
    have ha3' : q'.1 2 = c.1 := congrArg Prod.fst hqm'.2
    obtain ⟨hs, -⟩ := key q hqT
    obtain ⟨hs', -⟩ := key q' hqT'
    have h1 : q.1 1 = q'.1 1 := by
      have hsum : q.1 0 + q.1 1 = q'.1 0 + q'.1 1 := by rw [hs, hs']
      rw [hval] at hsum
      exact add_left_cancel hsum
    refine Prod.ext ?_ (hb.trans hb'.symm)
    funext i
    fin_cases i
    · exact hval
    · exact h1
    · exact ha3.trans ha3'.symm
  -- conclude
  have hsub : T.image (fun q => q.1 0) ⊆ {q₀.1 0, σ - q₀.1 0} := by
    intro x hx
    obtain ⟨q, hq, rfl⟩ := mem_image.mp hx
    rcases hdich q hq with h | h <;> simp [h]
  calc T.card = (T.image (fun q => q.1 0)).card := (Finset.card_image_of_injOn hinj).symm
    _ ≤ ({q₀.1 0, σ - q₀.1 0} : Finset F).card := Finset.card_le_card hsub
    _ ≤ 2 := by
        refine le_trans (Finset.card_insert_le _ _) ?_
        simp

/-! ### The bound -/

open scoped Classical in
/-- **Theorem 3.**  `R₃ ≤ 2·|S|⁴` for any finite `S` in a field of characteristic
`≠ 2`.  Fixing `(a₃, b)` leaves at most two completions, and there are `|S|⁴`
choices of `(a₃, b)`.

At `S = μ_s` this is `notes/targetE_proofs.md` Theorem 3: `R₃ ≤ 2s⁴`, the sharp
elementary bound at the prize scale `s ≈ √p`, one factor of `s = d` above the
truth `R₃ ≈ D₃ = 6s³ − 9s² + 4s` (`Proxigap.D3Assembly.D₃_closed_form`). -/
theorem card_Sol_le (S : Finset F) (h2 : (2 : F) ≠ 0) :
    (Sol S).card ≤ 2 * S.card ^ 4 := by
  classical
  have hmaps : ∀ q ∈ Sol S, fixData q ∈ S ×ˢ Fintype.piFinset (fun _ : Fin 3 => S) := by
    intro q hq
    rw [Sol, mem_filter] at hq
    obtain ⟨-, ha, hb, -, -⟩ := hq
    rw [mem_product]
    exact ⟨ha 2, Fintype.mem_piFinset.mpr (fun i => hb i)⟩
  have hcard : (S ×ˢ Fintype.piFinset (fun _ : Fin 3 => S)).card = S.card ^ 4 := by
    rw [Finset.card_product, Fintype.card_piFinset]
    simp [Finset.prod_const]
    ring
  calc (Sol S).card ≤ 2 * (S ×ˢ Fintype.piFinset (fun _ : Fin 3 => S)).card :=
        Finset.card_le_mul_card_image_of_maps_to hmaps 2
          (fun c _ => card_fibre_le_two S h2 c)
    _ = 2 * S.card ^ 4 := by rw [hcard]

/-! ### Where this sits

`card_Sol_le` and `D3Assembly.D₃_closed_form` are the two sides of the `d`-wall
at the prize point:

| | statement | module |
|---|---|---|
| truth, from below | `D₃ + 9s² = 6s³ + 4s` | `D3Assembly` |
| sharp elementary bound, above | `R₃ ≤ 2s⁴` | here |

and `R₃ ≥ D₃` since the diagonal pairs (same multiset) solve both equations.
The gap between them is the factor `s = d` that `notes/targetE_proofs.md`
establishes no method beats at `s ≈ √p` — two genuinely distinct methods (this
elementary energy bound, and monodromy per-class + coherence) stop at the same
place, and the Weil and Young routes are one inequality in two guises rather
than two independent ones.

So this file does not advance Target E. It fixes the location of the obstruction
in machine-checked form. -/

end Proxigap
