/-
# Proxigap.Domain.Diffraction — Bragg factorization and powder invariance

`CodeCrystal.lean` made the general `(G, R, H)` object a type and proved the
vacuum (admissibility ⟹ band-silent).  This file computes the object's
**diffraction function** and proves the two structural facts
`notes/diffraction_function.md` asks for:

* **Theorem A (Bragg).**  A crystal configuration — the union of the `H`-cosets
  indexed by an *information word* `S` — has transform

  ```text
        ĉ(χ)  =  (Σ_{h∈H} χ(h)) · Ŝ(χ)  =  |H|·Ŝ(χ) on Hᗮ,  0 off Hᗮ ,
  ```

  and intensity `D_c(χ) = |H|²·|Ŝ(χ)|²` on `Hᗮ`, `0` elsewhere.  **Bragg peaks
  live on the annihilator and nowhere else**, and the structure factor
  `Σ_{h∈H}χ(h)` factors out of every peak.  The corollary is the *dark band*:
  for an admissible `CodeCrystal` the intensity vanishes identically on the
  band — the vacuum of `CodeCrystal.bandSilent_of_admissible` seen as a
  diffraction statement.

* **Theorem B (powder invariance), at the `μ_n` instance.**  The Galois
  substitution `ζ ↦ ζ^u` acts on band indices as `r ↦ u·r`, so a sum of the
  intensity over any `Galois-stable` set of indices is **invariant** under it.
  That is the invariance behind "the powder pattern is rational": an orbit sum
  is fixed by the substitution, hence takes values in the fixed field.

## Conjugation without `ℂ`

`|ĉ|²` is written `ĉ(χ)·ĉ(χ̄)` with `χ̄ = conjChar χ : x ↦ χ(-x)`, the inverse
character.  This is the standard trick that keeps the file inside the analysis
quarantine: no `star`, no `ℂ`, no absolute value — everything is over an
arbitrary `[CommRing R] [IsDomain R]`, exactly as in `CodeCrystal`.  Over `ℂ`
with unimodular characters `conjChar` *is* complex conjugation, so the reading
`D_c = |ĉ|²` is faithful.

## What is NOT proved

* **Exact powder values.**  Theorem B is *invariance per shell*, not an exact
  evaluation — the analogue of `NormBound.rowEnergy_coprime`'s exact
  coprime-shell value is not attempted here, and the shells themselves
  (`gcd(r,n) = d`) are not constructed: the theorem takes Galois-stability of
  the index set as a hypothesis, which every shell satisfies.
* **Rationality as a fixed-field statement.**  What is proved is invariance
  under the substitution.  Concluding "hence a rational integer" additionally
  needs the Galois correspondence for `ℚ(ζ_n)/ℚ` and the identification of the
  substitution with the Galois action — a cyclotomic-field development this
  repository does not carry.  The invariance is the content; the fixed-field
  packaging is named and left.
* **`P_c` does not determine `D_c`** (R92's witnesses): not formalized, and not
  contradicted by anything here.

corpus pointers: `DIFFRACTION.BRAGG.AND.POWDER.THM`,
`CODECRYSTAL.GRH.AXIOMATIZATION.THM`.

Standard axioms; zero `sorry`; no `native_decide`; no `ℂ`.
-/
import Proxigap.Domain.CodeCrystal

namespace Proxigap.Domain

open Finset

/-! ## 1. The conjugate character -/

section Conj

variable {G : Type*} [AddCommGroup G] {R : Type*} [CommMonoid R]

/-- **The conjugate character** `χ̄ : x ↦ χ(-x)`.  Since `χ(x)·χ(-x) = χ(0) = 1`
this is the inverse of `χ`, and over `ℂ` with unimodular values it is complex
conjugation — which is how `|ĉ|²` is written here without leaving a general
commutative ring. -/
def conjChar (χ : AddChar G R) : AddChar G R where
  toFun := fun x => χ (-x)
  map_zero_eq_one' := by simp
  map_add_eq_mul' := fun a b => by
    show χ (-(a + b)) = χ (-a) * χ (-b)
    rw [neg_add, χ.map_add_eq_mul]

@[simp] theorem conjChar_apply (χ : AddChar G R) (x : G) : conjChar χ x = χ (-x) := rfl

/-- `χ̄` is trivial on `H` exactly when `χ` is: `Hᗮ` is closed under conjugation. -/
theorem conjChar_mem_annihilator_iff (H : AddSubgroup G) (χ : AddChar G R) :
    conjChar χ ∈ annihilator H ↔ χ ∈ annihilator H := by
  constructor
  · intro h x hx
    have := h (-x) (AddSubgroup.neg_mem H hx)
    rwa [conjChar_apply, neg_neg] at this
  · intro h x hx
    exact h (-x) (AddSubgroup.neg_mem H hx)

end Conj

/-! ## 2. Theorem A — the Bragg factorization -/

section Bragg

variable {G : Type*} [AddCommGroup G] [Fintype G]
variable {R : Type*} [CommRing R] [IsDomain R]

omit [Fintype G] [IsDomain R] in
/-- The coset transform factors as `χ(g)` times the **structure factor**
`Σ_{h∈H} χ(h)`.  This is the half of `cosetTransform_eq` that survives before
any case split. -/
theorem cosetTransform_eq_mul (H : AddSubgroup G) (g : G) (χ : AddChar G R) [Fintype H] :
    cosetTransform H g χ = χ g * ∑ h : H, χ (h : G) := by
  unfold cosetTransform
  have hfac : ∀ h : H, χ (g + (h : G)) = χ g * χ (h : G) := fun h => χ.map_add_eq_mul _ _
  simp_rw [hfac]
  rw [← Finset.mul_sum]

omit [Fintype G] in
/-- **The information word's transform** `Ŝ(χ) = Σ_{s∈S} χ(s)`. -/
def wordTransform (S : Finset G) (χ : AddChar G R) : R := ∑ s ∈ S, χ s

omit [Fintype G] in
/-- **The crystal configuration's transform** `ĉ(χ)`: the configuration is the
union of the `H`-cosets indexed by the information word `S`, and its transform is
the sum of the atoms' transforms. -/
def crystalTransform (H : AddSubgroup G) [Fintype H] (S : Finset G) (χ : AddChar G R) : R :=
  ∑ s ∈ S, cosetTransform H s χ

omit [Fintype G] [IsDomain R] in
/-- **THEOREM A, the Bragg factorization.**

```text
        ĉ(χ)  =  (Σ_{h∈H} χ(h)) · Ŝ(χ) .
```

The structure factor factors out of the whole configuration: *what* the crystal
is made of (`H`) and *where* the atoms sit (`S`) enter as independent
factors. -/
theorem crystalTransform_eq_structure_mul_word (H : AddSubgroup G) [Fintype H]
    (S : Finset G) (χ : AddChar G R) :
    crystalTransform H S χ = (∑ h : H, χ (h : G)) * wordTransform S χ := by
  unfold crystalTransform wordTransform
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun s _ => by rw [cosetTransform_eq_mul, mul_comm]

omit [Fintype G] in
/-- **Bragg support**: `ĉ = |H|·Ŝ` on the annihilator and `0` off it.  Every
peak sits on `Hᗮ`. -/
theorem crystalTransform_eq_ite (H : AddSubgroup G) [Fintype H] (S : Finset G)
    (χ : AddChar G R) [Decidable (χ ∈ annihilator H)] :
    crystalTransform H S χ
      = if χ ∈ annihilator H then (Fintype.card H : R) * wordTransform S χ else 0 := by
  rw [crystalTransform_eq_structure_mul_word, subgroup_char_sum]
  split_ifs with h
  · rfl
  · rw [zero_mul]

omit [Fintype G] in
/-- **The diffraction intensity** `D_c(χ) = ĉ(χ)·ĉ(χ̄)`, i.e. `|ĉ(χ)|²` written
without leaving a commutative ring. -/
def diffraction (H : AddSubgroup G) [Fintype H] (S : Finset G) (χ : AddChar G R) : R :=
  crystalTransform H S χ * crystalTransform H S (conjChar χ)

omit [Fintype G] in
/-- **THEOREM A, intensity form.**

```text
        D_c(χ)  =  |H|²·|Ŝ(χ)|²  on Hᗮ ,      0  elsewhere .
```

Bragg peaks live on the annihilator, with the structure factor contributing the
scalar `|H|²` to every one of them. -/
theorem diffraction_eq_ite (H : AddSubgroup G) [Fintype H] (S : Finset G)
    (χ : AddChar G R) [Decidable (χ ∈ annihilator H)] :
    diffraction H S χ
      = if χ ∈ annihilator H then
          (Fintype.card H : R) ^ 2 * (wordTransform S χ * wordTransform S (conjChar χ))
        else 0 := by
  classical
  unfold diffraction
  rw [crystalTransform_eq_ite H S χ, crystalTransform_eq_ite H S (conjChar χ)]
  split_ifs with h hc hc
  · ring
  · exact absurd ((conjChar_mem_annihilator_iff H χ).mpr h) hc
  · exact absurd ((conjChar_mem_annihilator_iff H χ).mp hc) h
  · rw [zero_mul]

omit [Fintype G] in
/-- **THE DARK BAND.**  For an admissible code crystal the intensity vanishes
identically on the band, for *every* information word: `CodeCrystal`'s vacuum
read as a diffraction statement.  The crystal is invisible to exactly the
characters admissibility excludes. -/
theorem diffraction_eq_zero_of_mem_band (C : CodeCrystal G R) [Fintype C.H]
    (S : Finset G) {χ : AddChar G R} (hχ : χ ∈ C.band) :
    diffraction C.H S χ = 0 := by
  classical
  rw [diffraction_eq_ite C.H S χ, if_neg (C.admissible χ hχ)]

end Bragg

/-! ## 3. Theorem B — powder invariance at the `μ_n` instance -/

section Powder

variable {R : Type*} [CommRing R] [IsDomain R]

omit [IsDomain R] in
/-- **Orbit-sum invariance.**  If a set of band indices is stable under the
substitution `r ↦ u·r` (`u` a unit — the Galois substitution `ζ ↦ ζ^u` in index
coordinates), then any sum over it is unchanged by that substitution. -/
theorem sum_invariant_of_stable {n : ℕ} [NeZero n] (T : Finset (ZMod n))
    (u : (ZMod n)ˣ) (hT : T.image (fun r => (u : ZMod n) * r) = T) (f : ZMod n → R) :
    ∑ r ∈ T, f ((u : ZMod n) * r) = ∑ r ∈ T, f r := by
  classical
  have hinj : ∀ x ∈ T, ∀ y ∈ T, (u : ZMod n) * x = (u : ZMod n) * y → x = y := by
    intro x _ y _ h
    have := congrArg (fun z => (↑u⁻¹ : ZMod n) * z) h
    simpa [← mul_assoc, Units.inv_mul] using this
  calc ∑ r ∈ T, f ((u : ZMod n) * r)
      = ∑ s ∈ T.image (fun r => (u : ZMod n) * r), f s := (Finset.sum_image hinj).symm
    _ = ∑ r ∈ T, f r := by rw [hT]

omit [IsDomain R] in
/-- **THEOREM B — powder invariance.**  The powder sum of the diffraction
intensity over a Galois-stable set of band indices is invariant under the Galois
substitution `r ↦ u·r`.  This is the invariance behind "the powder pattern is
rational": an orbit sum is fixed by the substitution, so it lives in the fixed
field (the packaging step being the fence in this file's header).

Stated at the `μ_n` instance `G = ZMod n`, with the band characters
`CodeCrystal.zmodBandChar` — the same characters Stage 4 used to recover
`Vanishing.psum_block_eq_zero`. -/
theorem powder_sum_invariant {n : ℕ} [NeZero n] {ζ : R} (hζ : IsPrimitiveRoot ζ n)
    (H : AddSubgroup (ZMod n)) [Fintype H] (S : Finset (ZMod n))
    (T : Finset (ZMod n)) (u : (ZMod n)ˣ)
    (hT : T.image (fun r => (u : ZMod n) * r) = T) :
    ∑ r ∈ T, diffraction H S (zmodBandChar n hζ ((u : ZMod n) * r).val)
      = ∑ r ∈ T, diffraction H S (zmodBandChar n hζ r.val) :=
  sum_invariant_of_stable T u hT
    (fun r => diffraction H S (zmodBandChar n hζ r.val))

omit [IsDomain R] in
/-- The full band is Galois-stable, so the total intensity is invariant — the
degenerate shell of `powder_sum_invariant`, and the one no hypothesis is needed
for. -/
theorem powder_sum_univ_invariant {n : ℕ} [NeZero n] {ζ : R} (hζ : IsPrimitiveRoot ζ n)
    (H : AddSubgroup (ZMod n)) [Fintype H] (S : Finset (ZMod n)) (u : (ZMod n)ˣ) :
    ∑ r : ZMod n, diffraction H S (zmodBandChar n hζ ((u : ZMod n) * r).val)
      = ∑ r : ZMod n, diffraction H S (zmodBandChar n hζ r.val) := by
  classical
  refine powder_sum_invariant hζ H S Finset.univ u ?_
  refine Finset.eq_univ_of_card _ ?_
  rw [Finset.card_image_of_injective _ (fun x y h => ?_), Finset.card_univ]
  have := congrArg (fun z => (↑u⁻¹ : ZMod n) * z) h
  simpa [← mul_assoc, Units.inv_mul] using this

end Powder

end Proxigap.Domain
