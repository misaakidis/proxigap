/-
# TerminalLean.List — list sizes at integer agreement thresholds

**What this file says.**  Definitions 2.8 and 2.9 of [ABF26] in grid form.
The *list* of a code `C` around a word `f` at threshold `s` is the set of
codewords agreeing with `f` on at least `s` positions; `listSizeAt` counts
it.  The *m-interleaved* list counts m-tuples of codewords that share a
**common** agreement set with an m-tuple word (a position counts as an error
if *any* row disagrees — the paper's interleaved metric).  Proved here:

* the faithfulness theorem `listAt_gridThreshold` — at `s = gridThreshold δ`
  the grid list **is** the paper's `Λ(C, δ, f)`;
* antitonicity — lists only grow as the radius grows, which is why one
  attacked grid point covers every larger radius;
* the diagonal embedding — a list element around `w` is an interleaved list
  element around the repeated word `(w, …, w)`, so the interleaved attack
  side is inherited from the plain one;
* a sanity check — a codeword lies in its own list.

Lean note: `Set.ncard s` is the size of a possibly-infinite collection as a
natural number; all collections here are subsets of a finite space, so it is
the honest count.  `noncomputable` flags that a definition counts rather
than computes — irrelevant to correctness.
-/
import TerminalLean.Basic

namespace TerminalLean

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The list of `C` around `f` at agreement threshold `s`
(Definition 2.8 of [ABF26], grid form): the codewords agreeing with `f` on
at least `s` positions. -/
def listAt (C : Set (ι → α)) (s : ℕ) (f : ι → α) : Set (ι → α) :=
  {c ∈ C | s ≤ (agreeSet f c).card}

/-- `|Λ(C, s, f)|`, the list size. -/
noncomputable def listSizeAt (C : Set (ι → α)) (s : ℕ) (f : ι → α) : ℕ :=
  (listAt C s f).ncard

omit [DecidableEq ι] [Fintype α] in
/-- Lists grow as the agreement threshold drops (= as the radius grows):
for `s ≤ s'` the threshold-`s'` list is inside the threshold-`s` list.
**Proof.**  An agreement count `≥ s'` is in particular `≥ s`.  ∎ -/
theorem listAt_antitone (C : Set (ι → α)) {s s' : ℕ} (h : s ≤ s') (f : ι → α) :
    listAt C s' f ⊆ listAt C s f :=
  fun _c hc => ⟨hc.1, h.trans hc.2⟩

omit [DecidableEq ι] in
/-- The same, for the counts.  (`Set.ncard_le_ncard`: a subset of a finite
set has no more elements.) -/
theorem listSizeAt_antitone (C : Set (ι → α)) {s s' : ℕ} (h : s ≤ s') (f : ι → α) :
    listSizeAt C s' f ≤ listSizeAt C s f :=
  Set.ncard_le_ncard (listAt_antitone C h f) (Set.toFinite _)

omit [DecidableEq ι] [Fintype α] in
/-- Faithfulness to Definition 2.8 of [ABF26]: at the grid threshold of `δ`,
`listAt` is *literally* the paper's list `Λ(C, δ, f) = {c ∈ C : Δ(f,c) ≤ δ}`.
**Proof.**  Membership on both sides asks `c ∈ C` plus one clause, and the
two clauses are equal by the dictionary (`relDist_le_iff`).  ∎ -/
theorem listAt_gridThreshold (C : Set (ι → α)) {δ : ℚ} (hδ : 0 ≤ δ) (f : ι → α) :
    listAt C (gridThreshold ι δ) f = {c ∈ C | relDist f c ≤ δ} := by
  -- Compare the two collections element by element (`ext`), then reduce the
  -- second clause of each membership to the other via the dictionary.
  ext c
  simp only [listAt, Set.mem_setOf_eq, and_congr_right_iff]
  intro _
  exact (relDist_le_iff hδ).symm

/-! ### Interleaving (Definition 2.9 of [ABF26]) -/

/-- The `m`-interleaved list around a tuple word `u : ι → Fin m → α` at
threshold `s`: tuples `c` of codewords (row `j` is the word `c j`) that
agree with `u`, **all rows at once**, on at least `s` common positions.
Each qualifying common agreement set determines its tuple by interpolation
(331-A2); the count below is of tuples — the challenge's own object. -/
def mListAt (C : Set (ι → α)) (m s : ℕ) (u : ι → Fin m → α) :
    Set (Fin m → ι → α) :=
  {c | (∀ j, c j ∈ C) ∧ s ≤ (univ.filter fun i => ∀ j, u i j = c j i).card}

/-- `|Λ(C^{≡m}, s, u)|`. -/
noncomputable def mListSizeAt (C : Set (ι → α)) (m s : ℕ) (u : ι → Fin m → α) : ℕ :=
  (mListAt C m s u).ncard

omit [DecidableEq ι] in
/-- The diagonal embedding: mapping a codeword `c` to the constant tuple
`(c, …, c)` embeds the list around `w` into the `m`-interleaved list around
the repeated word `(w, …, w)`.  Hence the interleaved attack side is
inherited from the plain one for every `m ≥ 1` ([ABF26] Def 2.9's displayed
inequality; T1 covers every constant `m`).

**Proof.**  The constant tuple's rows are codewords; its common agreement
set with the repeated word is exactly `agreeSet w c` (for `m ≥ 1` the
condition "`w i = c i` for every row" is just "`w i = c i`"); and the map is
injective since a constant tuple remembers its value at row `0`.  Counting
via an injection (`ncard_le_ncard_of_injOn`) finishes.  ∎ -/
theorem listSizeAt_le_mListSizeAt (C : Set (ι → α)) {m : ℕ} (hm : 0 < m)
    (s : ℕ) (w : ι → α) :
    listSizeAt C s w ≤ mListSizeAt C m s (fun i _ => w i) := by
  classical
  -- The injection: `c ↦ (c, …, c)`.
  apply Set.ncard_le_ncard_of_injOn (fun c _ => c)
  · -- It lands in the interleaved list:
    rintro c ⟨hcC, hcard⟩
    refine ⟨fun _ => hcC, ?_⟩
    -- The common agreement set of the constant tuple is `agreeSet w c`
    -- (the `∀ j`-clause collapses since `Fin m` is nonempty).
    have : (univ.filter fun i => ∀ _ : Fin m, w i = c i) =
        (univ.filter fun i => w i = c i) := by
      apply Finset.filter_congr
      intro i _
      constructor
      · intro h; exact h ⟨0, hm⟩
      · intro h _; exact h
    rw [this]
    exact hcard
  · -- It is injective: evaluate the tuple equality at row `0`.
    intro c₁ _ c₂ _ h
    exact congrFun h ⟨0, hm⟩

/-! ### Sanity: the definitions are inhabitable -/

omit [DecidableEq ι] [Fintype α] in
/-- A codeword lies in its own list at any threshold `≤ n` (its agreement
set with itself is everything). -/
theorem self_mem_listAt {C : Set (ι → α)} {f : ι → α} (hf : f ∈ C) {s : ℕ}
    (hs : s ≤ Fintype.card ι) : f ∈ listAt C s f := by
  refine ⟨hf, ?_⟩
  have h : agreeSet f f = univ := by simp [agreeSet]
  rw [h, Finset.card_univ]
  exact hs

end TerminalLean
