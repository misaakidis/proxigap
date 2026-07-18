/-
Proxigap: list-decoding counterexamples ⇒ MCA lower bounds (GYXK26).

Reference formalization of the Reed–Solomon *append* special case of
Gao–Yang–Xu–Kan, *List-Decoding Counterexamples Yield Lower Bounds on
Mutual Correlated Agreement Error*, arXiv:2607.10572.

**Idea.**  Given a received word `y` on domain `S` with nearby degree-`<k`
polynomials, append a fresh point `x₀ ∉ S` and form the line

* `π₀` = `y` on `S`, `0` at `x₀`
* `π₁` = `0` on `S`, `1` at `x₀`  (a spike on the new coordinate)

Each distinct value `α = P(x₀)` makes `π₀ + α·π₁` agree with `P` on a large
set that the pair `(π₀, π₁)` cannot jointly explain — an ABF Def 4.3 /
`mcaBadFrac` witness, discharged through `le_mcaBadFrac`.

**Proved here.**

* Append construction + `mcaErrorGE_of_rs_append` (fixed `x₀`).
* Collision averaging `exists_eval_spread` (GYXK Cor. 2, rational form).
* Composition `mcaErrorGE_of_rs_append_spread` (fresh `x₀` meeting the
  averaging bound ⇒ GYXK MCA error).
* Same-length puncture-and-append `exists_mcaErrorGE_of_rs_puncture_append`
  (GYXK Lemma 3 / Cor. 2): keep `n`, change ≤1 evaluation point.

**Prize caveat.**  Neither version pins `ε_mca` for a *fixed* smooth domain
without an extra rigidity step; the construction may move one coordinate.
-/
import Proxigap.Agreement
import Proxigap.Bracket

set_option linter.unusedSectionVars false
set_option linter.unusedVariables false

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### Append construction (GYXK §1.2 / Lemma 2, RS specialization) -/

/-- Extend a word on `S` by the value `0` at a fresh point `x₀`. -/
noncomputable def gyxkExtend (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) : ↥(insert x0 S) → F :=
  fun z =>
    if h : (z : F) = x0 then 0
    else y ⟨z.1, (mem_insert.mp z.2).resolve_left h⟩

/-- Spike word: `1` at `x₀`, `0` on `S`. -/
noncomputable def gyxkSpike (S : Finset F) (x0 : F) (_hx0 : x0 ∉ S) :
    ↥(insert x0 S) → F :=
  fun z => if (z : F) = x0 then 1 else 0

/-- Evaluation of a polynomial as an `S`-indexed word. -/
noncomputable def polyWord (S : Finset F) (p : Polynomial F) : ↥S → F :=
  fun z => p.eval (z : F)

lemma gyxkExtend_of_mem (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (z : ↥(insert x0 S)) (hz : (z : F) ∈ S) :
    gyxkExtend S x0 hx0 y z = y ⟨z, hz⟩ := by
  unfold gyxkExtend
  split_ifs with h
  · exact (hx0 (h ▸ hz)).elim
  · rfl

lemma gyxkExtend_at_x0 (S : Finset F) (x0 : F) (hx0 : x0 ∉ S) (y : ↥S → F) :
    gyxkExtend S x0 hx0 y ⟨x0, mem_insert_self x0 S⟩ = 0 := by
  simp [gyxkExtend]

lemma gyxkSpike_of_mem (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (z : ↥(insert x0 S)) (hz : (z : F) ∈ S) :
    gyxkSpike S x0 hx0 z = 0 := by
  unfold gyxkSpike
  split_ifs with h
  · exact (hx0 (h ▸ hz)).elim
  · rfl

lemma gyxkSpike_at_x0 (S : Finset F) (x0 : F) (hx0 : x0 ∉ S) :
    gyxkSpike S x0 hx0 ⟨x0, mem_insert_self x0 S⟩ = 1 := by
  simp [gyxkSpike]

lemma gyxk_combo_of_mem (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (α : F) (z : ↥(insert x0 S)) (hz : (z : F) ∈ S) :
    (gyxkExtend S x0 hx0 y + α • gyxkSpike S x0 hx0) z = y ⟨z, hz⟩ := by
  simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    gyxkExtend_of_mem S x0 hx0 y z hz, gyxkSpike_of_mem S x0 hx0 z hz]

lemma gyxk_combo_at_x0 (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (α : F) :
    (gyxkExtend S x0 hx0 y + α • gyxkSpike S x0 hx0)
      ⟨x0, mem_insert_self x0 S⟩ = α := by
  simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    gyxkExtend_at_x0, gyxkSpike_at_x0]

/-- Agreement locus of `y` with a polynomial on `S`. -/
noncomputable def agreeLocus (S : Finset F) (y : ↥S → F) (p : Polynomial F) :
    Finset ↥S :=
  univ.filter fun z : ↥S => y z = p.eval (z : F)

lemma polyWord_mem_RSCode (S : Finset F) (k : ℕ) (p : Polynomial F)
    (hp : p.degree < (k : WithBot ℕ)) :
    polyWord S p ∈ RSCode F S k :=
  ⟨p, hp, fun _ => rfl⟩

/-- Lift a point of `S` into `insert x₀ S`. -/
def liftInsert (S : Finset F) (x0 : F) (z : ↥S) : ↥(insert x0 S) :=
  ⟨(z : F), mem_insert_of_mem z.2⟩

lemma liftInsert_inj (S : Finset F) (x0 : F) :
    Function.Injective (liftInsert S x0) := by
  intro a b h
  cases a; cases b
  exact Subtype.ext (Subtype.mk.inj h)

/-- Enlarged agreement set `A ∪ {x₀}` inside `insert x₀ S`. -/
noncomputable def enlargeAgree (S : Finset F) (x0 : F) (A : Finset ↥S) :
    Finset ↥(insert x0 S) :=
  insert ⟨x0, mem_insert_self x0 S⟩ (A.image (liftInsert S x0))

lemma enlargeAgree_card (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (A : Finset ↥S) :
    (enlargeAgree S x0 A).card = A.card + 1 := by
  classical
  unfold enlargeAgree
  have hnin : (⟨x0, mem_insert_self x0 S⟩ : ↥(insert x0 S)) ∉
      A.image (liftInsert S x0) := by
    intro h
    obtain ⟨z, _, hz⟩ := mem_image.mp h
    have : (z : F) = x0 := Subtype.mk.inj hz
    exact hx0 (this ▸ z.2)
  rw [card_insert_of_notMem hnin, card_image_of_injective _ (liftInsert_inj S x0)]

/-! ### Local MCA witness for one list polynomial -/

/-- On `A ∪ {x₀}`, the combination at `α = p.eval x₀` agrees with the
extended Reed–Solomon codeword of `p`. -/
theorem gyxk_agreesOn_enlarge (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (k : ℕ) (p : Polynomial F)
    (hp : p.degree < (k : WithBot ℕ))
    (A : Finset ↥S) (hA : ∀ z ∈ A, y z = p.eval (z : F)) :
    AgreesOn (RSCode F (insert x0 S) k) (enlargeAgree S x0 A)
      (gyxkExtend S x0 hx0 y + (p.eval x0) • gyxkSpike S x0 hx0) := by
  refine ⟨polyWord (insert x0 S) p, polyWord_mem_RSCode _ k p hp, ?_⟩
  intro z hz
  rw [enlargeAgree, mem_insert] at hz
  rcases hz with hz0 | hzA
  · subst hz0
    have h := gyxk_combo_at_x0 S x0 hx0 y (p.eval x0)
    simpa [polyWord] using h
  · obtain ⟨zS, hzS, rfl⟩ := mem_image.mp hzA
    have h := gyxk_combo_of_mem S x0 hx0 y (p.eval x0) (liftInsert S x0 zS) zS.2
    -- h : combo (lift zS) = y ⟨↑(lift zS), zS.2⟩, and that subtype = zS
    have hzEq : (⟨(liftInsert S x0 zS : F), zS.2⟩ : ↥S) = zS := Subtype.ext rfl
    rw [h, hzEq, hA zS hzS]
    rfl

/-- The spike prevents correlated agreement of `(π₀, π₁)` on any set that
contains `x₀` and at least `k` points of `S`. -/
theorem gyxk_not_pairAgreesOn_of_large (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (k : ℕ) (_hk : 0 < k)
    (A : Finset ↥S) (hAk : k ≤ A.card) :
    ¬ PairAgreesOn (RSCode F (insert x0 S) k) (enlargeAgree S x0 A)
      (gyxkExtend S x0 hx0 y) (gyxkSpike S x0 hx0) := by
  rintro ⟨_c0, _hc0, c1, hc1, hagree⟩
  obtain ⟨p1, hp1deg, hp1⟩ := hc1
  have hroot : ∀ z ∈ A, p1.eval (z : F) = 0 := by
    intro z hz
    have hzS : liftInsert S x0 z ∈ enlargeAgree S x0 A := by
      rw [enlargeAgree, mem_insert]
      exact Or.inr (mem_image_of_mem _ hz)
    have hπ := (hagree _ hzS).2  -- π₁ = c₁
    have hπ1 : gyxkSpike S x0 hx0 (liftInsert S x0 z) = 0 :=
      gyxkSpike_of_mem S x0 hx0 _ z.2
    have : c1 (liftInsert S x0 z) = 0 := by rw [← hπ, hπ1]
    simpa [liftInsert, hp1] using this
  have hx1 : p1.eval x0 = 1 := by
    have hz0 : (⟨x0, mem_insert_self x0 S⟩ : ↥(insert x0 S)) ∈
        enlargeAgree S x0 A := by
      rw [enlargeAgree, mem_insert]; exact Or.inl rfl
    have hπ := (hagree _ hz0).2
    have hπ1 : gyxkSpike S x0 hx0 ⟨x0, mem_insert_self x0 S⟩ = 1 :=
      gyxkSpike_at_x0 S x0 hx0
    have : c1 ⟨x0, mem_insert_self x0 S⟩ = 1 := by rw [← hπ, hπ1]
    simpa [hp1] using this
  have hp1ne : p1 ≠ 0 := fun h => by simp [h] at hx1
  have himage : (A.image fun z : ↥S => (z : F)).card = A.card :=
    card_image_of_injective _ Subtype.coe_injective
  have hle : (A.image fun z : ↥S => (z : F)).card ≤ p1.roots.toFinset.card := by
    refine card_le_card_of_injOn id ?_ (fun _ _ _ _ h => h)
    intro x hx
    obtain ⟨z, hzA, rfl⟩ := mem_image.mp hx
    exact Multiset.mem_toFinset.mpr (mem_roots'.mpr ⟨hp1ne, hroot z hzA⟩)
  have hroots : (A.image fun z : ↥S => (z : F)).card ≤ p1.natDegree :=
    (le_trans hle (Multiset.toFinset_card_le _)).trans (card_roots' p1)
  have hdeg : p1.natDegree < k := (natDegree_lt_iff_degree_lt hp1ne).mpr hp1deg
  omega

/-! ### From distinct evals at `x₀` to `MCAErrorGE` -/

/-- **Append-only MCA attack (fixed `x₀`).**  If `Ps` is a set of degree-`<k`
polynomials each agreeing with `y` on a locus of size ≥ `max(k, ⌈(1−p)·|S|⌉)`,
and their evaluations at a fresh `x₀` take `t` distinct values, then the
extended Reed–Solomon code on `insert x₀ S` satisfies

`ε_mca(C', p·|S|/(|S|+1)) ≥ t/|F|`.

The hypothesis `|A| ≥ k` is the Lean stand-in for the paper’s `p < Δ`
(MDS) regime that makes the spike block pair-CA. -/
theorem mcaErrorGE_of_rs_append (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (k : ℕ) (hk : 0 < k) (p : ℚ) (Ps : Finset (Polynomial F))
    (hdeg : ∀ q ∈ Ps, q.degree < (k : WithBot ℕ))
    (hagree : ∀ q ∈ Ps,
      (1 - p) * (S.card : ℚ) ≤ ((agreeLocus S y q).card : ℚ))
    (hlarge : ∀ q ∈ Ps, k ≤ (agreeLocus S y q).card) :
    let S' := insert x0 S
    let δ : ℚ := p * (S.card : ℚ) / (S.card + 1 : ℚ)
    let T := Ps.image fun q => q.eval x0
    MCAErrorGE (RSCode F S' k) δ ((T.card : ℚ) / (Fintype.card F : ℚ)) := by
  intro S' δ T
  classical
  set π0 := gyxkExtend S x0 hx0 y
  set π1 := gyxkSpike S x0 hx0
  refine ⟨π0, π1, ?_⟩
  have hbad : ∀ α ∈ T, ∃ Senl : Finset ↥S',
      (1 - δ) * (Fintype.card ↥S' : ℚ) ≤ (Senl.card : ℚ) ∧
      AgreesOn (RSCode F S' k) Senl (π0 + α • π1) ∧
      ¬ PairAgreesOn (RSCode F S' k) Senl π0 π1 := by
    intro α hα
    obtain ⟨q, hqPs, rfl⟩ := mem_image.mp hα
    set A := agreeLocus S y q
    have hA : ∀ z ∈ A, y z = q.eval (z : F) := fun z hz =>
      (mem_filter.mp hz).2
    set Senl := enlargeAgree S x0 A
    refine ⟨Senl, ?_, ?_, ?_⟩
    · have hSenl : Senl.card = A.card + 1 := enlargeAgree_card S x0 hx0 A
      have hScard : (S'.card : ℚ) = (S.card : ℚ) + 1 := by
        rw [card_insert_of_notMem hx0]; norm_cast
      have hFcard : (Fintype.card ↥S' : ℚ) = (S'.card : ℚ) := by
        exact_mod_cast Fintype.card_coe S'
      have hAsize := hagree q hqPs
      have hδid : (1 - δ) * ((S.card : ℚ) + 1) =
          (1 - p) * (S.card : ℚ) + 1 := by
        have hn1 : (S.card : ℚ) + 1 ≠ 0 := by positivity
        unfold δ
        field_simp [hn1]
        ring
      calc (1 - δ) * (Fintype.card ↥S' : ℚ)
          = (1 - δ) * ((S.card : ℚ) + 1) := by rw [hFcard, hScard]
        _ = (1 - p) * (S.card : ℚ) + 1 := hδid
        _ ≤ (A.card : ℚ) + 1 := by linarith
        _ = (Senl.card : ℚ) := by rw [hSenl]; norm_cast
    · simpa [π0, π1, Senl] using
        gyxk_agreesOn_enlarge S x0 hx0 y k q (hdeg q hqPs) A hA
    · simpa [π0, π1, Senl] using
        gyxk_not_pairAgreesOn_of_large S x0 hx0 y k hk A (hlarge q hqPs)
  exact le_mcaBadFrac (RSCode F S' k) δ π0 π1 T hbad

/-- Convenience form when evaluations at `x₀` are pairwise distinct. -/
theorem mcaErrorGE_of_rs_append_card (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (k : ℕ) (hk : 0 < k) (p : ℚ) (Ps : Finset (Polynomial F))
    (hdeg : ∀ q ∈ Ps, q.degree < (k : WithBot ℕ))
    (hagree : ∀ q ∈ Ps,
      (1 - p) * (S.card : ℚ) ≤ ((agreeLocus S y q).card : ℚ))
    (hlarge : ∀ q ∈ Ps, k ≤ (agreeLocus S y q).card)
    (hspread : (Ps.image fun q => q.eval x0).card = Ps.card) :
    let S' := insert x0 S
    let δ : ℚ := p * (S.card : ℚ) / (S.card + 1 : ℚ)
    MCAErrorGE (RSCode F S' k) δ
      ((Ps.card : ℚ) / (Fintype.card F : ℚ)) := by
  intro S' δ
  have h := mcaErrorGE_of_rs_append S x0 hx0 y k hk p Ps hdeg hagree hlarge
  simpa [hspread] using h

/-! ### Collision averaging (GYXK Cor. 2 / Lemma 1 for RS) -/

/-- Distinct degree-`<k` polynomials agree at ≤ `k−1` field elements. -/
lemma eval_eq_card_le (k : ℕ) (p p' : Polynomial F)
    (hp : p.degree < (k : WithBot ℕ)) (hp' : p'.degree < (k : WithBot ℕ))
    (hne : p ≠ p') :
    (univ.filter fun x : F => p.eval x = p'.eval x).card ≤ k - 1 := by
  set q := p - p'
  have hq0 : q ≠ 0 := sub_ne_zero.mpr hne
  have hqd : q.degree < (k : WithBot ℕ) :=
    lt_of_le_of_lt (degree_sub_le p p') (max_lt hp hp')
  have hqnd : q.natDegree < k := (natDegree_lt_iff_degree_lt hq0).mpr hqd
  have hroot : ∀ x : F, p.eval x = p'.eval x → q.eval x = 0 := by
    intro x hx; simp [q, hx]
  calc (univ.filter fun x : F => p.eval x = p'.eval x).card
      ≤ q.roots.toFinset.card :=
        card_le_card_of_injOn id
          (fun x hx => Multiset.mem_toFinset.mpr
            (mem_roots'.mpr ⟨hq0, hroot x (mem_filter.mp hx).2⟩))
          (fun _ _ _ _ h => h)
    _ ≤ q.natDegree :=
        (le_trans (Multiset.toFinset_card_le _) (card_roots' q))
    _ ≤ k - 1 := by omega

/-- Ordered-pair collision count at `x`. -/
noncomputable def evalCollisions (Ps : Finset (Polynomial F)) (x : F) : ℕ :=
  (Ps.offDiag.filter fun pq => pq.1.eval x = pq.2.eval x).card

lemma sum_evalCollisions_le (k : ℕ) (Ps : Finset (Polynomial F))
    (hdeg : ∀ p ∈ Ps, p.degree < (k : WithBot ℕ)) :
    ∑ x : F, evalCollisions Ps x ≤ Ps.card * (Ps.card - 1) * (k - 1) := by
  classical
  have hpair : ∀ pq ∈ Ps.offDiag,
      (univ.filter fun x : F => pq.1.eval x = pq.2.eval x).card ≤ k - 1 := by
    intro pq hpq
    obtain ⟨hp1, hp2, hne⟩ := mem_offDiag.mp hpq
    exact eval_eq_card_le k pq.1 pq.2 (hdeg _ hp1) (hdeg _ hp2) hne
  have hswap :
      ∑ x : F, evalCollisions Ps x =
        ∑ pq ∈ Ps.offDiag,
          (univ.filter fun x : F => pq.1.eval x = pq.2.eval x).card := by
    unfold evalCollisions
    simp_rw [card_filter]
    rw [sum_comm]
  have hoff : Ps.offDiag.card = Ps.card * (Ps.card - 1) := by
    have h := offDiag_card (s := Ps)
    rw [h, ← Nat.mul_sub_one]
  rw [hswap]
  calc ∑ pq ∈ Ps.offDiag,
        (univ.filter fun x : F => pq.1.eval x = pq.2.eval x).card
      ≤ ∑ pq ∈ Ps.offDiag, (k - 1) :=
        sum_le_sum fun pq hpq => hpair pq hpq
    _ = Ps.offDiag.card * (k - 1) := by simp [sum_const]
    _ = Ps.card * (Ps.card - 1) * (k - 1) := by rw [hoff]

/-- There is a field element whose ordered collision count is at most average. -/
lemma exists_evalCollisions_le_avg (Ps : Finset (Polynomial F)) :
    ∃ x : F, evalCollisions Ps x * Fintype.card F ≤ ∑ y : F, evalCollisions Ps y := by
  classical
  set q := Fintype.card F
  set s := ∑ y : F, evalCollisions Ps y
  by_contra h
  push Not at h
  have hlt : ∑ _x : F, s < ∑ x : F, evalCollisions Ps x * q := by
    refine sum_lt_sum (fun x _ => (h x).le) ?_
    exact ⟨Classical.arbitrary F, mem_univ _, h _⟩
  have hL : ∑ _x : F, s = q * s := by
    simp [sum_const, card_univ, q, s]
  have hR : ∑ x : F, evalCollisions Ps x * q = s * q := by
    simp [← sum_mul, s]
  rw [hL, hR, mul_comm s q] at hlt
  exact (lt_irrefl _ hlt)

/-- Cauchy multiplicity bound: `m² ≤ r · (m + ordered_collisions)`. -/
lemma image_card_sq_le (Ps : Finset (Polynomial F)) (x : F) :
    (Ps.card : ℚ) ^ 2
      ≤ ((Ps.image fun p => p.eval x).card : ℚ)
          * ((Ps.card : ℚ) + (evalCollisions Ps x : ℚ)) := by
  classical
  set T := Ps.image fun p => p.eval x with hT
  set m := Ps.card
  set r := T.card
  let b : F → ℕ := fun α => (Ps.filter fun p => p.eval x = α).card
  have hsum_b : ∑ α ∈ T, b α = m := by
    change ∑ α ∈ T, (Ps.filter fun p => p.eval x = α).card = Ps.card
    exact (card_eq_sum_card_fiberwise
      (f := fun p : Polynomial F => p.eval x)
      (fun p hp => mem_image_of_mem (fun p => p.eval x) hp)).symm
  have hcoll : (∑ α ∈ T, b α * (b α - 1) : ℕ) = evalCollisions Ps x := by
    unfold evalCollisions
    have hpart :
        Ps.offDiag.filter (fun pq => pq.1.eval x = pq.2.eval x) =
          T.biUnion fun α => (Ps.filter fun p => p.eval x = α).offDiag := by
      ext pq
      constructor
      · intro hpq
        obtain ⟨hoff, heq⟩ := mem_filter.mp hpq
        obtain ⟨hp1, hp2, hne⟩ := mem_offDiag.mp hoff
        refine mem_biUnion.mpr ⟨pq.1.eval x, mem_image_of_mem _ hp1, ?_⟩
        exact mem_offDiag.mpr ⟨mem_filter.mpr ⟨hp1, rfl⟩,
          mem_filter.mpr ⟨hp2, heq ▸ rfl⟩, hne⟩
      · intro hpq
        obtain ⟨α, _, hoff⟩ := mem_biUnion.mp hpq
        obtain ⟨hp1, hp2, hne⟩ := mem_offDiag.mp hoff
        obtain ⟨hp1s, hp1e⟩ := mem_filter.mp hp1
        obtain ⟨hp2s, hp2e⟩ := mem_filter.mp hp2
        exact mem_filter.mpr ⟨mem_offDiag.mpr ⟨hp1s, hp2s, hne⟩,
          by rw [hp1e, hp2e]⟩
    rw [hpart, card_biUnion]
    · refine sum_congr rfl fun α _ => ?_
      -- #fiber.offDiag = #(fiber)*(#(fiber)-1)
      simp only [b]
      have h := offDiag_card (s := Ps.filter fun p => p.eval x = α)
      rw [h, ← Nat.mul_sub_one]
    · intro α _ β _ hne
      refine disjoint_left.mpr ?_
      intro pq hpqα hpqβ
      obtain ⟨hp1α, _, _⟩ := mem_offDiag.mp hpqα
      obtain ⟨hp1β, _, _⟩ := mem_offDiag.mp hpqβ
      have h1 : pq.1.eval x = α := (mem_filter.mp hp1α).2
      have h2 : pq.1.eval x = β := (mem_filter.mp hp1β).2
      exact hne (h1.symm.trans h2)
  have hsumsq : ∑ α ∈ T, (b α : ℚ) ^ 2 = (m : ℚ) + (evalCollisions Ps x : ℚ) := by
    have hnat : ∑ α ∈ T, b α * b α = evalCollisions Ps x + m := by
      have : ∑ α ∈ T, b α * (b α - 1) + ∑ α ∈ T, b α = ∑ α ∈ T, b α * b α := by
        rw [← sum_add_distrib]
        refine sum_congr rfl fun α _ => ?_
        cases hba : b α with
        | zero => simp
        | succ n =>
          simp only [Nat.add_succ_sub_one]
          ring
      rw [← this, hcoll, hsum_b]
    calc ∑ α ∈ T, (b α : ℚ) ^ 2
        = ((∑ α ∈ T, b α * b α : ℕ) : ℚ) := by
          simp only [pow_two, ← Nat.cast_mul, ← Nat.cast_sum]
      _ = (evalCollisions Ps x + m : ℕ) := by exact_mod_cast hnat
      _ = (m : ℚ) + (evalCollisions Ps x : ℚ) := by push_cast; ring
  have hcauchy : (m : ℚ) ^ 2 ≤ (r : ℚ) * ∑ α ∈ T, (b α : ℚ) ^ 2 := by
    have h := sq_sum_le_card_mul_sum_sq (s := T) (f := fun α => (b α : ℚ))
    have hsumbQ : (∑ α ∈ T, (b α : ℚ)) = (m : ℚ) := by exact_mod_cast hsum_b
    rw [hsumbQ] at h
    simpa [r] using h
  calc (m : ℚ) ^ 2
      ≤ (r : ℚ) * ∑ α ∈ T, (b α : ℚ) ^ 2 := hcauchy
    _ = (r : ℚ) * ((m : ℚ) + (evalCollisions Ps x : ℚ)) := by rw [hsumsq]
/-- **RS collision averaging.**  Among any nonempty set of degree-`<k`
polynomials there is a field element at which their values realize at least
`m·q / (q + (m−1)·(k−1))` distinct scalars (rational form of GYXK Cor. 2). -/
theorem exists_eval_spread (k : ℕ) (Ps : Finset (Polynomial F))
    (hdeg : ∀ p ∈ Ps, p.degree < (k : WithBot ℕ)) (hne : Ps.Nonempty) :
    ∃ x0 : F,
      (Ps.card : ℚ) * (Fintype.card F : ℚ)
        ≤ ((Ps.image fun p => p.eval x0).card : ℚ)
            * ((Fintype.card F : ℚ)
                + ((Ps.card - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ)) := by
  classical
  obtain ⟨x0, hx0⟩ := exists_evalCollisions_le_avg Ps
  refine ⟨x0, ?_⟩
  set m := Ps.card
  set qF := Fintype.card F
  set c := evalCollisions Ps x0
  set r := (Ps.image fun p => p.eval x0).card
  have hsum := sum_evalCollisions_le k Ps hdeg
  have hc : (c : ℕ) * qF ≤ m * (m - 1) * (k - 1) := le_trans hx0 hsum
  have hcauchy := image_card_sq_le Ps x0
  have hq0 : (0 : ℚ) < (qF : ℚ) := by exact_mod_cast Fintype.card_pos
  have hm0 : (0 : ℚ) < (m : ℚ) := by exact_mod_cast (card_pos.mpr hne)
  have hcQ : (c : ℚ) * (qF : ℚ)
      ≤ (m : ℚ) * ((m - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ) := by exact_mod_cast hc
  have hstep : (m : ℚ) ^ 2 * (qF : ℚ)
      ≤ (r : ℚ) * (m : ℚ)
          * ((qF : ℚ) + ((m - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ)) := by
    have h1 : (m : ℚ) ^ 2 * (qF : ℚ)
        ≤ (r : ℚ) * ((m : ℚ) + (c : ℚ)) * (qF : ℚ) := by
      nlinarith [hcauchy]
    have : ((m : ℚ) + (c : ℚ)) * (qF : ℚ)
        ≤ (m : ℚ) * (qF : ℚ)
            + (m : ℚ) * ((m - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ) := by
      nlinarith [hcQ]
    nlinarith
  have : (m : ℚ) * (qF : ℚ)
      ≤ (r : ℚ) * ((qF : ℚ) + ((m - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ)) := by
    nlinarith [hm0, hstep]
  simpa [m, qF, r] using this

/-- `MCAErrorGE` is monotone in the error parameter. -/
theorem MCAErrorGE_mono {ι : Type*} [Fintype ι] [DecidableEq ι]
    (C : Set (ι → F)) (δ ε ε' : ℚ) (hle : ε ≤ ε')
    (h : MCAErrorGE C δ ε') : MCAErrorGE C δ ε := by
  obtain ⟨f₁, f₂, hf⟩ := h
  exact ⟨f₁, f₂, le_trans hle hf⟩

/-- **Append MCA at a fixed fresh `x₀` with GYXK spread.**  If evaluations at
`x₀ ∉ S` already meet the collision-averaging lower bound, the extended code
has MCA error at least `m / (q + (m−1)(k−1))`. -/
theorem mcaErrorGE_of_rs_append_spread (S : Finset F) (x0 : F) (hx0 : x0 ∉ S)
    (y : ↥S → F) (k : ℕ) (hk : 0 < k) (p : ℚ) (Ps : Finset (Polynomial F))
    (hdeg : ∀ q ∈ Ps, q.degree < (k : WithBot ℕ))
    (hagree : ∀ q ∈ Ps,
      (1 - p) * (S.card : ℚ) ≤ ((agreeLocus S y q).card : ℚ))
    (hlarge : ∀ q ∈ Ps, k ≤ (agreeLocus S y q).card)
    (hspread :
      (Ps.card : ℚ) * (Fintype.card F : ℚ)
        ≤ ((Ps.image fun q => q.eval x0).card : ℚ)
            * ((Fintype.card F : ℚ)
                + ((Ps.card - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ))) :
    let S' := insert x0 S
    let δ : ℚ := p * (S.card : ℚ) / (S.card + 1 : ℚ)
    let bound : ℚ :=
      (Ps.card : ℚ)
        / ((Fintype.card F : ℚ)
            + ((Ps.card - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ))
    MCAErrorGE (RSCode F S' k) δ bound := by
  intro S' δ bound
  classical
  have h := mcaErrorGE_of_rs_append S x0 hx0 y k hk p Ps hdeg hagree hlarge
  set T := Ps.image fun q => q.eval x0
  have hq0 : (0 : ℚ) < (Fintype.card F : ℚ) := by exact_mod_cast Fintype.card_pos
  have hden0 : (0 : ℚ) <
      (Fintype.card F : ℚ)
        + ((Ps.card - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ) := by positivity
  have hle : bound ≤ (T.card : ℚ) / (Fintype.card F : ℚ) := by
    unfold bound
    rw [div_le_div_iff₀ hden0 hq0]
    nlinarith [hspread]
  exact MCAErrorGE_mono (RSCode F S' k) δ bound _ hle h


/-! ### Same-length puncture-and-append (GYXK Lemma 3 / Cor. 2) -/

/-- Restrict a word on `S` to `S.erase i`. -/
noncomputable def restrictErase (S : Finset F) (i : F) (_hi : i ∈ S)
    (y : ↥S → F) : ↥(S.erase i) → F :=
  fun z => y ⟨z, mem_of_mem_erase z.2⟩

/-- Agreement loci lose at most one point under puncturing. -/
theorem agreeLocus_erase_card (S : Finset F) (i : F) (hi : i ∈ S)
    (y : ↥S → F) (p : Polynomial F) :
    (agreeLocus S y p).card - 1 ≤
      (agreeLocus (S.erase i) (restrictErase S i hi y) p).card := by
  classical
  set A := agreeLocus S y p
  set A' := agreeLocus (S.erase i) (restrictErase S i hi y) p
  set Aeq := A.filter fun z : ↥S => (z : F) = i
  set Ane := A.filter fun z : ↥S => (z : F) ≠ i
  have hcardA : A.card = Aeq.card + Ane.card := by
    simpa [Aeq, Ane] using
      (card_filter_add_card_filter_not
        (s := A) (p := fun z : ↥S => (z : F) = i)).symm
  have hAeq : Aeq.card ≤ 1 := by
    refine card_le_one.mpr ?_
    intro a ha b hb
    exact Subtype.ext
      (((mem_filter.mp ha).2).trans ((mem_filter.mp hb).2).symm)
  have hAne : Ane.card ≤ A'.card := by
    -- attach gives access to the ≠ i proof
    let s : Finset ↥(S.erase i) :=
      Ane.attach.image fun z : {x // x ∈ Ane} =>
        ⟨(z.1 : F), mem_erase.mpr ⟨(mem_filter.mp z.2).2, z.1.2⟩⟩
    have hs : s ⊆ A' := by
      intro w hw
      obtain ⟨z, _, rfl⟩ := mem_image.mp hw
      have ⟨hzA, _hzne⟩ := mem_filter.mp z.2
      have hy : y ⟨(z.1 : F), z.1.2⟩ = p.eval (z.1 : F) :=
        (mem_filter.mp hzA).2
      refine mem_filter.mpr ⟨mem_univ _, ?_⟩
      simpa [restrictErase] using hy
    have hscard : s.card = Ane.card := by
      rw [card_image_of_injective, card_attach]
      intro a b h
      cases a; cases b
      exact Subtype.ext (Subtype.ext (Subtype.mk.inj h))
    exact hscard ▸ card_le_card hs
  omega

/-- Puncture point: `x₀` if it lies in `S`, otherwise an arbitrary element of `S`. -/
noncomputable def puncturePoint (S : Finset F) (x0 : F) (hS : S.Nonempty) : F :=
  if hx : x0 ∈ S then x0 else hS.choose

lemma puncturePoint_mem (S : Finset F) (x0 : F) (hS : S.Nonempty) :
    puncturePoint S x0 hS ∈ S := by
  unfold puncturePoint; split_ifs with hx
  · exact hx
  · exact hS.choose_spec

lemma puncturePoint_eq_or_fresh (S : Finset F) (x0 : F) (hS : S.Nonempty) :
    puncturePoint S x0 hS = x0 ∨ x0 ∉ S := by
  unfold puncturePoint; split_ifs with hx
  · exact Or.inl rfl
  · exact Or.inr hx

lemma x0_notMem_erase_puncture (S : Finset F) (x0 : F) (hS : S.Nonempty) :
    x0 ∉ S.erase (puncturePoint S x0 hS) := by
  intro hx
  obtain ⟨hne, hmem⟩ := mem_erase.mp hx
  rcases puncturePoint_eq_or_fresh S x0 hS with hEq | hFresh
  · exact hne hEq.symm
  · exact hFresh hmem

/-- Relative radius after puncturing one coordinate: `p · n / (n−1)`. -/
noncomputable def punctureRadius (p : ℚ) (n : ℕ) : ℚ :=
  p * (n : ℚ) / ((n : ℚ) - 1)

lemma punctureRadius_renorm (p : ℚ) (n : ℕ) (hn : 1 < n) :
    punctureRadius p n * ((n : ℚ) - 1) / (n : ℚ) = p := by
  have hn1 : (n : ℚ) - 1 ≠ 0 := by
    have : (0 : ℚ) < (n : ℚ) - 1 := by
      rw [lt_sub_iff_add_lt, zero_add]; exact_mod_cast hn
    exact this.ne'
  have hn0 : (n : ℚ) ≠ 0 := by
    have : (0 : ℚ) < (n : ℚ) := by exact_mod_cast (Nat.lt_trans Nat.zero_lt_one hn)
    exact this.ne'
  unfold punctureRadius
  field_simp [hn1, hn0]

lemma puncture_agree_size (S : Finset F) (i : F) (hi : i ∈ S)
    (y : ↥S → F) (p : Polynomial F) (δ : ℚ)
    (hagree : (1 - δ) * (S.card : ℚ) ≤ ((agreeLocus S y p).card : ℚ))
    (hn : 1 < S.card) :
    let δ' := punctureRadius δ S.card
    (1 - δ') * ((S.card - 1 : ℕ) : ℚ) ≤
      ((agreeLocus (S.erase i) (restrictErase S i hi y) p).card : ℚ) := by
  intro δ'
  have hcard := agreeLocus_erase_card S i hi y p
  have hncast : ((S.card - 1 : ℕ) : ℚ) = (S.card : ℚ) - 1 :=
    Nat.cast_sub (Nat.le_of_lt hn)
  have hδid : (1 - δ') * ((S.card - 1 : ℕ) : ℚ) =
      (1 - δ) * (S.card : ℚ) - 1 := by
    have hn1 : (S.card : ℚ) - 1 ≠ 0 := by
      have : (0 : ℚ) < (S.card : ℚ) - 1 := by
        rw [lt_sub_iff_add_lt, zero_add]; exact_mod_cast hn
      exact this.ne'
    rw [hncast]
    unfold δ' punctureRadius
    field_simp [hn1]
    ring
  have hA' : ((agreeLocus S y p).card : ℚ) - 1 ≤
      ((agreeLocus (S.erase i) (restrictErase S i hi y) p).card : ℚ) := by
    have h1 : ((agreeLocus S y p).card : ℚ) - 1 ≤
        ((agreeLocus S y p).card - 1 : ℕ) := by
      cases (agreeLocus S y p).card with
      | zero => simp
      | succ n => simp [Nat.cast_succ]
    exact le_trans h1 (by exact_mod_cast hcard)
  calc (1 - δ') * ((S.card - 1 : ℕ) : ℚ)
      = (1 - δ) * (S.card : ℚ) - 1 := hδid
    _ ≤ ((agreeLocus S y p).card : ℚ) - 1 := by linarith
    _ ≤ _ := hA'

/-- **Same-length GYXK MCA attack.**  Puncture one evaluation point and append
the collision-averaging point `x₀`, keeping block length `|S|` and changing
at most one coordinate.  Requires `|A| ≥ k+1` so loci survive puncturing. -/
theorem exists_mcaErrorGE_of_rs_puncture_append
    (S : Finset F) (y : ↥S → F) (k : ℕ) (hk : 0 < k) (p : ℚ)
    (Ps : Finset (Polynomial F))
    (hdeg : ∀ q ∈ Ps, q.degree < (k : WithBot ℕ))
    (hne : Ps.Nonempty)
    (hS : 1 < S.card)
    (hagree : ∀ q ∈ Ps,
      (1 - p) * (S.card : ℚ) ≤ ((agreeLocus S y q).card : ℚ))
    (hlarge : ∀ q ∈ Ps, k + 1 ≤ (agreeLocus S y q).card) :
    ∃ (S' : Finset F),
      S'.card = S.card ∧
      (S.card - 1 : ℕ) ≤ (S ∩ S').card ∧
      MCAErrorGE (RSCode F S' k) p
        ((Ps.card : ℚ)
          / ((Fintype.card F : ℚ)
              + ((Ps.card - 1 : ℕ) : ℚ) * ((k - 1 : ℕ) : ℚ))) := by
  classical
  obtain ⟨x0, hspread⟩ := exists_eval_spread k Ps hdeg hne
  have hSne : S.Nonempty := card_pos.mp (Nat.lt_trans Nat.zero_lt_one hS)
  set i := puncturePoint S x0 hSne
  have hi : i ∈ S := puncturePoint_mem S x0 hSne
  set S'' := S.erase i
  have hx0 : x0 ∉ S'' := x0_notMem_erase_puncture S x0 hSne
  set S' := insert x0 S''
  set y'' := restrictErase S i hi y
  set p' := punctureRadius p S.card
  refine ⟨S', ?card, ?inter, ?mca⟩
  · rw [card_insert_of_notMem hx0, card_erase_of_mem hi]; omega
  · have hsub : S'' ⊆ S ∩ S' := by
      intro z hz
      exact mem_inter.mpr ⟨mem_of_mem_erase hz, mem_insert_of_mem hz⟩
    have hcard : S''.card = S.card - 1 := card_erase_of_mem hi
    exact Nat.le_trans (Nat.le_of_eq hcard.symm) (card_le_card hsub)
  · have hagree' : ∀ q ∈ Ps,
        (1 - p') * (S''.card : ℚ) ≤ ((agreeLocus S'' y'' q).card : ℚ) := by
      intro q hq
      have h := puncture_agree_size S i hi y q p (hagree q hq) hS
      simpa [S'', y'', p', card_erase_of_mem hi] using h
    have hlarge' : ∀ q ∈ Ps, k ≤ (agreeLocus S'' y'' q).card := by
      intro q hq
      have h := agreeLocus_erase_card S i hi y q
      have hk1 := hlarge q hq
      calc k ≤ (agreeLocus S y q).card - 1 := by omega
        _ ≤ (agreeLocus (S.erase i) (restrictErase S i hi y) q).card := h
        _ = (agreeLocus S'' y'' q).card := rfl
    have hMCA :=
      mcaErrorGE_of_rs_append_spread S'' x0 hx0 y'' k hk p' Ps
        hdeg hagree' hlarge' hspread
    have hrad : p' * (S''.card : ℚ) / (S''.card + 1 : ℚ) = p := by
      have hcerase : S''.card = S.card - 1 := card_erase_of_mem hi
      have hn : (S''.card : ℚ) = (S.card : ℚ) - 1 := by
        rw [hcerase, Nat.cast_sub (Nat.le_of_lt hS)]
        norm_cast
      rw [hn, show (S.card : ℚ) - 1 + 1 = (S.card : ℚ) by ring]
      exact punctureRadius_renorm p S.card hS
    simpa [S', hrad] using hMCA

end Proxigap
