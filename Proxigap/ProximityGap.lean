/-
Proxigap: protocol soundness below unique decoding via RVW half-threshold CA.

**Proved.** Construction 6.9 `BatchSoundnessLE` with `ε = (n+1)/|F|` at
test radius `δ < δ_min/3`, using:
* Rothblum–Vadhan–Wigderson: `ε_ca(C, δ, 2δ) ≤ 1/|F|` for any linear code;
* MDS unique decoding / triangle upgrade under `3δ < δ_min`;
* fold–line challenge injection when the pair is strictly farther than `δ`.

**Concrete card.** `F97.batch_soundness_uniqueDecode` at `δ = 1/5`.

**Honest scope.** Does **not** claim full BCIKS `|S| ≤ n` at `δ_min/2`,
nor Johnson−η / near-capacity proximity gaps.
-/
import Proxigap.Bracket
import Proxigap.Agreement
import Proxigap.Protocol
import Proxigap.ParameterCard
import Proxigap.Instances.F97

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### Distance helpers -/

theorem relDist_comm {ι : Type*} [Fintype ι] [DecidableEq ι] {α : Type*} [DecidableEq α]
    (f g : ι → α) : relDist f g = relDist g f := by
  simp only [relDist_eq_div, ne_comm]

theorem relDist_triangle {ι : Type*} [Fintype ι] [DecidableEq ι] {α : Type*} [DecidableEq α]
    (f g h : ι → α) : relDist f h ≤ relDist f g + relDist g h := by
  rw [relDist_eq_div, relDist_eq_div, relDist_eq_div]
  have hsub : (univ.filter fun i => f i ≠ h i).card
      ≤ (univ.filter fun i => f i ≠ g i).card +
        (univ.filter fun i => g i ≠ h i).card := by
    classical
    refine le_trans (Finset.card_le_card ?_) (Finset.card_union_le _ _)
    intro i hi
    simp only [Finset.mem_filter, Finset.mem_union, mem_univ, true_and] at hi ⊢
    by_cases hfg : f i = g i
    · exact Or.inr fun hgh => hi (hfg.trans hgh)
    · exact Or.inl hfg
  rw [div_eq_mul_inv, div_eq_mul_inv, div_eq_mul_inv, ← add_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hsub) (by positivity)

/-! ### Unique decoding: list size ≤ 1 -/

theorem listSize_le_one_RS_uniqueDecode (L : Finset F) (k : ℕ)
    (hL : 0 < L.card) (f : ↥L → F) (δ : ℚ)
    (hUD : 2 * δ < 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) :
    listSize (RSCode F L k) δ f ≤ 1 := by
  classical
  set Sset : Set (↥L → F) :=
    {c | c ∈ RSCode F L k ∧ relDist f c ≤ δ}
  have hfin : Sset.Finite := Set.toFinite _
  rw [listSize, Set.ncard_eq_toFinset_card _ hfin]
  by_contra h
  push Not at h
  obtain ⟨c, c', hc, hc', hne⟩ := Finset.one_lt_card_iff.mp h
  have hc1 : c ∈ RSCode F L k ∧ relDist f c ≤ δ := hfin.mem_toFinset.mp hc
  have hc2 : c' ∈ RSCode F L k ∧ relDist f c' ≤ δ := hfin.mem_toFinset.mp hc'
  have hd := RSCode_relDist_ge L k hL c c' hc1.1 hc2.1 hne
  have ht := relDist_triangle (ι := ↥L) (α := F) c f c'
  have hc_f : relDist c f = relDist f c := relDist_comm c f
  linarith [ht, hc_f, hc1.2, hc2.2, hd]

/-! ### Encoder injectivity -/

omit [Fintype F] [DecidableEq F] in
theorem RSEnc_eq_zero_of_le (L : Finset F) (k : ℕ) (hL : 0 < L.card)
    (hkL : k ≤ L.card) (m : Fin k → F) (hm : RSEnc L k m = 0) : m = 0 := by
  classical
  cases k with
  | zero => exact Subsingleton.elim _ _
  | succ k' =>
    set p : F[X] := ∑ j : Fin (k' + 1), C (m j) * X ^ (j : ℕ)
    have heval : ∀ x ∈ L, p.eval x = 0 := by
      intro x hx
      simpa [RSEnc, p, eval_finsetSum] using congrFun hm ⟨x, hx⟩
    have hpdeg : p.natDegree < L.card := by
      refine lt_of_le_of_lt
        (natDegree_sum_le (s := (univ : Finset (Fin (k' + 1))))
          (fun j => C (m j) * X ^ (j : ℕ))) ?_
      exact (Finset.sup_lt_iff (α := ℕ) hL).2 fun j _ =>
        (natDegree_C_mul_X_pow_le (m j) (j : ℕ)).trans_lt
          (lt_of_lt_of_le j.isLt hkL)
    have hp0 : p = 0 :=
      eq_zero_of_natDegree_lt_card_of_eval_eq_zero' p L heval hpdeg
    ext j
    have hcoeff : p.coeff (j : ℕ) = m j := by
      change (∑ j' : Fin (k' + 1), C (m j') * X ^ (j' : ℕ)).coeff ↑j = m j
      rw [finsetSum_coeff, Finset.sum_eq_single j]
      · simp [coeff_C_mul, coeff_X_pow]
      · intro i _ hne
        simp [coeff_C_mul, coeff_X_pow]
        exact fun hji => (hne (Fin.ext hji.symm)).elim
      · simp
    simpa [hcoeff] using congr_arg (fun q : F[X] => q.coeff ↑j) hp0

omit [Fintype F] [DecidableEq F] in
theorem RSEnc_injective (L : Finset F) (k : ℕ) (hL : 0 < L.card) (hkL : k ≤ L.card) :
    Function.Injective (RSEnc L k) := by
  intro m₁ m₂ h
  exact sub_eq_zero.mp
    (RSEnc_eq_zero_of_le L k hL hkL (m₁ - m₂) (by rw [map_sub, h, sub_self]))

/-! ### RVW half-threshold CA -/

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [Fintype F] in
theorem pairCloseTo_two_mul_of_two_folds (C : Submodule F (ι → F)) (δ : ℚ)
    (hδ0 : 0 ≤ δ) (f₁ f₂ : ι → F) {γ₁ γ₂ : F} (hne : γ₁ ≠ γ₂)
    (h₁ : CloseTo (C : Set (ι → F)) δ (f₁ + γ₁ • f₂))
    (h₂ : CloseTo (C : Set (ι → F)) δ (f₁ + γ₂ • f₂)) :
    PairCloseTo (C : Set (ι → F)) (2 * δ) f₁ f₂ := by
  classical
  obtain ⟨c₁, hc₁, hd₁⟩ := h₁
  obtain ⟨c₂, hc₂, hd₂⟩ := h₂
  have hγ : γ₁ - γ₂ ≠ 0 := sub_ne_zero.mpr hne
  set g₂ : ι → F := (γ₁ - γ₂)⁻¹ • (c₁ - c₂)
  set g₁ : ι → F := c₁ - γ₁ • g₂
  have hg₂C : g₂ ∈ C := C.smul_mem _ (C.sub_mem hc₁ hc₂)
  have hg₁C : g₁ ∈ C := C.sub_mem hc₁ (C.smul_mem _ hg₂C)
  obtain ⟨S₁, hS₁card, hS₁⟩ := exists_agreeSet_of_relDist_le hd₁
  obtain ⟨S₂, hS₂card, hS₂⟩ := exists_agreeSet_of_relDist_le hd₂
  set S := S₁ ∩ S₂
  have hAgree : ∀ i ∈ S, f₁ i = g₁ i ∧ f₂ i = g₂ i := by
    intro i hi
    have eq1 : f₁ i + γ₁ * f₂ i = c₁ i := by
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using
        hS₁ i (mem_of_mem_inter_left hi)
    have eq2 : f₁ i + γ₂ * f₂ i = c₂ i := by
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using
        hS₂ i (mem_of_mem_inter_right hi)
    have hdiff : (γ₁ - γ₂) * f₂ i = c₁ i - c₂ i := by linear_combination eq1 - eq2
    have hf₂ : f₂ i = g₂ i := by
      simp only [g₂, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
      calc f₂ i
          = (γ₁ - γ₂)⁻¹ * ((γ₁ - γ₂) * f₂ i) := by
              rw [← mul_assoc, inv_mul_cancel₀ hγ, one_mul]
        _ = (γ₁ - γ₂)⁻¹ * (c₁ i - c₂ i) := by rw [hdiff]
    have hf₁ : f₁ i = g₁ i := by
      simp only [g₁, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination eq1 - γ₁ * hf₂
    exact ⟨hf₁, hf₂⟩
  have hScard : (1 - 2 * δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) := by
    have hunion : (S₁.card : ℕ) + S₂.card ≤ (S₁ ∩ S₂).card + Fintype.card ι := by
      have h := card_inter_add_card_union S₁ S₂
      have hu : (S₁ ∪ S₂).card ≤ Fintype.card ι := card_le_univ _
      omega
    have hunionQ : (S₁.card : ℚ) + S₂.card ≤ (S.card : ℚ) + (Fintype.card ι : ℚ) := by
      simpa [S] using (by exact_mod_cast hunion : (_ : ℚ) + _ ≤ _ + _)
    nlinarith [hS₁card, hS₂card, hunionQ]
  exact pairCloseTo_of_pairAgreesOn (by linarith) hScard
    ⟨g₁, hg₁C, g₂, hg₂C, fun i hi => hAgree i hi⟩

/-- **RVW:** `ε_ca(C, δ, 2δ) ≤ 1/|F|` for every linear code. -/
theorem caErrorLE_rvw (C : Submodule F (ι → F)) (δ : ℚ) (hδ0 : 0 ≤ δ) :
    CAErrorLE (C : Set (ι → F)) δ (2 * δ)
      (1 / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂
  have hFpos : (0 : ℚ) < (Fintype.card F : ℚ) := by exact_mod_cast Fintype.card_pos
  by_cases hp : PairCloseTo (C : Set (ι → F)) (2 * δ) f₁ f₂
  · unfold caBadFrac
    have hempty : (univ.filter fun γ : F =>
        CloseTo (C : Set (ι → F)) δ (f₁ + γ • f₂) ∧
          ¬ PairCloseTo (C : Set (ι → F)) (2 * δ) f₁ f₂) = ∅ :=
      filter_eq_empty_iff.mpr fun _ _ hγ => hγ.2 hp
    simp [hempty]
  · set S := univ.filter fun γ : F =>
      CloseTo (C : Set (ι → F)) δ (f₁ + γ • f₂)
    have hsub : (univ.filter fun γ : F =>
        CloseTo (C : Set (ι → F)) δ (f₁ + γ • f₂) ∧
          ¬ PairCloseTo (C : Set (ι → F)) (2 * δ) f₁ f₂) = S := by
      ext γ; simp [S, hp]
    rw [caBadFrac, hsub]
    have hcard : S.card ≤ 1 := by
      refine card_le_one.mpr fun γ₁ hγ₁ γ₂ hγ₂ => ?_
      by_contra hne
      exact hp (pairCloseTo_two_mul_of_two_folds C δ hδ0 f₁ f₂ hne
        (mem_filter.mp hγ₁).2 (mem_filter.mp hγ₂).2)
    rw [div_le_div_iff_of_pos_right hFpos]
    exact_mod_cast hcard

/-! ### Fold-line challenge bound -/

omit [DecidableEq ι] in
/-- If the pair is strictly farther than `δ`, at most `n` challenges make the
fold `δ`-close to a fixed decoded line (inject into disagreement coords). -/
theorem card_fold_line_close_le (f₁ f₂ c₁ c₂ : ι → F) (δ : ℚ)
    (hη : δ < relDist (fun i => (f₁ i, f₂ i)) (fun i => (c₁ i, c₂ i))) :
    (univ.filter fun γ : F =>
      relDist (f₁ + γ • f₂) (c₁ + γ • c₂) ≤ δ).card ≤ Fintype.card ι := by
  classical
  set D : Finset ι := univ.filter fun i => (f₁ i, f₂ i) ≠ (c₁ i, c₂ i)
  set S : Finset F := univ.filter fun γ =>
    relDist (f₁ + γ • f₂) (c₁ + γ • c₂) ≤ δ
  have hmeet : ∀ γ ∈ S, ∃ i ∈ D, (f₁ + γ • f₂) i = (c₁ + γ • c₂) i := by
    intro γ hγ
    by_contra hnone
    push Not at hnone
    have hsub : D ⊆ univ.filter fun i => (f₁ + γ • f₂) i ≠ (c₁ + γ • c₂) i :=
      fun i hi => mem_filter.mpr ⟨mem_univ _, fun heq => hnone i hi heq⟩
    have : relDist (fun i => (f₁ i, f₂ i)) (fun i => (c₁ i, c₂ i)) ≤
        relDist (f₁ + γ • f₂) (c₁ + γ • c₂) := by
      rw [relDist_eq_div, relDist_eq_div]
      exact div_le_div_of_nonneg_right (by exact_mod_cast card_le_card hsub)
        (by positivity)
    linarith [(mem_filter.mp hγ).2]
  let φ : S → D := fun γ =>
    ⟨Classical.choose (hmeet γ.1 γ.2), (Classical.choose_spec (hmeet γ.1 γ.2)).1⟩
  have hinjφ : Function.Injective φ := by
    intro γ₁ γ₂ hφ
    have hi : Classical.choose (hmeet γ₁.1 γ₁.2) =
        Classical.choose (hmeet γ₂.1 γ₂.2) := Subtype.ext_iff.mp hφ
    have h1 := Classical.choose_spec (hmeet γ₁.1 γ₁.2)
    have h2 := Classical.choose_spec (hmeet γ₂.1 γ₂.2)
    set i := Classical.choose (hmeet γ₁.1 γ₁.2)
    have heq1 := h1.2
    have heq2 : (f₁ + γ₂.1 • f₂) i = (c₁ + γ₂.1 • c₂) i := by rw [hi]; exact h2.2
    have hne : (f₁ i, f₂ i) ≠ (c₁ i, c₂ i) := (mem_filter.mp h1.1).2
    have hf2 : f₂ i ≠ c₂ i := by
      intro hf
      have hf1 : f₁ i ≠ c₁ i := fun h => hne (Prod.ext h hf)
      have : (f₁ + γ₁.1 • f₂) i ≠ (c₁ + γ₁.1 • c₂) i := by
        simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul, hf]; exact hf1
      exact this heq1
    have r1 : γ₁.1 * (f₂ i - c₂ i) = c₁ i - f₁ i := by
      have := heq1; simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
      linear_combination this
    have r2 : γ₂.1 * (f₂ i - c₂ i) = c₁ i - f₁ i := by
      have := heq2; simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
      linear_combination this
    exact Subtype.ext
      (mul_right_cancel₀ (sub_ne_zero.mpr hf2) (r1.trans r2.symm))
  have hcard : Fintype.card ↥S ≤ Fintype.card ↥D :=
    Fintype.card_le_of_injective φ hinjφ
  have hSD : S.card ≤ D.card := by simpa only [← Fintype.card_coe] using hcard
  exact le_trans hSD (card_le_univ _)

/-! ### Composition → BatchSoundnessLE -/

variable {κ : Type*} [Fintype κ] [DecidableEq κ]

omit [DecidableEq ι] [DecidableEq κ] in
/-- RVW `(δ, 2δ)` CA + min-distance triangle ⇒ Construction 6.9 soundness
`ε + n/|F|`. -/
theorem batchSoundnessLE_of_rvw
    (enc : (κ → F) →ₗ[F] (ι → F)) (δ ε δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : 3 * δ < δmin) (hn : 0 < Fintype.card ι)
    (hinj : Function.Injective enc)
    (hdist : ∀ {c c' : ι → F}, c ∈ Set.range enc → c' ∈ Set.range enc → c ≠ c' →
      δmin ≤ relDist c c')
    (hca : CAErrorLE (Set.range enc) δ (2 * δ) ε) :
    BatchSoundnessLE enc δ
      (ε + (Fintype.card ι : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂ v μ₁ μ₂ hinv
  have hFpos : (0 : ℚ) < (Fintype.card F : ℚ) := by exact_mod_cast Fintype.card_pos
  have hε0 : (0 : ℚ) ≤ ε :=
    le_trans (by unfold caBadFrac; positivity) (hca f₁ f₂)
  have hnF : (0 : ℚ) ≤ (Fintype.card ι : ℚ) / (Fintype.card F : ℚ) := by positivity
  have hn1 : (1 : ℚ) ≤ Fintype.card ι := by exact_mod_cast Nat.succ_le_of_lt hn
  by_cases hp : PairCloseTo (Set.range enc) (2 * δ) f₁ f₂
  · obtain ⟨c₁, hc₁, c₂, hc₂, hd⟩ := hp
    obtain ⟨m₁, rfl⟩ := Set.mem_range.mp hc₁
    obtain ⟨m₂, rfl⟩ := Set.mem_range.mp hc₂
    have henc_line : ∀ γ : F, enc (m₁ + γ • m₂) = enc m₁ + γ • enc m₂ := by
      intro γ; simp [map_add, map_smul]
    have hfold2 : ∀ γ : F,
        relDist (f₁ + γ • f₂) (enc (m₁ + γ • m₂)) ≤ 2 * δ := by
      intro γ
      obtain ⟨S, hScard, hSag⟩ := exists_agreeSet_of_relDist_le hd
      refine relDist_le_of_eqOn (by linarith) hScard fun i hi => ?_
      have h12 := hSag i hi
      have h1 : f₁ i = enc m₁ i := congrArg Prod.fst h12
      have h2 : f₂ i = enc m₂ i := congrArg Prod.snd h12
      have henc : enc (m₁ + γ • m₂) i = enc m₁ i + γ * enc m₂ i := by
        simp [map_add, map_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, h1, h2, henc]
    have hwin_msg : ∀ (γ : F) (m : κ → F), relDist (f₁ + γ • f₂) (enc m) ≤ δ →
        m = m₁ + γ • m₂ := by
      intro γ m hm
      refine hinj ?_
      by_contra hne
      have ht := relDist_triangle (enc m) (f₁ + γ • f₂) (enc (m₁ + γ • m₂))
      have hc := relDist_comm (enc m) (f₁ + γ • f₂)
      have hge := hdist (Set.mem_range_self m) (Set.mem_range_self _) hne
      linarith [ht, hc, hm, hfold2 γ, hge, htri]
    have hlin : ∀ γ,
        Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂) →
          (dotProduct v m₂ - μ₂) * γ = μ₁ - dotProduct v m₁ := by
      intro γ ⟨m, hm, hdot⟩
      have hm' : m = m₁ + γ • m₂ := hwin_msg γ m hm
      subst hm'
      have hexp : dotProduct v m₁ + γ * dotProduct v m₂ = μ₁ + γ * μ₂ := by
        rw [← hdot]
        simp only [dotProduct, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun _ _ => by ring
      calc (dotProduct v m₂ - μ₂) * γ
          = γ * dotProduct v m₂ - μ₂ * γ := by ring
        _ = (μ₁ + γ * μ₂ - dotProduct v m₁) - μ₂ * γ := by rw [← hexp]; ring
        _ = μ₁ - dotProduct v m₁ := by ring
    by_cases hη : relDist (fun i => (f₁ i, f₂ i))
        (fun i => (enc m₁ i, enc m₂ i)) ≤ δ
    · by_cases hμ2 : dotProduct v m₂ = μ₂
      · by_cases hμ1 : dotProduct v m₁ = μ₁
        · exact absurd ⟨m₁, m₂, hη, hμ1, hμ2⟩ hinv
        · have hempty : (univ.filter fun γ : F =>
              Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)) = ∅ := by
            refine filter_eq_empty_iff.mpr fun γ _ hw => ?_
            have hEq := hlin γ hw
            simp only [hμ2, sub_self, zero_mul] at hEq
            exact hμ1 (sub_eq_zero.mp hEq.symm).symm
          have hz : winningFrac enc δ f₁ f₂ v μ₁ μ₂ = 0 := by
            unfold winningFrac; simp [hempty]
          linarith [hz, hε0, hnF]
      · set a := dotProduct v m₂ - μ₂
        set b := μ₁ - dotProduct v m₁
        have ha0 : a ≠ 0 := sub_ne_zero.mpr hμ2
        have hsub : (univ.filter fun γ : F =>
            Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂))
            ⊆ ({b / a} : Finset F) := by
          intro γ hγ
          have hEq : a * γ = b := hlin γ (mem_filter.mp hγ).2
          have : γ = b / a :=
            Eq.symm ((div_eq_iff ha0).mpr (by rw [mul_comm]; exact hEq.symm))
          simp [this]
        have hcard : ((univ.filter fun γ : F =>
            Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)).card : ℚ) ≤ 1 :=
          by exact_mod_cast le_trans (card_le_card hsub) (by simp)
        have hle : winningFrac enc δ f₁ f₂ v μ₁ μ₂ ≤
            1 / (Fintype.card F : ℚ) := by
          unfold winningFrac
          rw [div_le_div_iff_of_pos_right hFpos]
          simpa using hcard
        have h1n : (1 : ℚ) / (Fintype.card F : ℚ) ≤
            (Fintype.card ι : ℚ) / (Fintype.card F : ℚ) :=
          div_le_div_of_nonneg_right hn1 (le_of_lt hFpos)
        exact le_trans hle (le_trans h1n (le_add_of_nonneg_left hε0))
    · have hη' : δ < relDist (fun i => (f₁ i, f₂ i))
          (fun i => (enc m₁ i, enc m₂ i)) := lt_of_not_ge hη
      have hwin_sub : (univ.filter fun γ : F =>
          Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)) ⊆
          univ.filter fun γ : F =>
            relDist (f₁ + γ • f₂) (enc m₁ + γ • enc m₂) ≤ δ := by
        intro γ hγ
        obtain ⟨m, hm, _⟩ := (mem_filter.mp hγ).2
        have hm' := hwin_msg γ m hm
        refine mem_filter.mpr ⟨mem_univ _, ?_⟩
        rw [← henc_line γ, ← hm']
        exact hm
      have hcard : ((univ.filter fun γ : F =>
          Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)).card : ℚ) ≤
          (Fintype.card ι : ℚ) :=
        le_trans (Nat.cast_le.mpr (card_le_card hwin_sub))
          (by exact_mod_cast card_fold_line_close_le f₁ f₂ (enc m₁) (enc m₂) δ hη')
      have hle : winningFrac enc δ f₁ f₂ v μ₁ μ₂ ≤
          (Fintype.card ι : ℚ) / (Fintype.card F : ℚ) := by
        unfold winningFrac
        rw [div_le_div_iff_of_pos_right hFpos]
        exact hcard
      exact le_trans hle (le_add_of_nonneg_left hε0)
  · have hwin_le : winningFrac enc δ f₁ f₂ v μ₁ μ₂
        ≤ caBadFrac (Set.range enc) δ (2 * δ) f₁ f₂ := by
      unfold winningFrac caBadFrac
      rw [div_eq_mul_inv, div_eq_mul_inv]
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      refine Nat.cast_le.mpr (card_le_card ?_)
      intro γ hγ
      rw [mem_filter] at hγ ⊢
      obtain ⟨m, hm, -⟩ := hγ.2
      exact ⟨hγ.1, ⟨enc m, Set.mem_range_self m, hm⟩, hp⟩
    exact le_trans hwin_le
      (le_trans (hca f₁ f₂) (le_add_of_nonneg_right hnF))

/-! ### Reed–Solomon protocol card -/

omit [Fintype F] [DecidableEq F] in
theorem range_RSEnc_eq (L : Finset F) (k : ℕ) (hk : 0 < k) :
    (Set.range (RSEnc L k) : Set (↥L → F)) = RSCode F L k := by
  ext f
  constructor
  · rintro ⟨m, rfl⟩; exact RSEnc_mem_code L k m
  · intro hf; obtain ⟨m, hm⟩ := exists_RSEnc_eq L k hk hf; exact ⟨m, hm⟩

/-- **Protocol soundness number** for `RS[F,L,k]` at `δ < δ_min/3`:
`ε ≤ (n+1)/|F|`. -/
theorem batchSoundnessLE_RS_uniqueDecode (L : Finset F) (k : ℕ)
    (hL : 0 < L.card) (hk : 1 ≤ k) (hkL : k ≤ L.card) (δ : ℚ)
    (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) / 3) :
    BatchSoundnessLE (RSEnc L k) δ
      ((L.card : ℚ) / (Fintype.card F : ℚ) + 1 / (Fintype.card F : ℚ)) := by
  have hinj := RSEnc_injective L k hL hkL
  let C : Submodule F (↥L → F) := LinearMap.range (RSEnc L k)
  have hca0 := caErrorLE_rvw C δ hδ0
  have hca : CAErrorLE (Set.range (RSEnc L k)) δ (2 * δ)
      (1 / (Fintype.card F : ℚ)) := hca0
  have h3 : (0 : ℚ) < 3 := by norm_num
  have htri : 3 * δ < 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by
    have := (lt_div_iff₀ h3).mp hUD
    linarith
  have hdist : ∀ {c c' : ↥L → F}, c ∈ Set.range (RSEnc L k) →
      c' ∈ Set.range (RSEnc L k) → c ≠ c' →
      1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ relDist c c' := by
    intro c c' hc hc' hne
    rw [range_RSEnc_eq L k (Nat.succ_le_iff.mp hk)] at hc hc'
    exact RSCode_relDist_ge L k hL c c' hc hc' hne
  have h := batchSoundnessLE_of_rvw (RSEnc L k) δ (1 / (Fintype.card F : ℚ))
    (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) hδ0 htri
    (by simpa [Fintype.card_coe] using hL) hinj hdist hca
  simpa [Fintype.card_coe, add_comm] using h

/-! ### Concrete F97 card -/

namespace F97

/-- F97 protocol card at `δ = 1/5 < δ_min/3 = 23/96`. -/
theorem batch_soundness_uniqueDecode :
    BatchSoundnessLE (RSEnc L 10) (1 / 5) ((32 : ℚ) / 97 + 1 / 97) := by
  have h := batchSoundnessLE_RS_uniqueDecode (F := F) L 10
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 5) (by norm_num) (by rw [L_card]; norm_num)
  simpa [L_card, ZMod.card, add_comm] using h

end F97

end Proxigap
