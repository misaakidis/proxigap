/-
Proxigap: the curve-batching card **on a `Smooth` domain**.

`Proxigap.CurveProtocol` proves the curve-batched soundness of Construction
6.9 over an arbitrary evaluation set `L : Finset F`, and states it over
`IsSmoothDomain` (Definition 2.12).  This module lands it on the `Smooth`
structure of `Proxigap.Domain.Basic` — the `μ_{2^v}` domains the whole
`Domain/` layer is built on — which is where every fold, tower and coupling
statement lives.

Before this file the protocol layer and the smooth layer never met:
`BatchSoundnessLE` had zero occurrences anywhere under `Proxigap/Domain/`.

* `Smooth.curveBatchSoundnessLE_uniqueDecode` — the card at `L = D.pts`.
* `Smooth.curveBatchSoundnessLE_fullRadius`, `Smooth.batchSoundnessLE_fullRadius`,
  `Smooth.caErrorLE_fullRadius`, `Smooth.pgErrorLE_fullRadius` — the same at
  the **full** unique-decoding radius `δ < δ_min/2` (`Proxigap.CurveUDCard`),
  for the curve family and for the line family.
* `F97_pts_eq` / `F97_L_isSmoothDomain` — the two `𝔽₉₇` objects are the same
  set (both are *the* order-`32` subgroup of `𝔽₉₇ˣ`, which is cyclic of order
  `96 = 2^5·3`), so the concrete cards of `Proxigap.Instances.F97` are
  smooth-domain cards.  Until now that was prose only.
-/
import Proxigap.CurveProtocol
import Proxigap.CurveUDCard
import Proxigap.Domain.Bridge
import Proxigap.Domain.Instances

namespace Proxigap.Domain

open Finset

namespace Smooth

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] (D : Smooth F)

/-- **Curve-batched Construction 6.9 on a smooth domain.**  Batching `ℓ+1`
Reed–Solomon words on `μ_{2^v}` with the powers of a single challenge is
sound with error `ℓ·n/|F|`, for any test radius `δ < δ_min/(ℓ+2)`.

At `ℓ = 2^t − 1` this is one FRI round at folding factor `2^t`. -/
theorem curveBatchSoundnessLE_uniqueDecode (k ℓ : ℕ) (hk : 1 ≤ k) (hkn : k ≤ D.n)
    (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (D.n : ℚ)) / ((ℓ : ℚ) + 2)) :
    Proxigap.CurveBatchSoundnessLE (Proxigap.RSEnc D.pts k) ℓ δ
      ((ℓ * D.n : ℚ) / (Fintype.card F : ℚ)) := by
  have hcard : D.pts.card = D.n := D.card_pts
  have h := Proxigap.curveBatchSoundnessLE_RS_uniqueDecode D.pts k ℓ
    (by rw [hcard]; exact D.n_pos) hk (by rw [hcard]; exact hkn) δ hδ0
    (by rw [hcard]; exact hUD)
  rwa [hcard] at h

/-- **Sharp curve card on a smooth domain.**  Error `ℓ·(⌊δn⌋+1)/|F|` — the
incidence-counted form, better than `curveBatchSoundnessLE_uniqueDecode` by a
factor `≈ 1/δ`. -/
theorem curveBatchSoundnessLE_uniqueDecode_sharp (k ℓ : ℕ) (hk : 1 ≤ k) (hkn : k ≤ D.n)
    (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (D.n : ℚ)) / ((ℓ : ℚ) + 2)) :
    Proxigap.CurveBatchSoundnessLE (Proxigap.RSEnc D.pts k) ℓ δ
      ((ℓ * (⌊δ * (D.n : ℚ)⌋₊ + 1) : ℚ) / (Fintype.card F : ℚ)) := by
  have hcard : D.pts.card = D.n := D.card_pts
  have h := Proxigap.curveBatchSoundnessLE_RS_uniqueDecode_sharp D.pts k ℓ
    (by rw [hcard]; exact D.n_pos) hk (by rw [hcard]; exact hkn) δ hδ0
    (by rw [hcard]; exact hUD)
  rwa [hcard] at h

/-- **Curve-batched Construction 6.9 on a smooth domain, at the full
unique-decoding radius.**  The radius condition is `k + 2⌊δn⌋ ≤ n`, i.e.
exactly `δ < δ_min/2`, rather than `δ < δ_min/(ℓ+2)`: the folding factor no
longer shrinks the admissible test radius, only the constant. -/
theorem curveBatchSoundnessLE_fullRadius (k ℓ : ℕ) (hk : 1 ≤ k) (hkn : k ≤ D.n)
    (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (D.n : ℚ)) / 2) :
    Proxigap.CurveBatchSoundnessLE (Proxigap.RSEnc D.pts k) ℓ δ
      ((Proxigap.curveUDBound k D.n ℓ δ : ℚ) / (Fintype.card F : ℚ)) := by
  have hcard : D.pts.card = D.n := D.card_pts
  have h := Proxigap.curveBatchSoundnessLE_RS_fullRadius D.pts k ℓ
    (by rw [hcard]; exact D.n_pos) hk (by rw [hcard]; exact hkn) δ hδ0
    (by rw [hcard]; exact hUD)
  rwa [hcard] at h

/-- **Correlated agreement on a smooth domain at the full unique-decoding
radius**, for the line family and with **no proximity loss**: equal radii,
for every `δ` with `k + 2⌊δn⌋ ≤ n`. -/
theorem caErrorLE_fullRadius (k : ℕ) (hk : 1 ≤ k) (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (D.n : ℚ)⌋₊ ≤ D.n) :
    Proxigap.CAErrorLE (Proxigap.RSCode F D.pts k) δ δ
      ((Proxigap.curveUDBound k D.n 1 δ : ℚ) / (Fintype.card F : ℚ)) := by
  have hcard : D.pts.card = D.n := D.card_pts
  have h := Proxigap.caErrorLE_RS_fullRadius D.pts k δ hk hδ0 (by rw [hcard]; exact hrad)
  rwa [hcard] at h

/-- **The proximity gap on a smooth domain at the full unique-decoding
radius**, for the line family. -/
theorem pgErrorLE_fullRadius (k : ℕ) (hk : 1 ≤ k) (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (D.n : ℚ)⌋₊ ≤ D.n) :
    Proxigap.PGErrorLE (Proxigap.RSCode F D.pts k) δ
      ((Proxigap.curveUDBound k D.n 1 δ : ℚ) / (Fintype.card F : ℚ)) := by
  have hcard : D.pts.card = D.n := D.card_pts
  have h := Proxigap.pgErrorLE_RS_fullRadius D.pts k δ hk hδ0 (by rw [hcard]; exact hrad)
  rwa [hcard] at h

/-- **Construction 6.9 on a smooth domain at `δ < δ_min/2`.**  The classic
two-word fold, above the `δ_min/3` band of
`Proxigap.batchSoundnessLE_RS_uniqueDecode`. -/
theorem batchSoundnessLE_fullRadius (k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ D.n)
    (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (D.n : ℚ)) / 2) :
    Proxigap.BatchSoundnessLE (Proxigap.RSEnc D.pts k) δ
      ((Proxigap.curveUDBound k D.n 1 δ : ℚ) / (Fintype.card F : ℚ)) := by
  have hcard : D.pts.card = D.n := D.card_pts
  have h := Proxigap.batchSoundnessLE_RS_fullRadius D.pts k
    (by rw [hcard]; exact D.n_pos) hk (by rw [hcard]; exact hkn) δ hδ0
    (by rw [hcard]; exact hUD)
  rwa [hcard] at h

end Smooth

/-! ### The two `𝔽₉₇` domains are one domain -/

/-- `Proxigap.Instances.F97`'s evaluation set `L = ⟨28⟩` and the `Smooth`
domain `Domain.F97 = ⟨19⟩` are the **same** subset of `𝔽₉₇`: `𝔽₉₇ˣ` is cyclic
of order `96 = 2^5·3`, so it has a unique subgroup of order `32`. -/
theorem F97_pts_eq : F97.pts = Proxigap.F97.L := by decide

/-- **The `𝔽₉₇` cards are smooth-domain cards.**  `Proxigap.F97.L` satisfies
Definition 2.12 — until now asserted only in prose in
`Proxigap/Instances/F97.lean`. -/
theorem F97_L_isSmoothDomain : Proxigap.IsSmoothDomain (ZMod 97) Proxigap.F97.L := by
  rw [← F97_pts_eq]
  exact F97.isSmoothDomain

/-- **The concrete curve card, on a certified smooth domain.**  Three
Reed–Solomon words over `𝔽₉₇`, batched with the powers of one challenge on
the smooth domain `μ₃₂`, at `δ = 1/6 < δ_min/4`: soundness error `12/97`
(the sharp, incidence-counted constant; the `ℓ·n` form gives `64/97`). -/
theorem F97_curve_card_smooth :
    Proxigap.IsSmoothDomain (ZMod 97) Proxigap.F97.L ∧
      Proxigap.CurveBatchSoundnessLE (Proxigap.RSEnc Proxigap.F97.L 10) 2 (1 / 6)
        ((12 : ℚ) / 97) :=
  ⟨F97_L_isSmoothDomain, Proxigap.F97.curve_batch_soundness_two_sharp⟩

end Proxigap.Domain
