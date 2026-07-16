/-
Proxigap: a fully concrete, machine-checked attack instance over 𝔽₉₇.

Instantiates the KKH template (`Proxigap.KKH`) with:
* field `F = ZMod 97`;
* smooth evaluation domain `L = ⟨28⟩`, the multiplicative subgroup of order
  `32 = 2⁵` (so `n = 32`, and `L` is smooth in the sense of Def. 2.12);
* `ψ(x) = x²` maps `L` two-to-one onto `G = ⟨8⟩` of order `s = 16`;
* `r = 6`, `k = 10`, hence rate `ρ = 10/32` and distance
  `δ = 1 − r/s = 5/8`.

The punchline, all verified by `native_decide`:
* the `6`-subset sums of `G` cover **all 97** field elements, so *every*
  `γ ∈ 𝔽₉₇` is a bad challenge: `ε_ca(C, 5/8) = 1`;
* `δ = 5/8` is strictly **above the Johnson radius** of the code
  (`J(δ_min) = 1 − √(9/32) ≈ 0.47`, see `johnson_lt_delta`);
* 136 of those subsets share the sum `0`, giving (via Corollary C.7) a
  list of `≥ 136 > 97 = |F|` codewords at radius `5/8` around one word.

This is a *toy* field — no conjecture about "sufficiently large fields" is
contradicted — but the certificates scale: the same `native_decide`
skeleton applies verbatim to production parameters (M31, QM31, BabyBear,
Goldilocks), which is Step 2 of the project roadmap (see README).
-/
import Proxigap.KKH
import Proxigap.Protocol

namespace Proxigap.F97

open Finset

abbrev F : Type := ZMod 97

instance : Fact (Nat.Prime 97) := ⟨by norm_num⟩

/-- `ω = 28` has multiplicative order `32` in `𝔽₉₇`. -/
def ω : F := 28

/-- `ξ = 8 = ω²` has multiplicative order `16`. -/
def ξ : F := 8

/-- The smooth evaluation domain: the order-`32` subgroup `⟨28⟩ ⊆ 𝔽₉₇ˣ`. -/
def L : Finset F := (Finset.range 32).image fun i => ω ^ i

/-- The image subgroup `G = ψ(L) = ⟨8⟩` of order `16`, for `ψ(x) = x²`. -/
def G : Finset F := (Finset.range 16).image fun i => ξ ^ i

theorem L_card : L.card = 32 := by native_decide

theorem G_card : G.card = 16 := by native_decide

/-- `ψ(x) = x²` is exactly two-to-one from `L` onto `G`. -/
theorem fiber_two_to_one : ∀ g ∈ G, (L.filter fun x => x ^ 2 = g).card = 2 := by
  native_decide

/-- The attack family: all `6`-element subsets of `G`. -/
def Fam : Finset (Finset F) := G.powersetCard 6

theorem Fam_spec : ∀ S ∈ Fam, S ⊆ G ∧ S.card = 6 := fun _ hS =>
  Finset.mem_powersetCard.mp hS

/-- `Λ_Fam`: the set of `6`-subset sums of `G`. -/
def badSums : Finset F := Fam.image fun S => S.sum id

/-- **Every** field element is a bad challenge: the `8008` subset sums cover
all of `𝔽₉₇`. -/
theorem badSums_eq_univ : badSums = Finset.univ := by native_decide

theorem badSums_card : badSums.card = 97 := by native_decide

/-- `136` of the subsets have sum `0` — the antipodal-family count of
Corollary C.7 promises only `(8 choose 3) = 56`. -/
theorem zeroSum_count : (Fam.filter fun S => S.sum id = 0).card = 136 := by
  native_decide

/-- The zero-sum attack family: the `136` six-subsets of `G` with sum `0`. -/
def zeroSumFam : Finset (Finset F) := Fam.filter fun S => S.sum id = 0

theorem zeroSumFam_card : zeroSumFam.card = 136 := zeroSum_count

/-- Certified list-decoding lower bound: some word has at least
`136 > 97 = |𝔽|` codewords of `RS[𝔽₉₇, L, 10]` within distance `5/8` —
i.e. above the Johnson radius the list size can exceed the field size.
Fully proved via `kkh_list_lower_bound_common_sum` (`λ = 0`). -/
theorem listSize_ge_136 :
    ∃ f : ↥L → F, 136 ≤ listSize (RSCode F L 10) (1 - (6 : ℚ) / 16) f := by
  obtain ⟨f, hf⟩ := kkh_list_lower_bound_common_sum L G 2 16 6 10 0
    (by norm_num) (by norm_num) (by norm_num)
    L_card G_card fiber_two_to_one zeroSumFam
    (fun S hS => Fam_spec S (Finset.mem_filter.mp hS).1)
    (fun S hS => (Finset.mem_filter.mp hS).2)
    (by norm_num)
  exact ⟨f, by rwa [zeroSumFam_card] at hf⟩

/-- An explicit antipodal transversal of `G = ⟨8⟩` (order 16): the first
eight powers `{8^0, …, 8^7}`.  Since `8^8 = -1`, the remaining powers are
its negation, so `P ⊔ (−P) = G`. -/
def P : Finset F := (Finset.range 8).image fun i => ξ ^ i

theorem P_disjoint : Disjoint P (P.image fun x => -x) := by native_decide

theorem P_union : P ∪ P.image (fun x => -x) = G := by native_decide

/-- Corollary C.7 in action over 𝔽₉₇: the antipodal construction yields
`(8 choose 3) = 56` codewords at distance `5/8`, via the proved
`kkh_list_lower_bound_antipodal` with the explicit transversal `P`. -/
theorem listSize_ge_56_antipodal :
    ∃ f : ↥L → F, 56 ≤ listSize (RSCode F L 10) (1 - (6 : ℚ) / 16) f := by
  obtain ⟨f, hf⟩ := kkh_list_lower_bound_antipodal L G P 2 16 6 10
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    L_card G_card fiber_two_to_one P_disjoint P_union (by norm_num)
  exact ⟨f, by norm_num at hf ⊢; exact hf⟩

/-- The distance `δ = 5/8` of the attack is strictly above the Johnson
radius `J(δ_min) = 1 − √(1 − δ_min)` of `RS[𝔽₉₇, L, 10]`, whose minimum
distance is `δ_min = (n − k + 1)/n = 23/32`. -/
theorem johnson_lt_delta : 1 - Real.sqrt (9 / 32) < 5 / 8 := by
  have h0 : (0 : ℝ) ≤ 9 / 32 := by norm_num
  have h1 : Real.sqrt (9 / 32) ^ 2 = 9 / 32 := Real.sq_sqrt h0
  nlinarith [Real.sqrt_nonneg (9 / 32 : ℝ), h1]

/-- The headline: `ε_ca(RS[𝔽₉₇, L, 10], 5/8) = 1` — correlated agreement
fails for *every* challenge `γ`, at a distance strictly above the Johnson
radius.  Fully proved: `kkh_ca_lower_bound` supplies the mathematics and
the `native_decide` certificates above supply the arithmetic; the only
axioms used are `propext`, `Classical.choice`, `Quot.sound`, and the
compiler-trust axioms of the four `native_decide` facts. -/
theorem ca_error_one_above_johnson :
    CAErrorGE (RSCode F L 10) (1 - (6 : ℚ) / 16) (1 - (6 : ℚ) / 16) 1 := by
  have h := kkh_ca_lower_bound (F := F) L G 2 16 6 10
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    L_card G_card fiber_two_to_one Fam Fam_spec
    (by norm_num) (by norm_num)
  have hcard : ((Fam.image fun S => S.sum id).card : ℚ) = 97 := by
    rw [show (Fam.image fun S => S.sum id) = badSums from rfl, badSums_card]
    norm_num
  have hF : (Fintype.card F : ℚ) = 97 := by
    rw [show Fintype.card F = 97 from ZMod.card 97]
    norm_num
  rw [hcard, hF] at h
  simpa using h

/-- **A fully certified protocol break.**  For the batching protocol of
Construction 6.9 [ABF26] over `RS[𝔽₉₇, L, 10]` at distance `δ = 5/8`
(strictly above the Johnson radius, see `johnson_lt_delta`), the soundness
error is `1`: there is an *invalid* instance — the committed pair is
`5/8`-far from every constrained codeword pair — that the verifier
accepts on **every** challenge `γ ∈ 𝔽₉₇`.

The chain: the `native_decide` subset-sum certificates give `ε_ca = 1`
(`ca_error_one_above_johnson`), Lemma 6.13 (`batchSoundnessGE_of_line`)
converts the bad line into a winning set with the trivial instance
`v = 0, μ₁ = μ₂ = 0`, and `RSEnc`/`exists_RSEnc_eq` transfer between the
code and the encoder language of the protocol. -/
theorem batch_soundness_one :
    BatchSoundnessGE (RSEnc L 10) (1 - (6 : ℚ) / 16) 1 := by
  obtain ⟨f₁, f₂, hbad⟩ := ca_error_one_above_johnson
  have hall := caBadFrac_ge_one_forall hbad
  have h := batchSoundnessGE_of_line (RSEnc L 10) (1 - (6 : ℚ) / 16) f₁ f₂
    Finset.univ
    (fun γ _ => by
      obtain ⟨c, hcC, hdist⟩ := (hall γ).1
      obtain ⟨m, hm⟩ := exists_RSEnc_eq L 10 (by norm_num) hcC
      exact ⟨m, by rwa [hm]⟩)
    (fun m₁ m₂ hd =>
      (hall 0).2 ⟨RSEnc L 10 m₁, RSEnc_mem_code L 10 m₁,
        RSEnc L 10 m₂, RSEnc_mem_code L 10 m₂, hd⟩)
  have hone : ((Finset.univ : Finset F).card : ℚ) / (Fintype.card F : ℚ) = 1 := by
    rw [Finset.card_univ, div_self]
    exact Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  rwa [hone] at h

end Proxigap.F97
