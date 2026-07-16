/-
Proxigap: certified list-decoding blowup over the Koala Bear prime field —
the exact base field of the concrete parametrization in §6.4 of [ABF26]
(ePrint 2026/680).

The paper's §6.4 setting: `𝔹 = 𝔽_q` with `q = 2³¹ − 2²⁴ + 1` (Koala Bear),
proof-system field `𝔽 = 𝔽_{q⁶}` (sextic extension), rate exactly `1/2`,
target soundness `ε* = 2⁻¹²⁸`.  On p. 35–36 the paper applies its
Corollaries C.6/C.7 — the statements proved in `Proxigap.KKH` — to the
rate-`1/2` base Reed–Solomon code to conclude that the grand
list-decoding challenge's budget `ε*·|𝔽|` is exceeded at `δ = 1/2`.
This file certifies that claim on a concrete smooth domain.

Instantiation (all arithmetic by `native_decide`; sizes kept small enough
for the interpreter, the margins are astronomically insensitive to `n`):
* `F = ZMod q`; `ω = 3^((q−1)/128)` generates the smooth (power-of-two)
  evaluation domain `L = ⟨ω⟩` of order `n = 128` (`q − 1 = 2²⁴·127`);
* `k = 64`, so the rate is *exactly* `1/2` and the capacity radius is
  `δ_min = (n−k+1)/n = 65/128 = 1/2 + 1/n`;
* **Headline** (`listSize_ge_central`, C.6 with `m = 1`, `r = 64`): some
  word has at least `(128 choose 64) ≈ 2¹²⁴·²` codewords within relative
  distance `δ = 1/2` — i.e. `1/n` below capacity.
  `exceeds_challenge_budget` then shows `2⁻¹²⁸·|𝔽_{q⁶}| < (128 choose 64)`
  (a `≈ 2⁶⁶` margin): the grand list-decoding budget fails at `δ = 1/2`
  for rate-`1/2` smooth-domain Koala Bear codes (list size only grows
  under interleaving, cf. §2.3 of the paper).
* **Folded structure** (`listSize_ge_folded`): `ψ(x) = x²` maps `L`
  two-to-one onto `G = ⟨ξ⟩`, `ξ = ω²`, of order `s = 64` (the FRI-folding
  picture), giving `(64 choose 32) ≈ 2⁶⁰·⁷` codewords at `δ = 1/2` —
  still above the `2⁻¹²⁸·q⁶ ≈ 2⁵⁷·⁹` budget
  (`folded_exceeds_challenge_budget`).
* **Antipodal C.7** (`listSize_ge_antipodal`): with the explicit
  transversal `P = {ξ⁰, …, ξ³¹}` (`ξ³² = −1`), the zero-sum construction
  yields `(32 choose 16) = 601080390` codewords under the weaker degree
  constraint `(r−2)·m < k`.
* `johnson_lt_delta`: `δ = 1/2` is strictly above the Johnson radius
  `1 − √(63/128) ≈ 0.298`, so the certified blowup lives strictly inside
  the prize gap `(J(δ_min), δ_min)`.

The CA side is *not* instantiated here, faithfully to the paper: §6.4
notes that the concrete Lemma C.1 does not apply to this setting (no
large family `ℱ` with large `Λ_ℱ` is known) — the list-decoding route
above is exactly the one the paper takes.
-/
import Proxigap.KKH

namespace Proxigap.KoalaBear

open Finset

/-- The Koala Bear prime `q = 2³¹ − 2²⁴ + 1`. -/
abbrev q : ℕ := 2130706433

theorem q_eq : q = 2 ^ 31 - 2 ^ 24 + 1 := by norm_num

abbrev F : Type := ZMod q

instance : Fact (Nat.Prime q) := ⟨by native_decide⟩

/-- `ω = 3^((q−1)/128)` has multiplicative order `128 = 2⁷`
(`q − 1 = 2²⁴·127`, so power-of-two subgroups exist up to order `2²⁴`;
`3` is a primitive root).  Note `ω⁶⁴ = −1`. -/
def ω : F := 699882112

/-- `ξ = ω²` has multiplicative order `64`; note `ξ³² = −1`. -/
def ξ : F := 1548376985

theorem ξ_eq : ξ = ω ^ 2 := by native_decide

/-- The smooth evaluation domain: the order-`128` subgroup `⟨ω⟩ ⊆ 𝔽_qˣ`. -/
def L : Finset F := (Finset.range 128).image fun i => ω ^ i

/-- The folded subgroup `G = ψ(L) = ⟨ξ⟩` of order `64`, for `ψ(x) = x²`. -/
def G : Finset F := (Finset.range 64).image fun i => ξ ^ i

theorem L_card : L.card = 128 := by native_decide

theorem G_card : G.card = 64 := by native_decide

/-! `native_decide` certificates are stated as *filter-count* equalities
rather than bounded quantifiers: compiling `Finset.decidableBAll` at a
`ZMod` modulus of this size costs ~5 GB in the native compiler (a
specialization pathology; harmless at `ZMod 97` scale), while `filter`/
`card`/set-equality props compile at baseline cost.  The `∀`-forms the
KKH engine consumes are recovered by `all_of_card_filter`. -/

private theorem all_of_card_filter {p : F → Prop} [DecidablePred p]
    {s : Finset F} {n : ℕ} (hs : s.card = n) (hf : (s.filter p).card = n) :
    ∀ x ∈ s, p x :=
  Finset.filter_eq_self.mp
    (Finset.eq_of_subset_of_card_le (Finset.filter_subset p s)
      ((hs.trans hf.symm).le))

theorem L_roots_count : (L.filter fun x => x ^ 128 = 1).card = 128 := by
  native_decide

/-- `L` is (the) power-of-two multiplicative subgroup of order `128`:
every element is a `128`-th root of unity, and by `L_card` there are
`128` of them — so `L` is smooth in the sense of Definition 2.12. -/
theorem L_roots_of_unity : ∀ x ∈ L, x ^ 128 = 1 :=
  all_of_card_filter L_card L_roots_count

theorem fiber_one_count :
    (L.filter fun g => (L.filter fun x => x ^ 1 = g).card = 1).card = 128 := by
  native_decide

/-- Trivial fibering (`m = 1`): the identity map is one-to-one on `L`. -/
theorem fiber_one_to_one : ∀ g ∈ L, (L.filter fun x => x ^ 1 = g).card = 1 :=
  all_of_card_filter L_card fiber_one_count

theorem fiber_two_count :
    (G.filter fun g => (L.filter fun x => x ^ 2 = g).card = 2).card = 64 := by
  native_decide

/-- `ψ(x) = x²` is exactly two-to-one from `L` onto `G`. -/
theorem fiber_two_to_one : ∀ g ∈ G, (L.filter fun x => x ^ 2 = g).card = 2 :=
  all_of_card_filter G_card fiber_two_count

/-- **Headline certificate** (Corollary C.6, `m = 1`, `s = n = 128`,
`r = k = 64`): some word has at least `(128 choose 64) ≈ 2¹²⁴·²`
codewords of the rate-`1/2` code `RS[𝔽_q, L, 64]` within relative
distance `1 − 64/128 = 1/2` — one `1/n` step below the capacity radius
`δ_min = 65/128`. -/
theorem listSize_ge_central :
    ∃ f : ↥L → F,
      Nat.choose 128 64 ≤ listSize (RSCode F L 64) (1 - (64 : ℚ) / 128) f :=
  kkh_list_lower_bound L L 1 128 64 64
    (by norm_num) (by norm_num) (by norm_num [L_card]) L_card
    fiber_one_to_one (by norm_num)

/-- The same radius, written as `1/2`. -/
theorem listSize_ge_central' :
    ∃ f : ↥L → F,
      Nat.choose 128 64 ≤ listSize (RSCode F L 64) (1 / 2 : ℚ) f := by
  have h : (1 : ℚ) - (64 : ℚ) / 128 = 1 / 2 := by norm_num
  simpa [h] using listSize_ge_central

/-- The folded certificate (Corollary C.6 through `ψ(x) = x²`, `s = 64`,
`r = 32`): `(64 choose 32) ≈ 2⁶⁰·⁷` codewords at distance `1/2`,
exhibited through the order-`64` subgroup — the FRI-folding-shaped
instance, which still beats the `2⁻¹²⁸·q⁶` budget. -/
theorem listSize_ge_folded :
    ∃ f : ↥L → F,
      Nat.choose 64 32 ≤ listSize (RSCode F L 64) (1 - (32 : ℚ) / 64) f :=
  kkh_list_lower_bound L G 2 64 32 64
    (by norm_num) (by norm_num) (by norm_num [L_card]) G_card
    fiber_two_to_one (by norm_num)

/-- An explicit antipodal transversal of `G` (order `64`): the first `32`
powers `{ξ⁰, …, ξ³¹}`.  Since `ξ³² = −1`, the remaining powers are its
negation, so `P ⊔ (−P) = G`. -/
def P : Finset F := (Finset.range 32).image fun i => ξ ^ i

theorem P_inter_card : (P ∩ P.image fun x => -x).card = 0 := by native_decide

theorem P_disjoint : Disjoint P (P.image fun x => -x) :=
  Finset.disjoint_iff_inter_eq_empty.mpr (Finset.card_eq_zero.mp P_inter_card)

theorem P_union : P ∪ P.image (fun x => -x) = G := by native_decide

/-- Corollary C.7 over Koala Bear: the antipodal (zero-sum) construction
yields `(32 choose 16) = 601080390` codewords at distance `1/2`, already
under the weaker degree constraint `(r−2)·m < k`. -/
theorem listSize_ge_antipodal :
    ∃ f : ↥L → F,
      Nat.choose 32 16 ≤ listSize (RSCode F L 64) (1 - (32 : ℚ) / 64) f :=
  kkh_list_lower_bound_antipodal L G P 2 64 32 64
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num [L_card]) G_card fiber_two_to_one
    P_disjoint P_union (by norm_num)

/-- The certified list at `δ = 1/2` exceeds the grand list-decoding
challenge's budget `ε*·|𝔽| = 2⁻¹²⁸·q⁶` for the §6.4 sextic-extension
setting `𝔽 = 𝔽_{q⁶}`:

    `q⁶ < 2¹²⁸ · (128 choose 64)`,

i.e. `ε*·|𝔽| < (128 choose 64) ≤ |Λ(C, 1/2, f)|`.  Via the central
binomial bound `4ⁿ < n·(2n choose n)`, so no giant literal is needed. -/
theorem exceeds_challenge_budget : q ^ 6 < 2 ^ 128 * Nat.choose 128 64 := by
  have h := Nat.four_pow_lt_mul_centralBinom 64 (by norm_num)
  have hc : Nat.centralBinom 64 = Nat.choose 128 64 := by
    unfold Nat.centralBinom
    norm_num
  rw [hc] at h
  -- `h : 4 ^ 64 < 64 * (128 choose 64)`
  have key : 64 * q ^ 6 ≤ 2 ^ 128 * 4 ^ 64 := by norm_num
  have step : 2 ^ 128 * 4 ^ 64 < 2 ^ 128 * (64 * Nat.choose 128 64) := by
    have h2 : (0 : ℕ) < 2 ^ 128 := by positivity
    exact mul_lt_mul_of_pos_left h h2
  have chain : 64 * q ^ 6 < 64 * (2 ^ 128 * Nat.choose 128 64) := by
    calc 64 * q ^ 6 ≤ 2 ^ 128 * 4 ^ 64 := key
      _ < 2 ^ 128 * (64 * Nat.choose 128 64) := step
      _ = 64 * (2 ^ 128 * Nat.choose 128 64) := by ring
  exact Nat.lt_of_mul_lt_mul_left chain

/-- Even the folded `(64 choose 32)` list exceeds the `2⁻¹²⁸·q⁶` budget
(`≈ 2⁶⁰·⁷` vs `≈ 2⁵⁷·⁹`). -/
theorem folded_exceeds_challenge_budget :
    q ^ 6 < 2 ^ 128 * Nat.choose 64 32 := by
  have h := Nat.four_pow_lt_mul_centralBinom 32 (by norm_num)
  have hc : Nat.centralBinom 32 = Nat.choose 64 32 := by
    unfold Nat.centralBinom
    norm_num
  rw [hc] at h
  have key : 32 * q ^ 6 ≤ 2 ^ 128 * 4 ^ 32 := by norm_num
  have step : 2 ^ 128 * 4 ^ 32 < 2 ^ 128 * (32 * Nat.choose 64 32) := by
    have h2 : (0 : ℕ) < 2 ^ 128 := by positivity
    exact mul_lt_mul_of_pos_left h h2
  have chain : 32 * q ^ 6 < 32 * (2 ^ 128 * Nat.choose 64 32) := by
    calc 32 * q ^ 6 ≤ 2 ^ 128 * 4 ^ 32 := key
      _ < 2 ^ 128 * (32 * Nat.choose 64 32) := step
      _ = 32 * (2 ^ 128 * Nat.choose 64 32) := by ring
  exact Nat.lt_of_mul_lt_mul_left chain

/-- The attack distance `δ = 1/2` is strictly above the Johnson radius
`J(δ_min) = 1 − √(1 − δ_min)` of `RS[𝔽_q, L, 64]`, whose minimum distance
is `δ_min = (n − k + 1)/n = 65/128`: the blowup lives strictly inside the
prize gap. -/
theorem johnson_lt_delta : 1 - Real.sqrt (63 / 128) < 1 / 2 := by
  have h0 : (0 : ℝ) ≤ 63 / 128 := by norm_num
  have h1 : Real.sqrt (63 / 128) ^ 2 = 63 / 128 := Real.sq_sqrt h0
  nlinarith [Real.sqrt_nonneg (63 / 128 : ℝ), h1]

end Proxigap.KoalaBear
