/-
Proxigap: proximity gaps, correlated agreement, mutual correlated agreement.

Formalizes Section 4.1 of [ABF26] (ePrint 2026/680): the proximity-gap
dichotomy, the CA error `ε_ca(C, δ_fld, δ_int)` (Definition 4.1, with
proximity loss `δ_int − δ_fld`), and the MCA error `ε_mca(C, δ)`
(Definition 4.3).  All notions are with respect to the family of *lines*
`L = {f₁ + γ·f₂}_{γ ∈ F}`, as in the paper.

The numeric quantities `ε_·(C, δ)` are defined here through the "bad
fraction" of a fixed line; the paper's error is the maximum over all lines,
which we expose as the predicates `…ErrorLE` (upper bounds, i.e. positive
results) and `…ErrorGE` (lower bounds, i.e. attacks).
-/
import Proxigap.Code

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### Per-line bad fractions -/

/-- `p(L)` of Section 4.1: the fraction of points on the line
`{f₁ + γ·f₂}_{γ ∈ F}` that are `δ`-close to `C`. -/
noncomputable def lineCloseFrac (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) : ℚ :=
  by classical exact
    ((univ.filter fun γ : F => CloseTo C δ (f₁ + γ • f₂)).card : ℚ) /
      (Fintype.card F : ℚ)

/-- The bad-event fraction of Definition 4.1 for a fixed line: the fraction
of `γ ∈ F` with `Δ(f₁ + γ·f₂, C) ≤ δ_fld` while `Δ((f₁, f₂), C^{≡2}) > δ_int`. -/
noncomputable def caBadFrac (C : Set (ι → F)) (δfld δint : ℚ) (f₁ f₂ : ι → F) : ℚ :=
  by classical exact
    ((univ.filter fun γ : F =>
        CloseTo C δfld (f₁ + γ • f₂) ∧ ¬ PairCloseTo C δint f₁ f₂).card : ℚ) /
      (Fintype.card F : ℚ)

/-- The bad-event fraction of Definition 4.3 for a fixed line: the fraction
of `γ ∈ F` for which some agreement set `S` with `|S| ≥ (1 − δ)·n` has
`Δ_S(f₁ + γ·f₂, C) = 0` but `Δ_S((f₁, f₂), C^{≡2}) > 0`. -/
noncomputable def mcaBadFrac (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) : ℚ :=
  by classical exact
    ((univ.filter fun γ : F => ∃ S : Finset ι,
        (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
        AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂).card : ℚ) /
      (Fintype.card F : ℚ)

/-! ### Error predicates -/

/-- `C` has a proximity gap with error `ε` at distance `δ` (Section 4.1):
for every line, either at most an `ε`-fraction of its points is `δ`-close
to `C`, or all of them are. -/
def PGErrorLE (C : Set (ι → F)) (δ ε : ℚ) : Prop :=
  ∀ f₁ f₂ : ι → F,
    lineCloseFrac C δ f₁ f₂ ≤ ε ∨ lineCloseFrac C δ f₁ f₂ = 1

/-- `ε_ca(C, δ_fld, δ_int) ≤ ε` (Definition 4.1). -/
def CAErrorLE (C : Set (ι → F)) (δfld δint ε : ℚ) : Prop :=
  ∀ f₁ f₂ : ι → F, caBadFrac C δfld δint f₁ f₂ ≤ ε

/-- `ε_ca(C, δ_fld, δ_int) ≥ ε` — an attack: some line witnesses a bad
fraction of at least `ε`. -/
def CAErrorGE (C : Set (ι → F)) (δfld δint ε : ℚ) : Prop :=
  ∃ f₁ f₂ : ι → F, ε ≤ caBadFrac C δfld δint f₁ f₂

/-- `ε_mca(C, δ) ≤ ε` (Definition 4.3). -/
def MCAErrorLE (C : Set (ι → F)) (δ ε : ℚ) : Prop :=
  ∀ f₁ f₂ : ι → F, mcaBadFrac C δ f₁ f₂ ≤ ε

/-- `ε_mca(C, δ) ≥ ε` — an attack on mutual correlated agreement. -/
def MCAErrorGE (C : Set (ι → F)) (δ ε : ℚ) : Prop :=
  ∃ f₁ f₂ : ι → F, ε ≤ mcaBadFrac C δ f₁ f₂

/-! ### Attack interfaces

To exhibit a lower bound on `ε_ca` / `ε_mca` it suffices to produce a set
`T` of bad challenges for a single line; these lemmas hide the classical
`Finset.filter` bookkeeping of the definitions. -/

omit [DecidableEq ι] in
theorem le_caBadFrac (C : Set (ι → F)) (δfld δint : ℚ) (f₁ f₂ : ι → F)
    (T : Finset F)
    (hclose : ∀ γ ∈ T, CloseTo C δfld (f₁ + γ • f₂))
    (hfar : ¬ PairCloseTo C δint f₁ f₂) :
    (T.card : ℚ) / (Fintype.card F : ℚ) ≤ caBadFrac C δfld δint f₁ f₂ := by
  classical
  unfold caBadFrac
  have hsub : T ⊆ univ.filter fun γ : F =>
      CloseTo C δfld (f₁ + γ • f₂) ∧ ¬ PairCloseTo C δint f₁ f₂ := fun γ hγ =>
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, hclose γ hγ, hfar⟩
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right
    (by exact_mod_cast Finset.card_le_card hsub) (by positivity)

omit [DecidableEq ι] [DecidableEq F] in
theorem le_mcaBadFrac (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F)
    (T : Finset F)
    (hbad : ∀ γ ∈ T, ∃ S : Finset ι,
        (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
        AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂) :
    (T.card : ℚ) / (Fintype.card F : ℚ) ≤ mcaBadFrac C δ f₁ f₂ := by
  classical
  unfold mcaBadFrac
  have hsub : T ⊆ univ.filter fun γ : F => ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂ := fun γ hγ =>
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, hbad γ hγ⟩
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right
    (by exact_mod_cast Finset.card_le_card hsub) (by positivity)

/-! ### Basic relations (Fact 4.5 of [ABF26]) -/

omit [DecidableEq ι] in
/-- Half of Fact 4.5: `ε_ca ≤ ε_mca` in predicate form — an MCA upper bound
yields a (zero-loss) CA upper bound. -/
theorem caErrorLE_of_mcaErrorLE (C : Set (ι → F)) (δ ε : ℚ) (hδ0 : 0 ≤ δ)
    (h : MCAErrorLE C δ ε) : CAErrorLE C δ δ ε := by
  classical
  intro f₁ f₂
  refine le_trans ?_ (h f₁ f₂)
  unfold caBadFrac mcaBadFrac
  rw [div_eq_mul_inv, div_eq_mul_inv]
  refine mul_le_mul_of_nonneg_right ?_ (by positivity)
  have hsub : (univ.filter fun γ : F =>
      CloseTo C δ (f₁ + γ • f₂) ∧ ¬ PairCloseTo C δ f₁ f₂)
      ⊆ univ.filter fun γ : F => ∃ S : Finset ι,
          (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
          AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂ := by
    intro γ hγ
    obtain ⟨-, hclose, hfar⟩ := Finset.mem_filter.mp hγ
    obtain ⟨S, hcard, hagree⟩ := (closeTo_iff_exists_sClose C δ hδ0 _).mp hclose
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, S, hcard, hagree,
      fun hpa => hfar (pairCloseTo_of_pairAgreesOn hδ0 hcard hpa)⟩
  exact_mod_cast Finset.card_le_card hsub

omit [DecidableEq ι] in
/-- Other half of Fact 4.5: `ε_pg ≤ ε_ca`, for *linear* codes (linearity is
what makes the proximity-gap dichotomy hold: a correlated pair of codewords
explains every point of the line). -/
theorem pgErrorLE_of_caErrorLE (C : Submodule F (ι → F)) (δ ε : ℚ)
    (hδ0 : 0 ≤ δ)
    (h : CAErrorLE (C : Set (ι → F)) δ δ ε) : PGErrorLE (C : Set (ι → F)) δ ε := by
  classical
  intro f₁ f₂
  by_cases hp : PairCloseTo (C : Set (ι → F)) δ f₁ f₂
  · right
    unfold lineCloseFrac
    have hall : (univ.filter fun γ : F =>
        CloseTo (C : Set (ι → F)) δ (f₁ + γ • f₂)) = univ := by
      refine Finset.eq_univ_iff_forall.mpr fun γ =>
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
      obtain ⟨c₁, hc₁, c₂, hc₂, hd⟩ := hp
      obtain ⟨S, hcard, hagree⟩ := exists_agreeSet_of_relDist_le hd
      refine ⟨c₁ + γ • c₂, C.add_mem hc₁ (C.smul_mem γ hc₂),
        relDist_le_of_eqOn hδ0 hcard fun i hi => ?_⟩
      have h1 : f₁ i = c₁ i := congrArg Prod.fst (hagree i hi)
      have h2 : f₂ i = c₂ i := congrArg Prod.snd (hagree i hi)
      simp [h1, h2]
    rw [hall, Finset.card_univ, div_self (by positivity)]
  · left
    refine le_trans (le_of_eq ?_) (h f₁ f₂)
    unfold lineCloseFrac caBadFrac
    have hfilter : (univ.filter fun γ : F =>
        CloseTo (C : Set (ι → F)) δ (f₁ + γ • f₂))
        = univ.filter fun γ : F =>
            CloseTo (C : Set (ι → F)) δ (f₁ + γ • f₂) ∧
              ¬ PairCloseTo (C : Set (ι → F)) δ f₁ f₂ :=
      Finset.filter_congr fun γ _ => (and_iff_left hp).symm
    rw [hfilter]

/-- Lemma 4.16 of [ABF26] (July 2026 revision): **every** linear code has
MCA error at least `min(⌊δ·n⌋/|F|, 1)`, for any `0 < δ ≤ 1` below its
minimum distance.

The paper's proof uses an information set and the Singleton bound; here we
observe that any coordinate set of size `n − r` works directly: a nonzero
codeword vanishing there would have relative weight `≤ r/n ≤ δ`,
contradicting `δ < δ_min`.  (We add the hypothesis `δ ≤ 1`, implicit in
the paper's `δ < δ_min(C)`, so that the statement also covers degenerate
codes.) -/
theorem mcaError_ge_of_linear (C : Submodule F (ι → F)) (δ : ℚ)
    (hδ0 : 0 < δ) (hδ1 : δ ≤ 1)
    (hmin : ∀ c₁ ∈ C, ∀ c₂ ∈ C, c₁ ≠ c₂ → δ < relDist c₁ c₂) :
    MCAErrorGE (C : Set (ι → F)) δ
      (min ((⌊δ * (Fintype.card ι : ℚ)⌋ : ℚ) / (Fintype.card F : ℚ)) 1) := by
  classical
  set n := Fintype.card ι with hn
  set q := Fintype.card F with hq
  have hq0 : 0 < q := Fintype.card_pos
  have hq0' : (0 : ℚ) < (q : ℚ) := by exact_mod_cast hq0
  -- the number of bad challenges we exhibit
  set r : ℕ := min (⌊δ * (n : ℚ)⌋.toNat) q with hr
  have hfloor0 : (0 : ℤ) ≤ ⌊δ * (n : ℚ)⌋ := Int.floor_nonneg.mpr (by positivity)
  have hfloorval : ((⌊δ * (n : ℚ)⌋.toNat : ℤ)) = ⌊δ * (n : ℚ)⌋ :=
    Int.toNat_of_nonneg hfloor0
  have hfloor_le : (⌊δ * (n : ℚ)⌋ : ℚ) ≤ δ * (n : ℚ) := Int.floor_le _
  have hfloorn : ⌊δ * (n : ℚ)⌋.toNat ≤ n := by
    rw [Int.toNat_le]
    exact_mod_cast Int.floor_le_floor (by nlinarith [hδ1,
      (by positivity : (0 : ℚ) ≤ (n : ℚ))] : δ * (n : ℚ) ≤ ((n : ℕ) : ℚ)) |>.trans
      (le_of_eq (Int.floor_natCast n))
  have hrn : r ≤ n := le_trans (min_le_left _ _) hfloorn
  have hrq : r ≤ q := min_le_right _ _
  have hrfloor : (r : ℚ) ≤ δ * (n : ℚ) := by
    calc (r : ℚ) ≤ ((⌊δ * (n : ℚ)⌋.toNat : ℕ) : ℚ) := by exact_mod_cast min_le_left _ _
      _ = ((⌊δ * (n : ℚ)⌋ : ℤ) : ℚ) := by exact_mod_cast hfloorval
      _ ≤ δ * (n : ℚ) := hfloor_le
  -- choose the support D and an injective enumeration of it inside F
  obtain ⟨D, -, hD⟩ := Finset.exists_subset_card_eq (le_trans hrn
    (le_of_eq (Finset.card_univ (α := ι)).symm))
  have hDF : Fintype.card ↥D ≤ Fintype.card F := by
    rw [Fintype.card_coe, hD]; exact hrq
  obtain ⟨emb⟩ : Nonempty (↥D ↪ F) :=
    Function.Embedding.nonempty_iff_card_le.mpr hDF
  -- the bad line: f₂ = 1_D and f₁ = -γ_x on D
  set f₂ : ι → F := fun i => if i ∈ D then 1 else 0 with hf₂
  set f₁ : ι → F := fun i => if h : i ∈ D then -(emb ⟨i, h⟩) else 0 with hf₁
  refine ⟨f₁, f₂, ?_⟩
  set T : Finset F := Finset.univ.image (fun x : ↥D => emb x) with hT
  have hTcard : T.card = r := by
    rw [hT, Finset.card_image_of_injective _ emb.injective, Finset.card_univ,
      Fintype.card_coe, hD]
  have hmain : (T.card : ℚ) / (q : ℚ) ≤ mcaBadFrac (C : Set (ι → F)) δ f₁ f₂ := by
    apply le_mcaBadFrac
    intro γ hγ
    obtain ⟨x, -, rfl⟩ := Finset.mem_image.mp hγ
    refine ⟨(univ \ D) ∪ {(x : ι)}, ?_, ?_, ?_⟩
    · -- the agreement set is large: |S_x| = n − r + 1 ≥ (1 − δ)·n
      have hx : (x : ι) ∉ univ \ D := fun h => (Finset.mem_sdiff.mp h).2 x.2
      have hcard : ((univ \ D) ∪ {(x : ι)}).card = n - r + 1 := by
        rw [Finset.card_union_of_disjoint (Finset.disjoint_singleton_right.mpr hx),
          Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, hD,
          Finset.card_singleton]
      rw [hcard]
      have hcast : ((n - r + 1 : ℕ) : ℚ) = (n : ℚ) - (r : ℚ) + 1 := by
        push_cast [Nat.cast_sub hrn]
        ring
      rw [hcast]
      nlinarith [hrfloor]
    · -- the combination agrees with the zero codeword on S_x
      refine ⟨0, C.zero_mem, fun i hi => ?_⟩
      rcases Finset.mem_union.mp hi with hi | hi
      · have hiD : i ∉ D := (Finset.mem_sdiff.mp hi).2
        simp [hf₁, hf₂, hiD]
      · have hix : i = (x : ι) := Finset.mem_singleton.mp hi
        subst hix
        simp [hf₁, hf₂, x.2, Subtype.coe_eta]
    · -- but no codeword pair explains (f₁, f₂) on S_x
      rintro ⟨c₁, hc₁, c₂, hc₂, hagree⟩
      have hc₂0 : c₂ = 0 := by
        by_contra hne
        have hd := hmin c₂ hc₂ 0 C.zero_mem hne
        have hclose : relDist c₂ (0 : ι → F) ≤ δ := by
          apply relDist_le_of_eqOn hδ0.le (S := univ \ D)
          · rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, hD]
            have hcast : ((n - r : ℕ) : ℚ) = (n : ℚ) - (r : ℚ) := by
              push_cast [Nat.cast_sub hrn]
              ring
            rw [hcast]
            linarith [hrfloor]
          · intro i hi
            have hiD : i ∉ D := (Finset.mem_sdiff.mp hi).2
            have h2 := (hagree i (Finset.mem_union_left _ hi)).2
            simp only [hf₂, if_neg hiD] at h2
            simp [← h2]
        linarith
      have hx := (hagree (x : ι)
        (Finset.mem_union_right _ (Finset.mem_singleton_self _))).2
      rw [hc₂0] at hx
      simp [hf₂, x.2] at hx
  rw [hTcard] at hmain
  refine le_trans (le_of_eq ?_) hmain
  -- min(⌊δn⌋/q, 1) = r/q
  rcases Nat.lt_or_ge q (⌊δ * (n : ℚ)⌋.toNat) with hlt | hle
  · have hrval : r = q := min_eq_right hlt.le
    have hmineq : min ((⌊δ * (n : ℚ)⌋ : ℚ) / (q : ℚ)) 1 = 1 := by
      refine min_eq_right ?_
      rw [le_div_iff₀ hq0', one_mul]
      calc (q : ℚ) ≤ ((⌊δ * (n : ℚ)⌋.toNat : ℕ) : ℚ) := by exact_mod_cast hlt.le
        _ = ((⌊δ * (n : ℚ)⌋ : ℤ) : ℚ) := by exact_mod_cast hfloorval
    rw [hmineq, hrval, div_self (ne_of_gt hq0')]
  · have hrval : r = ⌊δ * (n : ℚ)⌋.toNat := min_eq_left hle
    have hmineq : min ((⌊δ * (n : ℚ)⌋ : ℚ) / (q : ℚ)) 1
        = (⌊δ * (n : ℚ)⌋ : ℚ) / (q : ℚ) := by
      refine min_eq_left ?_
      rw [div_le_one hq0']
      calc ((⌊δ * (n : ℚ)⌋ : ℤ) : ℚ)
          = ((⌊δ * (n : ℚ)⌋.toNat : ℕ) : ℚ) := by exact_mod_cast hfloorval.symm
        _ ≤ (q : ℚ) := by exact_mod_cast hle
    rw [hmineq, hrval]
    congr 1
    exact_mod_cast hfloorval.symm

end Proxigap
