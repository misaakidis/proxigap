/-
# Proxigap.univ.Bulk — the Hamiltonian of the fold operation, radially

`Hamiltonian.lean` and `Vacuum.lean` give the *boundary* picture: an energy on
the domain `μ_n` itself, zero exactly on the crystal. This file gives the
*bulk* picture the "holographic machine" reading of `Proxigap/Domain/DEEP.md`
asks for: an energy attached to the **fold operation**, `Domain.Fold`'s map
`μ_n → μ_{n/2}`, which is the one operation that actually moves radially
through the 2-adic tower `n → n/2 → n/4 → …` that the rest of the session's
holography discussion has been calling the "bulk" direction.

## Where the energy comes from

`Domain.Fold.card_agr_le_add_card_both` proves, for `f c : ↥D.pts → F` and a
fold depth `hv : 1 ≤ D.v`,

```text
        agr(f, c)  ≤  n/2  +  |Both(f, c)| ,
```

where `n/2 = (D.powImage 2).card` is the folded domain's size and `Both(f,c)`
is the set of folded positions where **both** halves of the fold agree
(`D.foldPair hv f y = D.foldPair hv c y`). The right side is the fold's
*capacity* — the most agreement the folded picture could possibly account
for — and the left side is what the boundary actually delivers. The gap
between them is not bookkeeping slack: `Domain.Fold`'s own docstring identifies
it as "the exact price of a fibre that agrees in only one of its two places",
and `Domain.FoldCoupling`'s docstring calls the analogous coupling term "the
MCA challenge" one level down. It is a genuine energy: nonnegative, zero
exactly when the fold step is lossless, and it is *this* quantity — not the
boundary `Hamiltonian` of `Hamiltonian.lean` — that a holographic reading
should call the bulk/radial Hamiltonian, since it is attached to the map
between levels of the tower rather than to a state at one level of it.

## What is proved and what is not

`BulkHamiltonian` is defined here as the honest gap, and
`bulkHamiltonian_add_agr_eq` upgrades `card_agr_le_add_card_both`'s inequality
to an exact conservation law:

```text
        BulkHamiltonian D hv f c  +  agr(f, c)  =  n/2  +  |Both(f, c)| .
```

Read as physics: capacity splits exactly into what the boundary keeps (`agr`)
and what the bulk step loses (`BulkHamiltonian`) — nothing is unaccounted for,
because the ℕ-subtraction in the definition never truncates (that is exactly
what this theorem checks).

## The zero locus (proved, 2026-07-29)

The natural next question — a zero-locus characterization of
`BulkHamiltonian`, analogous to `hamiltonian_eq_zero_iff` on the boundary
side — is now `bulkHamiltonian_eq_card_bothDisagree` and
`bulkHamiltonian_eq_zero_iff`.  The statement is the one recovered in the
task-#73 review, *not* the sketch this docstring originally carried (that
sketch was self-contradictory and pointed the wrong way; the corrected
statement is what got formalized, unchanged).

The squaring map is exactly `2`-to-1 with antipodal fibres `{x, −x}`, and
`fold_agree_iff` says `foldPair f y = foldPair c y` holds **iff `f` and `c`
agree at *both* points of the fibre over `y`**.  Writing `a_y ∈ {0,1,2}` for the
number of agreements in the fibre over `y`:

```text
   agr = Σ_y a_y ,      |Both| = #{y : a_y = 2} ,      n/2 = #{y} ,
   BulkHamiltonian = Σ_y (1 + [a_y = 2] − a_y) ,   and the summand is
        a_y = 0 ↦ 1 ,      a_y = 1 ↦ 0 ,      a_y = 2 ↦ 0 .
```

(The `ℕ`-subtraction is never actually performed pointwise: the proof runs the
balance `1 + [a_y = 2] = a_y + [a_y = 0]` in `ℕ` — `fibre_balance` — sums it
with `Finset.card_eq_sum_card_fiberwise` along `x ↦ x²`, and only then hands
the single global identity to `omega` together with
`card_agr_le_add_card_both`.)  So the theorem is

```text
   BulkHamiltonian D hv f c  =  #{y : f and c disagree at BOTH points of the
                                    antipodal fibre over y}
```

and in particular `BulkHamiltonian = 0` **iff every antipodal fibre contains at
least one point of agreement** — i.e. iff the disagreement set contains no full
fibre.  That is the opposite of the original sketch's "the loss comes from
fibres where the fold agrees", and it is also *weaker*, not stronger, than
antipodal symmetry of the disagreement set: a fibre that disagrees in exactly
one of its two places is free, because the fold has already lost that position.

One expectation from the review's proof sketch did **not** survive contact:
`Fold.card_fibre_powImage` is not used here.  The size-`2` fact enters in the
sharper form `Fold.eq_or_eq_negPt` (the fibre *is* `{x, −x}`) together with
`Fold.negPt_ne` (`−x ≠ x`), which is what a `Finset.card_pair` needs;
`card_fibre_powImage` reaches this file only indirectly, as the ingredient
`Fold.exists_sqrt` uses to build the section `Fold.rep`.

corpus pointers: `BULK.ZERO.LOCUS.THM`, `MCA.LINEKERNEL.ONLY.ROUTE`,
`FOLDING.NOT.INTERLEAVING` (the latter two already tracked in `Domain.Fold`'s
own docstring).

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Fold

namespace Proxigap.univ

open Finset Proxigap.Domain

variable {F : Type*} [Field F] [DecidableEq F] [Fintype F]

/-! ## The bulk Hamiltonian of one fold step -/

/-- **The radial/bulk Hamiltonian of the fold operation.** The gap in
`Domain.Fold.card_agr_le_add_card_both`: how far the boundary agreement count
`agr(f, c)` falls short of the fold's capacity `n/2 + |Both(f, c)|`. This is
the energy a holographic reading should attach to the map between levels of
the 2-adic tower, as opposed to `Hamiltonian.lean`'s energy of a state at one
level. -/
noncomputable def BulkHamiltonian (D : Smooth F) (hv : 1 ≤ D.v)
    (f c : ↥D.pts → F) : ℕ :=
  ((D.powImage 2).card +
      ((univ : Finset ↥(D.powImage 2)).filter
          fun y => D.foldPair hv f y = D.foldPair hv c y).card)
    - ((univ : Finset ↥D.pts).filter fun i => f i = c i).card

omit [Fintype F] in
/-- **Energy conservation across the fold.** What the boundary keeps
(`agr(f, c)`) plus what the bulk step loses (`BulkHamiltonian`) is exactly the
fold's capacity `n/2 + |Both(f, c)|` — the ℕ-subtraction in the definition of
`BulkHamiltonian` never truncates, so nothing is silently dropped. This is
`card_agr_le_add_card_both` read as an equality rather than an inequality. -/
theorem bulkHamiltonian_add_agr_eq (D : Smooth F) (hv : 1 ≤ D.v) (f c : ↥D.pts → F) :
    BulkHamiltonian D hv f c +
        ((univ : Finset ↥D.pts).filter fun i => f i = c i).card
      = (D.powImage 2).card +
          ((univ : Finset ↥(D.powImage 2)).filter
              fun y => D.foldPair hv f y = D.foldPair hv c y).card := by
  have h := D.card_agr_le_add_card_both hv f c
  unfold BulkHamiltonian
  omega

/-! ## The zero locus

The fibre lemmas below are `Fold.lean`-level facts about the squaring map
`D.sqPt : μ_n → μ_{n/2}`; they are kept `private` here rather than exported from
`Domain.Fold`, since nothing outside this file consumes them yet. -/

omit [Fintype F] in
/-- **Membership in the antipodal fibre.** `x` squares to `y` iff `x` is the
chosen square root of `y` or its antipode. (`Fold.eq_or_eq_negPt` in `iff`
form.) -/
private theorem mem_fibre_iff (D : Smooth F) (hv : 1 ≤ D.v) (y : ↥(D.powImage 2))
    (x : ↥D.pts) :
    D.sqPt hv x = y ↔ (x = D.rep hv y ∨ x = D.negPt hv (D.rep hv y)) := by
  constructor
  · intro hx
    have hxy : (x : F) ^ 2 = (y : F) := congrArg Subtype.val hx
    have hsq : (x : F) ^ 2 = ((D.rep hv y : ↥D.pts) : F) ^ 2 := by
      rw [hxy, D.rep_sq hv y]
    exact D.eq_or_eq_negPt hv hsq
  · rintro (rfl | rfl)
    · exact D.sqPt_rep hv y
    · rw [D.sqPt_negPt hv]; exact D.sqPt_rep hv y

omit [Fintype F] in
/-- **The fibre of the squaring map, as a `Finset`**: the antipodal pair
`{x, −x}`. -/
private theorem fibre_eq_pair (D : Smooth F) (hv : 1 ≤ D.v) (y : ↥(D.powImage 2)) :
    ((univ : Finset ↥D.pts).filter fun x => D.sqPt hv x = y)
      = {D.rep hv y, D.negPt hv (D.rep hv y)} := by
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
    Finset.mem_singleton]
  exact mem_fibre_iff D hv y x

omit [Fintype F] in
/-- **The per-fibre balance**, the arithmetic heart of the zero-locus theorem.
With `a_y ∈ {0, 1, 2}` the number of points of the antipodal fibre over `y` at
which `f` and `c` agree:

```text
        1 + [a_y = 2]  =  a_y + [a_y = 0] ,
```

since the left side is `1, 1, 2` and the right side is `0+1, 1+0, 2+0` for
`a_y = 0, 1, 2`. Summing this over `y` is the whole content of
`bulkHamiltonian_eq_card_bothDisagree`. -/
private theorem fibre_balance (D : Smooth F) (hv : 1 ≤ D.v) (f c : ↥D.pts → F)
    (y : ↥(D.powImage 2)) :
    1 + (if D.foldPair hv f y = D.foldPair hv c y then 1 else 0)
      = (((univ : Finset ↥D.pts).filter fun i => f i = c i).filter
            fun x => D.sqPt hv x = y).card
        + (if ∀ x : ↥D.pts, D.sqPt hv x = y → f x ≠ c x then 1 else 0) := by
  set r : ↥D.pts := D.rep hv y with hr
  set r' : ↥D.pts := D.negPt hv r with hr'
  have hne : r ≠ r' := fun h => D.negPt_ne hv r h.symm
  -- the fold agrees at `y` iff `f` and `c` agree at both points of the fibre
  have hfold : D.foldPair hv f y = D.foldPair hv c y ↔ (f r = c r ∧ f r' = c r') :=
    D.foldPair_apply_eq_iff_fibre hv f c (D.rep_sq hv y)
  -- the fibre is entirely inside the disagreement set iff both points disagree
  have hdis : (∀ x : ↥D.pts, D.sqPt hv x = y → f x ≠ c x) ↔ (f r ≠ c r ∧ f r' ≠ c r') := by
    constructor
    · intro h
      exact ⟨h r (D.sqPt_rep hv y), h r' (by rw [hr', D.sqPt_negPt hv]; exact D.sqPt_rep hv y)⟩
    · rintro ⟨h1, h2⟩ x hx
      rcases (mem_fibre_iff D hv y x).mp hx with rfl | rfl
      · exact h1
      · exact h2
  -- the agreements inside the fibre over `y`
  have hfil : (((univ : Finset ↥D.pts).filter fun i => f i = c i).filter
      fun x => D.sqPt hv x = y)
      = ({r, r'} : Finset ↥D.pts).filter fun i => f i = c i := by
    rw [hr', hr, ← fibre_eq_pair D hv y, Finset.filter_comm]
  rw [hfil]
  by_cases h1 : f r = c r <;> by_cases h2 : f r' = c r'
  · rw [if_pos (hfold.mpr ⟨h1, h2⟩), if_neg (fun h => (hdis.mp h).1 h1)]
    rw [Finset.filter_insert, if_pos h1, Finset.filter_singleton, if_pos h2,
      Finset.card_pair hne]
  · rw [if_neg (fun h => h2 (hfold.mp h).2), if_neg (fun h => (hdis.mp h).1 h1)]
    rw [Finset.filter_insert, if_pos h1, Finset.filter_singleton, if_neg h2]
    simp
  · rw [if_neg (fun h => h1 (hfold.mp h).1), if_neg (fun h => (hdis.mp h).2 h2)]
    rw [Finset.filter_insert, if_neg h1, Finset.filter_singleton, if_pos h2]
    simp
  · rw [if_neg (fun h => h1 (hfold.mp h).1), if_pos (hdis.mpr ⟨h1, h2⟩)]
    rw [Finset.filter_insert, if_neg h1, Finset.filter_singleton, if_neg h2]
    simp

omit [Fintype F] in
/-- **The bulk Hamiltonian counts the fully-disagreeing antipodal fibres.**

```text
   BulkHamiltonian D hv f c  =  #{y : f and c disagree at BOTH points of the
                                    antipodal fibre over y} .
```

The squaring map `x ↦ x²` is exactly `2`-to-1 with antipodal fibres `{x, −x}`,
and `Fold.fold_agree_iff` says the folded words agree at `y` iff `f` and `c`
agree at *both* points of the fibre over `y`. So, writing `a_y ∈ {0, 1, 2}` for
the number of agreements in that fibre, `agr = Σ_y a_y`, `|Both| = #{y : a_y =
2}` and `n/2 = #{y}`, whence the summand `1 + [a_y = 2] − a_y` is `1, 0, 0` for
`a_y = 0, 1, 2` (`fibre_balance`) — i.e. only the fibres with *no* agreement at
all are charged.

Note the direction: a fibre on which `f` and `c` disagree in exactly one of the
two places costs nothing, because the fold has already lost that position; the
energy sits on the fibres the fold cannot see at all. -/
theorem bulkHamiltonian_eq_card_bothDisagree (D : Smooth F) (hv : 1 ≤ D.v)
    (f c : ↥D.pts → F) :
    BulkHamiltonian D hv f c
      = ((univ : Finset ↥(D.powImage 2)).filter
          fun y => ∀ x : ↥D.pts, D.sqPt hv x = y → f x ≠ c x).card := by
  have h1 : (D.powImage 2).card = ∑ _y : ↥(D.powImage 2), 1 := by simp
  have h2 : ((univ : Finset ↥(D.powImage 2)).filter
        fun y => D.foldPair hv f y = D.foldPair hv c y).card
      = ∑ y : ↥(D.powImage 2),
          (if D.foldPair hv f y = D.foldPair hv c y then 1 else 0) :=
    Finset.card_filter _ _
  have h3 : ((univ : Finset ↥D.pts).filter fun i => f i = c i).card
      = ∑ y : ↥(D.powImage 2),
          (((univ : Finset ↥D.pts).filter fun i => f i = c i).filter
            fun x => D.sqPt hv x = y).card :=
    Finset.card_eq_sum_card_fiberwise fun x _ => Finset.mem_univ _
  have h4 : ((univ : Finset ↥(D.powImage 2)).filter
        fun y => ∀ x : ↥D.pts, D.sqPt hv x = y → f x ≠ c x).card
      = ∑ y : ↥(D.powImage 2),
          (if ∀ x : ↥D.pts, D.sqPt hv x = y → f x ≠ c x then 1 else 0) :=
    Finset.card_filter _ _
  have key : (D.powImage 2).card +
      ((univ : Finset ↥(D.powImage 2)).filter
          fun y => D.foldPair hv f y = D.foldPair hv c y).card
      = ((univ : Finset ↥D.pts).filter fun i => f i = c i).card
        + ((univ : Finset ↥(D.powImage 2)).filter
            fun y => ∀ x : ↥D.pts, D.sqPt hv x = y → f x ≠ c x).card := by
    rw [h1, h2, h3, h4, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun y _ => fibre_balance D hv f c y
  have hle := D.card_agr_le_add_card_both hv f c
  unfold BulkHamiltonian
  omega

omit [Fintype F] in
/-- **The zero locus of the bulk Hamiltonian.** The fold step is lossless
exactly when *every* antipodal fibre carries at least one agreement — i.e. when
the disagreement set of `f` and `c` contains no full fibre `{x, −x}`. This is
the radial counterpart of `Hamiltonian.lean`'s `hamiltonian_eq_zero_iff`.

Note that this is *weaker*, not stronger, than antipodal symmetry of the
disagreement set: half-disagreeing fibres are free. -/
theorem bulkHamiltonian_eq_zero_iff (D : Smooth F) (hv : 1 ≤ D.v)
    (f c : ↥D.pts → F) :
    BulkHamiltonian D hv f c = 0
      ↔ ∀ y : ↥(D.powImage 2), ∃ x : ↥D.pts, D.sqPt hv x = y ∧ f x = c x := by
  rw [bulkHamiltonian_eq_card_bothDisagree, Finset.card_eq_zero,
    Finset.filter_eq_empty_iff]
  constructor
  · intro h y
    by_contra hy
    exact h (Finset.mem_univ y) fun x hx hfc => hy ⟨x, hx, hfc⟩
  · intro h y _ hy
    obtain ⟨x, hx, hfc⟩ := h y
    exact hy x hx hfc

end Proxigap.univ
