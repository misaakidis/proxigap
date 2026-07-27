/-
# Proxigap.Domain.Targets — the open problems, as Lean statements

The point of this file is that **the targets are propositions in the same
vocabulary as the theorems**, so a future proof plugs in rather than being
translated.  Nothing here is assumed; the `Prop`s are definitions, and the
theorems below are the relations between them that *are* proved.

## The targets

| corpus id | here | status |
|---|---|---|
| `JOHNSON.MILESTONE` | `PolyLambdaMax` at one point below `√ρ − ρ` | `OPEN` |
| `MILE.SEED.SANDWICH` (upper half) | `PolySeedMultiplicity` — `Ψ ≤ poly(n)` | `OPEN` |
| `Λ_max = Λ₀^gen` | `CondensateExact` | `MEASURED` at `n = 16, 32` |
| `MILE.NO.COUNTING` | `OnlyBlocksBelow` — no non-block PTE pair below the block size | `MEASURED` |
| `CAP.FALSE` | negation of `PolyLambdaMax` near capacity | **refuted** — see `Condensate.lambdaMax_exp_lower` |

## The relations that are proved here

* `lambdaMax_antitone_w` — **monotonicity in the gap.**  `Λ_max` is
  *antitone* in `w`: more syndrome coordinates, smaller fibres.  This is the
  statement `notes/CRACKING_JOHNSON.md` relies on when it says "prove it at one
  `γ` below `√ρ − ρ` and monotonicity gives every larger `γ`" — the milestone
  really is a *single point*, not a region.
* `polyLambdaMax_compl` — **the target is closed under complement duality.**
  Solving it at rate `ρ` solves it at `1 − ρ − 2γ`; the high-rate and low-rate
  halves of the open window are one problem (`MILE.DUALITY`).
* `condensate_le_lambdaMax` — any solution must sit above `C(B, m/d)`, so a
  candidate bound below the condensate is refuted before it is attempted.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Duality
import Proxigap.Domain.Condensate
import Proxigap.Domain.Elimination

namespace Proxigap.Domain

open Finset
open scoped Classical

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. Monotonicity in `w` -/

/-- Restricting a syndrome to its first `w` coordinates. -/
def truncSyn {w w' : ℕ} (h : w ≤ w') (z : Fin w' → F) : Fin w → F :=
  fun j => z ⟨(j : ℕ), lt_of_lt_of_le j.isLt h⟩

namespace Smooth

variable (D : Smooth F)

theorem fibre_subset_of_le {m w w' : ℕ} (h : w ≤ w') (z : Fin w' → F) :
    D.fibre m w' z ⊆ D.fibre m w (truncSyn h z) := by
  intro M hM
  rw [mem_fibre] at hM ⊢
  refine ⟨hM.1, ?_⟩
  funext j
  have := congrFun hM.2 ⟨(j : ℕ), lt_of_lt_of_le j.isLt h⟩
  simpa [truncSyn, Ew_apply] using this

/-- **`Λ_max` is antitone in `w`.**  Enlarging the syndrome can only split
fibres, so a bound at one gap `γ` transfers to every larger gap.  This is why
`JOHNSON.MILESTONE` is stated at a *single* parameter point. -/
theorem lambdaMax_antitone_w [Fintype F] {m w w' : ℕ} (h : w ≤ w') :
    D.lambdaMax m w' ≤ D.lambdaMax m w := by
  refine Finset.sup_le fun z _ => ?_
  exact le_trans (Finset.card_le_card (D.fibre_subset_of_le h z))
    (D.le_lambdaMax (truncSyn h z))

/-! ## 2. `Ψ` — the seed multiplicity -/

/-- **`Ψ`** — the largest number of *block-free* `s`-subsets of the domain
sharing a syndrome.  `MILE.SEED.SANDWICH` reduces the milestone at `B = 4` to
`Ψ ≤ poly(n)`, with constant `2^B = 16`. -/
noncomputable def seedMultiplicity [Fintype F] (d s w : ℕ) : ℕ :=
  univ.sup fun z : Fin w → F =>
    ((D.pts.powersetCard s).filter
      (fun S => D.BlockFree d S ∧ Rigidity.Ew w S = z)).card

/-- **`Λ₀^gen` at the aligned point** — the free condensate `C(B, m/d)`. -/
def condensate (d m : ℕ) : ℕ := (D.blockCount d).choose (m / d)

/-- Restatement of `Condensate.choose_le_lambdaMax` in target vocabulary: any
proposed bound on `Λ_max` at an aligned `m` must exceed the condensate. -/
theorem condensate_le_lambdaMax [Fintype F] {d w t : ℕ} (hd : d ∣ D.n)
    (hd0 : 0 < d) (hw : w < d) :
    D.condensate d (t * d) ≤ D.lambdaMax (t * d) w := by
  have : (t * d) / d = t := Nat.mul_div_cancel _ hd0
  rw [condensate, this]
  exact D.choose_le_lambdaMax hd hw

end Smooth

/-! ## 3. The targets -/

/-- **`Λ_max ≤ poly(n)`** for a scaling family of domains — the grand
challenge, and (restricted to one parameter point below `√ρ − ρ`) the
`JOHNSON.MILESTONE`.

`K v` is the field at depth `v`, `D v` the domain, `m v`/`w v` the list
parameters.  The statement is `∃ C k, ∀ v, Λ_max ≤ C·n^k` — a *uniform*
polynomial, which is the content: a per-`v` bound is vacuous. -/
def PolyLambdaMax {K : ℕ → Type} [∀ v, Field (K v)] [∀ v, DecidableEq (K v)]
    [∀ v, Fintype (K v)] (D : ∀ v, Smooth (K v)) (m w : ℕ → ℕ) : Prop :=
  ∃ C k : ℕ, ∀ v, (D v).lambdaMax (m v) (w v) ≤ C * ((D v).n) ^ k

/-- **`Ψ ≤ poly(n)`** at a **single seed size** per depth.

**This is not the version that reduces.** `Sandwich.lambdaMax_le_seedMax` sums
over all `2^B` subsets of blocks, so seeds of every size `m − t·d` occur; a
bound at one size `s v` says nothing about the others.
`Sandwich.PolySeedMax` — the same bound on `seedMax`, the sup over `s ≤ n` — is
what implies `PolyLambdaMax` (`Sandwich.polyLambdaMax_of_polySeedMax`, at fixed
block count `B`).

Kept because it is the literal reading of the corpus's "at `B = 4` the
milestone is exactly `Ψ ≤ poly(n)`", and because the discrepancy is worth
having in the file rather than in a changelog. See `G-SANDWICH`. -/
def PolySeedMultiplicity {K : ℕ → Type} [∀ v, Field (K v)] [∀ v, DecidableEq (K v)]
    [∀ v, Fintype (K v)] (D : ∀ v, Smooth (K v)) (d s w : ℕ → ℕ) : Prop :=
  ∃ C k : ℕ, ∀ v, (D v).seedMultiplicity (d v) (s v) (w v) ≤ C * ((D v).n) ^ k

/-- **`Λ_max = Λ₀^gen`** — the measured statement of
`notes/MILESTONE_B4_FIRST_MEASUREMENT.md`: no syndrome accumulates more
seed-mass than a single best seed carries.  Strictly stronger than
`PolySeedMultiplicity`, and strictly weaker than `Ψ = 1`.

**It is false without conditions on `p` and on the strip**, which is why this
is a predicate on a *family* rather than a pointwise statement.  Measured at
the aligned points `d₀ ∣ m` that the published sweep omits
(`experiments/aligned_condensate_sweep.py`): at `n = 16, w = 2, m = 8` the
condensate is `C(4,2) = 6` but `Λ_max` is `8` at `p = 97` and `7` at
`p = 113`, reaching `6` only from `p = 193` on; at `m = 7` the excess is a
factor two.  The effect vanishes at `w = 4` (`n = 32`, aligned `m = 8`, every
prime tested), so it is a `w = 2` artifact — but any family instantiating this
`Prop` must exclude it.  See `G-STRIP` in `Proxigap/Domain/GAPS.md`. -/
def CondensateExact {K : ℕ → Type} [∀ v, Field (K v)] [∀ v, DecidableEq (K v)]
    [∀ v, Fintype (K v)] (D : ∀ v, Smooth (K v)) (d m w : ℕ → ℕ) : Prop :=
  ∀ v, (D v).lambdaMax (m v) (w v) = (D v).condensate (d v) (m v)

/-- **"There is no PTE pair below the block size."**  Every nontrivial PTE pair
of degree `w` has at least `d` elements a side.

**Corrected 2026-07-27.** An earlier version of this docstring said the census
found "no non-block pair of size `≤ d₀+1`, and a first one at `d₀+2`". That
reading was one prime wide: `notes/THE_PTE_NULL_WAS_WRONG.md` §4.2 measures the
disjoint-pair counts `D(a')` at `n = 32, w = 4` across many primes and finds
`D(8) = 6 + 32` at `p = 1217` and `p = 2113` — **32 accidental, non-block pairs
at exactly the block size `d₀ = 8`.** Non-block pairs are not confined above
`d₀`; what is stable is only the coset floor `D(d₀) ⊇ C(B,2) = 6`.

The `Prop` below survives that correction unchanged — accidents at size exactly
`d` still satisfy `d ≤ |A|`, and `D(5) = D(6) = D(7) = 0` at every prime
measured. What died is the gloss, not the statement. -/
def OnlyBlocksBelow (D : Smooth F) (d w : ℕ) : Prop :=
  ∀ A B : Finset F, A ⊆ D.pts → B ⊆ D.pts → IsPTE w A B → A.Nonempty →
    d ≤ A.card

/-- The floor gives the unconditional half of `OnlyBlocksBelow`: every
nontrivial PTE pair has size `≥ w + 1`, and `d₀(w) ≤ 2w`, so the census
question is only ever about the window `w + 1 ≤ a < d`. -/
theorem onlyBlocksBelow_floor {D : Smooth F} {w : ℕ}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0) :
    OnlyBlocksBelow D (w + 1) w := by
  intro A B _ _ hpte hne
  exact hpte.card_ge hchar hne

/-! ## 4. The target is closed under duality -/

/-- **`PolyLambdaMax` is invariant under complement duality** (`MILE.DUALITY`).
Proving the milestone at rate `ρ` proves it at `1 − ρ − 2γ`. -/
theorem polyLambdaMax_compl {K : ℕ → Type} [∀ v, Field (K v)] [∀ v, DecidableEq (K v)]
    [∀ v, Fintype (K v)] (D : ∀ v, Smooth (K v)) (m w : ℕ → ℕ)
    (hw : ∀ v, w v < (D v).n) (hm : ∀ v, m v ≤ (D v).n) :
    PolyLambdaMax D m w ↔ PolyLambdaMax D (fun v => (D v).n - m v) w := by
  constructor <;> rintro ⟨C, k, h⟩ <;> refine ⟨C, k, fun v => ?_⟩
  · rw [(D v).lambdaMax_compl (hw v) (hm v)]; exact h v
  · have := h v
    rwa [(D v).lambdaMax_compl (hw v) (hm v)] at this

end Proxigap.Domain
