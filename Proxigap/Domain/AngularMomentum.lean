/-
# Proxigap.Domain.AngularMomentum — the fold on modes, and rotation number

`FoldNetwork.lean` asks which modes survive to which radial depth.  This file
asks the dual, finer question: **what does one fold step do to a single mode?**
The answer is a one-line computation with a conservation law inside it, and it is
`DEEP.md`'s conservation catalogue (2026-07-29) in mode-level form:

```text
        T χ_r  =  2 · χ_{r/2}   (r even)          T χ_r  =  0   (r odd)
```

where `T f (y) = Σ_{x² = y} f(x)` is the fold in summed form, `χ_r : x ↦ x^r`,
and the two square roots `±x` contribute `x^r + (−x)^r`.

## The physics reading

The mode label `r` is a **rotation number**: `μ_n`'s characters are indexed by
`ℤ/n`, and the natural invariant attached to `χ_r` is the *fraction* `r/n` — a
point of the Prüfer group `ℚ/ℤ`, i.e. an angle.  The fold halves both the label
and the domain, so **the angle is conserved**: `r/n = (r/2)/(n/2)`.  That is the
model's conservation-of-angular-momentum statement, and `rotationNumber_conserved`
states it without ever leaving `ℕ` (see below).

The odd modes are the **parity non-conservation** half of the same catalogue
entry: `T` annihilates them.  Nothing is smuggled: the information in the parity
bit of `r` is not destroyed, it is *moved into the other slot* of the fold — the
odd half `foldO` picks up exactly the odd modes (`foldO_monomial_odd`), with the
same label `⌊r/2⌋`.  So one fold step **is the binary-digit shift on the mode
label**, and the parity bit selects which of the two output slots receives it.

## Which form of the fold is used, and the factor bookkeeping

`Fold.lean` exposes the *averaged/paired* form, not the sum:
`foldE f (x²) = (f x + f(−x))/2` and `foldO f (x²) = (f x − f(−x))/(2x)`.  Per
instruction `Fold.lean` is **not** refactored for this file; instead `foldT` is
defined here as `2 · foldE`, which `foldT_eq` immediately identifies with the
honest fibre sum `f x + f(−x)` for *any* square root `x` of `y`.  The factor
bookkeeping is therefore:

```text
        T = 2 · foldE ,        T χ_{2s} = 2 · χ_s ,        foldE χ_{2s} = χ_s .
```

The averaged form is the one with no constant at all — `foldE` maps `χ_{2s}` to
`χ_s` on the nose — which is worth knowing before anyone chases a stray `2` in a
normalization.

## What is proved

* `foldT`, `foldT_eq` — the summed fold and its fibre formula.
* `foldT_monomial_even`, `foldT_monomial_odd` — `T χ_r = 2 χ_{r/2}` and `0`.
* `foldE_monomial_even`, `foldO_monomial_odd`, `foldO_monomial_even` — the same
  computation in `Fold.lean`'s own two slots: the surviving label is `⌊r/2⌋` in
  **both** cases, and the parity of `r` chooses the slot.
* `foldT_monomial_eq_zero_iff` — **the selection rule**: `T` kills exactly the
  odd modes.
* `rotationNumber_conserved` — `r/n = (r/2)/(n/2)`, in the rational-free form
  `r · |μ_{n/2}| = s · |μ_n|` for `r = 2s`.
* `monomial_mem_depthSector_one_iff_foldT_ne_zero` — the tie to
  `FoldNetwork.lean`: the modes `T` does *not* kill are exactly the modes of the
  depth-`1` sector.  Two independent routes to `Even r` (the torsion-generator
  test of `monomial_mem_depthSector_iff`, and this file's `± x` computation)
  agree, which is the consistency check worth having.

## Fences

* Rotation number is *not* defined here as an element of `ℚ/ℤ`.  Introducing the
  Prüfer group would buy a name, not a theorem, and would drag `ℚ` into a file
  that otherwise lives over an arbitrary field; `rotationNumber_conserved` is
  the same content as an identity in `ℕ`.
* `χ_r` here is the *function* `x ↦ x^r` on `μ_n`, and distinct `r` can give the
  same function (`r` matters mod `n`).  Every statement below is about the given
  exponent `r`, so nothing depends on choosing representatives; but "the mode
  `r`" should be read as "the exponent `r`", not as an element of `ℤ/n`.
* Nothing here is a statement about codewords, list sizes, or harith.

corpus pointers: `ANGULAR.MOMENTUM.THM`, `FOLDNETWORK.FILTRATION.THM`.

Standard axioms; zero `sorry`; no `native_decide`; no `ℂ`.
-/
import Proxigap.Domain.FoldNetwork

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The fold in summed form -/

/-- **The fold in summed form**, `T f (y) = Σ_{x² = y} f(x)`.  Defined as
`2 · foldE` so that no refactor of `Fold.lean` is needed; `foldT_eq` identifies
it with the fibre sum, for any choice of square root. -/
noncomputable def foldT (hv : 1 ≤ D.v) (f : ↥D.pts → F)
    (y : ↥(D.powImage 2)) : F :=
  2 * D.foldE hv f y

/-- **The fibre formula for the summed fold**: `T f (x²) = f(x) + f(−x)`,
independent of which square root is used. -/
theorem foldT_eq (hv : 1 ≤ D.v) (f : ↥D.pts → F) {y : ↥(D.powImage 2)}
    {x : ↥D.pts} (hx : (x : F) ^ 2 = (y : F)) :
    D.foldT hv f y = f x + f (D.negPt hv x) := by
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  unfold foldT
  rw [D.foldE_eq hv f hx]
  field_simp

/-! ## 2. The action on a single mode -/

/-- **The fold halves an even mode.**  `T χ_{2s} = 2 · χ_s`: the two square
roots `±x` contribute `x^{2s} + (−x)^{2s} = 2 (x²)^s`. -/
theorem foldT_monomial_even (hv : 1 ≤ D.v) {r s : ℕ} (h : r = 2 * s) :
    D.foldT hv (fun x : ↥D.pts => (x : F) ^ r)
      = fun y : ↥(D.powImage 2) => 2 * (y : F) ^ s := by
  funext y
  have hx : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
  rw [D.foldT_eq hv _ hx]
  have heven : Even r := ⟨s, by omega⟩
  rw [D.coe_negPt hv, heven.neg_pow, h, ← hx, ← pow_mul]
  ring

/-- **The fold annihilates an odd mode.**  `T χ_r = 0` for `r` odd: the two
square roots cancel, `x^r + (−x)^r = 0`.  This is parity non-conservation in
mode-level form — and the information is not lost, it moves to the other slot
(`foldO_monomial_odd`). -/
theorem foldT_monomial_odd (hv : 1 ≤ D.v) {r : ℕ} (h : Odd r) :
    D.foldT hv (fun x : ↥D.pts => (x : F) ^ r) = 0 := by
  funext y
  have hx : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
  rw [D.foldT_eq hv _ hx, D.coe_negPt hv, h.neg_pow]
  simp

/-- **The averaged form carries no constant at all**: `foldE χ_{2s} = χ_s`. -/
theorem foldE_monomial_even (hv : 1 ≤ D.v) {r s : ℕ} (h : r = 2 * s) :
    D.foldE hv (fun x : ↥D.pts => (x : F) ^ r)
      = fun y : ↥(D.powImage 2) => (y : F) ^ s := by
  funext y
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  have hT := congrFun (D.foldT_monomial_even hv h) y
  unfold foldT at hT
  field_simp at hT
  exact hT

/-- **The odd half sees exactly the odd modes**, with the *same* halved label:
`foldO χ_{2s+1} = χ_s`.  Together with `foldE_monomial_even` this is the
statement that one fold step is the binary-digit shift on the mode label, the
parity bit choosing the slot. -/
theorem foldO_monomial_odd (hv : 1 ≤ D.v) {r s : ℕ} (h : r = 2 * s + 1) :
    D.foldO hv (fun x : ↥D.pts => (x : F) ^ r)
      = fun y : ↥(D.powImage 2) => (y : F) ^ s := by
  funext y
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  have hx : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
  have hne : ((D.rep hv y : ↥D.pts) : F) ≠ 0 := D.ne_zero_of_mem (D.rep hv y).2
  rw [D.foldO_eq hv _ hx, D.coe_negPt hv, h, (odd_two_mul_add_one s).neg_pow, ← hx,
    ← pow_mul, div_eq_iff (mul_ne_zero h2 hne)]
  ring

/-- The even modes are invisible to the odd half. -/
theorem foldO_monomial_even (hv : 1 ≤ D.v) {r s : ℕ} (h : r = 2 * s) :
    D.foldO hv (fun x : ↥D.pts => (x : F) ^ r) = 0 := by
  funext y
  have hx : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
  have heven : Even r := ⟨s, by omega⟩
  rw [D.foldO_eq hv _ hx, D.coe_negPt hv, heven.neg_pow]
  simp

/-! ## 3. The selection rule -/

/-- **THE SELECTION RULE.**  The summed fold annihilates a mode **iff** its label
is odd:

```text
        ker T  ∩  {modes}  =  { χ_r : r odd } .
```

`⇐` is the cancellation `x^r + (−x)^r = 0`; `⇒` evaluates at the point `1 ∈
μ_{n/2}`, where an even mode gives the value `2 ≠ 0` (the domain forces
`char F ≠ 2`, `Fold.two_ne_zero'`). -/
theorem foldT_monomial_eq_zero_iff (hv : 1 ≤ D.v) (r : ℕ) :
    D.foldT hv (fun x : ↥D.pts => (x : F) ^ r) = 0 ↔ Odd r := by
  constructor
  · intro h
    rcases Nat.even_or_odd r with he | ho
    · obtain ⟨s, hs⟩ := he
      have hone : (1 : F) ∈ D.pts := by simpa using D.pow_mem_pts 0
      have hval := congrFun (D.foldT_monomial_even hv (r := r) (s := s) (by omega))
        (D.sqPt hv ⟨1, hone⟩)
      rw [h] at hval
      have hcoe : ((D.sqPt hv ⟨1, hone⟩ : ↥(D.powImage 2)) : F) = 1 := by
        rw [D.coe_sqPt hv]; norm_num
      rw [hcoe, one_pow, mul_one] at hval
      exact absurd hval.symm (D.two_ne_zero' hv)
    · exact ho
  · exact fun h => D.foldT_monomial_odd hv h

/-! ## 4. Rotation-number conservation -/

/-- **CONSERVATION OF THE ROTATION NUMBER.**  The mode label as a fraction of the
domain is invariant under the fold: `r/n = (r/2)/(n/2)`.  Stated without
rationals — `r · |μ_{n/2}| = s · |μ_n|` for `r = 2s` — which is the same content
and keeps the file over an arbitrary field.

This is the model's conservation-of-angular-momentum statement: the fold halves
the label and halves the domain, so the *angle* `r/n ∈ ℚ/ℤ` that the mode names
is untouched. -/
theorem rotationNumber_conserved (hv : 1 ≤ D.v) {r s : ℕ} (h : r = 2 * s) :
    r * (D.powImage 2).card = s * D.pts.card := by
  rw [D.card_pts_eq_two_mul hv, h]
  ring

/-! ## 5. The tie to the radial filtration -/

/-- **The selection rule is the depth-`1` sector.**  A mode survives one fold
step (in the summed/even slot) **iff** it lives at radial depth `1`.  The two
sides are proved by genuinely different arguments —
`FoldNetwork.monomial_mem_depthSector_iff` tests the mode against the
`2^k`-torsion generator, while `foldT_monomial_eq_zero_iff` is the `±x`
cancellation — so their agreement is a real consistency check on both files. -/
theorem monomial_mem_depthSector_one_iff_foldT_ne_zero (hv : 1 ≤ D.v) (r : ℕ) :
    (fun x : ↥D.pts => (x : F) ^ r) ∈ D.DepthSector 1
      ↔ D.foldT hv (fun x : ↥D.pts => (x : F) ^ r) ≠ 0 := by
  rw [D.monomial_mem_depthSector_iff hv r, ne_eq, D.foldT_monomial_eq_zero_iff hv r,
    Nat.not_odd_iff_even, pow_one]
  simp [Nat.even_iff, Nat.dvd_iff_mod_eq_zero]

end Smooth

end Proxigap.Domain
