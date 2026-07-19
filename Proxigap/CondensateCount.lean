/-
Proxigap: the counting half of the condensate formula.

`Condensate.lean` proves half (a): a subset invariant under multiplication by an
element of order `> w` has `E_w = 0`, so the condensate sits in the fiber over
`z = 0`.  This module proves half (b) of

    X(0) = C(s/d₀, j/d₀),   d₀ = least divisor of gcd(j,s) exceeding w

namely the **count**: there are exactly `C(s/d, j/d)` such invariant `j`-subsets.

The content is a bijection, isolated here in `card_saturated` in the generality it
actually has:

> If every fiber of `π : α → β` has size `d > 0`, then the `π`-saturated subsets
> of size `j` correspond bijectively to the `(j/d)`-subsets of `β`, via
> `S ↦ π⁻¹(S)`.  Hence there are `C(#β, j/d)` of them, and none unless `d ∣ j`.

`card_invariant_subsets` instantiates this at `π = ` the quotient map
`G → G ⧸ ⟨g⟩` for a finite abelian `G`: the fibers are the `⟨g⟩`-cosets, of size
`d = orderOf g`, and Lagrange gives `#(G ⧸ ⟨g⟩) = #G / d`.  Taking `G = μ_s` and
`g` a primitive `d`-th root of unity reads off `C(s/d, j/d)` literally.

**Scope.**  Together with `Condensate.lean` this gives `X(0) ≥ C(s/d₀, j/d₀)`.
The measurement in `condensate_measurement.md` §1 reports **equality**; upgrading
`≥` to `=` needs the *converse* of half (a) — that μ_d-invariance is the only way
to kill the first `w` power sums.  That converse is proved on paper for `s = 2^v`
in `notes/converse_condensate_2power.md` (single-prime Lam–Leung only, not the
full classification), but is **not** formalized, so `=` is not claimed here.

Standard axioms only.  Not root-wired.
-/
import Proxigap.Rigidity

namespace Proxigap.CondCount

open Finset

variable {α β : Type*} [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β]

/-- `M` is saturated for `π` when it is a union of fibers of `π`. -/
def Saturated (π : α → β) (M : Finset α) : Prop :=
  ∀ x y, π x = π y → x ∈ M → y ∈ M

instance (π : α → β) (M : Finset α) : Decidable (Saturated π M) := by
  unfold Saturated; infer_instance

/-- The saturated set carried by a set `S` of fiber labels: `π⁻¹(S)`. -/
def sat (π : α → β) (S : Finset β) : Finset α := {x | π x ∈ S}

omit [DecidableEq α] [Fintype β] in
@[simp] theorem mem_sat {π : α → β} {S : Finset β} {x : α} :
    x ∈ sat π S ↔ π x ∈ S := by simp [sat]

theorem saturated_sat (π : α → β) (S : Finset β) : Saturated π (sat π S) := by
  intro x y h hx
  rw [mem_sat] at hx ⊢
  rwa [← h]

/-- A saturated set is the saturation of its own label set. -/
theorem eq_sat_image {π : α → β} {M : Finset α} (h : Saturated π M) :
    M = sat π (M.image π) := by
  ext x
  simp only [mem_sat, mem_image]
  constructor
  · exact fun hx => ⟨x, hx, rfl⟩
  · rintro ⟨y, hy, hxy⟩
    exact h y x hxy hy

/-- Saturation multiplies cardinality by the fiber size. -/
theorem card_sat {d : ℕ} {π : α → β} (hd : ∀ b, #{x | π x = b} = d) (S : Finset β) :
    #(sat π S) = d * #S := by
  rw [Finset.card_eq_sum_card_fiberwise (t := S) (f := π) (fun x hx => by simpa using hx)]
  have : ∀ b ∈ S, #{x ∈ sat π S | π x = b} = d := by
    intro b hb
    rw [← hd b]
    congr 1
    ext x
    simp only [mem_filter, mem_sat, mem_univ, true_and]
    exact ⟨fun h => h.2, fun h => ⟨h ▸ hb, h⟩⟩
  rw [Finset.sum_congr rfl this, Finset.sum_const, smul_eq_mul, mul_comm]

theorem sat_injective {d : ℕ} (hd0 : 0 < d) {π : α → β} (hd : ∀ b, #{x | π x = b} = d) :
    Function.Injective (sat π) := by
  have surj : ∀ b : β, ∃ x, π x = b := by
    intro b
    have : ({x | π x = b} : Finset α).Nonempty := by
      rw [← Finset.card_pos, hd b]; exact hd0
    obtain ⟨x, hx⟩ := this
    exact ⟨x, (mem_filter.mp hx).2⟩
  intro S S' h
  ext b
  obtain ⟨x, hx⟩ := surj b
  constructor
  · intro hb
    have hxs : x ∈ sat π S := by rw [mem_sat, hx]; exact hb
    rw [h, mem_sat, hx] at hxs; exact hxs
  · intro hb
    have hxs : x ∈ sat π S' := by rw [mem_sat, hx]; exact hb
    rw [← h, mem_sat, hx] at hxs; exact hxs

/-- **The counting half.**  If every fiber of `π` has size `d > 0` and `d ∣ j`,
the saturated subsets of size `j` are in bijection with the `(j/d)`-subsets of the
label set `β`, so there are exactly `C(#β, j/d)` of them. -/
theorem card_saturated {d j : ℕ} (hd0 : 0 < d) {π : α → β}
    (hd : ∀ b, #{x | π x = b} = d) (hdj : d ∣ j) :
    #{M : Finset α | Saturated π M ∧ #M = j} = (Fintype.card β).choose (j / d) := by
  have himg : ({M : Finset α | Saturated π M ∧ #M = j} : Finset (Finset α))
      = (Finset.powersetCard (j / d) (univ : Finset β)).image (sat π) := by
    ext M
    simp only [mem_filter, mem_univ, true_and, mem_image, Finset.mem_powersetCard]
    constructor
    · rintro ⟨hsat, hcard⟩
      refine ⟨M.image π, ⟨Finset.subset_univ _, ?_⟩, (eq_sat_image hsat).symm⟩
      have hc := card_sat hd (M.image π)
      rw [← eq_sat_image hsat, hcard] at hc
      rw [hc, Nat.mul_div_cancel_left _ hd0]
    · rintro ⟨S, ⟨-, hS⟩, rfl⟩
      exact ⟨saturated_sat π S, by rw [card_sat hd, hS, Nat.mul_div_cancel' hdj]⟩
  rw [himg, Finset.card_image_of_injective _ (sat_injective hd0 hd),
    Finset.card_powersetCard, Finset.card_univ]

/-- If the fiber size does not divide `j`, there are no saturated `j`-subsets. -/
theorem card_saturated_of_not_dvd {d j : ℕ} {π : α → β}
    (hd : ∀ b, #{x | π x = b} = d) (hdj : ¬ d ∣ j) :
    #{M : Finset α | Saturated π M ∧ #M = j} = 0 := by
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  rintro M - ⟨hsat, hcard⟩
  have hc := card_sat hd (M.image π)
  rw [← eq_sat_image hsat, hcard] at hc
  exact hdj ⟨_, hc⟩

/-! ### Instantiation: `μ_d`-invariant subsets of a finite abelian group -/

section Group

open QuotientGroup Subgroup

variable {G : Type*} [CommGroup G] [Fintype G] [DecidableEq G]

/-- Invariance under the single map `x ↦ g*x` upgrades to closure under all of
`⟨g⟩`: in a finite group every `zpow` of `g` is a `pow` of `g`. -/
theorem mul_mem_of_mem_zpowers {M : Finset G} {g : G}
    (hM : M.image (fun x => g * x) = M) {h : G} (hh : h ∈ zpowers g)
    {x : G} (hx : x ∈ M) : h * x ∈ M := by
  have hstep : ∀ y ∈ M, g * y ∈ M := by
    intro y hy; rw [← hM]; exact Finset.mem_image_of_mem _ hy
  have hnat : ∀ n : ℕ, ∀ y ∈ M, g ^ n * y ∈ M := by
    intro n
    induction n with
    | zero => intro y hy; simpa using hy
    | succ k ih =>
        intro y hy
        rw [pow_succ, mul_comm (g ^ k) g, mul_assoc]
        exact hstep _ (ih y hy)
  obtain ⟨n, rfl⟩ := (isOfFinOrder_of_finite g).mem_powers_iff_mem_zpowers.mpr hh
  exact hnat n x hx

/-- Invariance under `x ↦ g*x` is exactly saturation for the quotient by `⟨g⟩`. -/
theorem invariant_iff_saturated {M : Finset G} {g : G} :
    M.image (fun x => g * x) = M ↔
      Saturated (fun x : G => (x : G ⧸ zpowers g)) M := by
  classical
  constructor
  · intro hM x y hxy hx
    have : x⁻¹ * y ∈ zpowers g := QuotientGroup.eq.mp hxy
    have hy := mul_mem_of_mem_zpowers hM this hx
    rwa [mul_comm, ← mul_assoc, mul_inv_cancel, one_mul] at hy
  · intro hsat
    have hsub : M.image (fun x => g * x) ⊆ M := by
      intro y hy
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hy
      refine hsat x (g * x) ?_ hx
      apply QuotientGroup.eq.mpr
      have hgx : x⁻¹ * (g * x) = g := by
        rw [mul_comm g x, ← mul_assoc, inv_mul_cancel, one_mul]
      rw [hgx]
      exact Subgroup.mem_zpowers g
    refine Finset.eq_of_subset_of_card_le hsub ?_
    rw [Finset.card_image_of_injective _ (fun a b h => mul_left_cancel h)]

/-- **The condensate count.**  In a finite abelian group `G`, the subsets of size
`j` invariant under multiplication by `g` number exactly `C(#G / d, j / d)` where
`d = orderOf g`.  With `G = μ_s` and `d ∣ gcd(j, s)` this is `C(s/d, j/d)` — the
count in `condensate_measurement.md` §1. -/
theorem card_invariant_subsets {g : G} {j : ℕ} (hdvd : orderOf g ∣ j) :
    #{M : Finset G | M.image (fun x => g * x) = M ∧ #M = j}
      = (Fintype.card G / orderOf g).choose (j / orderOf g) := by
  classical
  set H := zpowers g with hH
  set π : G → G ⧸ H := fun x => (x : G ⧸ H) with hπ
  -- every fiber of the quotient map is a coset of `H`, of size `orderOf g`
  have hfib : ∀ q : G ⧸ H, #{x | π x = q} = orderOf g := by
    intro q
    have hpre : Nat.card ((QuotientGroup.mk ⁻¹' ({q} : Set (G ⧸ H))) : Set G)
        = Nat.card H * Nat.card ({q} : Set (G ⧸ H)) :=
      QuotientGroup.card_preimage_mk H {q}
    have hq : Nat.card ({q} : Set (G ⧸ H)) = 1 := by simp
    have hHcard : Nat.card H = orderOf g := by rw [hH]; exact Nat.card_zpowers g
    rw [hq, hHcard, mul_one] at hpre
    rw [← hpre]
    simp [Set.preimage, Nat.card_eq_fintype_card, Fintype.card_subtype, hπ]
  -- Lagrange: the number of cosets is `#G / orderOf g`
  have hbase : Fintype.card (G ⧸ H) = Fintype.card G / orderOf g := by
    have hlag : Nat.card G = Nat.card (G ⧸ H) * Nat.card H :=
      Subgroup.card_eq_card_quotient_mul_card_subgroup H
    have hHcard : Nat.card H = orderOf g := by rw [hH]; exact Nat.card_zpowers g
    rw [hHcard] at hlag
    have hpos : 0 < orderOf g := orderOf_pos g
    simp only [Nat.card_eq_fintype_card] at hlag ⊢
    rw [hlag, Nat.mul_div_cancel _ hpos]
  have hset : ({M : Finset G | M.image (fun x => g * x) = M ∧ #M = j} : Finset (Finset G))
      = ({M : Finset G | Saturated π M ∧ #M = j} : Finset (Finset G)) := by
    refine Finset.filter_congr fun M _ => ?_
    rw [invariant_iff_saturated]
  rw [hset, card_saturated (orderOf_pos g) hfib hdvd, hbase]

end Group

end Proxigap.CondCount
