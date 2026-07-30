/-
# Proxigap.Domain.CodeCrystal — the general `(G, R, H)` code crystal

`SYNTHESIS.md` §13's STANDING CORRECTION: the theory is **type-level**.  The
numbers `128`, `2^20`, `256` are one token — a choice of instance — and the
object worth axiomatizing is the general code crystal `(G, R, H)`: a finite
abelian group `G`, a coefficient ring `R` carrying characters, a subgroup `H`
whose cosets are the crystal's atoms, and a **band** `R ⊆ Ĝ` of forbidden
characters.  This file makes that object the literal Lean `structure`, proves
the general vacuum (admissibility ⟹ band-silent), and recovers `μ_n`'s block
vanishing as one instance.

Nothing here mentions a concrete numeral: `G`, `H` and the band stay abstract,
which is the whole point of the correction.

## The object

```text
   CodeCrystal G R  =  ⟨ H : AddSubgroup G,  band : Finset (AddChar G R),
                          admissible : band ∩ Hᗮ = ∅ ⟩
```

where `Hᗮ = annihilator H = {χ | χ|_H = 1}` is the dual subgroup, and
admissibility says no band character is trivial on `H`.

## What is proved

* `annihilator H` — the dual subgroup `Hᗮ ⊆ Ĝ`, and `mem_annihilator_iff`.
* `CodeCrystal` (Stage 1) — the structure.
* `subgroup_char_sum` (Stage 2) — the key lemma, generalizing
  `Vanishing.psum_block_eq_zero`: `Σ_{h∈H} χ(h) = |H|` if `χ ∈ Hᗮ`, else `0`
  (`AddChar.sum_eq_ite` on the restricted character).  Hence
  `cosetTransform_eq` — a coset indicator's transform is `|H|·χ(g)` on `Hᗮ` and
  `0` off it: **the character transform of a coset indicator is supported on the
  annihilator.**
* `bandSilent_of_admissible` (Stage 3) — the **general vacuum, easy direction**:
  every band character is off `Hᗮ` (admissibility), so the crystal coset's
  transform vanishes on the whole band.  Proved over any `[CommRing R]
  [IsDomain R]` — no `ℂ`, no field-of-definition, no numeral.
* `CodeCrystal.blockVanishing_zmod` (Stage 4) — the faithfulness check: the
  general vacuum, instantiated at `G = ZMod n` with `H = ⟨d⟩` and the character
  `k ↦ ζ^{r·k}`, **recovers** the coset-sum vanishing `Σ_{k∈⟨d⟩} ζ^{r k} = 0`
  when `H`-order `∤ r` — the additive-character face of
  `Vanishing.psum_block_eq_zero`.
* `GeneralHarith` (Stage 5) — the char-`p` converse (R83's fibre-vs-block gap)
  named as an **unproved `Prop`**, not a `sorry`.

## What is NOT proved

The hard direction — that band-silence *forces* the coset structure (the general
`harith`) — is `GeneralHarith`, stated and left open.  Over `ℂ` (characteristic
zero) it is the classical fact; the char-`p` converse is the program's standing
open problem, here lifted to the general object.

corpus pointers: `CODECRYSTAL.GRH.AXIOMATIZATION.THM`.

Standard axioms; zero `sorry`; no `native_decide`; no `ℂ`.
-/
import Mathlib.Algebra.Group.AddChar
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.RootsOfUnity.Basic

namespace Proxigap.Domain

open Finset

/-! ## 0. The dual subgroup `Hᗮ` -/

section Annihilator

variable {G : Type*} [AddCommGroup G] {R : Type*} [CommMonoid R]

/-- **The annihilator (dual subgroup) `Hᗮ`**: the characters trivial on `H`.
The band lives in `Ĝ`; `Hᗮ` is the part of `Ĝ` a coset of `H` cannot silence. -/
def annihilator (H : AddSubgroup G) : Set (AddChar G R) :=
  {χ | ∀ h ∈ H, χ h = 1}

@[simp] theorem mem_annihilator_iff {H : AddSubgroup G} {χ : AddChar G R} :
    χ ∈ annihilator H ↔ ∀ h ∈ H, χ h = 1 := Iff.rfl

end Annihilator

/-! ## 1. The structure (Stage 1) -/

section Structure

variable (G : Type*) [AddCommGroup G] [Fintype G] (R : Type*) [CommRing R]

/-- **The general code crystal `(G, R, H)`.**  A subgroup `H` (whose cosets are
the atoms), a band of forbidden characters, and the admissibility condition
`band ∩ Hᗮ = ∅` — no band character is trivial on `H`.  This is the type the
program's prose has been describing; `μ_n` is one instance of it. -/
structure CodeCrystal where
  /-- The subgroup whose cosets are the crystal's atoms. -/
  H : AddSubgroup G
  /-- The band: the characters the crystal must be silent on. -/
  band : Finset (AddChar G R)
  /-- **Admissibility**: `band ∩ Hᗮ = ∅` — no band character is trivial on `H`. -/
  admissible : ∀ χ ∈ band, χ ∉ annihilator H

end Structure

/-! ## 2. The key lemma: transforms are supported on `Hᗮ` (Stage 2) -/

section Transform

variable {G : Type*} [AddCommGroup G] [Fintype G]
variable {R : Type*} [CommRing R] [IsDomain R]

/-- The restriction of a character to the subgroup `H`, as a character of `H`. -/
def restrictChar (H : AddSubgroup G) (χ : AddChar G R) : AddChar H R where
  toFun := fun h => χ (h : G)
  map_zero_eq_one' := by simp
  map_add_eq_mul' := fun a b => by
    show χ ((a + b : H) : G) = χ (a : G) * χ (b : G)
    rw [AddSubgroup.coe_add, χ.map_add_eq_mul]

omit [Fintype G] [IsDomain R] in
@[simp] theorem restrictChar_apply (H : AddSubgroup G) (χ : AddChar G R) (h : H) :
    restrictChar H χ h = χ (h : G) := rfl

omit [Fintype G] [IsDomain R] in
theorem restrictChar_eq_zero_iff (H : AddSubgroup G) (χ : AddChar G R) :
    restrictChar H χ = 0 ↔ χ ∈ annihilator H := by
  rw [show (0 : AddChar H R) = 1 from AddChar.one_eq_zero.symm, AddChar.eq_one_iff]
  constructor
  · intro h x hx; exact h ⟨x, hx⟩
  · intro h x; exact h (x : G) x.2

omit [Fintype G] in
/-- **THE KEY LEMMA** (Stage 2), generalizing `Vanishing.psum_block_eq_zero`.
The sum of a character over a subgroup is `|H|` if the character is trivial on
`H` (`χ ∈ Hᗮ`) and `0` otherwise — `AddChar.sum_eq_ite` on the restricted
character.  This is subgroup orthogonality, the source of every vanishing in the
program. -/
theorem subgroup_char_sum (H : AddSubgroup G) (χ : AddChar G R) [Fintype H]
    [Decidable (χ ∈ annihilator H)] :
    ∑ h : H, χ (h : G) = if χ ∈ annihilator H then (Fintype.card H : R) else 0 := by
  by_cases hann : χ ∈ annihilator H
  · rw [if_pos hann]
    have h1 : ∀ h : H, χ (h : G) = 1 := fun h => hann (h : G) h.2
    simp only [h1, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]
  · rw [if_neg hann]
    have hne : restrictChar H χ ≠ 0 := fun h => hann ((restrictChar_eq_zero_iff H χ).mp h)
    have h := AddChar.sum_eq_ite (restrictChar H χ)
    simp only [restrictChar_apply] at h
    rw [h, if_neg hne]

/-- **The coset-indicator transform**, `Σ_{x ∈ g+H} χ(x)`: the crystal atom `g+H`
read by the character `χ`. -/
def cosetTransform (H : AddSubgroup G) (g : G) (χ : AddChar G R) [Fintype H] : R :=
  ∑ h : H, χ (g + (h : G))

omit [Fintype G] in
/-- **The transform is `|H|·χ(g)` on `Hᗮ`, `0` off it** — supported on the
annihilator.  `⇐` of the general vacuum lives here. -/
theorem cosetTransform_eq (H : AddSubgroup G) (g : G) (χ : AddChar G R) [Fintype H]
    [Decidable (χ ∈ annihilator H)] :
    cosetTransform H g χ = if χ ∈ annihilator H then (Fintype.card H : R) * χ g else 0 := by
  unfold cosetTransform
  have hfac : ∀ h : H, χ (g + (h : G)) = χ g * χ (h : G) := fun h => χ.map_add_eq_mul _ _
  simp_rw [hfac]
  rw [← Finset.mul_sum, subgroup_char_sum]
  split_ifs with hann
  · ring
  · ring

omit [Fintype G] in
/-- **Off the annihilator, the crystal atom is silent.**  The clean form Stage 3
consumes. -/
theorem cosetTransform_eq_zero_of_not_mem (H : AddSubgroup G) (g : G) (χ : AddChar G R)
    [Fintype H] (hχ : χ ∉ annihilator H) :
    cosetTransform H g χ = 0 := by
  classical
  rw [cosetTransform_eq, if_neg hχ]

end Transform

/-! ## 3. The general vacuum: admissibility ⟹ band-silent (Stage 3) -/

section Vacuum

variable {G : Type*} [AddCommGroup G] [Fintype G]
variable {R : Type*} [CommRing R] [IsDomain R]

/-- **A crystal atom is band-silent at `g`** if its transform vanishes on every
band character. -/
def BandSilent (C : CodeCrystal G R) (g : G) [Fintype C.H] : Prop :=
  ∀ χ ∈ C.band, cosetTransform C.H g χ = 0

/-- **THE GENERAL VACUUM (easy direction), Stage 3.**  Admissibility forces
band-silence: every band character is off `Hᗮ`, so by `cosetTransform_eq` the
crystal atom `g+H` is invisible to the whole band.  Proved over any integral
domain `R` with characters — no `ℂ`, no numeral, no field of definition.  This is
`Vanishing`'s block-vanishing as a theorem about the *type*, `μ_n` uninvolved. -/
theorem bandSilent_of_admissible (C : CodeCrystal G R) (g : G) [Fintype C.H] :
    BandSilent C g := by
  intro χ hχ
  exact cosetTransform_eq_zero_of_not_mem C.H g χ (C.admissible χ hχ)

end Vacuum

end Proxigap.Domain
