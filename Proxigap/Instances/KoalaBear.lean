/-
Proxigap: certified list-decoding blowup over the Koala Bear prime field —
the exact base field of the concrete parametrization in §6.4 of [ABF26]
(ePrint 2026/680).

The paper's §6.4 setting: `𝔹 = 𝔽_q` with `q = 2³¹ − 2²⁴ + 1` (Koala Bear),
proof-system field `𝔽 = 𝔽_{q⁶}` (sextic extension), rate exactly `1/2`,
target soundness `ε* = 2⁻¹²⁸`.  On p. 35–36 the paper applies its
Corollaries C.6/C.7 — the statements proved in `Proxigap.KKH` — to the
rate-`1/2` base Reed–Solomon code to conclude the grand-list-decoding
budget `ε*·|𝔽|` is exceeded at `δ = 1/2`.  This file certifies that claim.

Instantiation (all arithmetic by `native_decide`):
* `F = ZMod q`, primitive root `3`; `ω = 3^((q−1)/2048)` generates the
  smooth (power-of-two) evaluation domain `L = ⟨ω⟩` of order `n = 2048`;
* `k = 1024`, so the rate is *exactly* `1/2` and the capacity radius is
  `δ_min = (n−k+1)/n = 1025/2048 = 1/2 + 1/n`;
* **Headline** (`listSize_ge_central`, C.6 with `m = 1`, `r = 1024`): some
  word has at least `(2048 choose 1024) ≈ 2²⁰⁴³` codewords within distance
  `δ = 1/2` — i.e. `1/n` below capacity.  `exceeds_challenge_budget` then
  shows `2⁻¹²⁸·|𝔽_{q⁶}| < (2048 choose 1024)`: the grand list-decoding
  challenge's budget fails at `δ = 1/2` for this rate-`1/2` smooth-domain
  Koala Bear code (list size only grows under interleaving, cf. §2.3).
* **Folded structure** (`listSize_ge_fibered`, `listSize_ge_antipodal`):
  `ψ(x) = x¹⁶` maps `L` sixteen-to-one onto `G = ⟨ξ⟩` of order `s = 128`
  (the FRI-folding picture), giving `(128 choose 64)` codewords via C.6
  and `(64 choose 32)` via the antipodal Corollary C.7 with the explicit
  transversal `P = {ξ⁰, …, ξ⁶³}` (`ξ⁶⁴ = −1`).
* `johnson_lt_delta`: `δ = 1/2` is strictly above the Johnson radius
  `1 − √(1023/2048) ≈ 0.293`, so the certified blowup lives strictly
  inside the prize gap `(J(δ_min), δ_min)`.

The CA side is *not* instantiated here, faithfully to the paper: §6.4
notes Lemma C.1 does not apply to this setting (no large family `ℱ` with
large `Λ_ℱ` is known), and enumerating 1024-subset sums is infeasible —
the list-decoding route above is exactly the one the paper takes.
-/
import Proxigap.KKH

namespace Proxigap.KoalaBear

open Finset

/-- The Koala Bear prime `q = 2³¹ − 2²⁴ + 1`. -/
abbrev q : ℕ := 2130706433

theorem q_eq : q = 2 ^ 31 - 2 ^ 24 + 1 := by norm_num

abbrev F : Type := ZMod q

instance : Fact (Nat.Prime q) := ⟨by native_decide⟩

/-- `ω = 3^((q−1)/2048)` has multiplicative order `2048 = 2¹¹`
(`q − 1 = 2²⁴·127`, so the power-of-two subgroups go up to `2²⁴`). -/
def ω : F := 2000983452

/-- `ξ = ω¹⁶` has multiplicative order `128`. -/
def ξ : F := 699882112

theorem ξ_eq : ξ = ω ^ 16 := by native_decide

/-- The smooth evaluation domain: the order-`2048` subgroup `⟨ω⟩ ⊆ 𝔽_qˣ`. -/
def L : Finset F := (Finset.range 2048).image fun i => ω ^ i

/-- The folded subgroup `G = ψ(L) = ⟨ξ⟩` of order `128`, for `ψ(x) = x¹⁶`. -/
def G : Finset F := (Finset.range 128).image fun i => ξ ^ i

theorem L_card : L.card = 2048 := by native_decide

theorem G_card : G.card = 128 := by native_decide

/-- `L` is (the) power-of-two multiplicative subgroup of order `2048`:
every element is a `2048`-th root of unity, and by `L_card` there are
`2048` of them, so `L` is smooth in the sense of Definition 2.12. -/
theorem L_roots_of_unity : ∀ x ∈ L, x ^ 2048 = 1 := by native_decide

/-- Trivial fibering (`m = 1`): the identity map is one-to-one on `L`. -/
theorem fiber_one_to_one : ∀ g ∈ L, (L.filter fun x => x ^ 1 = g).card = 1 := by
  native_decide

/-- `ψ(x) = x¹⁶` is exactly sixteen-to-one from `L` onto `G`. -/
theorem fiber_sixteen_to_one :
    ∀ g ∈ G, (L.filter fun x => x ^ 16 = g).card = 16 := by native_decide

/-- **Headline certificate** (Corollary C.6, `m = 1`, `s = n = 2048`,
`r = k = 1024`): some word has at least `(2048 choose 1024) ≈ 2²⁰⁴³`
codewords of the rate-`1/2` code `RS[𝔽_q, L, 1024]` within relative
distance `1 − 1024/2048 = 1/2` — one `1/n` step below the capacity radius
`δ_min = 1025/2048`. -/
theorem listSize_ge_central :
    ∃ f : ↥L → F,
      Nat.choose 2048 1024 ≤ listSize (RSCode F L 1024) (1 - (1024 : ℚ) / 2048) f :=
  kkh_list_lower_bound L L 1 2048 1024 1024
    (by norm_num) (by norm_num) (by norm_num [L_card]) L_card
    fiber_one_to_one (by norm_num)

/-- The same radius, written as `1/2`. -/
theorem listSize_ge_central' :
    ∃ f : ↥L → F,
      Nat.choose 2048 1024 ≤ listSize (RSCode F L 1024) (1 / 2 : ℚ) f := by
  have h : (1 : ℚ) - (1024 : ℚ) / 2048 = 1 / 2 := by norm_num
  simpa [h] using listSize_ge_central

/-- The folded certificate (Corollary C.6 through `ψ(x) = x¹⁶`, `s = 128`,
`r = 64`): `(128 choose 64) ≈ 2¹²⁴` codewords at distance `1/2`, exhibited
through the order-`128` subgroup — the FRI-folding-shaped instance. -/
theorem listSize_ge_fibered :
    ∃ f : ↥L → F,
      Nat.choose 128 64 ≤ listSize (RSCode F L 1024) (1 - (64 : ℚ) / 128) f :=
  kkh_list_lower_bound L G 16 128 64 1024
    (by norm_num) (by norm_num) (by norm_num [L_card]) G_card
    fiber_sixteen_to_one (by norm_num)

/-- An explicit antipodal transversal of `G` (order `128`): the first `64`
powers `{ξ⁰, …, ξ⁶³}`.  Since `ξ⁶⁴ = −1`, the remaining powers are its
negation, so `P ⊔ (−P) = G`. -/
def P : Finset F := (Finset.range 64).image fun i => ξ ^ i

theorem P_disjoint : Disjoint P (P.image fun x => -x) := by native_decide

theorem P_union : P ∪ P.image (fun x => -x) = G := by native_decide

/-- Corollary C.7 over Koala Bear: the antipodal (zero-sum) construction
yields `(64 choose 32) ≈ 2⁶⁰·⁷` codewords at distance `1/2`, already under
the weaker degree constraint `(r−2)·m < k`. -/
theorem listSize_ge_antipodal :
    ∃ f : ↥L → F,
      Nat.choose 64 32 ≤ listSize (RSCode F L 1024) (1 - (64 : ℚ) / 128) f :=
  kkh_list_lower_bound_antipodal L G P 16 128 64 1024
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [L_card]) G_card fiber_sixteen_to_one
    P_disjoint P_union (by norm_num)

/-- The certified list at `δ = 1/2` exceeds the grand list-decoding
challenge's budget `ε*·|𝔽| = 2⁻¹²⁸·q⁶` for the §6.4 sextic-extension
setting `𝔽 = 𝔽_{q⁶}`:

    `q⁶ < 2¹²⁸ · (2048 choose 1024)`,

i.e. `ε*·|𝔽| < (2048 choose 1024) ≤ |Λ(C, 1/2, f)|`.  Via the central
binomial bound `4ⁿ < n·(2n choose n)`, so no giant literal is evaluated. -/
theorem exceeds_challenge_budget : q ^ 6 < 2 ^ 128 * Nat.choose 2048 1024 := by
  have h := Nat.four_pow_lt_mul_centralBinom 1024 (by norm_num)
  have hc : Nat.centralBinom 1024 = Nat.choose 2048 1024 := by
    unfold Nat.centralBinom
    norm_num
  rw [hc] at h
  -- `h : 4 ^ 1024 < 1024 * (2048 choose 1024)`
  have key : 1024 * q ^ 6 ≤ 2 ^ 128 * 4 ^ 1024 := by norm_num
  have step : 2 ^ 128 * 4 ^ 1024 < 2 ^ 128 * (1024 * Nat.choose 2048 1024) := by
    have h2 : (0 : ℕ) < 2 ^ 128 := by positivity
    exact mul_lt_mul_of_pos_left h h2
  have chain : 1024 * q ^ 6 < 1024 * (2 ^ 128 * Nat.choose 2048 1024) := by
    calc 1024 * q ^ 6 ≤ 2 ^ 128 * 4 ^ 1024 := key
      _ < 2 ^ 128 * (1024 * Nat.choose 2048 1024) := step
      _ = 1024 * (2 ^ 128 * Nat.choose 2048 1024) := by ring
  exact Nat.lt_of_mul_lt_mul_left chain

/-- The attack distance `δ = 1/2` is strictly above the Johnson radius
`J(δ_min) = 1 − √(1 − δ_min)` of `RS[𝔽_q, L, 1024]`, whose minimum
distance is `δ_min = (n − k + 1)/n = 1025/2048`: the blowup lives strictly
inside the prize gap. -/
theorem johnson_lt_delta : 1 - Real.sqrt (1023 / 2048) < 1 / 2 := by
  have h0 : (0 : ℝ) ≤ 1023 / 2048 := by norm_num
  have h1 : Real.sqrt (1023 / 2048) ^ 2 = 1023 / 2048 := Real.sq_sqrt h0
  nlinarith [Real.sqrt_nonneg (1023 / 2048 : ℝ), h1]

end Proxigap.KoalaBear
