/-
# TerminalLean.MCA — mutual correlated agreement, grid form of Definition 4.3

**What this file says.**  Fix a *line* `{f₁ + γ·f₂ : γ ∈ F}` of words.  A
challenge `γ` is **bad** at threshold `s` if some set `S` of at least `s`
positions has the member `f₁ + γ·f₂` agreeing with a codeword on all of `S`
while the pair `(f₁, f₂)` does **not** jointly agree there — the *mutual*
clause, which deletes exactly the correlated (rank-0) stratum.  The MCA
error of [ABF26] Definition 4.3 is `(#bad γ)/|F|`, maximised over lines;
this file works with the numerator `mcaBadCount`.

Proved here:

* `mcaBadSetFrac_eq` — the grid form at `gridThreshold δ` **is** the
  verbatim Definition 4.3 bad set (faithfulness by theorem);
* antitonicity — badness only spreads as the radius grows;
* `mcaBadSet_eq_empty_of_pairAgrees` — the mutual clause at work: if the
  pair agrees on every large set, no challenge is bad;
* `mcaBadSet_eq_empty_of_right_mem` — sanity matching the paper's
  degeneracy structure: a line whose direction `f₂` is a *codeword* has no
  bad challenge at all (so attacks must take `f₂` far from the code);
* **`mcaBadCount_le_ncard_witness`** — the count form of 331-A1: the number
  of bad challenges is at most the number of *witness sets* (non-correlated
  sets carrying some member's agreement).  This is the machine-checked
  reduction that turns T4's safety side into a count of rank-exactly-1
  sets; the attack side must additionally realise *distinct* values, which
  is [ABF26] Lemma C.1's `Λ_ℱ`.
-/
import TerminalLean.Basic

namespace TerminalLean

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The bad-challenge set of a line at agreement threshold `s`
(Definition 4.3 of [ABF26], grid form).  Read: "`γ` is bad if there is a
large set `S` on which the member `f₁ + γ•f₂` agrees with the code while
the pair `(f₁, f₂)` does not." -/
def mcaBadSet (C : Set (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) : Set F :=
  {γ | ∃ S : Finset ι, s ≤ S.card ∧
    AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂}

/-- The number of bad challenges of a line: `ε_mca`'s numerator. -/
noncomputable def mcaBadCount (C : Set (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) : ℕ :=
  (mcaBadSet C s f₁ f₂).ncard

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Unfolding lemma: membership in the bad set is the displayed existential.
(Purely definitional — `Iff.rfl` means "true by unfolding".) -/
theorem mem_mcaBadSet {C : Set (ι → F)} {s : ℕ} {f₁ f₂ : ι → F} {γ : F} :
    γ ∈ mcaBadSet C s f₁ f₂ ↔ ∃ S : Finset ι, s ≤ S.card ∧
      AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂ := Iff.rfl

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Badness is easier at smaller thresholds (larger radii): one attacked
grid point covers everything above it (R332 §4).
**Proof.**  A witness of size `≥ s'` is in particular of size `≥ s`.  ∎ -/
theorem mcaBadSet_antitone (C : Set (ι → F)) {s s' : ℕ} (h : s ≤ s')
    (f₁ f₂ : ι → F) : mcaBadSet C s' f₁ f₂ ⊆ mcaBadSet C s f₁ f₂ := by
  rintro γ ⟨S, hS, hA, hP⟩
  exact ⟨S, h.trans hS, hA, hP⟩

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- The same, for the counts. -/
theorem mcaBadCount_antitone (C : Set (ι → F)) {s s' : ℕ} (h : s ≤ s')
    (f₁ f₂ : ι → F) : mcaBadCount C s' f₁ f₂ ≤ mcaBadCount C s f₁ f₂ :=
  Set.ncard_le_ncard (mcaBadSet_antitone C h f₁ f₂) (Set.toFinite _)

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- The mutual clause at work: if the pair agrees on every large set, no `γ`
is bad — the rank-0 stratum certifies nothing (331-A1, easy half).
**Proof.**  Any would-be witness `S` comes with `¬PairAgreesOn`, which the
hypothesis contradicts.  ∎ -/
theorem mcaBadSet_eq_empty_of_pairAgrees (C : Set (ι → F)) (s : ℕ)
    {f₁ f₂ : ι → F} (h : ∀ S : Finset ι, s ≤ S.card → PairAgreesOn C S f₁ f₂) :
    mcaBadSet C s f₁ f₂ = ∅ := by
  -- Show elementwise that no `γ` qualifies.
  ext γ
  simp only [mcaBadSet, Set.mem_setOf_eq, Set.mem_empty_iff_false, iff_false,
    not_exists]
  rintro S ⟨hS, _, hP⟩
  exact hP (h S hS)

/-! ### Faithfulness to the paper's fractional form -/

/-- Definition 4.3 of [ABF26], *verbatim*: the fractional-threshold bad set,
with the paper's size clause `|S| ≥ (1-δ)·n` as a rational inequality. -/
def mcaBadSetFrac (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) : Set F :=
  {γ | ∃ S : Finset ι, (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
    AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂}

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Faithfulness: the grid form at `gridThreshold δ` **is** the paper's own
bad set.  **Proof.**  For each candidate witness `S` the two size clauses
are equal by the dictionary (`gridThreshold_le_iff`); the other two clauses
are shared.  ∎ -/
theorem mcaBadSetFrac_eq (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) :
    mcaBadSetFrac C δ f₁ f₂ = mcaBadSet C (gridThreshold ι δ) f₁ f₂ := by
  ext γ
  simp only [mcaBadSetFrac, mcaBadSet, Set.mem_setOf_eq]
  -- Same existential, clause-by-clause; only the size clause differs, and
  -- the dictionary identifies the two versions.
  refine exists_congr fun S => and_congr_left fun _ => ?_
  exact gridThreshold_le_iff.symm

/-! ### The count form of 331-A1, and sanity -/

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **331-A1, count form (proved).**  Over a *linear* code, the number of
bad challenges of a line is at most the number of its **witness sets** —
the non-correlated sets on which some member of the line fully agrees.
This makes T4's safety side a count of rank-exactly-1 sets; the attack side
must additionally realise *distinct* values ([ABF26] Lemma C.1's `Λ_ℱ`).

**Paper proof.**  To each bad `γ` associate one of its witness sets `S_γ`
(a choice).  By `badGamma_unique`, two different bad challenges can never
share a witness set, so `γ ↦ S_γ` is injective into the witness family, and
counting through an injection gives the bound.  ∎ -/
theorem mcaBadCount_le_ncard_witness (C : Submodule F (ι → F)) (s : ℕ)
    (f₁ f₂ : ι → F) :
    mcaBadCount (C : Set (ι → F)) s f₁ f₂ ≤
      {S : Finset ι | s ≤ S.card ∧ ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ ∧
        ∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)}.ncard := by
  classical
  -- The choice map `γ ↦ S_γ`: pick any witness of `γ`'s badness (`choose`);
  -- the `if` is a formality giving the map a value off the bad set.
  apply Set.ncard_le_ncard_of_injOn
    (fun γ => if h : γ ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
      then (mem_mcaBadSet.mp h).choose else ∅)
  · -- The map lands in the witness family: unpack the chosen witness's
    -- three properties and reorder them.
    intro γ hγ
    show (if h : γ ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
      then (mem_mcaBadSet.mp h).choose else ∅) ∈ _
    rw [dif_pos hγ]
    obtain ⟨hcard, hagree, hpair⟩ := (mem_mcaBadSet.mp hγ).choose_spec
    exact ⟨hcard, hpair, γ, hagree⟩
  · -- Injectivity: if `γ` and `γ'` chose the same witness set, then two
    -- members of the line agree on that one set, and `badGamma_unique`
    -- forces `γ = γ'`.
    intro γ hγ γ' hγ' h
    have h' : (if hh : γ ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
        then (mem_mcaBadSet.mp hh).choose else ∅) =
        (if hh : γ' ∈ mcaBadSet (C : Set (ι → F)) s f₁ f₂
        then (mem_mcaBadSet.mp hh).choose else ∅) := h
    rw [dif_pos hγ, dif_pos hγ'] at h'
    obtain ⟨_, ha, hp⟩ := (mem_mcaBadSet.mp hγ).choose_spec
    obtain ⟨_, ha', hp'⟩ := (mem_mcaBadSet.mp hγ').choose_spec
    rw [h'] at ha
    exact badGamma_unique ha ha' hp'

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Sanity, matching the paper's degeneracy structure: a line whose second
word is a *codeword* has no bad challenge at all — every member's agreement
transfers to the pair by linearity.  This is why attacks must take `f₂` far
from `C` (the deep-hole condition of [ABF26] Lemma 6.13 and of 331-C).

**Paper proof.**  Suppose the member at `γ` matches a codeword `c` on `S`.
Then `f₁ = (f₁ + γf₂) - γf₂` matches the codeword `c - γ·f₂` on `S`, and
`f₂` matches itself; so the pair agrees on `S` and the mutual clause is
never satisfied.  ∎ -/
theorem mcaBadSet_eq_empty_of_right_mem {C : Submodule F (ι → F)}
    {f₂ : ι → F} (hf₂ : f₂ ∈ C) (s : ℕ) (f₁ : ι → F) :
    mcaBadSet (C : Set (ι → F)) s f₁ f₂ = ∅ := by
  ext γ
  simp only [mem_mcaBadSet, Set.mem_empty_iff_false, iff_false, not_exists]
  -- Take a purported witness `S` with its codeword `c`; derive joint
  -- agreement, contradicting the mutual clause.
  rintro S ⟨-, ⟨c, hc, hfc⟩, hpair⟩
  refine hpair ⟨⟨c - γ • f₂, sub_mem hc (C.smul_mem γ hf₂), fun i hi => ?_⟩,
    ⟨f₂, hf₂, fun _ _ => rfl⟩⟩
  -- Position-wise: from `f₁ i + γ·f₂ i = c i` conclude `f₁ i = c i - γ·f₂ i`.
  have h1 := hfc i hi
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at h1
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  linear_combination h1

end TerminalLean
