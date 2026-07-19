/-
Proxigap: the diagonal-exact moment-curve energy `R₂ = 2s² − s`.

The recent "swap the assembler" result (`notes/halasz_w2_proof.md`, commits
`5d098d4`/`071bed9`) proves the `w = 2` list kernel is `poly·annealed` via tilted
Halász, and states that its **only arithmetic input** is the 4th-order moment-curve
energy on the subgroup being diagonal-exact:

  `R₂(G) = #{ (a,b,c,d) ∈ G⁴ : a+b=c+d ∧ a²+b²=c²+d² } = 2|G|² − |G|`,

for any finite `G` in a field of characteristic ≠ 2 — "two power sums determine two
points." This module machine-checks that identity (the note's
`experiments/verify_halasz_w2_bound.py` verified it numerically only).

* `moment_pair_iff` — the mathematical heart: `a+b=c+d ∧ a²+b²=c²+d² ↔
  (c=a ∧ d=b) ∨ (c=b ∧ d=a)` (char ≠ 2). Pure field algebra.
* `card_momentPairs` — `#momentPairs G = 2·|G|² − |G|`, via
  `momentPairs G = diagPairs G ∪ swapPairs G` and inclusion–exclusion.

The analytic layer-cake / tilted-Halász assembler around this identity is genuine
real analysis (cos, exp, Markov) and is left in the note, not Lean; this is the
load-bearing arithmetic fact it rests on.

The **general-`w`** version — "`w` power sums determine `w` points", i.e. the
qualitative diagonal-exactness of `R_w` at every fixed `w` that makes the
tilted-Halász bound `w`-uniform — is machine-checked separately in
`Proxigap/PowerSumRigidity.lean` (`psum_determines_multiset`, char `0` or `> w`,
via mathlib's Newton identities + Vieta).  `card_momentPairs` here is the sharper
*count* in the `w = 2` case.

Standard axioms only.  Import-light (`Proxigap.Basic`); not wired into the root.
-/
import Proxigap.Basic

set_option linter.unusedSectionVars false

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- The moment-curve 4th-order energy set: pairs of pairs `((a,b),(c,d))` in
`(G×G)²` whose first two power sums agree. -/
def momentPairs (G : Finset F) : Finset ((F × F) × (F × F)) :=
  ((G ×ˢ G) ×ˢ (G ×ˢ G)).filter
    (fun p => p.1.1 + p.1.2 = p.2.1 + p.2.2 ∧ p.1.1 ^ 2 + p.1.2 ^ 2 = p.2.1 ^ 2 + p.2.2 ^ 2)

/-- The diagonal `{((a,b),(a,b))}`. -/
def diagPairs (G : Finset F) : Finset ((F × F) × (F × F)) :=
  (G ×ˢ G).image (fun x => (x, x))

/-- The swapped diagonal `{((a,b),(b,a))}`. -/
def swapPairs (G : Finset F) : Finset ((F × F) × (F × F)) :=
  (G ×ˢ G).image (fun x => (x, (x.2, x.1)))

/-- **Two power sums determine two points** (char ≠ 2): matching the sum and the
sum of squares forces the multiset to match. -/
theorem moment_pair_iff (h2 : (2 : F) ≠ 0) (a b c d : F) :
    (a + b = c + d ∧ a ^ 2 + b ^ 2 = c ^ 2 + d ^ 2)
      ↔ ((c = a ∧ d = b) ∨ (c = b ∧ d = a)) := by
  constructor
  · rintro ⟨hs, hsq⟩
    have h2ab : (2 : F) * (a * b) = 2 * (c * d) := by
      linear_combination (a + b + c + d) * hs - hsq
    have hab : a * b = c * d := mul_left_cancel₀ h2 h2ab
    have hroot : (c - a) * (c - b) = 0 := by linear_combination (-c) * hs + hab
    rcases mul_eq_zero.mp hroot with h | h
    · have hca : c = a := by linear_combination h
      exact Or.inl ⟨hca, by linear_combination -hs - hca⟩
    · have hcb : c = b := by linear_combination h
      exact Or.inr ⟨hcb, by linear_combination -hs - hcb⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> refine ⟨?_, ?_⟩ <;> ring

/-- Membership in `momentPairs`, on an explicit quadruple. -/
theorem mem_momentPairs' {G : Finset F} {a b c d : F} :
    ((a, b), (c, d)) ∈ momentPairs G ↔
      ((a ∈ G ∧ b ∈ G) ∧ (c ∈ G ∧ d ∈ G)) ∧
        (a + b = c + d ∧ a ^ 2 + b ^ 2 = c ^ 2 + d ^ 2) := by
  unfold momentPairs
  rw [mem_filter, mem_product, mem_product, mem_product]

/-- Membership in `diagPairs`, on an explicit quadruple. -/
theorem mem_diagPairs' {G : Finset F} {a b c d : F} :
    ((a, b), (c, d)) ∈ diagPairs G ↔ (a ∈ G ∧ b ∈ G) ∧ (c = a ∧ d = b) := by
  unfold diagPairs
  rw [mem_image]
  constructor
  · rintro ⟨⟨x, y⟩, hxy, he⟩
    rw [mem_product] at hxy
    simp only [Prod.mk.injEq] at he
    obtain ⟨⟨hxa, hyb⟩, hxc, hyd⟩ := he        -- x=a, y=b, x=c, y=d
    have haG : a ∈ G := by rw [← hxa]; exact hxy.1
    have hbG : b ∈ G := by rw [← hyb]; exact hxy.2
    exact ⟨⟨haG, hbG⟩, hxc.symm.trans hxa, hyd.symm.trans hyb⟩
  · rintro ⟨⟨ha, hb⟩, hc, hd⟩
    exact ⟨(a, b), mem_product.mpr ⟨ha, hb⟩, by rw [hc, hd]⟩

/-- Membership in `swapPairs`, on an explicit quadruple. -/
theorem mem_swapPairs' {G : Finset F} {a b c d : F} :
    ((a, b), (c, d)) ∈ swapPairs G ↔ (a ∈ G ∧ b ∈ G) ∧ (c = b ∧ d = a) := by
  unfold swapPairs
  rw [mem_image]
  constructor
  · rintro ⟨⟨x, y⟩, hxy, he⟩
    rw [mem_product] at hxy
    simp only [Prod.mk.injEq] at he
    obtain ⟨⟨hxa, hyb⟩, hyc, hxd⟩ := he        -- x=a, y=b, y=c, x=d
    have haG : a ∈ G := by rw [← hxa]; exact hxy.1
    have hbG : b ∈ G := by rw [← hyb]; exact hxy.2
    exact ⟨⟨haG, hbG⟩, hyc.symm.trans hyb, hxd.symm.trans hxa⟩
  · rintro ⟨⟨ha, hb⟩, hc, hd⟩
    exact ⟨(a, b), mem_product.mpr ⟨ha, hb⟩, by rw [hc, hd]⟩

/-- The energy set splits into the diagonal and the swapped diagonal. -/
theorem momentPairs_eq_union (h2 : (2 : F) ≠ 0) (G : Finset F) :
    momentPairs G = diagPairs G ∪ swapPairs G := by
  ext ⟨⟨a, b⟩, ⟨c, d⟩⟩
  rw [mem_union, mem_momentPairs', mem_diagPairs', mem_swapPairs']
  constructor
  · rintro ⟨⟨⟨ha, hb⟩, _⟩, hpred⟩
    rcases (moment_pair_iff h2 a b c d).mp hpred with hcd | hcd
    · exact Or.inl ⟨⟨ha, hb⟩, hcd⟩
    · exact Or.inr ⟨⟨ha, hb⟩, hcd⟩
  · rintro (⟨⟨ha, hb⟩, hc, hd⟩ | ⟨⟨ha, hb⟩, hc, hd⟩)
    · refine ⟨⟨⟨ha, hb⟩, ?_, ?_⟩, (moment_pair_iff h2 a b c d).mpr (Or.inl ⟨hc, hd⟩)⟩
      · rw [hc]; exact ha
      · rw [hd]; exact hb
    · refine ⟨⟨⟨ha, hb⟩, ?_, ?_⟩, (moment_pair_iff h2 a b c d).mpr (Or.inr ⟨hc, hd⟩)⟩
      · rw [hc]; exact hb
      · rw [hd]; exact ha

theorem card_diagPairs (G : Finset F) : (diagPairs G).card = G.card * G.card := by
  rw [diagPairs, Finset.card_image_of_injective _ (fun x y h => (Prod.ext_iff.mp h).1),
    Finset.card_product]

theorem card_swapPairs (G : Finset F) : (swapPairs G).card = G.card * G.card := by
  rw [swapPairs, Finset.card_image_of_injective _ (fun x y h => (Prod.ext_iff.mp h).1),
    Finset.card_product]

/-- The diagonal and swapped diagonal meet exactly in the "constant" quadruples. -/
theorem diag_inter_swap (G : Finset F) :
    diagPairs G ∩ swapPairs G = G.image (fun a => ((a, a), (a, a))) := by
  ext ⟨⟨a, b⟩, ⟨c, d⟩⟩
  rw [mem_inter, mem_diagPairs', mem_swapPairs', mem_image]
  constructor
  · rintro ⟨⟨⟨ha, _⟩, hc, hd⟩, ⟨_, hc', _⟩⟩
    -- hc : c = a, hd : d = b, hc' : c = b  ⟹  a = b
    have hab : a = b := by rw [← hc, hc']
    refine ⟨a, ha, ?_⟩
    exact Prod.ext (Prod.ext rfl hab) (Prod.ext hc.symm (hab.trans hd.symm))
  · rintro ⟨a', ha', he⟩
    simp only [Prod.mk.injEq] at he
    obtain ⟨⟨ea, eb⟩, ec, ed⟩ := he               -- a'=a, a'=b, a'=c, a'=d
    have haG : a ∈ G := by rw [← ea]; exact ha'
    have hbG : b ∈ G := by rw [← eb]; exact ha'
    exact ⟨⟨⟨haG, hbG⟩, ec.symm.trans ea, ed.symm.trans eb⟩,
      ⟨haG, hbG⟩, ec.symm.trans eb, ed.symm.trans ea⟩

theorem card_diag_inter_swap (G : Finset F) :
    (diagPairs G ∩ swapPairs G).card = G.card := by
  rw [diag_inter_swap,
    Finset.card_image_of_injective _
      (fun x y h => (Prod.ext_iff.mp (Prod.ext_iff.mp h).1).1)]

/-- **The diagonal-exact 4th-order moment-curve energy on a subgroup.**  For any
finite `G` in a field of characteristic ≠ 2,
`#{ (a,b,c,d) ∈ G⁴ : a+b=c+d ∧ a²+b²=c²+d² } = 2|G|² − |G|`.  This is the load-
bearing input (`R₂ = 2s²−s`) of the `w=2` tilted-Halász list bound
(`notes/halasz_w2_proof.md`). -/
theorem card_momentPairs (h2 : (2 : F) ≠ 0) (G : Finset F) :
    (momentPairs G).card = 2 * (G.card * G.card) - G.card := by
  have hs : (momentPairs G).card + G.card = G.card * G.card + G.card * G.card := by
    have hce := Finset.card_union_add_card_inter (diagPairs G) (swapPairs G)
    rw [card_diagPairs, card_swapPairs, card_diag_inter_swap] at hce
    rw [momentPairs_eq_union h2]
    exact hce
  omega

/-- The load-bearing consequence in the form the tilted-Halász level-set estimate
`#{ξ : |P(ξ)| ≥ τ} ≤ p²·R₂/τ⁴` consumes: `R₂(G) ≤ 2|G|²`, with **no accidental
excess** over the diagonal. -/
theorem card_momentPairs_le (h2 : (2 : F) ≠ 0) (G : Finset F) :
    (momentPairs G).card ≤ 2 * (G.card * G.card) := by
  rw [card_momentPairs h2]; omega

/-- Specialization to the smooth-domain field `ZMod p` (`p` prime, `p ≠ 2`): for
any `G ⊆ 𝔽_p` — in particular the smooth domain `G = μ_s` — the moment-curve
energy is exactly `2|G|² − |G|`, i.e. `R₂ = 2s² − s`.  A per-field, machine-checked
certificate of the diagonal-exactness underlying the fixed-`w` list bound. -/
theorem card_momentPairs_zmod {p : ℕ} [Fact p.Prime] (hp : p ≠ 2) (G : Finset (ZMod p)) :
    (momentPairs G).card = 2 * (G.card * G.card) - G.card := by
  refine card_momentPairs ?_ G
  intro h
  have h' : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  exact hp ((Nat.prime_dvd_prime_iff_eq Fact.out Nat.prime_two).mp h')

end Proxigap
