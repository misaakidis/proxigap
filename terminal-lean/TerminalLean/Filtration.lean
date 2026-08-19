/-
# TerminalLean.Filtration — proximity gap, correlated agreement, and the pigeonhole collapse

**What this file says.**  [ABF26] §1 defines three errors for a line
`{f₁ + γ·f₂}` against a code, in a strict hierarchy
`ε_pg ≤ ε_ca ≤ ε_mca`:

* **proximity gap** (`pg`): if more than an `ε_pg`-fraction of the line's
  members are close to the code, *all* of them are;
* **correlated agreement** (`ca`): beyond `ε_ca`, there is one *common*
  set `S` on which the whole line agrees — equivalently (the paper's span
  remark) on which the *pair* `(f₁, f₂)` agrees: the rank-0 stratum of
  `Basic`'s window matrix;
* **mutual correlated agreement** (`mca`, Definition 4.3, file `MCA`):
  the count of challenges certified by a *non*-correlated (rank-1) set.

This file proves the campaign's structural account of that hierarchy
(round R370; `THE_FILTRATION.md` §2):

1. **The dichotomy** (`certifiedSet_dichotomy`): a line's close set is
   either *everything* or *exactly* its Definition-4.3 bad set.  The two
   proximity-gap branches are the two sides, and on the second branch the
   three errors count one and the same set.
2. **The pigeonhole collapse** (`certifiedSet_eq_univ_iff`): when the
   field is larger than the number of candidate witness sets
   (`C(n,s) < |F|` — true at the prize at *every* threshold: the worst
   case is `C(256,128) = 2^{251.67}` against `p > 2^{254}`, a room of
   `2.3` bits; the answer point `C(256,130) = 2^{251.63}` has `3.4`), a
   line with *every* challenge close must possess a common correlated
   witness.  Reason: by
   331-A1 (`badGamma_unique`) a non-correlated set certifies at most one
   challenge, and there are not enough sets.  Hence the conclusions of
   `pg` and `ca` are *equivalent* — `ε_pg = ε_ca`, with no proximity
   loss, for every line — and the entire hierarchy collapses to two
   numbers: the shared `pg = ca` census and the `mca` census.

The quantitative form (`ncard_certifiedSet_le_choose`) is also a crude
unconditional CA bound — `ε_ca ≤ C(n,s)/|F|` for lines — whose content
here is the collapse, not the constant.
-/
import TerminalLean.MCA

namespace TerminalLean

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### The close set of a line (the proximity-gap object) -/

/-- The **close set** of the line `{f₁ + γ·f₂}` at agreement threshold `s`:
the challenges whose member agrees with a codeword on *some* set of at
least `s` positions.  This is the set whose fraction the proximity gap
measures ("`p(L)`" in [ABF26] §1); no mutual clause — every witness
counts, correlated or not. -/
def certifiedSet (C : Set (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) : Set F :=
  {γ | ∃ S : Finset ι, s ≤ S.card ∧ AgreesOn C S (f₁ + γ • f₂)}

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Unfolding lemma: membership is the displayed existential. -/
theorem mem_certifiedSet {C : Set (ι → F)} {s : ℕ} {f₁ f₂ : ι → F} {γ : F} :
    γ ∈ certifiedSet C s f₁ f₂ ↔
      ∃ S : Finset ι, s ≤ S.card ∧ AgreesOn C S (f₁ + γ • f₂) := Iff.rfl

/-- The paper's fractional form of the close set, verbatim: the size
clause is `|S| ≥ (1-δ)·n` as a rational inequality.  (Faithfulness
companion, mirroring `mcaBadSetFrac`.) -/
def certifiedSetFrac (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) : Set F :=
  {γ | ∃ S : Finset ι, (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
    AgreesOn C S (f₁ + γ • f₂)}

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Faithfulness: the grid form at `gridThreshold δ` **is** the paper's
close set — same dictionary as `mcaBadSetFrac_eq`. -/
theorem certifiedSetFrac_eq (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) :
    certifiedSetFrac C δ f₁ f₂ = certifiedSet C (gridThreshold ι δ) f₁ f₂ := by
  ext γ
  simp only [certifiedSetFrac, certifiedSet, Set.mem_setOf_eq]
  refine exists_congr fun S => and_congr_left fun _ => ?_
  exact gridThreshold_le_iff.symm

omit [Fintype ι] [DecidableEq ι] [Field F] [Fintype F] [DecidableEq F] in
/-- Agreement restricts to subsets: a codeword matching `f` on `S` matches
it on any `T ⊆ S`.  (The monotonicity that lets every certified challenge
choose a witness of size *exactly* `s`.) -/
theorem AgreesOn.mono {C : Set (ι → F)} {S T : Finset ι} {f : ι → F}
    (h : AgreesOn C S f) (hTS : T ⊆ S) : AgreesOn C T f := by
  obtain ⟨c, hc, hfc⟩ := h
  exact ⟨c, hc, fun i hi => hfc i (hTS hi)⟩

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Every Definition-4.3 bad challenge is in particular close: the mca
census is a sub-census of the pg one. -/
theorem mcaBadSet_subset_certifiedSet (C : Set (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) :
    mcaBadSet C s f₁ f₂ ⊆ certifiedSet C s f₁ f₂ := by
  rintro γ ⟨S, hS, hA, -⟩
  exact ⟨S, hS, hA⟩

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- The rank-0 stratum certifies **everything**: if the pair agrees on `S`,
so does every member of the line.
**Paper proof.**  Say `f₁, f₂` match codewords `c₁, c₂` on `S`.  Then
`f₁ + γ·f₂` matches `c₁ + γ·c₂` — a codeword, by linearity — position by
position.  ∎ -/
theorem agreesOn_combo_of_pairAgreesOn {C : Submodule F (ι → F)} {S : Finset ι}
    {f₁ f₂ : ι → F} (h : PairAgreesOn (C : Set (ι → F)) S f₁ f₂) (γ : F) :
    AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂) := by
  obtain ⟨⟨c₁, hc₁, hf₁⟩, ⟨c₂, hc₂, hf₂⟩⟩ := h
  have hc₁C : c₁ ∈ C := hc₁
  have hc₂C : c₂ ∈ C := hc₂
  refine ⟨c₁ + γ • c₂, C.add_mem hc₁C (C.smul_mem γ hc₂C), fun i hi => ?_⟩
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  rw [hf₁ i hi, hf₂ i hi]

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- A correlated witness anywhere makes the whole line close: the
`p(L) = 1` branch of the proximity-gap dichotomy. -/
theorem certifiedSet_eq_univ_of_pairAgreesOn (C : Submodule F (ι → F))
    {s : ℕ} {f₁ f₂ : ι → F}
    (h : ∃ S : Finset ι, s ≤ S.card ∧ PairAgreesOn (C : Set (ι → F)) S f₁ f₂) :
    certifiedSet (C : Set (ι → F)) s f₁ f₂ = Set.univ := by
  obtain ⟨S, hS, hpair⟩ := h
  ext γ
  simp only [Set.mem_univ, iff_true]
  exact ⟨S, hS, agreesOn_combo_of_pairAgreesOn hpair γ⟩

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Without a correlated witness the close set **is** the Definition-4.3
bad set: the mutual clause deletes nothing, and `pg`, `ca`, `mca` count one
set.  (Pure bookkeeping — the mutual clause is vacuously satisfied.) -/
theorem certifiedSet_eq_mcaBadSet_of_forall_not (C : Set (ι → F)) {s : ℕ}
    {f₁ f₂ : ι → F}
    (hno : ∀ S : Finset ι, s ≤ S.card → ¬ PairAgreesOn C S f₁ f₂) :
    certifiedSet C s f₁ f₂ = mcaBadSet C s f₁ f₂ := by
  ext γ
  constructor
  · rintro ⟨S, hS, hA⟩
    exact ⟨S, hS, hA, hno S hS⟩
  · rintro ⟨S, hS, hA, -⟩
    exact ⟨S, hS, hA⟩

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **The proximity-gap dichotomy, census form.**  Every line's close set
is either *all* of `F` or *exactly* its Definition-4.3 bad set.
**Paper proof.**  Either some large set carries pair agreement — then every
challenge is certified through it — or none does, and the mutual clause is
free.  ∎ -/
theorem certifiedSet_dichotomy (C : Submodule F (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) :
    certifiedSet (C : Set (ι → F)) s f₁ f₂ = Set.univ ∨
      certifiedSet (C : Set (ι → F)) s f₁ f₂ = mcaBadSet (C : Set (ι → F)) s f₁ f₂ := by
  by_cases h : ∃ S : Finset ι, s ≤ S.card ∧ PairAgreesOn (C : Set (ι → F)) S f₁ f₂
  · exact Or.inl (certifiedSet_eq_univ_of_pairAgreesOn C h)
  · push Not at h
    exact Or.inr (certifiedSet_eq_mcaBadSet_of_forall_not _ h)

/-! ### The pigeonhole -/

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Shrinking a witness to size exactly `s`: agreement is monotone, so a
certified challenge always has a witness on the grid line `|S| = s`. -/
theorem exists_witness_card_eq {C : Set (ι → F)} {s : ℕ} {f₁ f₂ : ι → F} {γ : F}
    (h : γ ∈ certifiedSet C s f₁ f₂) :
    ∃ S : Finset ι, S.card = s ∧ AgreesOn C S (f₁ + γ • f₂) := by
  obtain ⟨S, hle, hA⟩ := h
  obtain ⟨T, hTS, hT⟩ := Finset.exists_subset_card_eq hle
  exact ⟨T, hT, hA.mono hTS⟩

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **The pigeonhole (R370).**  On a line with *no* correlated witness, the
close set has at most `C(n, s)` elements — one challenge per size-`s`
set.  This is simultaneously a crude unconditional CA bound for lines
(`ε_ca ≤ C(n,s)/|F|`) and the engine of the collapse below.

**Paper proof.**  Each certified `γ` picks a witness of size exactly `s`
(shrinking, previous lemma).  Two distinct challenges can never pick the
same set: two members of the line agreeing on one set force pair agreement
there (`badGamma_unique` / 331-A1), which the hypothesis forbids.  So
`γ ↦ S_γ` is injective into the `C(n,s)` sets of size `s`.  ∎ -/
theorem ncard_certifiedSet_le_choose (C : Submodule F (ι → F)) (s : ℕ)
    (f₁ f₂ : ι → F)
    (hno : ∀ S : Finset ι, s ≤ S.card → ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂) :
    (certifiedSet (C : Set (ι → F)) s f₁ f₂).ncard ≤ (Fintype.card ι).choose s := by
  classical
  -- The counting target: the size-`s` subsets, of which there are `C(n,s)`.
  have htarget : ((Finset.univ.powersetCard s : Finset (Finset ι)) : Set (Finset ι)).ncard
      = (Fintype.card ι).choose s := by
    rw [Set.ncard_coe_finset, Finset.card_powersetCard, Finset.card_univ]
  rw [← htarget]
  -- The choice map `γ ↦ S_γ` (any size-exactly-`s` witness; `∅` off the set).
  apply Set.ncard_le_ncard_of_injOn
    (fun γ => if h : γ ∈ certifiedSet (C : Set (ι → F)) s f₁ f₂
      then (exists_witness_card_eq h).choose else ∅)
  · -- The map lands among the size-`s` sets.
    intro γ hγ
    show (if h : γ ∈ certifiedSet (C : Set (ι → F)) s f₁ f₂
      then (exists_witness_card_eq h).choose else ∅) ∈ _
    rw [dif_pos hγ, Finset.mem_coe, Finset.mem_powersetCard]
    exact ⟨Finset.subset_univ _, (exists_witness_card_eq hγ).choose_spec.1⟩
  · -- Injectivity: a shared witness forces equal challenges (331-A1).
    intro γ hγ γ' hγ' h
    have h' : (if hh : γ ∈ certifiedSet (C : Set (ι → F)) s f₁ f₂
        then (exists_witness_card_eq hh).choose else ∅) =
        (if hh : γ' ∈ certifiedSet (C : Set (ι → F)) s f₁ f₂
        then (exists_witness_card_eq hh).choose else ∅) := h
    rw [dif_pos hγ, dif_pos hγ'] at h'
    obtain ⟨hcard, hA⟩ := (exists_witness_card_eq hγ).choose_spec
    obtain ⟨hcard', hA'⟩ := (exists_witness_card_eq hγ').choose_spec
    rw [h'] at hA
    exact badGamma_unique hA hA' (hno _ (le_of_eq hcard'.symm))

omit [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Contrapositive: more certified challenges than sets forces a correlated
witness.  (The unconditional CA statement for lines.) -/
theorem exists_pairAgreesOn_of_choose_lt (C : Submodule F (ι → F)) {s : ℕ}
    {f₁ f₂ : ι → F}
    (h : (Fintype.card ι).choose s < (certifiedSet (C : Set (ι → F)) s f₁ f₂).ncard) :
    ∃ S : Finset ι, s ≤ S.card ∧ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
  by_contra hno
  push Not at hno
  exact absurd (ncard_certifiedSet_le_choose C s f₁ f₂ hno) (not_le.mpr h)

omit [DecidableEq ι] [DecidableEq F] in
/-- **The pigeonhole collapse (R370; `THE_FILTRATION.md` §2).**  When the
field outnumbers the candidate witness sets — `C(n,s) < |F|` — a line has
*every* challenge close **iff** it has a single common (correlated)
witness.  The conclusion of the proximity gap and the conclusion of
correlated agreement are equivalent line by line: `ε_pg = ε_ca`, with no
proximity loss.

**Paper proof.**  (⇐) a correlated witness certifies everything.
(⇒) all `|F|` challenges certified with no correlated witness would inject
into fewer than `|F|` sets.  ∎ -/
theorem certifiedSet_eq_univ_iff (C : Submodule F (ι → F)) (s : ℕ) (f₁ f₂ : ι → F)
    (hcount : (Fintype.card ι).choose s < Fintype.card F) :
    certifiedSet (C : Set (ι → F)) s f₁ f₂ = Set.univ ↔
      ∃ S : Finset ι, s ≤ S.card ∧ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
  constructor
  · intro h
    refine exists_pairAgreesOn_of_choose_lt C ?_
    rw [h, Set.ncard_univ, Nat.card_eq_fintype_card]
    exact hcount
  · exact certifiedSet_eq_univ_of_pairAgreesOn C

omit [DecidableEq ι] [DecidableEq F] in
/-- The collapse, in `∀`-form (the shape quoted in `THE_FILTRATION.md`). -/
theorem forall_certified_iff_pairAgreesOn (C : Submodule F (ι → F)) (s : ℕ)
    (f₁ f₂ : ι → F)
    (hcount : (Fintype.card ι).choose s < Fintype.card F) :
    (∀ γ : F, γ ∈ certifiedSet (C : Set (ι → F)) s f₁ f₂) ↔
      ∃ S : Finset ι, s ≤ S.card ∧ PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
  rw [← Set.eq_univ_iff_forall]
  exact certifiedSet_eq_univ_iff C s f₁ f₂ hcount

end TerminalLean
