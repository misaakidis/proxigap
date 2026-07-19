/-
Proxigap: the moment-curve additive energy is diagonal-exact (`notes/halasz_w2_proof.md`).

The fixed-`w` list-challenge closure (`notes/halasz_w2_proof.md §6`) rests on a
single arithmetic fact: the 4th-order additive energy of the moment curve on the
smooth domain has *no* excess beyond the diagonal.  Concretely, for a finite set
`G` in a field of characteristic ≠ 2, the number of solutions of the joint system

    a + b = c + d,     a² + b² = c² + d²        (a, b, c, d ∈ G)

is exactly `2·|G|² − |G|` — the diagonal count `{a,b} = {c,d}`, with **no**
accidental solutions.  For `G = μ_s` this is `R_2 = 2s² − s`, the load-bearing
input to `ρ_tilt ≤ 32/s²` and hence to `Λ_max ≤ poly(s)·max(1, A)` at fixed `w`.

The mechanism is elementary and `char ≠ 2`: two power sums pin two points.
Standard axioms; import-light (`Proxigap.Basic`).
-/
import Proxigap.Basic

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

omit [DecidableEq F] in
/-- **Two power sums determine two points** (`char ≠ 2`).  The joint system
`a+b=c+d ∧ a²+b²=c²+d²` holds iff `(c,d)` is `(a,b)` or its swap `(b,a)`. -/
lemma powerSum2_iff {a b c d : F} (h2 : (2 : F) ≠ 0) :
    (a + b = c + d ∧ a ^ 2 + b ^ 2 = c ^ 2 + d ^ 2) ↔
      ((c = a ∧ d = b) ∨ (c = b ∧ d = a)) := by
  constructor
  · rintro ⟨h1, hq⟩
    -- `2ab = (a+b)² − (a²+b²) = (c+d)² − (c²+d²) = 2cd`, so `ab = cd`.
    have hab : a * b = c * d := by
      have h : 2 * (a * b) = 2 * (c * d) := by linear_combination (a + b + c + d) * h1 - hq
      exact mul_left_cancel₀ h2 h
    -- `(c−a)(c−b) = c² − (a+b)c + ab = c² − (c+d)c + cd = 0`.
    have hz : (c - a) * (c - b) = 0 := by linear_combination (-c) * h1 + hab
    rcases mul_eq_zero.mp hz with hca | hcb
    · exact Or.inl ⟨by linear_combination hca, by linear_combination -h1 - hca⟩
    · exact Or.inr ⟨by linear_combination hcb, by linear_combination -h1 - hcb⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> exact ⟨by ring, by ring⟩

/-- For fixed `a, b ∈ G`, the `(c,d) ∈ G²` matching both power sums are exactly
`{(a,b), (b,a)}`: a `1`- or `2`-element fiber. -/
lemma inner_filter_card (G : Finset F) (h2 : (2 : F) ≠ 0) {a b : F}
    (ha : a ∈ G) (hb : b ∈ G) :
    ((G ×ˢ G).filter
      (fun q : F × F => a + b = q.1 + q.2 ∧ a ^ 2 + b ^ 2 = q.1 ^ 2 + q.2 ^ 2)).card
      = if a = b then 1 else 2 := by
  have hset : (G ×ˢ G).filter
      (fun q : F × F => a + b = q.1 + q.2 ∧ a ^ 2 + b ^ 2 = q.1 ^ 2 + q.2 ^ 2)
      = {(a, b), (b, a)} := by
    ext ⟨c, d⟩
    simp only [mem_filter, mem_product, mem_insert, mem_singleton, Prod.mk.injEq]
    constructor
    · rintro ⟨_, hcond⟩
      exact (powerSum2_iff h2).mp hcond
    · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
      · exact ⟨⟨ha, hb⟩, by ring, by ring⟩
      · exact ⟨⟨hb, ha⟩, by ring, by ring⟩
  rw [hset]
  by_cases hab : a = b
  · subst hab; simp
  · have hne : (a, b) ≠ (b, a) := fun h => hab ((Prod.mk.injEq _ _ _ _).mp h).1
    rw [Finset.card_pair hne, if_neg hab]

/-- The **moment-curve additive energy** of `G`: the number of `(a,b,c,d) ∈ G⁴`
with `a+b=c+d` and `a²+b²=c²+d²` (`= (1/p²)∑_ξ |∑_{x∈G} e_p(ξ·(x,x²))|⁴`). -/
def momentEnergy2 (G : Finset F) : ℕ :=
  (((G ×ˢ G) ×ˢ (G ×ˢ G)).filter
    (fun x : (F × F) × (F × F) =>
      x.1.1 + x.1.2 = x.2.1 + x.2.2 ∧
      x.1.1 ^ 2 + x.1.2 ^ 2 = x.2.1 ^ 2 + x.2.2 ^ 2)).card

/-- **Diagonal-exactness (`R_2 = 2s² − s`).** In a field of characteristic ≠ 2,
the moment-curve additive energy of a finite set `G` is exactly `2·|G|² − |G|` —
its diagonal, with no accidental excess.  This is the arithmetic core certifying
the fixed-`w` list-challenge bound of `notes/halasz_w2_proof.md`. -/
theorem momentEnergy2_eq (G : Finset F) (h2 : (2 : F) ≠ 0) :
    momentEnergy2 G = 2 * G.card ^ 2 - G.card := by
  -- Fiber-count: energy = ∑_{(a,b)∈G²} #{(c,d) : both power sums match}.
  have key : momentEnergy2 G = ∑ p ∈ G ×ˢ G, (if p.1 = p.2 then (1 : ℕ) else 2) := by
    unfold momentEnergy2
    rw [Finset.card_filter, Finset.sum_product]
    apply Finset.sum_congr rfl
    intro p hp
    rw [← Finset.card_filter]
    exact inner_filter_card G h2 (mem_product.mp hp).1 (mem_product.mp hp).2
  rw [key]
  -- Evaluate the sum: 2 on each pair, minus 1 back on the diagonal.
  have hdiag : ((G ×ˢ G).filter (fun p : F × F => p.1 = p.2)).card = G.card := by
    have himg : (G ×ˢ G).filter (fun p : F × F => p.1 = p.2) = G.image (fun a => (a, a)) := by
      ext ⟨a, b⟩
      simp only [mem_filter, mem_product, mem_image, Prod.mk.injEq]
      constructor
      · rintro ⟨⟨ha, _⟩, rfl⟩; exact ⟨a, ha, rfl, rfl⟩
      · rintro ⟨c, hc, rfl, rfl⟩; exact ⟨⟨hc, hc⟩, rfl⟩
    rw [himg, Finset.card_image_of_injective _ (fun _ _ h => congrArg Prod.fst h)]
  have hconst : ∑ _p ∈ G ×ˢ G, (2 : ℕ) = 2 * G.card ^ 2 := by
    rw [Finset.sum_const, Finset.card_product, smul_eq_mul]; ring
  have hind : ∑ p ∈ G ×ˢ G, (if p.1 = p.2 then (1 : ℕ) else 0) = G.card := by
    rw [Finset.sum_boole]; exact hdiag
  have hsplit : (∑ p ∈ G ×ˢ G, (if p.1 = p.2 then (1 : ℕ) else 2))
              + (∑ p ∈ G ×ˢ G, (if p.1 = p.2 then (1 : ℕ) else 0))
              = ∑ _p ∈ G ×ˢ G, (2 : ℕ) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro p _; split <;> rfl
  rw [hconst, hind] at hsplit
  omega

/-- The load-bearing consequence in the form the tilted-Halász level-set estimate
`#{ξ : |P(ξ)| ≥ τ} ≤ p²·R_2/τ⁴` consumes: the moment-curve energy is `≤ 2|G|²`,
with **no accidental excess** over the diagonal. -/
theorem momentEnergy2_le (G : Finset F) (h2 : (2 : F) ≠ 0) :
    momentEnergy2 G ≤ 2 * G.card ^ 2 := by
  rw [momentEnergy2_eq G h2]; omega

/-- Specialization to the smooth-domain field `ZMod p` (`p` prime, `p ≠ 2`): for
any `G ⊆ 𝔽_p` — in particular the smooth domain `G = μ_s` — the moment-curve
additive energy is exactly `2|G|² − |G|`, i.e. `R_2 = 2s² − s`.  A per-field,
machine-checked certificate of the diagonal-exactness underlying the fixed-`w`
list-challenge bound. -/
theorem momentEnergy2_zmod {p : ℕ} [Fact p.Prime] (hp : p ≠ 2) (G : Finset (ZMod p)) :
    momentEnergy2 G = 2 * G.card ^ 2 - G.card := by
  refine momentEnergy2_eq G ?_
  intro h
  have h' : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  exact hp ((Nat.prime_dvd_prime_iff_eq Fact.out Nat.prime_two).mp h')

end Proxigap
