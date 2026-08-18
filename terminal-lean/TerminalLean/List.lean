/-
TerminalLean.List: list sizes at integer agreement thresholds.

Definitions 2.8 and 2.9 of [ABF26] in grid form: `Λ(C, s, f)` is the set of
codewords agreeing with `f` on at least `s` coordinates, and the interleaved
list counts m-tuples of codewords with a *common* agreement set of size ≥ s
(a position is an error if any row disagrees).  The paper's fractional radius
`δ` enters only through `s = gridThreshold δ` (R331 §0 / R332 §4).
-/
import TerminalLean.Basic

namespace TerminalLean

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The list of `C` around `f` at agreement threshold `s`
(Definition 2.8 of [ABF26], grid form). -/
def listAt (C : Set (ι → α)) (s : ℕ) (f : ι → α) : Set (ι → α) :=
  {c ∈ C | s ≤ (agreeSet f c).card}

/-- `|Λ(C, s, f)|`. -/
noncomputable def listSizeAt (C : Set (ι → α)) (s : ℕ) (f : ι → α) : ℕ :=
  (listAt C s f).ncard

omit [DecidableEq ι] [Fintype α] in
/-- Lists grow as the agreement threshold drops: `s ≤ s'` ⟹ the threshold-`s'`
list is inside the threshold-`s` list.  This is the monotonicity that lets one
attacked grid point cover every larger radius (R332 §4). -/
theorem listAt_antitone (C : Set (ι → α)) {s s' : ℕ} (h : s ≤ s') (f : ι → α) :
    listAt C s' f ⊆ listAt C s f :=
  fun _c hc => ⟨hc.1, h.trans hc.2⟩

omit [DecidableEq ι] in
theorem listSizeAt_antitone (C : Set (ι → α)) {s s' : ℕ} (h : s ≤ s') (f : ι → α) :
    listSizeAt C s' f ≤ listSizeAt C s f :=
  Set.ncard_le_ncard (listAt_antitone C h f) (Set.toFinite _)

/-! ### Interleaving (Definition 2.9 of [ABF26]) -/

/-- The `m`-interleaved list around a tuple word `u : ι → Fin m → α` at
agreement threshold `s`: tuples of codewords agreeing with `u`, all rows at
once, on a common set of at least `s` coordinates.  Each qualifying common
agreement set determines the tuple by interpolation (331-A2); the count here
is of tuples, the challenge's own object. -/
def mListAt (C : Set (ι → α)) (m s : ℕ) (u : ι → Fin m → α) :
    Set (Fin m → ι → α) :=
  {c | (∀ j, c j ∈ C) ∧ s ≤ (univ.filter fun i => ∀ j, u i j = c j i).card}

/-- `|Λ(C^{≡m}, s, u)|`. -/
noncomputable def mListSizeAt (C : Set (ι → α)) (m s : ℕ) (u : ι → Fin m → α) : ℕ :=
  (mListAt C m s u).ncard

omit [DecidableEq ι] in
/-- The diagonal embedding: a list element of `C` around `w` is an
`m`-interleaved list element around the repeated word.  Hence the `m ≥ 1`
interleaved attack is inherited from the plain one ([ABF26] Def 2.9's
displayed inequality; T1 covers every constant `m`). -/
theorem listSizeAt_le_mListSizeAt (C : Set (ι → α)) {m : ℕ} (hm : 0 < m)
    (s : ℕ) (w : ι → α) :
    listSizeAt C s w ≤ mListSizeAt C m s (fun i _ => w i) := by
  classical
  apply Set.ncard_le_ncard_of_injOn (fun c _ => c)
  · rintro c ⟨hcC, hcard⟩
    refine ⟨fun _ => hcC, ?_⟩
    have : (univ.filter fun i => ∀ _ : Fin m, w i = c i) =
        (univ.filter fun i => w i = c i) := by
      apply Finset.filter_congr
      intro i _
      constructor
      · intro h; exact h ⟨0, hm⟩
      · intro h _; exact h
    rw [this]
    exact hcard
  · intro c₁ _ c₂ _ h
    exact congrFun h ⟨0, hm⟩

omit [DecidableEq ι] [Fintype α] in
/-- Faithfulness to Definition 2.8 of [ABF26]: at the grid threshold of `δ`,
`listAt` is literally the paper's list `Λ(C, δ, f)`. -/
theorem listAt_gridThreshold (C : Set (ι → α)) {δ : ℚ} (hδ : 0 ≤ δ) (f : ι → α) :
    listAt C (gridThreshold ι δ) f = {c ∈ C | relDist f c ≤ δ} := by
  ext c
  simp only [listAt, Set.mem_setOf_eq, and_congr_right_iff]
  intro _
  exact (relDist_le_iff hδ).symm

end TerminalLean
