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

What is **not** proved is the natural next question: a clean zero-locus
characterization of `BulkHamiltonian`, analogous to `hamiltonian_eq_zero_iff`
on the boundary side.

**Review correction (2026-07-29).**  The sketch this docstring originally
carried was self-contradictory and pointed the wrong way; here is the actual
statement, computed from `fold_agree_iff`.  The squaring map is exactly `2`-to-1
with antipodal fibres `{x, −x}` (`card_fibre_powImage` at `d = 2`), and
`fold_agree_iff` says `foldPair f y = foldPair c y` holds **iff `f` and `c`
agree at *both* points of the fibre over `y`**.  Writing `a_y ∈ {0,1,2}` for the
number of agreements in the fibre over `y`:

```text
   agr = Σ_y a_y ,      |Both| = #{y : a_y = 2} ,      n/2 = #{y} ,
   BulkHamiltonian = Σ_y (1 + [a_y = 2] − a_y) ,   and the summand is
        a_y = 0 ↦ 1 ,      a_y = 1 ↦ 0 ,      a_y = 2 ↦ 0 .
```

So the honest theorem is

```text
   BulkHamiltonian D hv f c  =  #{y : f and c disagree at BOTH points of the
                                    antipodal fibre over y}
```

and in particular `BulkHamiltonian = 0` **iff every antipodal fibre contains at
least one point of agreement** — i.e. iff the disagreement set contains no full
fibre.  That is the opposite of the original sketch's "the loss comes from
fibres where the fold agrees".  Formalizing it needs the fibre partition of
`univ : Finset ↥D.pts` along `x ↦ x²` (`Finset.card_eq_sum_card_fiberwise`)
plus a three-case split per fibre — moderate, not one line, and left open
deliberately rather than sketched wrongly again.

corpus pointers: `MCA.LINEKERNEL.ONLY.ROUTE`, `FOLDING.NOT.INTERLEAVING` (both
already tracked in `Domain.Fold`'s own docstring; this file adds no new corpus
claim, only a name for a quantity `Fold.lean` already computes with).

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

end Proxigap.univ
