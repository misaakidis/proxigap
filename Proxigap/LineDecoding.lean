/-
Proxigap: the line dichotomy and the reduction of MCA to the cluster kernel.

Formalizes, in the vocabulary of [ABF26] (ePrint 2026/680) §4 and [GG25]
(line decoding, Definition 3.1; relation Theorem 3.5 = [ABF26] Thm 4.22),
the bridge of `bridging_lemma.md` / `lines_above_johnson.md`:

* anatomy of a line `{f₁ + γ·f₂}`: the zero set `Z(f₂)`, persistent
  agreement `P(c)`, sporadic agreement `spor_γ(c)`, and the pointwise
  dichotomy (agreement at two distinct challenges forces `f₂ i = 0`);
* the two codeword classes of a line: the *cluster class* (`N_t`) and the
  *persistent class* (`L_pers`);
* `LineKernel` — THE single unproved hypothesis: per-line bounds on those
  two classes.  The subfield-aware cluster-count conjecture (draft note
  §7, `bridging_lemma.md` B7) is exactly a numerical supply of it;
* `mcaErrorLE_of_lineKernel` — proved end-to-end from the kernel to
  [ABF26] Definition 4.3: `ε_mca(C, δ) ≤ n·(N̄ + L̄)/|F|` at EVERY
  distance `δ`, in particular above the Johnson radius.  The relation
  mechanism of Thm 4.22 (n+1 witness sets in an n-set, one covered by the
  rest; agreement at two challenges kills the generator pointwise) is
  proved inline; constant collinear witnesses `(c, 0)` suffice, so the
  linearity of `C` enters only through `0 ∈ C`.

The narrative is top-down: the conclusion is the already-formalized
Definition 4.3 (`MCAErrorLE`); the proof runs backwards until exactly one
Prop is left open — the kernel.
-/
import Proxigap.Agreement

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### Anatomy of a line (`dichotomy_lemma.md`; draft note §2) -/

/-- `Z(f₂)`: the zero set of the line's generator. -/
def zeroSet (f₂ : ι → F) : Finset ι := univ.filter fun i => f₂ i = 0

/-- Persistent agreement `P(c)`: agreement with `f₁` on `Z(f₂)`.  By the
pointwise dichotomy these coordinates agree at every challenge or at none. -/
def persAgr (f₁ f₂ c : ι → F) : ℕ :=
  ((zeroSet f₂).filter fun i => c i = f₁ i).card

/-- Sporadic agreement `spor_γ(c)`: agreement with `f₁ + γ·f₂` off `Z(f₂)`.
Each off-`Z` coordinate agrees at exactly one challenge. -/
def sporAgr (f₁ f₂ : ι → F) (γ : F) (c : ι → F) : ℕ :=
  ((univ \ zeroSet f₂).filter fun i => c i = f₁ i + γ * f₂ i).card

omit [Fintype ι] [DecidableEq ι] [Fintype F] in
/-- Pointwise dichotomy (draft note Theorem 1), vanishing form: matching the
line at one coordinate for two distinct challenges forces `f₂ i = 0` and
pins the value to `f₁ i`. -/
theorem eq_and_zero_of_two_challenges {f₁ f₂ c : ι → F} {γ γ' : F} {i : ι}
    (hne : γ ≠ γ') (h : c i = f₁ i + γ * f₂ i) (h' : c i = f₁ i + γ' * f₂ i) :
    f₂ i = 0 ∧ c i = f₁ i := by
  have h3 : γ * f₂ i = γ' * f₂ i := add_left_cancel (h.symm.trans h')
  have hz : f₂ i = 0 := by
    by_contra hnz
    exact hne (mul_right_cancel₀ hnz h3)
  exact ⟨hz, by rw [h, hz, mul_zero, add_zero]⟩

omit [Fintype F] in
/-- Class membership (`bridging_lemma.md` B1, the split): a codeword
agreeing with a line point on a set of size `≥ (1−δ)·n` lies in the
persistent class (`P(c) ≥ (1−δ)·n − t`) or the cluster class
(`spor_γ(c) ≥ t+1`). -/
theorem persistent_or_cluster {δ : ℚ} {t : ℕ}
    {f₁ f₂ c : ι → F} {γ : F} {S : Finset ι}
    (hS : (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ))
    (hagr : ∀ i ∈ S, (f₁ + γ • f₂) i = c i) :
    ((1 - δ) * (Fintype.card ι : ℚ) - t ≤ (persAgr f₁ f₂ c : ℚ)) ∨
      t + 1 ≤ sporAgr f₁ f₂ γ c := by
  classical
  have hsplit : (S ∩ zeroSet f₂).card + (S \ zeroSet f₂).card = S.card :=
    card_inter_add_card_sdiff S (zeroSet f₂)
  have hpers : (S ∩ zeroSet f₂).card ≤ persAgr f₁ f₂ c := by
    refine card_le_card fun i hi => ?_
    rcases mem_inter.mp hi with ⟨hiS, hiZ⟩
    have hz : f₂ i = 0 := (mem_filter.mp hiZ).2
    refine mem_filter.mpr ⟨hiZ, ?_⟩
    have h' : f₁ i = c i := by
      have := hagr i hiS
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul, hz] using this
    exact h'.symm
  have hspor : (S \ zeroSet f₂).card ≤ sporAgr f₁ f₂ γ c := by
    refine card_le_card fun i hi => ?_
    rcases mem_sdiff.mp hi with ⟨hiS, hiZ⟩
    refine mem_filter.mpr ⟨mem_sdiff.mpr ⟨mem_univ _, hiZ⟩, ?_⟩
    have := hagr i hiS
    have h' : f₁ i + γ * f₂ i = c i := by
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using this
    exact h'.symm
  by_cases hcase : (1 - δ) * (Fintype.card ι : ℚ) - t ≤ (persAgr f₁ f₂ c : ℚ)
  · exact Or.inl hcase
  · right
    have hlt : (persAgr f₁ f₂ c : ℚ) < (1 - δ) * (Fintype.card ι : ℚ) - t :=
      not_le.mp hcase
    have h1 : ((S ∩ zeroSet f₂).card : ℚ) < (1 - δ) * (Fintype.card ι : ℚ) - t :=
      lt_of_le_of_lt (by exact_mod_cast hpers) hlt
    have hs' : ((S ∩ zeroSet f₂).card : ℚ) + ((S \ zeroSet f₂).card : ℚ)
        = (S.card : ℚ) := by exact_mod_cast hsplit
    have h2 : (t : ℚ) < ((S \ zeroSet f₂).card : ℚ) := by linarith
    have h3 : t < (S \ zeroSet f₂).card := by exact_mod_cast h2
    exact le_trans h3 hspor

omit [Field F] [Fintype F] in
/-- The n+1-subsets pigeonhole of [ABF26] Theorem 4.22 / [GG25] Thm 3.5:
among more than `card ι` challenges, each carrying a witness set of
coordinates, some challenge's set is covered by the others'. -/
theorem exists_covered_witness (T : Finset F) (S : F → Finset ι)
    (hT : Fintype.card ι < T.card) :
    ∃ γ ∈ T, ∀ i ∈ S γ, ∃ γ' ∈ T, γ' ≠ γ ∧ i ∈ S γ' := by
  classical
  by_contra hcon
  push Not at hcon
  have hchoice : ∀ γs : {γ // γ ∈ T},
      ∃ i, i ∈ S γs.1 ∧ ∀ γ' ∈ T, γ' ≠ γs.1 → i ∉ S γ' := by
    intro γs
    obtain ⟨i, hiS, hi⟩ := hcon γs.1 γs.2
    exact ⟨i, hiS, hi⟩
  choose x hxS hxpriv using hchoice
  have hinj : Function.Injective x := by
    intro a b hab
    by_contra hne
    have hne' : a.1 ≠ b.1 := fun h => hne (Subtype.ext h)
    have h1 := hxS a
    rw [hab] at h1
    exact hxpriv b a.1 a.2 hne' h1
  have hcard := Fintype.card_le_of_injective x hinj
  rw [Fintype.card_coe] at hcard
  omega

/-! ### The kernel and the composite theorem -/

/-- **The kernel** — the single unproved hypothesis of this module: uniform
per-line bounds on the two codeword classes of a line, the *cluster class*
(the `N_t` of the draft note, at sporadic threshold `t+1`) and the
*persistent class* (`L_pers((1−δ)·n − t)`).  The subfield-aware
cluster-count conjecture (draft note §7 / `bridging_lemma.md` B7) is
exactly a numerical supply of this hypothesis; `experiments/` contains the
census evidence. -/
def LineKernel (C : Set (ι → F)) (δ : ℚ) (t Nb Lb : ℕ) : Prop :=
  ∀ f₁ f₂ : ι → F,
    {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c}.ncard ≤ Nb ∧
    {c | c ∈ C ∧
      (1 - δ) * (Fintype.card ι : ℚ) - t ≤ (persAgr f₁ f₂ c : ℚ)}.ncard ≤ Lb

/-- The bridge, proved end-to-end (coarse form of `bridging_lemma.md`
B1 + B3): the kernel implies `ε_mca(C, δ) ≤ n·(N̄ + L̄)/|F|` at every
distance `δ` — in particular above the Johnson radius, where no
unconditional bound is known.  The collinear witness of line decodability
is produced with slope `u₂ = 0` (constant family), so linearity enters
only through `0 ∈ C`. -/
theorem mcaErrorLE_of_lineKernel (C : Set (ι → F)) (h0 : (0 : ι → F) ∈ C)
    (δ : ℚ) (t Nb Lb : ℕ) (hK : LineKernel C δ t Nb Lb) :
    MCAErrorLE C δ
      (((Fintype.card ι * (Nb + Lb) : ℕ) : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂
  unfold mcaBadFrac
  have key : (univ.filter fun γ : F => ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂).card
      ≤ Fintype.card ι * (Nb + Lb) := by
    by_contra hbig
    push Not at hbig
    set bad := univ.filter fun γ : F => ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂ with hbaddef
    have hwit : ∀ γ, γ ∈ bad → ∃ p : (ι → F) × Finset ι,
        p.1 ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) ≤ (p.2.card : ℚ) ∧
        (∀ i ∈ p.2, (f₁ + γ • f₂) i = p.1 i) ∧
        ¬ PairAgreesOn C p.2 f₁ f₂ := by
      intro γ hγ
      obtain ⟨S, hS, ⟨c, hcC, hagr⟩, hnp⟩ := (mem_filter.mp hγ).2
      exact ⟨(c, S), hcC, hS, hagr, hnp⟩
    choose W hWC hWS hWagr hWnp using hwit
    set Wc : F → (ι → F) := fun γ => if h : γ ∈ bad then (W γ h).1 else 0
      with hWcdef
    set Ws : F → Finset ι := fun γ => if h : γ ∈ bad then (W γ h).2 else ∅
      with hWsdef
    obtain ⟨hNb, hLb⟩ := hK f₁ f₂
    -- the image of the witness map lies in the union of the two classes
    have himg : ∀ γ ∈ bad, Wc γ ∈
        ({c | c ∈ C ∧ ∃ γ' : F, t + 1 ≤ sporAgr f₁ f₂ γ' c} ∪
         {c | c ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
              ≤ (persAgr f₁ f₂ c : ℚ)} : Set (ι → F)) := by
      intro γ hγ
      have hWceq : Wc γ = (W γ hγ).1 := by rw [hWcdef]; exact dif_pos hγ
      have hC := hWC γ hγ
      have hS := hWS γ hγ
      have hagr := hWagr γ hγ
      rw [hWceq]
      rcases persistent_or_cluster hS hagr with hp | hs
      · exact Or.inr ⟨hC, hp⟩
      · exact Or.inl ⟨hC, γ, hs⟩
    -- hence the image has at most N̄ + L̄ elements
    have hKcard : (bad.image Wc).card ≤ Nb + Lb := by
      have hsub : (↑(bad.image Wc) : Set (ι → F)) ⊆
          ({c | c ∈ C ∧ ∃ γ' : F, t + 1 ≤ sporAgr f₁ f₂ γ' c} ∪
           {c | c ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
                ≤ (persAgr f₁ f₂ c : ℚ)}) := by
        intro c hc
        simp only [coe_image, Set.mem_image, mem_coe] at hc
        obtain ⟨γ, hγ, rfl⟩ := hc
        exact himg γ hγ
      calc (bad.image Wc).card
          = (↑(bad.image Wc) : Set (ι → F)).ncard :=
            (Set.ncard_coe_finset _).symm
        _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)
        _ ≤ _ := Set.ncard_union_le _ _
        _ ≤ Nb + Lb := add_le_add hNb hLb
    -- fiberwise counting: some codeword serves more than n challenges
    have hsum : bad.card
        = ∑ c ∈ bad.image Wc, (bad.filter fun γ => Wc γ = c).card :=
      card_eq_sum_card_fiberwise fun γ hγ => mem_image_of_mem _ hγ
    by_cases hfib : ∀ c ∈ bad.image Wc,
        (bad.filter fun γ => Wc γ = c).card ≤ Fintype.card ι
    · have hle : bad.card ≤ (bad.image Wc).card * Fintype.card ι := by
        rw [hsum]
        calc ∑ c ∈ bad.image Wc, (bad.filter fun γ => Wc γ = c).card
            ≤ (bad.image Wc).card • Fintype.card ι :=
              sum_le_card_nsmul _ _ _ hfib
          _ = (bad.image Wc).card * Fintype.card ι := smul_eq_mul _ _
      have hle2 : bad.card ≤ (Nb + Lb) * Fintype.card ι :=
        le_trans hle (Nat.mul_le_mul_right _ hKcard)
      exact absurd (hle2.trans_eq (Nat.mul_comm _ _)) (not_le.mpr hbig)
    · push Not at hfib
      obtain ⟨c₀, hc₀K, hbigfib⟩ := hfib
      set T := bad.filter (fun γ => Wc γ = c₀) with hTdef
      obtain ⟨γs, hγsT, hcover⟩ := exists_covered_witness T Ws hbigfib
      have hγsbad : γs ∈ bad := (mem_filter.mp hγsT).1
      have hWcγs : Wc γs = c₀ := (mem_filter.mp hγsT).2
      have hWceqs : Wc γs = (W γs hγsbad).1 := by
        rw [hWcdef]; exact dif_pos hγsbad
      have hWseqs : Ws γs = (W γs hγsbad).2 := by
        rw [hWsdef]; exact dif_pos hγsbad
      -- the pair (f₁, f₂) agrees with (c₀, 0) on the witness set at γs
      have hpair : PairAgreesOn C (Ws γs) f₁ f₂ := by
        refine ⟨c₀, ?_, 0, h0, ?_⟩
        · rw [← hWcγs, hWceqs]; exact hWC γs hγsbad
        · intro i hi
          have hstar : c₀ i = f₁ i + γs * f₂ i := by
            have h := hWagr γs hγsbad i (by rw [← hWseqs]; exact hi)
            rw [← hWceqs, hWcγs] at h
            simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using h.symm
          obtain ⟨γ', hγ'T, hne, hi'⟩ := hcover i hi
          have hγ'bad : γ' ∈ bad := (mem_filter.mp hγ'T).1
          have hWcγ' : Wc γ' = c₀ := (mem_filter.mp hγ'T).2
          have hWceq' : Wc γ' = (W γ' hγ'bad).1 := by
            rw [hWcdef]; exact dif_pos hγ'bad
          have hWseq' : Ws γ' = (W γ' hγ'bad).2 := by
            rw [hWsdef]; exact dif_pos hγ'bad
          have hprime : c₀ i = f₁ i + γ' * f₂ i := by
            have h := hWagr γ' hγ'bad i (by rw [← hWseq']; exact hi')
            rw [← hWceq', hWcγ'] at h
            simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using h.symm
          have h2 := eq_and_zero_of_two_challenges
            (γ := γs) (γ' := γ') (fun h => hne h.symm) hstar hprime
          exact ⟨h2.2.symm, by simp [h2.1]⟩
      exact (hWnp γs hγsbad) (by rw [← hWseqs]; exact hpair)
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast key) (by positivity)

omit [Fintype F] in
/-- Domination (`bridging_lemma.md` B7), Lean form: on a line whose
generator has empty zero set, every codeword `(1 − (t+1)/n)`-close to the
base word `f₁` lies in the cluster class at `γ = 0`.  So any uniform
cluster bound implies a single-word list bound at reduced radius: the
cluster problem contains list decoding; it does not evade it. -/
theorem cluster_of_close_zeroFree {C : Set (ι → F)} {t : ℕ}
    {f₁ f₂ c : ι → F} (hZ : zeroSet f₂ = ∅) (hc : c ∈ C)
    (hagr : t + 1 ≤ ((univ.filter fun i => c i = f₁ i).card)) :
    c ∈ {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c} := by
  refine ⟨hc, 0, ?_⟩
  have : (univ.filter fun i => c i = f₁ i).card
      ≤ sporAgr f₁ f₂ 0 c := by
    refine card_le_card fun i hi => ?_
    rcases mem_filter.mp hi with ⟨-, hci⟩
    refine mem_filter.mpr ⟨?_, by simp [hci]⟩
    rw [hZ]
    simp
  exact le_trans hagr this

end Proxigap

