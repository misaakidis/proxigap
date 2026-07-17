/-
Proxigap: the batching protocol of Construction 6.9 [ABF26] and its
soundness attacks (Lemmas 6.12 and 6.13).

Construction 6.9 is the linear-batching IOR at the heart of BaseFold/
WHIR-style provers: the prover is committed to `f₁, f₂` and claims the
linear values `μ₁ = ⟨m₁, v⟩`, `μ₂ = ⟨m₂, v⟩` of their messages; the
verifier samples `γ ← F` and reduces to the single claim
`(f₁ + γ·f₂, μ₁ + γ·μ₂)`.  We formalize:

* the constrained proximity relation `R̃¹_{C,δ}[v, μ]` (`Rel1Mem`), and
  validity of a pair instance (`PairValid` = membership in
  `R̃²_{C,δ}[v, μ₁, μ₂]`);
* the winning-challenge fraction of Definition 6.11 (`winningFrac`), and
  the soundness-attack predicate `BatchSoundnessGE enc δ ε`: some
  *invalid* instance is accepted on at least an `ε`-fraction of
  challenges;
* **Lemma 6.13**: a correlated-agreement attack (a line far from `C^{≡2}`
  whose combinations are close to `C`) yields a soundness attack with the
  trivial instance `v = 0`, `μ₁ = μ₂ = 0` (`batchSoundnessGE_of_line`,
  with `caBadFrac_ge_one_forall` extracting per-challenge badness from the
  `ε_ca = 1` certificates of `Proxigap.Instances.*`);
* **Lemma 6.12** repackaged: the winning-set bound of `Proxigap.Attack`
  in fraction form — a full pair list `Λ` with `0 < |Λ| < |F|` gives an
  invalid instance accepted with probability `≥ |Λ|/(|F| + 2|Λ|)`
  (`batchSoundnessGE_of_pairList`);
* the Reed–Solomon encoder `RSEnc` as a linear map
  `(Fin k → F) →ₗ (↥L → F)` with image exactly `RSCode F L k`
  (`RSEnc_mem_code`, `exists_RSEnc_eq`), so code-level certificates
  transfer to the encoder language of the protocol.

`Proxigap.Instances.F97` instantiates all of this into a fully certified
protocol break: soundness error `1` above the Johnson radius.
-/
import Proxigap.Attack
import Proxigap.Agreement

namespace Proxigap

open Finset Matrix Polynomial

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-! ### Construction 6.9: relations, validity, winning fraction -/

/-- Membership in the relaxed constrained relation `R̃¹_{C,δ}[v, μ]`:
`f` is `δ`-close to the encoding of a message with `⟨v, m⟩ = μ`. -/
def Rel1Mem (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ) (v : κ → F) (μ : F)
    (f : ι → F) : Prop :=
  ∃ m : κ → F, relDist f (enc m) ≤ δ ∧ dotProduct v m = μ

/-- Validity of the pair instance `(v, μ₁, μ₂)` with implicit input
`(f₁, f₂)`: membership in `R̃²_{C,δ}[v, μ₁, μ₂]` — the pair is `δ`-close
(in the interleaved metric) to encodings of messages satisfying both
claimed linear values. -/
def PairValid (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ) (v : κ → F) (μ₁ μ₂ : F)
    (f₁ f₂ : ι → F) : Prop :=
  ∃ m₁ m₂ : κ → F,
    relDist (fun i => (f₁ i, f₂ i)) (fun i => (enc m₁ i, enc m₂ i)) ≤ δ ∧
    dotProduct v m₁ = μ₁ ∧ dotProduct v m₂ = μ₂

/-- The winning fraction of Definition 6.11: the fraction of challenges
`γ` for which the folded word `f₁ + γ·f₂` satisfies the folded claim
`μ₁ + γ·μ₂`. -/
noncomputable def winningFrac (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) (v : κ → F) (μ₁ μ₂ : F) : ℚ :=
  by classical exact
    ((univ.filter fun γ : F =>
        Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)).card : ℚ) /
      (Fintype.card F : ℚ)

/-- Soundness-attack predicate for Construction 6.9 (Definition 6.11): an
*invalid* instance that the verifier nonetheless accepts on at least an
`ε`-fraction of the challenges. -/
def BatchSoundnessGE (enc : (κ → F) →ₗ[F] (ι → F)) (δ ε : ℚ) : Prop :=
  ∃ (f₁ f₂ : ι → F) (v : κ → F) (μ₁ μ₂ : F),
    ¬ PairValid enc δ v μ₁ μ₂ f₁ f₂ ∧
    ε ≤ winningFrac enc δ f₁ f₂ v μ₁ μ₂

omit [DecidableEq ι] [DecidableEq κ] in
/-- Interface lemma: a set `T` of winning challenges lower-bounds the
winning fraction. -/
theorem le_winningFrac (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) (v : κ → F) (μ₁ μ₂ : F) (T : Finset F)
    (hwin : ∀ γ ∈ T, Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)) :
    (T.card : ℚ) / (Fintype.card F : ℚ) ≤ winningFrac enc δ f₁ f₂ v μ₁ μ₂ := by
  classical
  unfold winningFrac
  have hsub : T ⊆ univ.filter fun γ : F =>
      Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂) := fun γ hγ =>
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, hwin γ hγ⟩
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right
    (by exact_mod_cast Finset.card_le_card hsub) (by positivity)

/-! ### Lemma 6.13: a CA attack is a soundness attack -/

omit [DecidableEq ι] [DecidableEq κ] in
/-- **Lemma 6.13 of [ABF26]** (attack form).  If the pair `(f₁, f₂)` is
far from every encoded pair, while for every `γ ∈ T` the folded word
`f₁ + γ·f₂` is close to some encoding, then the trivial instance `v = 0`,
`μ₁ = μ₂ = 0` is invalid yet wins on all of `T`:  the soundness error of
Construction 6.9 is at least `|T|/|F|` — i.e. at least `ε_ca(C, δ)`. -/
theorem batchSoundnessGE_of_line (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) (T : Finset F)
    (hclose : ∀ γ ∈ T, ∃ m : κ → F, relDist (f₁ + γ • f₂) (enc m) ≤ δ)
    (hfar : ∀ m₁ m₂ : κ → F,
      ¬ relDist (fun i => (f₁ i, f₂ i)) (fun i => (enc m₁ i, enc m₂ i)) ≤ δ) :
    BatchSoundnessGE enc δ ((T.card : ℚ) / (Fintype.card F : ℚ)) := by
  refine ⟨f₁, f₂, 0, 0, 0, ?_, ?_⟩
  · rintro ⟨m₁, m₂, hd, -, -⟩
    exact hfar m₁ m₂ hd
  · refine le_winningFrac enc δ f₁ f₂ 0 0 0 T fun γ hγ => ?_
    obtain ⟨m, hm⟩ := hclose γ hγ
    exact ⟨m, hm, by simp [zero_dotProduct]⟩

omit [DecidableEq ι] in
/-- Extract per-challenge badness from a saturated CA bad fraction: if
`caBadFrac ≥ 1` then *every* challenge is bad. -/
theorem caBadFrac_ge_one_forall {C : Set (ι → F)} {δfld δint : ℚ}
    {f₁ f₂ : ι → F} (h : 1 ≤ caBadFrac C δfld δint f₁ f₂) :
    ∀ γ : F, CloseTo C δfld (f₁ + γ • f₂) ∧ ¬ PairCloseTo C δint f₁ f₂ := by
  classical
  unfold caBadFrac at h
  have h0 : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos
  rw [le_div_iff₀ h0, one_mul] at h
  set p : F → Prop := fun γ =>
    CloseTo C δfld (f₁ + γ • f₂) ∧ ¬ PairCloseTo C δint f₁ f₂ with hp
  have hcard : Fintype.card F ≤ (univ.filter p).card := by exact_mod_cast h
  have huniv : (univ.filter p) = (univ : Finset F) :=
    Finset.eq_of_subset_of_card_le (Finset.filter_subset _ _)
      (by rw [Finset.card_univ]; exact hcard)
  intro γ
  have hγ : γ ∈ univ.filter p := by rw [huniv]; exact Finset.mem_univ γ
  exact (Finset.mem_filter.mp hγ).2

/-! ### Lemma 6.12 in fraction form -/

omit [DecidableEq ι] in
/-- **Lemma 6.12 of [ABF26]**, soundness-error form: a full pair list `Λ`
with `0 < |Λ| < |F|` yields an invalid instance accepted with probability
at least `|Λ|/(|F| + 2·|Λ|)`. -/
theorem batchSoundnessGE_of_pairList (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) (Λ : Finset ((κ → F) × (κ → F)))
    (hΛ : ∀ p : (κ → F) × (κ → F),
      p ∈ Λ ↔ relDist (fun i => (f₁ i, f₂ i))
          (fun i => (enc p.1 i, enc p.2 i)) ≤ δ)
    (hne : Λ.Nonempty) (hsize : Λ.card < Fintype.card F) :
    BatchSoundnessGE enc δ
      ((Λ.card : ℚ) / ((Fintype.card F : ℚ) + 2 * (Λ.card : ℚ))) := by
  classical
  obtain ⟨v, μ₁, μ₂, Γ, hinv, hwin, hbound⟩ :=
    winning_set_lower_bound enc δ f₁ f₂ Λ hΛ hne hsize
  refine ⟨f₁, f₂, v, μ₁, μ₂, ?_, ?_⟩
  · rintro ⟨m₁, m₂, hd, -, h2⟩
    exact hinv m₁ m₂ hd h2
  · have hΓ : (Γ.card : ℚ) / (Fintype.card F : ℚ)
        ≤ winningFrac enc δ f₁ f₂ v μ₁ μ₂ := by
      refine le_winningFrac enc δ f₁ f₂ v μ₁ μ₂ Γ fun γ hγ => ?_
      obtain ⟨m, hm, hdot⟩ := hwin γ hγ
      exact ⟨m, hm, hdot⟩
    refine le_trans ?_ hΓ
    have h0 : (0 : ℚ) < (Fintype.card F : ℚ) := by
      exact_mod_cast Fintype.card_pos
    have hlam0 : (0 : ℚ) ≤ (Λ.card : ℚ) := by positivity
    have hden : (0 : ℚ) < (Fintype.card F : ℚ) + 2 * (Λ.card : ℚ) := by
      linarith
    rw [div_le_div_iff₀ hden h0]
    linarith [hbound]

/-! ### The Reed–Solomon encoder -/

section RSEncoder

variable (L : Finset F) (k : ℕ)

/-- The Reed–Solomon encoder: coefficient vectors to evaluations on `L`.
Its image is exactly `RSCode F L k` (`RSEnc_mem_code`, `exists_RSEnc_eq`). -/
def RSEnc : (Fin k → F) →ₗ[F] (↥L → F) where
  toFun m := fun x => ∑ j : Fin k, m j * (x : F) ^ (j : ℕ)
  map_add' m m' := funext fun x => by
    simp only [Pi.add_apply]
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  map_smul' c m := funext fun x => by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring

omit [Fintype F] [DecidableEq F] in
/-- Every encoding is a Reed–Solomon codeword. -/
theorem RSEnc_mem_code (m : Fin k → F) : RSEnc L k m ∈ RSCode F L k := by
  classical
  refine ⟨∑ j : Fin k, C (m j) * X ^ (j : ℕ), ?_, fun x => ?_⟩
  · refine lt_of_le_of_lt (Polynomial.degree_sum_le _ _) ?_
    rw [Finset.sup_lt_iff (by exact_mod_cast WithBot.bot_lt_coe k)]
    intro j _
    exact lt_of_le_of_lt (Polynomial.degree_C_mul_X_pow_le _ _)
      (by exact_mod_cast j.2)
  · simp [RSEnc, Polynomial.eval_finsetSum]

omit [Fintype F] [DecidableEq F] in
/-- Every Reed–Solomon codeword is an encoding (for `k > 0`): take the
coefficient vector of its polynomial. -/
theorem exists_RSEnc_eq (hk : 0 < k) {f : ↥L → F} (hf : f ∈ RSCode F L k) :
    ∃ m : Fin k → F, RSEnc L k m = f := by
  classical
  obtain ⟨p, hdeg, heval⟩ := hf
  have hnd : p.natDegree < k := by
    rcases eq_or_ne p 0 with rfl | hp0
    · simpa using hk
    · exact (Polynomial.natDegree_lt_iff_degree_lt hp0).mpr hdeg
  refine ⟨fun j => p.coeff (j : ℕ), funext fun x => ?_⟩
  have h1 : RSEnc L k (fun j => p.coeff (j : ℕ)) x
      = ∑ i ∈ Finset.range k, p.coeff i * (x : F) ^ i := by
    simp only [RSEnc, LinearMap.coe_mk, AddHom.coe_mk]
    exact Fin.sum_univ_eq_sum_range (fun i => p.coeff i * (x : F) ^ i) k
  rw [h1, ← Polynomial.eval_eq_sum_range' hnd, heval x]

end RSEncoder

end Proxigap
