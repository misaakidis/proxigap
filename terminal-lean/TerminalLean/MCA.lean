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
/-- **331-A1, count form.**  For a *linear* code, a single set `S` on which
the pair does not jointly agree can witness badness of at most one `γ`.
(The safety side of T4 therefore reduces to counting the rank-exactly-1
witness sets of the pencil; the attack side must additionally realise
*distinct* values, which is [ABF26] Lemma C.1's `Λ_ℱ`.) -/
theorem badGamma_unique_of_witness {C : Submodule F (ι → F)} {S : Finset ι}
    {f₁ f₂ : ι → F} {γ γ' : F} {s : ℕ}
    (_hS : s ≤ S.card)
    (hγ : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
    (hγ' : AgreesOn (C : Set (ι → F)) S (f₁ + γ' • f₂))
    (hpair : ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂) :
    γ = γ' :=
  badGamma_unique hγ hγ'  hpair

end TerminalLean
