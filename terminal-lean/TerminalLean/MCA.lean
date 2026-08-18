/-
TerminalLean.MCA: mutual correlated agreement, grid form of Definition 4.3.

`γ` is *bad* for the line `{f₁ + γ•f₂}` at threshold `s` if some set `S` with
`|S| ≥ s` has the combination agreeing with a codeword on all of `S` while the
pair `(f₁, f₂)` does not — the *mutual* clause, which deletes exactly the
rank-0 (correlated) stratum.  `ε_mca(C, δ) · |F|` is the maximum over lines of
the number of bad `γ` (R331-A; verified against the PDF in R332 §1 item 4).
-/
import TerminalLean.Basic

namespace TerminalLean

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The bad-challenge set of a line at agreement threshold `s`
(Definition 4.3 of [ABF26], grid form). -/
def mcaBadSet (C : Set (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) : Set F :=
  {γ | ∃ S : Finset ι, s ≤ S.card ∧
    AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂}

/-- The number of bad challenges of a line: `ε_mca`'s numerator. -/
noncomputable def mcaBadCount (C : Set (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) : ℕ :=
  (mcaBadSet C s f₁ f₂).ncard

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Badness is easier at smaller thresholds (larger radii): one attacked grid
point covers everything above it (R332 §4). -/
theorem mcaBadSet_antitone (C : Set (ι → F)) {s s' : ℕ} (h : s ≤ s')
    (f₁ f₂ : ι → F) : mcaBadSet C s' f₁ f₂ ⊆ mcaBadSet C s f₁ f₂ := by
  rintro γ ⟨S, hS, hA, hP⟩
  exact ⟨S, h.trans hS, hA, hP⟩

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
theorem mcaBadCount_antitone (C : Set (ι → F)) {s s' : ℕ} (h : s ≤ s')
    (f₁ f₂ : ι → F) : mcaBadCount C s' f₁ f₂ ≤ mcaBadCount C s f₁ f₂ :=
  Set.ncard_le_ncard (mcaBadSet_antitone C h f₁ f₂) (Set.toFinite _)

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- The mutual clause at work: if the pair agrees on every large set, no `γ`
is bad — the rank-0 stratum certifies nothing (331-A1, easy half). -/
theorem mcaBadSet_eq_empty_of_pairAgrees (C : Set (ι → F)) (s : ℕ)
    {f₁ f₂ : ι → F} (h : ∀ S : Finset ι, s ≤ S.card → PairAgreesOn C S f₁ f₂) :
    mcaBadSet C s f₁ f₂ = ∅ := by
  ext γ
  simp only [mcaBadSet, Set.mem_setOf_eq, Set.mem_empty_iff_false, iff_false,
    not_exists]
  rintro S ⟨hS, _, hP⟩
  exact hP (h S hS)

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
theorem mem_mcaBadSet {C : Set (ι → F)} {s : ℕ} {f₁ f₂ : ι → F} {γ : F} :
    γ ∈ mcaBadSet C s f₁ f₂ ↔ ∃ S : Finset ι, s ≤ S.card ∧
      AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂ := Iff.rfl

/-- Definition 4.3 of [ABF26], literally: the fractional-threshold bad set. -/
def mcaBadSetFrac (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) : Set F :=
  {γ | ∃ S : Finset ι, (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
    AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂}

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Faithfulness to Definition 4.3: the grid form at `gridThreshold δ` is the
paper's own bad set. -/
theorem mcaBadSetFrac_eq (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) :
    mcaBadSetFrac C δ f₁ f₂ = mcaBadSet C (gridThreshold ι δ) f₁ f₂ := by
  ext γ
  simp only [mcaBadSetFrac, mcaBadSet, Set.mem_setOf_eq]
  refine exists_congr fun S => and_congr_left fun _ => ?_
  exact gridThreshold_le_iff.symm

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **331-A1, count form (proved).**  Over a *linear* code, the number of bad
challenges of a line is at most the number of its witness sets — the
non-correlated sets on which some member of the line fully agrees.  This is
the reduction that makes T4 a count of rank-exactly-1 sets; the attack side
must additionally realise *distinct* values ([ABF26] Lemma C.1's `Λ_ℱ`). -/
theorem mcaBadCount_le_ncard_witness (C : Submodule F (ι → F)) (s : ℕ)
    (f₁ f₂ : ι → F) :
    mcaBadCount (C : Set (ι → F)) s f₁ f₂ ≤
      {S : Finset ι | s ≤ S.card ∧ ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ ∧
        ∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)}.ncard := by
  classical
  apply Set.ncard_le_ncard_of_injOn
    (fun γ => if h : γ ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
      then (mem_mcaBadSet.mp h).choose else ∅)
  · intro γ hγ
    show (if h : γ ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
      then (mem_mcaBadSet.mp h).choose else ∅) ∈ _
    rw [dif_pos hγ]
    obtain ⟨hcard, hagree, hpair⟩ := (mem_mcaBadSet.mp hγ).choose_spec
    exact ⟨hcard, hpair, γ, hagree⟩
  · intro γ hγ γ' hγ' h
    have h' : (if hh : γ ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
        then (mem_mcaBadSet.mp hh).choose else ∅) =
        (if hh : γ' ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
        then (mem_mcaBadSet.mp hh).choose else ∅) := h
    rw [dif_pos hγ, dif_pos hγ'] at h'
    obtain ⟨_, ha, hp⟩ := (mem_mcaBadSet.mp hγ).choose_spec
    obtain ⟨_, ha', hp'⟩ := (mem_mcaBadSet.mp hγ').choose_spec
    rw [h'] at ha
    exact badGamma_unique ha ha' hp'

end TerminalLean
