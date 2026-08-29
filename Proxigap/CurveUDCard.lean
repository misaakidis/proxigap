/-
Proxigap: the curve card at the **full** unique-decoding radius.

`Proxigap.CurveUniqueDecoding` proves correlated agreement for the degree-`ℓ`
curve family whenever `k + 2⌊δn⌋ ≤ n`.  This module cashes that in for
Reed–Solomon codes in the shape the rest of the repository speaks:
`TupleCloseTo`, `CurveCAErrorLE`, `CurvePGErrorLE`.

The radius condition `k + 2⌊δn⌋ ≤ n` is exactly `δ < δ_min/2`
(`radius_of_lt_half`) — the true unique-decoding radius, with nothing
subtracted.  Compare `Proxigap.CurveAgreement.curveCAErrorLE_ud`, whose
radius is `δ_min/(ℓ+2)`.  The price is the constant:
`(k+2)·ℓ(e+1) + ℓ` with `e = ⌊δn⌋`, against the elementary `ℓ·(e+1)`.  The
two bounds are incomparable and both are kept.

The elementary constant does **not** extend: `Proxigap.CurveSharpLimit`
exhibits a far tuple on the smooth domain `μ₄ ⊆ 𝔽₉₇` at `k = 2`, `δ = 1/4`
— inside `δ_min/2`, just outside the elementary band — with **four** good
challenges against `ℓ·(⌊δn⌋+1) = 2`.  So some loss above the elementary band
is forced, and the target for the constant here is `[BCIKS20]` Thm 1.5's
`ℓ·n`, which `experiments/curve_sharp_constant_limit.py` finds exhaustively
to be the truth at the boundary.  What this module buys is the radius.

* `card_le_of_forall_curveCloseTo_uniqueDecode` — the card bound.
* `curveCAErrorLE_uniqueDecode`, `curvePGErrorLE_uniqueDecode` — packaged.
-/
import Proxigap.CurveUniqueDecoding
import Proxigap.CurveProtocol

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Field F] [Fintype F] [DecidableEq F] in
/-- Transporting a filter on the subtype `↥L` to a filter on `L`. -/
theorem card_filter_coe (L : Finset F) (P : F → Prop) [DecidablePred P] :
    (Finset.filter (fun i : ↥L => P (↑i : F)) Finset.univ).card = (L.filter P).card := by
  classical
  refine Finset.card_bij (fun (i : ↥L) _ => (↑i : F)) (fun a ha => ?_)
    (fun (a : ↥L) _ (b : ↥L) _ hab => ?_) (fun b hb => ?_)
  · exact Finset.mem_filter.mpr ⟨a.2, (Finset.mem_filter.mp ha).2⟩
  · exact Subtype.ext hab
  · obtain ⟨hbL, hbP⟩ := Finset.mem_filter.mp hb
    exact ⟨⟨b, hbL⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hbP⟩, rfl⟩

omit [Fintype F] in
/-- **The curve card at the unique-decoding radius.**  If the coefficient
tuple is not `δ`-close to `RS[F,L,k]^{≡ℓ+1}`, then at most
`(k+2)·ℓ(e+1) + ℓ` challenges — with `e = ⌊δn⌋` — carry the curve into the
code.  The radius hypothesis is `k + 2e ≤ n`: no factor `ℓ`. -/
theorem card_le_of_forall_curveCloseTo_uniqueDecode
    (L : Finset F) (k ℓ : ℕ) (δ : ℚ) (hk : 1 ≤ k) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card)
    (u : Fin (ℓ + 1) → (↥L → F))
    (hfar : ¬ TupleCloseTo (RSCode F L k) δ u)
    (T : Finset F) (hT : ∀ γ ∈ T, CloseTo (RSCode F L k) δ (curveEval u γ)) :
    T.card ≤ (k + 2) * (ℓ * (⌊δ * (L.card : ℚ)⌋₊ + 1)) + ℓ := by
  classical
  set n := L.card with hndef
  set e : ℕ := ⌊δ * (n : ℚ)⌋₊ with hedef
  have hnpos : 0 < n := by omega
  have hcardcoe : Fintype.card ↥L = n := by rw [hndef]; exact Fintype.card_coe L
  by_contra hcon
  rw [Nat.not_le] at hcon
  -- the total extension of the coefficient words
  set uu : Fin (ℓ + 1) → F → F :=
    fun j y => if h : y ∈ L then u j ⟨y, h⟩ else 0 with huudef
  have huu : ∀ (j : Fin (ℓ + 1)) (i : ↥L), uu j (↑i : F) = u j i := by
    intro j i
    rw [huudef]
    exact dif_pos i.2
  have hword : ∀ (γ : F) (i : ↥L), curveWord ℓ uu γ (↑i : F) = curveEval u γ i := by
    intro γ i
    rw [curveWord, curveEval_apply]
    exact Finset.sum_congr rfl fun j _ => by rw [huu]; ring
  -- every good challenge decodes with at most `e` errors
  have hG : ∀ γ ∈ T, ∃ Q : F[X], Q.degree < (k : ℕ) ∧
      (L.filter fun y => ¬ (curveWord ℓ uu γ y = Q.eval y)).card ≤ e := by
    intro γ hγ
    obtain ⟨c, hcC, hd⟩ := hT γ hγ
    obtain ⟨p, hpdeg, hpev⟩ := hcC
    refine ⟨p, hpdeg, ?_⟩
    have hfil : (L.filter fun y => ¬ (curveWord ℓ uu γ y = p.eval y)).card
        = (Finset.filter (fun i : ↥L => ¬ (curveWord ℓ uu γ (↑i : F)
            = p.eval (↑i : F))) Finset.univ).card :=
      (card_filter_coe L (fun y => ¬ (curveWord ℓ uu γ y = p.eval y))).symm
    rw [hfil]
    refine Nat.le_floor ?_
    have heq : Finset.filter (fun i : ↥L => ¬ (curveWord ℓ uu γ (↑i : F)
        = p.eval (↑i : F))) Finset.univ
        = Finset.filter (fun i : ↥L => curveEval u γ i ≠ c i) Finset.univ := by
      refine Finset.filter_congr fun i _ => ?_
      rw [hword γ i, ← hpev i]
    rw [heq]
    rw [relDist_eq_div, hcardcoe, div_le_iff₀ (by exact_mod_cast hnpos)] at hd
    exact hd
  -- correlated agreement
  obtain ⟨cpoly, S, hcdeg, hSsub, hScard, hagree⟩ :=
    exists_curve_correlated_agreement_of_close L k e ℓ uu hk (by omega) T hG (by omega)
  -- read it back as a tuple agreement on the subtype
  refine hfar ?_
  set S' : Finset ↥L := Finset.filter (fun i : ↥L => (↑i : F) ∈ S) Finset.univ with hS'def
  have hS'card : S'.card = S.card := by
    rw [hS'def, card_filter_coe L (fun y => y ∈ S)]
    congr 1
    rw [Finset.filter_mem_eq_inter, Finset.inter_eq_right.mpr hSsub]
  refine tupleCloseTo_of_tupleAgreesOn (S := S') hδ0 ?_
    ⟨fun j i => (cpoly j).eval (i : F), fun j => ⟨cpoly j, hcdeg j, fun _ => rfl⟩,
      fun i hi j => ?_⟩
  · rw [hcardcoe, hS'card]
    have h1 : (e : ℚ) ≤ δ * (n : ℚ) := Nat.floor_le (by positivity)
    have h2 : ((n - e : ℕ) : ℚ) = (n : ℚ) - (e : ℚ) :=
      Nat.cast_sub (show e ≤ n by omega)
    have h3 : ((n - e : ℕ) : ℚ) ≤ (S.card : ℚ) := by exact_mod_cast hScard
    rw [h2] at h3
    nlinarith
  · rw [← huu j i]
    exact hagree (i : F) (Finset.mem_filter.mp hi).2 j

/-- **Curve correlated agreement at the unique-decoding radius**, with no
proximity loss: `ε_ca^{(ℓ)} ≤ ((k+2)ℓ(e+1)+ℓ)/|F|` for `e = ⌊δn⌋` and
`k + 2e ≤ n`, i.e. for every `δ < δ_min/2`. -/
theorem curveCAErrorLE_uniqueDecode (L : Finset F) (k ℓ : ℕ) (δ : ℚ)
    (hk : 1 ≤ k) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card) :
    CurveCAErrorLE (RSCode F L k) ℓ δ δ
      ((((k + 2) * (ℓ * (⌊δ * (L.card : ℚ)⌋₊ + 1)) + ℓ : ℕ) : ℚ)
        / (Fintype.card F : ℚ)) :=
  curveCAErrorLE_of_card_bound (RSCode F L k) ℓ δ _
    fun u hfar T hT =>
      card_le_of_forall_curveCloseTo_uniqueDecode L k ℓ δ hk hδ0 hrad u hfar T hT

omit [Field F] [Fintype F] [DecidableEq F] in
/-- The radius hypothesis in rational form: `δ < δ_min/2`, the unique-decoding
radius itself. -/
theorem radius_of_lt_half (L : Finset F) (k : ℕ) (δ : ℚ) (hδ0 : 0 ≤ δ) (hk : 1 ≤ k)
    (hL : 0 < L.card) (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) / 2) :
    k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card := by
  have hnQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  have hkc : ((k - 1 : ℕ) : ℚ) = (k : ℚ) - 1 := by rw [Nat.cast_sub hk, Nat.cast_one]
  have hmul := (lt_div_iff₀ (by norm_num : (0 : ℚ) < 2)).mp hUD
  rw [hkc] at hmul
  have hprod : (1 - ((k : ℚ) - 1) / (L.card : ℚ)) * (L.card : ℚ)
      = (L.card : ℚ) - (k : ℚ) + 1 := by field_simp; ring
  have h3 : (⌊δ * (L.card : ℚ)⌋₊ : ℚ) ≤ δ * (L.card : ℚ) := Nat.floor_le (by positivity)
  have h4 : (k : ℚ) + 2 * (⌊δ * (L.card : ℚ)⌋₊ : ℚ) < (L.card : ℚ) + 1 := by
    nlinarith
  have h5 : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ < L.card + 1 := by exact_mod_cast h4
  omega

/-! ### The curve proximity gap and the protocol card -/

/-- The soundness constant of the full-radius card: `(k+2)·ℓ(e+1) + ℓ` with
`e = ⌊δn⌋`. -/
def curveUDBound (k n ℓ : ℕ) (δ : ℚ) : ℕ :=
  (k + 2) * (ℓ * (⌊δ * (n : ℚ)⌋₊ + 1)) + ℓ

omit [Fintype F] in
theorem le_curveUDBound (k n ℓ : ℕ) (δ : ℚ) : ℓ ≤ curveUDBound k n ℓ δ :=
  Nat.le_add_left _ _

/-- **The curve proximity gap at the unique-decoding radius.**  Every
degree-`ℓ` curve over `RS[F,L,k]` is either `curveUDBound/|F|`-rarely
`δ`-close, or entirely `δ`-close — with no proximity loss on either branch,
and with the radius condition `k + 2⌊δn⌋ ≤ n` (i.e. `δ < δ_min/2`) rather
than `(ℓ+2)δ < δ_min`. -/
theorem curvePGErrorLE_uniqueDecode (L : Finset F) (k ℓ : ℕ) (δ : ℚ)
    (hk : 1 ≤ k) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card) :
    CurvePGErrorLE (RSCode F L k) ℓ δ
      ((curveUDBound k L.card ℓ δ : ℚ) / (Fintype.card F : ℚ)) := by
  have hC : ((LinearMap.range (RSEnc L k) : Submodule F (↥L → F)) : Set (↥L → F))
      = RSCode F L k := by
    exact range_RSEnc_eq L k (by omega)
  have h := curvePGErrorLE_of_card_bound (LinearMap.range (RSEnc L k)) ℓ δ
    (curveUDBound k L.card ℓ δ) hδ0 (by
      rw [hC]
      exact fun u hfar T hT =>
        card_le_of_forall_curveCloseTo_uniqueDecode L k ℓ δ hk hδ0 hrad u hfar T hT)
  rwa [hC] at h

/-- **The curve-batched protocol card at the unique-decoding radius.**
Construction 6.9 batched with the powers of one challenge — one FRI round at
folding factor `2^t` when `ℓ = 2^t − 1` — is sound with error
`curveUDBound/|F|` for every `δ < δ_min/2`.

Compare `curveBatchSoundnessLE_RS_uniqueDecode`: the same protocol, error
`ℓ·n/|F|`, but only for `δ < δ_min/(ℓ+2)`.  The two are incomparable — this
one buys radius, that one buys constant. -/
theorem curveBatchSoundnessLE_RS_fullRadius (L : Finset F) (k ℓ : ℕ)
    (hL : 0 < L.card) (hk : 1 ≤ k) (hkL : k ≤ L.card) (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) / 2) :
    CurveBatchSoundnessLE (RSEnc L k) ℓ δ
      ((curveUDBound k L.card ℓ δ : ℚ) / (Fintype.card F : ℚ)) := by
  have hinj := RSEnc_injective L k hL hkL
  have hrad : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card :=
    radius_of_lt_half L k δ hδ0 hk hL hUD
  have h2δ : 2 * δ < 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by
    have := (lt_div_iff₀ (by norm_num : (0 : ℚ) < 2)).mp hUD
    linarith
  have hdist : ∀ c ∈ Set.range (RSEnc L k), ∀ c' ∈ Set.range (RSEnc L k), c ≠ c' →
      1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ relDist c c' := by
    intro c hc c' hc' hne
    rw [range_RSEnc_eq L k (Nat.succ_le_iff.mp hk)] at hc hc'
    exact RSCode_relDist_ge L k hL c c' hc hc' hne
  refine curveBatchSoundnessLE_of_card_bound (RSEnc L k) ℓ δ
    (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) (curveUDBound k L.card ℓ δ) hδ0 h2δ
    (le_curveUDBound k L.card ℓ δ) hinj hdist ?_
  intro u hfar T hT
  rw [range_RSEnc_eq L k (Nat.succ_le_iff.mp hk)] at hfar hT
  exact card_le_of_forall_curveCloseTo_uniqueDecode L k ℓ δ hk hδ0 hrad u hfar T hT

/-! ### `ℓ = 1`: the line chain, at `δ_min/2` -/

/-- **Line correlated agreement at the full unique-decoding radius, with no
proximity loss.**  `Proxigap.CurveAgreement.caErrorLE_ud_noloss` needs
`3δ < δ_min`; `Proxigap.ProximityGap.caErrorLE_rvw` has no radius hypothesis
but pays the `(δ, 2δ)` proximity loss.  This one has neither restriction:
equal radii, and every `δ < δ_min/2`.  The price is the constant
`(k+2)(⌊δn⌋+1) + 1` in place of `n` or `1`. -/
theorem caErrorLE_RS_fullRadius (L : Finset F) (k : ℕ) (δ : ℚ)
    (hk : 1 ≤ k) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card) :
    CAErrorLE (RSCode F L k) δ δ
      ((curveUDBound k L.card 1 δ : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂
  have hcurve := curveCAErrorLE_uniqueDecode L k 1 δ hk hδ0 hrad ![f₁, f₂]
  refine le_trans (le_of_eq ?_) hcurve
  unfold caBadFrac curveCABadFrac
  refine congrArg (fun m : ℕ => (m : ℚ) / (Fintype.card F : ℚ)) ?_
  refine congrArg Finset.card ?_
  refine Finset.filter_congr fun γ _ => ?_
  rw [curveEval_one, tupleCloseTo_two_iff]
  simp

/-- **The line proximity gap at the full unique-decoding radius.**  Every line
`f₁ + γ·f₂` over `RS[F,L,k]` is either `curveUDBound/|F|`-rarely `δ`-close or
entirely `δ`-close, for every `δ < δ_min/2`. -/
theorem pgErrorLE_RS_fullRadius (L : Finset F) (k : ℕ) (δ : ℚ)
    (hk : 1 ≤ k) (hδ0 : 0 ≤ δ)
    (hrad : k + 2 * ⌊δ * (L.card : ℚ)⌋₊ ≤ L.card) :
    PGErrorLE (RSCode F L k) δ
      ((curveUDBound k L.card 1 δ : ℚ) / (Fintype.card F : ℚ)) :=
  (curvePGErrorLE_one_iff _ _ _).mp (curvePGErrorLE_uniqueDecode L k 1 δ hk hδ0 hrad)

/-- **Construction 6.9 at `δ < δ_min/2`.**  The repository's protocol card
(`Proxigap.ProximityGap.batchSoundnessLE_RS_uniqueDecode`) is proved for
`δ < δ_min/3` with error `(n+1)/|F|`.  This one reaches the whole
unique-decoding band `δ < δ_min/2`, at the constant `(k+2)(⌊δn⌋+1) + 1`.
Incomparable, and the radius is the point. -/
theorem batchSoundnessLE_RS_fullRadius (L : Finset F) (k : ℕ)
    (hL : 0 < L.card) (hk : 1 ≤ k) (hkL : k ≤ L.card) (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) / 2) :
    BatchSoundnessLE (RSEnc L k) δ
      ((curveUDBound k L.card 1 δ : ℚ) / (Fintype.card F : ℚ)) :=
  batchSoundnessLE_of_curve_one (RSEnc L k) δ _
    (curveBatchSoundnessLE_RS_fullRadius L k 1 hL hk hkL δ hδ0 hUD)

/-! ### Concrete cards -/

namespace F97

/-- **𝔽₉₇ two-word card above `δ_min/3`.**  At `k = 4` on `n = 32`,
`δ_min = 29/32`, so `δ_min/3 = 29/96 ≈ 0.302` and `δ_min/2 = 29/64 ≈ 0.453`.
The proposed radius `δ = 1/3 ≈ 0.333` is **outside** the reach of
`batchSoundnessLE_RS_uniqueDecode` and inside the reach of this card:
soundness error `67/97`, a theorem where the old card is silent.

Small field, so the constant is close to vacuity — `67/97` and not much
room.  That is the honest shape of this trade over `𝔽₉₇`. -/
theorem batch_soundness_above_third :
    BatchSoundnessLE (RSEnc Proxigap.F97.L 4) (1 / 3) ((67 : ℚ) / 97) := by
  have h := batchSoundnessLE_RS_fullRadius (F := Proxigap.F97.F) Proxigap.F97.L 4
    (by rw [Proxigap.F97.L_card]; norm_num) (by norm_num)
    (by rw [Proxigap.F97.L_card]; norm_num) (1 / 3) (by norm_num)
    (by rw [Proxigap.F97.L_card]; norm_num)
  intro f₁ f₂ v μ₁ μ₂ hinv
  refine le_trans (h f₁ f₂ v μ₁ μ₂ hinv) ?_
  have hfl : ⌊(1 / 3 : ℚ) * ((Proxigap.F97.L.card : ℕ) : ℚ)⌋₊ = 10 := by
    rw [Proxigap.F97.L_card, Nat.floor_eq_iff (by norm_num)]
    norm_num
  rw [curveUDBound, hfl]
  norm_num [ZMod.card]

end F97

/-! ### A deployment-shaped card -/

namespace KoalaBear

/-- **KoalaBear at FRI folding factor 16, at the full unique-decoding
radius.**  Rate `1/2` on `n = 128` over `q = 2130706433`, so
`δ_min = 65/128` and `δ_min/2 = 65/256 ≈ 0.254`.  The elementary card
`curve_batch_soundness_fold16` needs `δ < δ_min/17 = 65/2176 ≈ 0.030`; here
`δ = 1/4`, more than **eight times** larger and essentially the whole
unique-decoding band.  The price is the constant: `32685/q ≈ 2^-16` instead
of `60/q ≈ 2^-25` on the smaller band — nine bits of soundness for eight
times the radius.

Over a small field it is still no trade: the constant is `O(ℓ·k·e)`, so over
`𝔽₉₇` with `n = 32` every full-radius card is vacuous. -/
theorem curve_batch_soundness_fold16_fullRadius :
    CurveBatchSoundnessLE (RSEnc L 64) 15 (1 / 4) ((32685 : ℚ) / 2130706433) := by
  have hfl : ⌊(1 / 4 : ℚ) * ((L.card : ℕ) : ℚ)⌋₊ = 32 := by
    rw [L_card, Nat.floor_eq_iff (by norm_num)]
    norm_num
  have h := curveBatchSoundnessLE_RS_fullRadius (F := F) L 64 15
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 4) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [curveUDBound, hfl]
  norm_num [ZMod.card]

/-- **KoalaBear two-word card above `δ_min/3`.**  Rate `1/2` on `n = 128`:
`δ_min/3 = 65/384 ≈ 0.169`, `δ_min/2 = 65/256 ≈ 0.254`.  At `δ = 1/4` —
48% beyond the reach of `batchSoundnessLE_RS_uniqueDecode` — the classic
two-word fold of Construction 6.9 is sound with error `2179/q ≈ 2⁻²⁰`
(against `129/q ≈ 2⁻²⁴` on the smaller band). -/
theorem batch_soundness_fullRadius :
    BatchSoundnessLE (RSEnc L 64) (1 / 4) ((2179 : ℚ) / 2130706433) := by
  have hfl : ⌊(1 / 4 : ℚ) * ((L.card : ℕ) : ℚ)⌋₊ = 32 := by
    rw [L_card, Nat.floor_eq_iff (by norm_num)]
    norm_num
  have h := batchSoundnessLE_RS_fullRadius (F := F) L 64
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 4) (by norm_num) (by rw [L_card]; norm_num)
  intro f₁ f₂ v μ₁ μ₂ hinv
  refine le_trans (h f₁ f₂ v μ₁ μ₂ hinv) ?_
  rw [curveUDBound, hfl]
  norm_num [ZMod.card]

end KoalaBear


end Proxigap


