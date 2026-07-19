/-
Proxigap: the line dichotomy and the reduction of MCA to the cluster kernel.

Formalizes, in the vocabulary of [ABF26] (ePrint 2026/680) §4 and [GG25]
(line decoding, Definition 3.1; relation Theorem 3.5 = [ABF26] Thm 4.22),
the bridge of `bridging_lemma.md` / `lines_above_johnson.md`:

* anatomy of a line `{f₁ + γ·f₂}`: the zero set `Z(f₂)`, persistent
  agreement `P(c)`, sporadic agreement `spor_γ(c)`, and the pointwise
  dichotomy (agreement at two distinct challenges forces `f₂ i = 0`);
* the sporadic challenge cap (dichotomy Lemma 2): each off-`Z` coordinate
  serves exactly one challenge, so `Σ_γ spor_γ(c) ≤ n − |Z|` and a
  codeword carries a `(t+1)`-cluster at at most `⌊(n−|Z|)/(t+1)⌋`
  challenges — the sharp constants of `bridging_lemma.md` B1;
* `LineKernel` — THE single unproved hypothesis: per-line bounds on the
  cluster class (`N_t`) and the persistent class (`L_pers`).  The
  subfield-aware cluster-count conjecture (draft note §7,
  `bridging_lemma.md` B7) is exactly a numerical supply of it;
* `mcaBadFrac_le_of_line_classBounds` (per line, sharp constants),
  `mcaErrorLE_of_lineKernel_sharp`, and the coarse corollary
  `mcaErrorLE_of_lineKernel`: the kernel implies
  `ε_mca(C, δ) ≤ (N̄·⌊n/(t+1)⌋ + n·L̄)/|F|` at EVERY distance `δ`.  The
  relation mechanism of Thm 4.22 (n+1 witness sets in an n-set, one
  covered by the rest; two challenges kill the generator pointwise) is
  proved inline; constant collinear witnesses `(c, 0)` suffice;
* `mcaBadFrac_le_of_scalar` — B2 in MCA-endpoint form, strictly stronger
  than the prose version: on a degenerate line `f₂ = s • f₁` the scaling
  automorphism transports any combination witness to a pair witness, so
  the bad fraction is at most `1/|F|` with NO list hypothesis;
* `mcaErrorLE_of_lineKernel_nonscalar` — the B3-faithful composite: the
  kernel is required only on non-degenerate lines.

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

/-! ### The sporadic challenge cap (dichotomy Lemma 2, sharp constants) -/

/-- Each off-`Z` coordinate serves exactly one challenge, so the total
sporadic agreement of a codeword across all challenges is at most
`n − |Z|`. -/
theorem sum_sporAgr_le (f₁ f₂ c : ι → F) :
    ∑ γ : F, sporAgr f₁ f₂ γ c ≤ Fintype.card ι - (zeroSet f₂).card := by
  classical
  have key : ∀ i ∈ univ \ zeroSet f₂,
      (univ.filter fun γ : F => c i = f₁ i + γ * f₂ i).card ≤ 1 := by
    intro i hi
    have hz : f₂ i ≠ 0 := by
      have := (mem_sdiff.mp hi).2
      simpa [zeroSet, mem_filter] using this
    refine card_le_one.mpr fun γ hγ γ' hγ' => ?_
    have e1 := (mem_filter.mp hγ).2
    have e2 := (mem_filter.mp hγ').2
    have h3 : γ * f₂ i = γ' * f₂ i := add_left_cancel (e1.symm.trans e2)
    exact mul_right_cancel₀ hz h3
  calc ∑ γ : F, sporAgr f₁ f₂ γ c
      = ∑ γ : F, ∑ i ∈ univ \ zeroSet f₂,
          (if c i = f₁ i + γ * f₂ i then 1 else 0) := by
        simp only [sporAgr, card_filter]
    _ = ∑ i ∈ univ \ zeroSet f₂, ∑ γ : F,
          (if c i = f₁ i + γ * f₂ i then 1 else 0) := sum_comm
    _ = ∑ i ∈ univ \ zeroSet f₂,
          (univ.filter fun γ : F => c i = f₁ i + γ * f₂ i).card := by
        simp only [← card_filter]
    _ ≤ ∑ _i ∈ univ \ zeroSet f₂, 1 := sum_le_sum key
    _ = (univ \ zeroSet f₂).card := by simp
    _ = Fintype.card ι - (zeroSet f₂).card := by
        rw [card_sdiff, inter_univ, card_univ]

/-- Markov over the challenge axis: a codeword carries a `(t+1)`-cluster at
at most `⌊(n − |Z|)/(t+1)⌋` challenges — the sharp per-codeword fiber cap
of `bridging_lemma.md` B1. -/
theorem card_sporChallenges_le (f₁ f₂ c : ι → F) (t : ℕ) :
    (univ.filter fun γ : F => t + 1 ≤ sporAgr f₁ f₂ γ c).card
      ≤ (Fintype.card ι - (zeroSet f₂).card) / (t + 1) := by
  classical
  rw [Nat.le_div_iff_mul_le (Nat.succ_pos t)]
  calc (univ.filter fun γ : F => t + 1 ≤ sporAgr f₁ f₂ γ c).card * (t + 1)
      = (univ.filter fun γ : F => t + 1 ≤ sporAgr f₁ f₂ γ c).card • (t + 1) :=
        (smul_eq_mul _ _).symm
    _ ≤ ∑ γ ∈ univ.filter fun γ : F => t + 1 ≤ sporAgr f₁ f₂ γ c,
          sporAgr f₁ f₂ γ c :=
        card_nsmul_le_sum _ _ _ fun γ hγ => (mem_filter.mp hγ).2
    _ ≤ ∑ γ : F, sporAgr f₁ f₂ γ c :=
        sum_le_sum_of_subset (filter_subset _ _)
    _ ≤ Fintype.card ι - (zeroSet f₂).card := sum_sporAgr_le f₁ f₂ c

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

omit [Fintype F] in
/-- No codeword can be the chosen MCA-bad witness at more than `card ι`
challenges: the relation mechanism of [ABF26] Thm 4.22, constant-family
case.  n+1 witness sets pigeonhole into a covered one; agreement with the
same codeword at two distinct challenges kills the generator pointwise;
the pair `(c₀, 0)` then witnesses pair-agreement, contradicting badness. -/
theorem heavy_fiber_false {C : Set (ι → F)} (h0 : (0 : ι → F) ∈ C)
    {δ : ℚ} {f₁ f₂ c₀ : ι → F} (hc₀ : c₀ ∈ C) {T : Finset F}
    (hwit : ∀ γ ∈ T, ∃ S : Finset ι,
        (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
        (∀ i ∈ S, (f₁ + γ • f₂) i = c₀ i) ∧ ¬ PairAgreesOn C S f₁ f₂)
    (hT : Fintype.card ι < T.card) : False := by
  classical
  choose Sw _hSw hagr hnp using hwit
  set Ws : F → Finset ι := fun γ => if h : γ ∈ T then Sw γ h else ∅
    with hWsdef
  obtain ⟨γs, hγsT, hcover⟩ := exists_covered_witness T Ws hT
  have hWseqs : Ws γs = Sw γs hγsT := by rw [hWsdef]; exact dif_pos hγsT
  have hpair : PairAgreesOn C (Sw γs hγsT) f₁ f₂ := by
    refine ⟨c₀, hc₀, 0, h0, fun i hi => ?_⟩
    have hstar : c₀ i = f₁ i + γs * f₂ i := by
      have h := hagr γs hγsT i hi
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using h.symm
    obtain ⟨γ', hγ'T, hne, hi'⟩ := hcover i (by rw [hWseqs]; exact hi)
    have hWseq' : Ws γ' = Sw γ' hγ'T := by rw [hWsdef]; exact dif_pos hγ'T
    have hprime : c₀ i = f₁ i + γ' * f₂ i := by
      have h := hagr γ' hγ'T i (by rw [← hWseq']; exact hi')
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using h.symm
    have h2 := eq_and_zero_of_two_challenges
      (γ := γs) (γ' := γ') (fun h => hne h.symm) hstar hprime
    exact ⟨h2.2.symm, by simp [h2.1]⟩
  exact hnp γs hγsT hpair

/-! ### The kernel and the composite theorems -/

/-- **The kernel** — the single unproved hypothesis of this module: uniform
per-line bounds on the two codeword classes of a line, the *cluster class*
(the `N_t` of the draft note, at sporadic threshold `t+1`) and the
*persistent class* (`L_pers((1−δ)·n − t)`).  The subfield-aware
cluster-count conjecture (draft note §7 / `bridging_lemma.md` B7) is
exactly a numerical supply of this hypothesis; `experiments/` contains the
census evidence.

CAVEAT (B10): as stated — quantified over ALL lines — this hypothesis is
provably unsupplyable with useful constants: a generator near a codeword
(f₂ = v + small) carries the harmless family c₀ + γ·v of ≈ |𝔽| cluster
codewords (`experiments/verify_translation.py`).  Since `mcaBadFrac` is
invariant under translating either word by a codeword
(`mcaBadFrac_translate`), it suffices to supply the bounds for ONE
representative of each translation class — see
`mcaErrorLE_of_lineKernel_upToTranslation`, the form the conjecture
actually feeds. -/
def LineKernel (C : Set (ι → F)) (δ : ℚ) (t Nb Lb : ℕ) : Prop :=
  ∀ f₁ f₂ : ι → F,
    {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c}.ncard ≤ Nb ∧
    {c | c ∈ C ∧
      (1 - δ) * (Fintype.card ι : ℚ) - t ≤ (persAgr f₁ f₂ c : ℚ)}.ncard ≤ Lb

/-- Per-line sharp bound (`bridging_lemma.md` B1 with its true constants):
class bounds for ONE line imply
`mcaBadFrac ≤ (N̄·⌊n/(t+1)⌋ + n·L̄)/|F|`.  Cluster-class codewords are
challenge-capped by `card_sporChallenges_le`; persistent-class codewords
are capped at `n` by `heavy_fiber_false` (the constant-family escape). -/
theorem mcaBadFrac_le_of_line_classBounds (C : Set (ι → F))
    (h0 : (0 : ι → F) ∈ C) (δ : ℚ) (t Nb Lb : ℕ) (f₁ f₂ : ι → F)
    (hN : {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c}.ncard ≤ Nb)
    (hL : {c | c ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
          ≤ (persAgr f₁ f₂ c : ℚ)}.ncard ≤ Lb) :
    mcaBadFrac C δ f₁ f₂ ≤
      ((Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb : ℕ) : ℚ) /
        (Fintype.card F : ℚ) := by
  classical
  unfold mcaBadFrac
  have key : (univ.filter fun γ : F => ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂).card
      ≤ Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb := by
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
    have hWceq : ∀ γ (h : γ ∈ bad), Wc γ = (W γ h).1 := fun γ h => by
      rw [hWcdef]; exact dif_pos h
    set pcond : (ι → F) → Prop := fun c =>
      (1 - δ) * (Fintype.card ι : ℚ) - t ≤ (persAgr f₁ f₂ c : ℚ) with hpcond
    -- every fiber is at most n (constant-family escape, Thm 4.22 mechanism)
    have hfib : ∀ c₀ ∈ bad.image Wc,
        (bad.filter fun γ => Wc γ = c₀).card ≤ Fintype.card ι := by
      intro c₀ hc₀mem
      by_contra hgt
      push Not at hgt
      obtain ⟨γ₀, hγ₀, hγ₀eq⟩ := mem_image.mp hc₀mem
      have hc₀C : c₀ ∈ C := by
        rw [← hγ₀eq, hWceq γ₀ hγ₀]; exact hWC γ₀ hγ₀
      refine heavy_fiber_false (δ := δ) (f₁ := f₁) (f₂ := f₂) h0 hc₀C
        (T := bad.filter fun γ => Wc γ = c₀) ?_ hgt
      intro γ hγT
      have hγbad := (mem_filter.mp hγT).1
      have hWcγ : Wc γ = c₀ := (mem_filter.mp hγT).2
      refine ⟨(W γ hγbad).2, hWS γ hγbad, fun i hi => ?_, hWnp γ hγbad⟩
      have h := hWagr γ hγbad i hi
      rw [← hWceq γ hγbad, hWcγ] at h
      exact h
    have hsum : bad.card
        = ∑ c ∈ bad.image Wc, (bad.filter fun γ => Wc γ = c).card :=
      card_eq_sum_card_fiberwise fun γ hγ => mem_image_of_mem _ hγ
    have hsplit :
        ∑ c ∈ (bad.image Wc).filter pcond,
            (bad.filter fun γ => Wc γ = c).card
          + ∑ c ∈ (bad.image Wc).filter (fun c => ¬ pcond c),
              (bad.filter fun γ => Wc γ = c).card
        = ∑ c ∈ bad.image Wc, (bad.filter fun γ => Wc γ = c).card :=
      sum_filter_add_sum_filter_not _ _ _
    -- persistent part: at most L̄ codewords, at most n challenges each
    have hLcard : ((bad.image Wc).filter pcond).card ≤ Lb := by
      have hsub : (↑((bad.image Wc).filter pcond) : Set (ι → F)) ⊆
          {c | c ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
            ≤ (persAgr f₁ f₂ c : ℚ)} := by
        intro c hc
        rw [mem_coe, mem_filter] at hc
        obtain ⟨hcK, hcp⟩ := hc
        obtain ⟨γ, hγ, rfl⟩ := mem_image.mp hcK
        exact ⟨by rw [hWceq γ hγ]; exact hWC γ hγ, hcp⟩
      calc ((bad.image Wc).filter pcond).card
          = (↑((bad.image Wc).filter pcond) : Set (ι → F)).ncard :=
            (Set.ncard_coe_finset _).symm
        _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)
        _ ≤ Lb := hL
    have hLsum : ∑ c ∈ (bad.image Wc).filter pcond,
        (bad.filter fun γ => Wc γ = c).card
        ≤ Fintype.card ι * Lb := by
      calc ∑ c ∈ (bad.image Wc).filter pcond,
            (bad.filter fun γ => Wc γ = c).card
          ≤ ((bad.image Wc).filter pcond).card • Fintype.card ι :=
            sum_le_card_nsmul _ _ _ fun c hc =>
              hfib c (mem_of_mem_filter c hc)
        _ = ((bad.image Wc).filter pcond).card * Fintype.card ι :=
            smul_eq_mul _ _
        _ ≤ Lb * Fintype.card ι := Nat.mul_le_mul_right _ hLcard
        _ = Fintype.card ι * Lb := Nat.mul_comm _ _
    -- sporadic part: at most N̄ codewords, at most ⌊n/(t+1)⌋ challenges each
    have hNcard : ((bad.image Wc).filter (fun c => ¬ pcond c)).card ≤ Nb := by
      have hsub : (↑((bad.image Wc).filter (fun c => ¬ pcond c)) :
          Set (ι → F)) ⊆
          {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c} := by
        intro c hc
        rw [mem_coe, mem_filter] at hc
        obtain ⟨hcK, hcnp⟩ := hc
        obtain ⟨γ, hγ, rfl⟩ := mem_image.mp hcK
        have hC := hWC γ hγ
        rw [hWceq γ hγ] at hcnp ⊢
        rcases persistent_or_cluster (hWS γ hγ) (hWagr γ hγ) with hp | hs
        · exact absurd hp hcnp
        · exact ⟨hC, γ, hs⟩
      calc ((bad.image Wc).filter (fun c => ¬ pcond c)).card
          = (↑((bad.image Wc).filter (fun c => ¬ pcond c)) :
              Set (ι → F)).ncard := (Set.ncard_coe_finset _).symm
        _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)
        _ ≤ Nb := hN
    have hNfib : ∀ c ∈ (bad.image Wc).filter (fun c => ¬ pcond c),
        (bad.filter fun γ => Wc γ = c).card
          ≤ Fintype.card ι / (t + 1) := by
      intro c hc
      have hcnp := (mem_filter.mp hc).2
      have hsub2 : bad.filter (fun γ => Wc γ = c)
          ⊆ univ.filter fun γ : F => t + 1 ≤ sporAgr f₁ f₂ γ c := by
        intro γ hγT
        have hγbad := (mem_filter.mp hγT).1
        have hWcγ : Wc γ = c := (mem_filter.mp hγT).2
        refine mem_filter.mpr ⟨mem_univ _, ?_⟩
        rcases persistent_or_cluster (hWS γ hγbad) (hWagr γ hγbad)
          with hp | hs
        · rw [← hWceq γ hγbad, hWcγ] at hp
          exact absurd hp hcnp
        · rw [← hWceq γ hγbad, hWcγ] at hs
          exact hs
      calc (bad.filter fun γ => Wc γ = c).card
          ≤ _ := card_le_card hsub2
        _ ≤ (Fintype.card ι - (zeroSet f₂).card) / (t + 1) :=
            card_sporChallenges_le f₁ f₂ c t
        _ ≤ Fintype.card ι / (t + 1) :=
            Nat.div_le_div_right (Nat.sub_le _ _)
    have hNsum : ∑ c ∈ (bad.image Wc).filter (fun c => ¬ pcond c),
        (bad.filter fun γ => Wc γ = c).card
        ≤ Nb * (Fintype.card ι / (t + 1)) := by
      calc ∑ c ∈ (bad.image Wc).filter (fun c => ¬ pcond c),
            (bad.filter fun γ => Wc γ = c).card
          ≤ ((bad.image Wc).filter (fun c => ¬ pcond c)).card
              • (Fintype.card ι / (t + 1)) :=
            sum_le_card_nsmul _ _ _ hNfib
        _ = ((bad.image Wc).filter (fun c => ¬ pcond c)).card
              * (Fintype.card ι / (t + 1)) := smul_eq_mul _ _
        _ ≤ Nb * (Fintype.card ι / (t + 1)) :=
            Nat.mul_le_mul_right _ hNcard
    calc bad.card
        = ∑ c ∈ bad.image Wc, (bad.filter fun γ => Wc γ = c).card := hsum
      _ = ∑ c ∈ (bad.image Wc).filter pcond,
            (bad.filter fun γ => Wc γ = c).card
          + ∑ c ∈ (bad.image Wc).filter (fun c => ¬ pcond c),
              (bad.filter fun γ => Wc γ = c).card := hsplit.symm
      _ ≤ Fintype.card ι * Lb + Nb * (Fintype.card ι / (t + 1)) :=
          Nat.add_le_add hLsum hNsum
      _ = Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb :=
          Nat.add_comm _ _
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast key) (by positivity)

/-- The bridge with sharp constants (`bridging_lemma.md` B1 + B3): the
kernel implies `ε_mca(C, δ) ≤ (N̄·⌊n/(t+1)⌋ + n·L̄)/|F|` at every `δ`. -/
theorem mcaErrorLE_of_lineKernel_sharp (C : Set (ι → F))
    (h0 : (0 : ι → F) ∈ C) (δ : ℚ) (t Nb Lb : ℕ)
    (hK : LineKernel C δ t Nb Lb) :
    MCAErrorLE C δ
      (((Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb : ℕ) : ℚ) /
        (Fintype.card F : ℚ)) :=
  fun f₁ f₂ => mcaBadFrac_le_of_line_classBounds C h0 δ t Nb Lb f₁ f₂
    (hK f₁ f₂).1 (hK f₁ f₂).2

/-- Coarse corollary (the original form): `ε_mca ≤ n·(N̄+L̄)/|F|`. -/
theorem mcaErrorLE_of_lineKernel (C : Set (ι → F)) (h0 : (0 : ι → F) ∈ C)
    (δ : ℚ) (t Nb Lb : ℕ) (hK : LineKernel C δ t Nb Lb) :
    MCAErrorLE C δ
      (((Fintype.card ι * (Nb + Lb) : ℕ) : ℚ) / (Fintype.card F : ℚ)) := by
  intro f₁ f₂
  refine le_trans (mcaBadFrac_le_of_line_classBounds C h0 δ t Nb Lb f₁ f₂
    (hK f₁ f₂).1 (hK f₁ f₂).2) ?_
  have hnat : Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb
      ≤ Fintype.card ι * (Nb + Lb) := by
    have h1 : Nb * (Fintype.card ι / (t + 1)) ≤ Nb * Fintype.card ι :=
      Nat.mul_le_mul_left _ (Nat.div_le_self _ _)
    calc Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb
        ≤ Nb * Fintype.card ι + Fintype.card ι * Lb :=
          Nat.add_le_add_right h1 _
      _ = Fintype.card ι * Nb + Fintype.card ι * Lb := by
          rw [Nat.mul_comm Nb]
      _ = Fintype.card ι * (Nb + Lb) := (Nat.mul_add _ _ _).symm
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hnat) (by positivity)

/-! ### Degenerate lines (`bridging_lemma.md` B2, MCA-endpoint form) -/

omit [DecidableEq ι] in
/-- B2, strengthened at the MCA endpoint: on a scalar line `f₂ = s • f₁`
(including `s = 0`), mutual correlated agreement can fail at no challenge
except the single `γ` with `1 + γ·s = 0` — the scaling automorphism
transports any combination witness `c` to the pair witness
`((1+γs)⁻¹ • c, s • (1+γs)⁻¹ • c)`.  So the bad fraction is at most
`1/|F|`, with no cluster or list hypothesis at all.  (Stronger than the
prose B2, which bounded the harder notion of line decodability and paid a
`|Λ(C,δ)|` factor.) -/
theorem mcaBadFrac_le_of_scalar (C : Submodule F (ι → F)) (δ : ℚ)
    (f₁ : ι → F) (s : F) :
    mcaBadFrac (C : Set (ι → F)) δ f₁ (s • f₁)
      ≤ 1 / (Fintype.card F : ℚ) := by
  classical
  unfold mcaBadFrac
  have hsub : (univ.filter fun γ : F => ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      AgreesOn (C : Set (ι → F)) S (f₁ + γ • s • f₁) ∧
      ¬ PairAgreesOn (C : Set (ι → F)) S f₁ (s • f₁))
      ⊆ univ.filter fun γ : F => 1 + γ * s = 0 := by
    intro γ hγ
    obtain ⟨S, _hS, ⟨c, hcC, hagr⟩, hnp⟩ := (mem_filter.mp hγ).2
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    by_contra hunit
    apply hnp
    refine ⟨(1 + γ * s)⁻¹ • c, C.smul_mem _ hcC,
      s • (1 + γ * s)⁻¹ • c, C.smul_mem _ (C.smul_mem _ hcC),
      fun i hi => ?_⟩
    have h := hagr i hi
    have h' : f₁ i + γ * (s * f₁ i) = c i := by
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using h
    have h'' : (1 + γ * s) * f₁ i = c i := by
      rw [add_mul, one_mul, mul_assoc]; exact h'
    have hf : f₁ i = (1 + γ * s)⁻¹ * c i := by
      rw [← h'', inv_mul_cancel_left₀ hunit]
    constructor
    · simpa [Pi.smul_apply, smul_eq_mul] using hf
    · have hsf : s * f₁ i = s * ((1 + γ * s)⁻¹ * c i) := by rw [← hf]
      simpa [Pi.smul_apply, smul_eq_mul] using hsf
  have hone : (univ.filter fun γ : F => 1 + γ * s = 0).card ≤ 1 := by
    refine card_le_one.mpr fun γ hγ γ' hγ' => ?_
    have e1 := (mem_filter.mp hγ).2
    have e2 := (mem_filter.mp hγ').2
    have hs : s ≠ 0 := by
      intro h
      rw [h, mul_zero, add_zero] at e1
      exact one_ne_zero e1
    have h3 : γ * s = γ' * s := add_left_cancel (e1.trans e2.symm)
    exact mul_right_cancel₀ hs h3
  have hcard := le_trans (card_le_card hsub) hone
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) (by positivity)

/-- The B3-faithful composite: the kernel is required only on
NON-degenerate lines (`f₂ ∉ 𝔽·f₁`); scalar lines are handled
unconditionally by `mcaBadFrac_le_of_scalar`.  Sharp constants, `+1` for
the scalar challenge.  CAVEAT: the hypothesis here is still unsupplyable
on near-codeword generators (B10); the supply-ready form is
`mcaErrorLE_of_lineKernel_main`. -/
theorem mcaErrorLE_of_lineKernel_nonscalar (C : Submodule F (ι → F))
    (δ : ℚ) (t Nb Lb : ℕ)
    (hK : ∀ f₁ f₂ : ι → F, (∀ s : F, f₂ ≠ s • f₁) →
      {c | c ∈ (C : Set (ι → F)) ∧
        ∃ γ : F, t + 1 ≤ sporAgr f₁ f₂ γ c}.ncard ≤ Nb ∧
      {c | c ∈ (C : Set (ι → F)) ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
        ≤ (persAgr f₁ f₂ c : ℚ)}.ncard ≤ Lb) :
    MCAErrorLE (C : Set (ι → F)) δ
      (((Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb + 1 : ℕ) : ℚ) /
        (Fintype.card F : ℚ)) := by
  intro f₁ f₂
  by_cases hsc : ∃ s : F, f₂ = s • f₁
  · obtain ⟨s, rfl⟩ := hsc
    refine le_trans (mcaBadFrac_le_of_scalar C δ f₁ s) ?_
    rw [div_eq_mul_inv, div_eq_mul_inv]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact_mod_cast Nat.le_add_left 1 _
  · push Not at hsc
    obtain ⟨hN, hL⟩ := hK f₁ f₂ hsc
    refine le_trans (mcaBadFrac_le_of_line_classBounds
      (C : Set (ι → F)) C.zero_mem δ t Nb Lb f₁ f₂ hN hL) ?_
    rw [div_eq_mul_inv, div_eq_mul_inv]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact_mod_cast Nat.le_succ _

/-! ### Concentration and rigidity (`bridging_lemma.md` B4–B5) -/

omit [Fintype ι] [Fintype F] [DecidableEq F] in
/-- B4(i), slope extraction (pointwise form): two clusters at distinct
challenges force the slope word `(γ₁−γ₂)⁻¹·(c₁−c₂)` to agree with the
generator on the overlap of their agreement sets. -/
theorem slope_agrees_on_inter {f₁ f₂ c₁ c₂ : ι → F} {γ₁ γ₂ : F}
    {S₁ S₂ : Finset ι} (hne : γ₁ ≠ γ₂)
    (h₁ : ∀ i ∈ S₁, c₁ i = f₁ i + γ₁ * f₂ i)
    (h₂ : ∀ i ∈ S₂, c₂ i = f₁ i + γ₂ * f₂ i) :
    ∀ i ∈ S₁ ∩ S₂, ((γ₁ - γ₂)⁻¹ • (c₁ - c₂)) i = f₂ i := by
  intro i hi
  rcases mem_inter.mp hi with ⟨hi₁, hi₂⟩
  have e : c₁ i - c₂ i = (γ₁ - γ₂) * f₂ i := by
    rw [h₁ i hi₁, h₂ i hi₂]; ring
  have hγ : γ₁ - γ₂ ≠ 0 := sub_ne_zero.mpr hne
  simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
  rw [e, inv_mul_cancel_left₀ hγ]

omit [Fintype F] in
/-- B4(i), counting form: with `m₂` an upper bound on any codeword's
agreement with the generator (for RS: the coset agreement, ≥ k by
interpolation), distinct-challenge clusters overlap in at most `m₂`
coordinates. -/
theorem card_inter_le_of_distinct_challenges (C : Submodule F (ι → F))
    {f₁ f₂ c₁ c₂ : ι → F} {γ₁ γ₂ : F} {S₁ S₂ : Finset ι} {m₂ : ℕ}
    (hm : ∀ u ∈ C, ((univ.filter fun i => u i = f₂ i).card) ≤ m₂)
    (hc₁ : c₁ ∈ C) (hc₂ : c₂ ∈ C) (hne : γ₁ ≠ γ₂)
    (h₁ : ∀ i ∈ S₁, c₁ i = f₁ i + γ₁ * f₂ i)
    (h₂ : ∀ i ∈ S₂, c₂ i = f₁ i + γ₂ * f₂ i) :
    (S₁ ∩ S₂).card ≤ m₂ := by
  have huC : (γ₁ - γ₂)⁻¹ • (c₁ - c₂) ∈ C :=
    C.smul_mem _ (C.sub_mem hc₁ hc₂)
  refine le_trans (card_le_card fun i hi => ?_) (hm _ huC)
  exact mem_filter.mpr ⟨mem_univ _, slope_agrees_on_inter hne h₁ h₂ i hi⟩

omit [Fintype F] in
/-- B4(ii), concentration: if `2t` exceeds `(n − |Z|) + m₂`, all
`t`-clusters lie at a single challenge.  (By `m₂ ≥ k` — interpolation —
the top-of-window instance forces δ < (1−ρ)/2: this lemma *recovers* the
classical half-distance mechanism and locates its barrier; see the B4
regime caveat in `bridging_lemma.md`.) -/
theorem challenge_eq_of_two_clusters (C : Submodule F (ι → F))
    {f₁ f₂ c₁ c₂ : ι → F} {γ₁ γ₂ : F} {m₂ t : ℕ}
    (hm : ∀ u ∈ C, ((univ.filter fun i => u i = f₂ i).card) ≤ m₂)
    (hcond : Fintype.card ι - (zeroSet f₂).card + m₂ < 2 * t)
    (hc₁ : c₁ ∈ C) (hc₂ : c₂ ∈ C)
    (hs₁ : t ≤ sporAgr f₁ f₂ γ₁ c₁) (hs₂ : t ≤ sporAgr f₁ f₂ γ₂ c₂) :
    γ₁ = γ₂ := by
  classical
  by_contra hne
  set S₁ := (univ \ zeroSet f₂).filter fun i => c₁ i = f₁ i + γ₁ * f₂ i
    with hS₁
  set S₂ := (univ \ zeroSet f₂).filter fun i => c₂ i = f₁ i + γ₂ * f₂ i
    with hS₂
  have hie := card_union_add_card_inter S₁ S₂
  have hunion : (S₁ ∪ S₂).card ≤ Fintype.card ι - (zeroSet f₂).card := by
    have hsub : S₁ ∪ S₂ ⊆ univ \ zeroSet f₂ :=
      union_subset (filter_subset _ _) (filter_subset _ _)
    calc (S₁ ∪ S₂).card ≤ (univ \ zeroSet f₂).card := card_le_card hsub
      _ = Fintype.card ι - (zeroSet f₂).card := by
          rw [card_sdiff, inter_univ, card_univ]
  have hcap : (S₁ ∩ S₂).card ≤ m₂ :=
    card_inter_le_of_distinct_challenges C hm hc₁ hc₂ hne
      (fun i hi => (mem_filter.mp hi).2) (fun i hi => (mem_filter.mp hi).2)
  have hs₁' : t ≤ S₁.card := hs₁
  have hs₂' : t ≤ S₂.card := hs₂
  omega

omit [Fintype F] in
/-- B5(i): two distinct clusters at the SAME challenge agree with the same
word, hence with each other, on the overlap — at most `k−1` points when
distinct codewords agree on at most `k−1` points (for RS:
`RSCode_agreement_le` in `Proxigap/Bracket.lean`). -/
theorem same_challenge_inter_le {C : Set (ι → F)} {k : ℕ}
    (hdist : ∀ u₁ ∈ C, ∀ u₂ ∈ C, u₁ ≠ u₂ →
      ((univ.filter fun i => u₁ i = u₂ i).card) ≤ k - 1)
    {f₁ f₂ c₁ c₂ : ι → F} {γ : F} {S₁ S₂ : Finset ι}
    (hc₁ : c₁ ∈ C) (hc₂ : c₂ ∈ C) (hne : c₁ ≠ c₂)
    (h₁ : ∀ i ∈ S₁, c₁ i = f₁ i + γ * f₂ i)
    (h₂ : ∀ i ∈ S₂, c₂ i = f₁ i + γ * f₂ i) :
    (S₁ ∩ S₂).card ≤ k - 1 := by
  refine le_trans (card_le_card fun i hi => ?_) (hdist c₁ hc₁ c₂ hc₂ hne)
  rcases mem_inter.mp hi with ⟨hi₁, hi₂⟩
  exact mem_filter.mpr ⟨mem_univ _, (h₁ i hi₁).trans (h₂ i hi₂).symm⟩

omit [Fintype F] in
/-- B5(ii), triple rigidity: a `k`-subset lying in cluster sets at three
pairwise-distinct challenges forces the three codewords onto ONE affine
family — the two slopes agree with the generator on `k` points, hence
coincide.  The degenerate class is thus the only home of multi-challenge
shared structure. -/
theorem collinear_of_triple (C : Submodule F (ι → F)) {k : ℕ}
    (hdist : ∀ u₁ ∈ (C : Set (ι → F)), ∀ u₂ ∈ (C : Set (ι → F)), u₁ ≠ u₂ →
      ((univ.filter fun i => u₁ i = u₂ i).card) ≤ k - 1)
    {f₁ f₂ ca cb cc : ι → F} {γa γb γc : F} {T : Finset ι}
    (hk : k ≤ T.card) (hkpos : 0 < k)
    (hca : ca ∈ C) (hcb : cb ∈ C) (hcc : cc ∈ C)
    (hab : γa ≠ γb) (hac : γa ≠ γc)
    (ha : ∀ i ∈ T, ca i = f₁ i + γa * f₂ i)
    (hb : ∀ i ∈ T, cb i = f₁ i + γb * f₂ i)
    (hc : ∀ i ∈ T, cc i = f₁ i + γc * f₂ i) :
    cc = ca + (γc - γa) • ((γb - γa)⁻¹ • (cb - ca)) := by
  classical
  set u := (γb - γa)⁻¹ • (cb - ca) with hu
  set u' := (γc - γa)⁻¹ • (cc - ca) with hu'
  have hagru : ∀ i ∈ T, u i = f₂ i := by
    intro i hi
    have := slope_agrees_on_inter (fun h => hab h.symm) hb ha i
      (mem_inter.mpr ⟨hi, hi⟩)
    simpa [hu] using this
  have hagru' : ∀ i ∈ T, u' i = f₂ i := by
    intro i hi
    have := slope_agrees_on_inter (fun h => hac h.symm) hc ha i
      (mem_inter.mpr ⟨hi, hi⟩)
    simpa [hu'] using this
  have huC : u ∈ C := C.smul_mem _ (C.sub_mem hcb hca)
  have hu'C : u' ∈ C := C.smul_mem _ (C.sub_mem hcc hca)
  have hequ : u' = u := by
    by_contra hneq
    have hbound := hdist u' hu'C u huC hneq
    have hagree : k ≤ (univ.filter fun i => u' i = u i).card := by
      refine le_trans hk (card_le_card fun i hi => ?_)
      exact mem_filter.mpr ⟨mem_univ _,
        (hagru' i hi).trans (hagru i hi).symm⟩
    omega
  have hcc' : (γc - γa) • u' = cc - ca := by
    rw [hu', smul_smul, mul_inv_cancel₀ (sub_ne_zero.mpr (Ne.symm hac)),
      one_smul]
  rw [← hequ, hcc']
  abel

/-! ### Translation invariance (`bridging_lemma.md` B10) -/

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Agreement with a shifted word: subtracting a codeword from the target
does not change `Δ_S(·, C) = 0`, by shifting the witness. -/
theorem agreesOn_sub_mem_iff (C : Submodule F (ι → F)) (S : Finset ι)
    (g u : ι → F) (hu : u ∈ C) :
    AgreesOn (C : Set (ι → F)) S (g - u) ↔
      AgreesOn (C : Set (ι → F)) S g := by
  constructor
  · rintro ⟨c, hc, h⟩
    exact ⟨c + u, C.add_mem hc hu, fun i hi => by
      have := h i hi
      simpa [Pi.sub_apply, Pi.add_apply, sub_eq_iff_eq_add] using this⟩
  · rintro ⟨c, hc, h⟩
    exact ⟨c - u, C.sub_mem hc hu, fun i hi => by
      have := h i hi
      simp [Pi.sub_apply, this]⟩

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Pair agreement is invariant under componentwise codeword translation. -/
theorem pairAgreesOn_translate_iff (C : Submodule F (ι → F)) (S : Finset ι)
    (f₁ f₂ w v : ι → F) (hw : w ∈ C) (hv : v ∈ C) :
    PairAgreesOn (C : Set (ι → F)) S (f₁ - w) (f₂ - v) ↔
      PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
  constructor
  · rintro ⟨c₁, h₁, c₂, h₂, h⟩
    refine ⟨c₁ + w, C.add_mem h₁ hw, c₂ + v, C.add_mem h₂ hv,
      fun i hi => ?_⟩
    obtain ⟨e₁, e₂⟩ := h i hi
    constructor
    · have := e₁; simpa [Pi.sub_apply, Pi.add_apply, sub_eq_iff_eq_add]
        using this
    · have := e₂; simpa [Pi.sub_apply, Pi.add_apply, sub_eq_iff_eq_add]
        using this
  · rintro ⟨c₁, h₁, c₂, h₂, h⟩
    refine ⟨c₁ - w, C.sub_mem h₁ hw, c₂ - v, C.sub_mem h₂ hv,
      fun i hi => ?_⟩
    obtain ⟨e₁, e₂⟩ := h i hi
    exact ⟨by simp [Pi.sub_apply, e₁], by simp [Pi.sub_apply, e₂]⟩

omit [DecidableEq ι] [DecidableEq F] in
/-- **B10 (translation invariance).**  `mcaBadFrac` is invariant under
translating either word of the line by a codeword: the combination shifts
by the codeword `w + γ·v` and every witness shifts with it.  Hence the
kernel need only be supplied on one representative per translation class
— coset-leader lines — where the near-codeword blowup provably vanishes. -/
theorem mcaBadFrac_translate (C : Submodule F (ι → F)) (δ : ℚ)
    (f₁ f₂ w v : ι → F) (hw : w ∈ C) (hv : v ∈ C) :
    mcaBadFrac (C : Set (ι → F)) δ (f₁ - w) (f₂ - v)
      = mcaBadFrac (C : Set (ι → F)) δ f₁ f₂ := by
  classical
  unfold mcaBadFrac
  have hline : ∀ γ : F, (f₁ - w) + γ • (f₂ - v)
      = (f₁ + γ • f₂) - (w + γ • v) := by
    intro γ; funext i
    simp [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hfilt : (univ.filter fun γ : F => ∃ S : Finset ι,
        (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
        AgreesOn (C : Set (ι → F)) S ((f₁ - w) + γ • (f₂ - v)) ∧
        ¬ PairAgreesOn (C : Set (ι → F)) S (f₁ - w) (f₂ - v))
      = univ.filter fun γ : F => ∃ S : Finset ι,
        (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
        AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂) ∧
        ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
    refine filter_congr fun γ _ => exists_congr fun S => ?_
    rw [hline γ]
    exact and_congr_right fun _ => and_congr
      (agreesOn_sub_mem_iff C S _ _ (C.add_mem hw (C.smul_mem γ hv)))
      (not_congr (pairAgreesOn_translate_iff C S f₁ f₂ w v hw hv))
  rw [hfilt]

/-- The kernel up to translation: since `mcaBadFrac` is
translation-invariant, it suffices that SOME codeword translate of each
line satisfies the class bounds — e.g. the coset-leader representative,
where near-codeword generators lose their harmless `c₀ + γ·v` family.
CAVEAT: scalar lines with a listy base word remain unsupplyable even
after translation (the family (1+γs)·Λ survives every translate); the
supply-ready form adding the B2 carve-out is
`mcaErrorLE_of_lineKernel_main`. -/
theorem mcaErrorLE_of_lineKernel_upToTranslation (C : Submodule F (ι → F))
    (δ : ℚ) (t Nb Lb : ℕ)
    (hK : ∀ f₁ f₂ : ι → F, ∃ w ∈ C, ∃ v ∈ C,
      {c | c ∈ (C : Set (ι → F)) ∧
        ∃ γ : F, t + 1 ≤ sporAgr (f₁ - w) (f₂ - v) γ c}.ncard ≤ Nb ∧
      {c | c ∈ (C : Set (ι → F)) ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
        ≤ (persAgr (f₁ - w) (f₂ - v) c : ℚ)}.ncard ≤ Lb) :
    MCAErrorLE (C : Set (ι → F)) δ
      (((Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb : ℕ) : ℚ) /
        (Fintype.card F : ℚ)) := by
  intro f₁ f₂
  obtain ⟨w, hw, v, hv, hN, hL⟩ := hK f₁ f₂
  rw [← mcaBadFrac_translate C δ f₁ f₂ w v hw hv]
  exact mcaBadFrac_le_of_line_classBounds _ C.zero_mem δ t Nb Lb _ _ hN hL

/-- **The capstone composite** (B1 sharp + B2 + B10): scalar lines cost
`1/|F|` unconditionally, and every non-scalar line needs the class bounds
only at SOME codeword translate.  The two unsupplyable regimes of the
naive kernel — near-codeword generators (fixed by translation, B10) and
scalar lines with listy base words (fixed by the scaling automorphism,
B2) — are exactly the two carve-outs, and they are independent: neither
repair covers the other's regime.  This is the exact supply target of the
subfield-aware cluster conjecture. -/
theorem mcaErrorLE_of_lineKernel_main (C : Submodule F (ι → F))
    (δ : ℚ) (t Nb Lb : ℕ)
    (hK : ∀ f₁ f₂ : ι → F, (∀ s : F, f₂ ≠ s • f₁) → ∃ w ∈ C, ∃ v ∈ C,
      {c | c ∈ (C : Set (ι → F)) ∧
        ∃ γ : F, t + 1 ≤ sporAgr (f₁ - w) (f₂ - v) γ c}.ncard ≤ Nb ∧
      {c | c ∈ (C : Set (ι → F)) ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
        ≤ (persAgr (f₁ - w) (f₂ - v) c : ℚ)}.ncard ≤ Lb) :
    MCAErrorLE (C : Set (ι → F)) δ
      (((Nb * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb + 1 : ℕ) : ℚ) /
        (Fintype.card F : ℚ)) := by
  intro f₁ f₂
  by_cases hsc : ∃ s : F, f₂ = s • f₁
  · obtain ⟨s, rfl⟩ := hsc
    refine le_trans (mcaBadFrac_le_of_scalar C δ f₁ s) ?_
    rw [div_eq_mul_inv, div_eq_mul_inv]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact_mod_cast Nat.le_add_left 1 _
  · push Not at hsc
    obtain ⟨w, hw, v, hv, hN, hL⟩ := hK f₁ f₂ hsc
    rw [← mcaBadFrac_translate C δ f₁ f₂ w v hw hv]
    refine le_trans (mcaBadFrac_le_of_line_classBounds _ C.zero_mem
      δ t Nb Lb _ _ hN hL) ?_
    rw [div_eq_mul_inv, div_eq_mul_inv]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    exact_mod_cast Nat.le_succ _

/-! ### The annealed benchmark (`bridging_lemma.md` B8 core) -/

omit [Field F] in
/-- Words agreeing with a fixed `u` on a fixed set `T` form the box that
pins the `T`-coordinates and frees the rest; there are exactly
`q^{n − |T|}` of them. -/
theorem card_agreeOn_eq (u : ι → F) (T : Finset ι) :
    (univ.filter fun g : ι → F => ∀ i ∈ T, g i = u i).card
      = Fintype.card F ^ (Fintype.card ι - T.card) := by
  classical
  have hset : (univ.filter fun g : ι → F => ∀ i ∈ T, g i = u i)
      = Fintype.piFinset (fun i => if i ∈ T then {u i} else univ) := by
    ext g
    simp only [mem_filter, mem_univ, true_and, Fintype.mem_piFinset]
    constructor
    · intro h i
      by_cases hi : i ∈ T
      · simp [hi, h i hi]
      · simp [hi]
    · intro h i hi
      have hgi := h i
      simp only [hi, if_true, mem_singleton] at hgi
      exact hgi
  rw [hset, Fintype.card_piFinset]
  have hcard : ∀ i : ι, #(if i ∈ T then ({u i} : Finset F) else univ)
      = Fintype.card F ^ (if i ∈ T then 0 else 1) := by
    intro i; split <;> simp
  rw [Finset.prod_congr rfl (fun i _ => hcard i), Finset.prod_pow_eq_pow_sum]
  congr 1
  rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const,
    smul_eq_mul, mul_one]
  have h := (univ : Finset ι).card_filter_add_card_filter_not (fun i => i ∈ T)
  have hT : (univ.filter fun i => i ∈ T) = T := by ext i; simp
  rw [hT, Finset.card_univ] at h
  omega

omit [Field F] in
/-- **The annealed benchmark** (`bridging_lemma.md` B8, core count): the
number of words agreeing with a fixed `u` on at least `m` coordinates is at
most `C(n, m)·q^{n−m}` — every such word contains an `m`-subset of its
agreement set, and the box on any such subset has `q^{n−m}` words. -/
theorem card_agree_ge_le (u : ι → F) (m : ℕ) :
    (univ.filter fun g : ι → F =>
        m ≤ (univ.filter fun i => g i = u i).card).card
      ≤ (Fintype.card ι).choose m * Fintype.card F ^ (Fintype.card ι - m) := by
  classical
  set big := univ.filter fun g : ι → F =>
      m ≤ (univ.filter fun i => g i = u i).card with hbig
  set fam := (univ : Finset ι).powersetCard m with hfam
  have hcover : big ⊆ fam.biUnion
      fun T => univ.filter fun g : ι → F => ∀ i ∈ T, g i = u i := by
    intro g hg
    have hge : m ≤ (univ.filter fun i => g i = u i).card :=
      (mem_filter.mp hg).2
    obtain ⟨T, hTsub, hTcard⟩ :=
      exists_subset_card_eq hge
    refine mem_biUnion.mpr ⟨T, ?_, ?_⟩
    · exact mem_powersetCard.mpr ⟨subset_univ _, hTcard⟩
    · exact mem_filter.mpr ⟨mem_univ _, fun i hi =>
        (mem_filter.mp (hTsub hi)).2⟩
  calc big.card
      ≤ (fam.biUnion fun T =>
          univ.filter fun g : ι → F => ∀ i ∈ T, g i = u i).card :=
        card_le_card hcover
    _ ≤ ∑ T ∈ fam, (univ.filter fun g : ι → F => ∀ i ∈ T, g i = u i).card :=
        card_biUnion_le
    _ = ∑ T ∈ fam, Fintype.card F ^ (Fintype.card ι - m) := by
        refine Finset.sum_congr rfl fun T hT => ?_
        rw [card_agreeOn_eq, (mem_powersetCard.mp hT).2]
    _ = fam.card * Fintype.card F ^ (Fintype.card ι - m) := by
        rw [Finset.sum_const, smul_eq_mul]
    _ = (Fintype.card ι).choose m * Fintype.card F ^ (Fintype.card ι - m) := by
        rw [hfam, card_powersetCard, card_univ]

/-- **B8 connector**: for a FIXED codeword `c` and FIXED nonzero challenge
`γ`, the generators `f₂` making `c` a `(t+1)`-cluster at `γ` are exactly
the words agreeing with `(c − f₁)·γ⁻¹` on `≥ t+1` coordinates.  So their
count is at most the annealed benchmark `C(n, t+1)·q^{n−t−1}`
(`card_agree_ge_le`).  Summed over `c ∈ 𝒞` and `γ ≠ 0` and divided by the
`q^n` generators, this is the half-quenched moment: for every base word,
the expected off-`γ=0` cluster count is `≤ C(n,t+1)·q^{k−t}`. -/
theorem card_generators_cluster_le (f₁ c : ι → F) (γ : F) (hγ : γ ≠ 0)
    (t : ℕ) :
    (univ.filter fun f₂ : ι → F => t + 1 ≤ sporAgr f₁ f₂ γ c).card
      ≤ (Fintype.card ι).choose (t + 1)
          * Fintype.card F ^ (Fintype.card ι - (t + 1)) := by
  classical
  refine le_trans (card_le_card ?_)
    (card_agree_ge_le (fun i => (c i - f₁ i) * γ⁻¹) (t + 1))
  intro f₂ hf₂
  have hspor : t + 1 ≤ sporAgr f₁ f₂ γ c := (mem_filter.mp hf₂).2
  refine mem_filter.mpr ⟨mem_univ _, le_trans hspor (card_le_card ?_)⟩
  intro i hi
  have hgi : c i = f₁ i + γ * f₂ i := (mem_filter.mp hi).2
  refine mem_filter.mpr ⟨mem_univ _, ?_⟩
  -- f₂ i = (c i − f₁ i)·γ⁻¹
  have : c i - f₁ i = γ * f₂ i := by rw [hgi]; ring
  rw [this, mul_comm γ, mul_assoc, mul_inv_cancel₀ hγ, mul_one]

/-- **B8, full half-quenched moment** (outer Fubini sum over the code and
nonzero challenges).  For any base word `f₁`, code `Cs`, and `t`, summing
the off-`γ=0` cluster class over ALL generators is at most
`|Cs|·(q−1)·A(t+1)` with `A(t+1) = C(n,t+1)·q^{n−t−1}` the annealed
benchmark.  Dividing by the `q^n` generators gives
`E_{f₂}[…] ≤ |Cs|·(q−1)/q · C(n,t+1)·q^{−t}`, i.e. `≈ C(n,t+1)·q^{k−t}` for
`|Cs| = q^k`: B7 is tight up to annealed slack in expectation. -/
theorem sum_generators_cluster_le (Cs : Finset (ι → F)) (f₁ : ι → F)
    (t : ℕ) :
    ∑ f₂ : ι → F,
        (Cs.filter fun c => ∃ γ : F, γ ≠ 0
          ∧ t + 1 ≤ sporAgr f₁ f₂ γ c).card
      ≤ Cs.card * ((Fintype.card F - 1)
          * ((Fintype.card ι).choose (t + 1)
             * Fintype.card F ^ (Fintype.card ι - (t + 1)))) := by
  classical
  set A := (Fintype.card ι).choose (t + 1)
      * Fintype.card F ^ (Fintype.card ι - (t + 1)) with hA
  set nz := univ.filter fun γ : F => γ ≠ 0 with hnz
  calc ∑ f₂ : ι → F,
        (Cs.filter fun c => ∃ γ : F, γ ≠ 0 ∧ t + 1 ≤ sporAgr f₁ f₂ γ c).card
      ≤ ∑ f₂ : ι → F, ∑ c ∈ Cs,
          (nz.filter fun γ => t + 1 ≤ sporAgr f₁ f₂ γ c).card := by
        refine Finset.sum_le_sum fun f₂ _ => ?_
        rw [Finset.card_filter]
        refine Finset.sum_le_sum fun c _ => ?_
        by_cases hp : ∃ γ : F, γ ≠ 0 ∧ t + 1 ≤ sporAgr f₁ f₂ γ c
        · rw [if_pos hp]
          obtain ⟨γ, hγ0, hγ⟩ := hp
          exact Finset.card_pos.mpr ⟨γ, mem_filter.mpr
            ⟨mem_filter.mpr ⟨mem_univ _, hγ0⟩, hγ⟩⟩
        · rw [if_neg hp]; exact Nat.zero_le _
    _ = ∑ c ∈ Cs, ∑ γ ∈ nz,
          (univ.filter fun f₂ : ι → F => t + 1 ≤ sporAgr f₁ f₂ γ c).card := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun c _ => ?_
        simp_rw [Finset.card_filter]
        rw [Finset.sum_comm]
    _ ≤ ∑ c ∈ Cs, ∑ _γ ∈ nz, A := by
        refine Finset.sum_le_sum fun c _ => Finset.sum_le_sum fun γ hγ => ?_
        exact card_generators_cluster_le f₁ c γ (mem_filter.mp hγ).2 t
    _ = Cs.card * ((Fintype.card F - 1) * A) := by
        rw [Finset.sum_const, Finset.sum_const, smul_eq_mul, smul_eq_mul]
        have hnzc : nz.card = Fintype.card F - 1 := by
          rw [hnz, Finset.filter_ne', Finset.card_erase_of_mem (mem_univ _),
            Finset.card_univ]
        rw [hnzc, mul_comm Cs.card]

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

/-! ### B2⁺: near-codeword generator stability (proximity-loss form) -/

omit [Fintype ι] [Fintype F] [DecidableEq F] in
/-- Core of B2⁺: where the generator agrees with a codeword `v` — i.e.
`f₂ = v` off a set `E` — a codeword agreement of the line point
`f₁ + γ·f₂` on `S` upgrades to a PAIR agreement of `(f₁, f₂)` with the
codeword pair `(c − γ·v, v)` on `S ∖ E`.  Distance-to-code is invariant
under adding the codeword `γ·v`, so the shift costs nothing off `E`. -/
theorem pairAgreesOn_sdiff_of_near_codeword (C : Submodule F (ι → F))
    {f₁ v f₂ : ι → F} {E : Finset ι} (hv : v ∈ C)
    (he : ∀ i, i ∉ E → f₂ i = v i) {γ : F} {S : Finset ι}
    (hagr : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)) :
    PairAgreesOn (C : Set (ι → F)) (S \ E) f₁ f₂ := by
  classical
  obtain ⟨c, hcC, hc⟩ := hagr
  refine ⟨c - γ • v, C.sub_mem hcC (C.smul_mem γ hv), v, hv, fun i hi => ?_⟩
  rcases mem_sdiff.mp hi with ⟨hiS, hiE⟩
  have hf₂ : f₂ i = v i := he i hiE
  have hline : f₁ i + γ * f₂ i = c i := by
    have := hc i hiS
    simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using this
  refine ⟨?_, hf₂⟩
  have h1 : f₁ i = c i - γ * f₂ i := eq_sub_of_add_eq hline
  rw [hf₂] at h1
  simpa [Pi.sub_apply, Pi.smul_apply, smul_eq_mul] using h1

omit [Fintype F] [DecidableEq F] in
/-- **B2⁺ (near-codeword generator stability).**  If the generator agrees
with a codeword off a set `E` of size `w`, then at proximity loss `w/n`
no challenge is MCA-bad: every codeword agreement of `f₁ + γ·f₂` on a set
`S` with `(1−δ)·n ≤ |S|` yields a pair agreement of `(f₁, f₂)` on a set of
size `≥ (1−δ)·n − w = (1 − (δ + w/n))·n`.  So the exceptional set of B8
(near-codeword generators, `w = n − e₂` small) is handled directly, with
proximity loss `w/n` small precisely when the generator is close to the
code — a proximity-loss companion to `mcaBadFrac_le_of_scalar` (B2). -/
theorem mca_pairAgree_of_near_codeword (C : Submodule F (ι → F))
    {f₁ v f₂ : ι → F} {E : Finset ι} (hv : v ∈ C)
    (he : ∀ i, i ∉ E → f₂ i = v i) (δ : ℚ) {γ : F} {S : Finset ι}
    (hS : (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ))
    (hagr : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)) :
    ∃ S' : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) - (E.card : ℚ) ≤ (S'.card : ℚ) ∧
      PairAgreesOn (C : Set (ι → F)) S' f₁ f₂ := by
  classical
  refine ⟨S \ E, ?_, pairAgreesOn_sdiff_of_near_codeword C hv he hagr⟩
  have h1 : (S ∩ E).card + (S \ E).card = S.card :=
    card_inter_add_card_sdiff S E
  have h2 : (S ∩ E).card ≤ E.card := card_le_card inter_subset_right
  have hsdiff : (S.card : ℚ) - (E.card : ℚ) ≤ ((S \ E).card : ℚ) := by
    have h1' : ((S ∩ E).card : ℚ) + ((S \ E).card : ℚ) = (S.card : ℚ) := by
      exact_mod_cast h1
    have h2' : ((S ∩ E).card : ℚ) ≤ (E.card : ℚ) := by exact_mod_cast h2
    linarith
  linarith

/-- Two-radius (proximity-loss) MCA bad fraction: the fraction of challenges
`γ` at which the line point `f₁+γ·f₂` is `δ_fld`-close-to-code (witnessed by
some `S`) yet the pair `(f₁,f₂)` is NOT `δ_int`-correlated (no witness `S'`).
The single-radius `mcaBadFrac` (Agreement.lean) is the `δ_int = δ_fld` case;
this mirrors the two-threshold `caBadFrac`/`CAErrorLE`. -/
noncomputable def mcaBadFracProx (C : Set (ι → F)) (δfld δint : ℚ)
    (f₁ f₂ : ι → F) : ℚ := by
  classical exact
    ((univ.filter fun γ : F =>
        (∃ S : Finset ι, (1 - δfld) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ)
            ∧ AgreesOn C S (f₁ + γ • f₂)) ∧
        ¬ ∃ S' : Finset ι, (1 - δint) * (Fintype.card ι : ℚ) ≤ (S'.card : ℚ)
            ∧ PairAgreesOn C S' f₁ f₂).card : ℚ) / (Fintype.card F : ℚ)

omit [DecidableEq F] in
/-- **B2⁺, headline form.**  A line whose generator agrees with a codeword off
a set `E` of size `w` has ZERO proximity-loss MCA bad fraction at any loss
`≥ w/n`: `mcaBadFracProx C δ_fld δ_int f₁ f₂ = 0` whenever
`(1−δ_int)·n ≤ (1−δ_fld)·n − w`.  Instantiating `δ_int = δ_fld + w/n` gives
`ε_mca(𝒞, δ, δ + w/n) = 0` — B8's exceptional set (near-codeword generators,
`w = n − e₂` small) is MCA-safe at proximity loss `w/n`, a proximity-loss
companion to `mcaBadFrac_le_of_scalar` (B2). -/
theorem mcaBadFracProx_eq_zero_of_near_codeword (C : Submodule F (ι → F))
    {f₁ v f₂ : ι → F} {E : Finset ι} (hv : v ∈ C)
    (he : ∀ i, i ∉ E → f₂ i = v i) (δfld δint : ℚ)
    (hloss : (1 - δint) * (Fintype.card ι : ℚ)
        ≤ (1 - δfld) * (Fintype.card ι : ℚ) - (E.card : ℚ)) :
    mcaBadFracProx (C : Set (ι → F)) δfld δint f₁ f₂ = 0 := by
  classical
  have hempty : (univ.filter fun γ : F =>
      (∃ S : Finset ι, (1 - δfld) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ)
          ∧ AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)) ∧
      ¬ ∃ S' : Finset ι, (1 - δint) * (Fintype.card ι : ℚ) ≤ (S'.card : ℚ)
          ∧ PairAgreesOn (C : Set (ι → F)) S' f₁ f₂) = ∅ := by
    rw [Finset.filter_eq_empty_iff]
    intro γ _
    rintro ⟨⟨S, hS, hagr⟩, hnp⟩
    obtain ⟨S', hS'card, hS'pair⟩ :=
      mca_pairAgree_of_near_codeword C hv he δfld hS hagr
    exact hnp ⟨S', le_trans hloss hS'card, hS'pair⟩
  unfold mcaBadFracProx
  rw [hempty]
  simp

end Proxigap





