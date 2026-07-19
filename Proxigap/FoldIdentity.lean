/-
Proxigap: the fold identity — the `z = 0` fiber is recursive.

`notes/zero_fiber_recursion.md` (2026-07-20) proves that the fiber over `z = 0`
decomposes exactly by `μ_s`-stabiliser, each stratum being *the same problem one
fold down*:

> Let `M ⊆ μ_s` with `stab(M) = μ_e`.  Write `M = ⊔_l b_l μ_e`, `c_l = b_l^e`.
> Then `p_i(M) = 0` whenever `e ∤ i`, and `p_{et}(M) = e·∑_l c_l^t`.

This file formalises that identity.  Both clauses come from one factorisation —
`∑_{x∈M} x^i = (∑_l b_l^i)·(∑_{u∈μ_e} u^i)` — with the second factor being `e`
or `0` according as `e ∣ i`.

**Why this and not another vanishing module.**  `Proxigap/Condensate.lean`
(rescaling-invariance) and `Proxigap/CosetVanishing.lean` (per-coset geometric
series) each prove the `e ∤ i` clause alone, by different routes; that
duplication is recorded in `SESSION_2026-07-19_FINDINGS.md` §17.3.  The fold
identity **subsumes both** — they are `fold_powerSum_of_not_dvd` below — and adds
the clause they lack, `p_{et} = e·∑ c_l^t`, which is what makes the fiber
recursive.  This file therefore *reuses* `CosetVanishing` rather than re-deriving
it a third time.

**Scope.**  This is an identity about power sums, valid in any field.  It is
**not** a statement about `X(0)` over `𝔽_p` being equal to the condensate — that
is open and false in general (`condensate_measurement.md` §8 #8).  What the
identity gives is the structural half: the stratification, and hence the lower
bound.

**Status.**  Builds; zero `sorry`.
-/
import Proxigap.CosetVanishing

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- **The `μ_e` power sum.**  `∑_{j<e} (ζ^j)^i` is `e` when `e ∣ i` and `0`
otherwise — the whole content of the fold. -/
theorem sum_pow_rootsOfUnity {ζ : F} {e i : ℕ} (hζ : IsPrimitiveRoot ζ e)
    (he : 0 < e) :
    ∑ j ∈ range e, (ζ ^ j) ^ i = if e ∣ i then (e : F) else 0 := by
  by_cases hdvd : e ∣ i
  · rw [if_pos hdvd]
    obtain ⟨t, rfl⟩ := hdvd
    have hone : ∀ j ∈ range e, (ζ ^ j) ^ (e * t) = 1 := by
      intro j _
      rw [← pow_mul]
      exact (hζ.pow_eq_one_iff_dvd _).mpr ⟨j * t, by ring⟩
    rw [Finset.sum_congr rfl hone, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      mul_one]
  · rw [if_neg hdvd]
    have := powerSum_coset_eq_zero (c := (1 : F)) hζ he hdvd
    simpa using this

/-- **The coset factorisation.**  If `M` is the disjoint union `⊔_{b ∈ B} b·H`,
its power sums factor. -/
theorem powerSum_cosetDecomp {B H M : Finset F}
    (hM : M = (B ×ˢ H).image (fun p => p.1 * p.2))
    (hinj : ∀ p ∈ B ×ˢ H, ∀ q ∈ B ×ˢ H,
      (fun p : F × F => p.1 * p.2) p = (fun p : F × F => p.1 * p.2) q → p = q)
    (i : ℕ) :
    ∑ x ∈ M, x ^ i = (∑ b ∈ B, b ^ i) * (∑ u ∈ H, u ^ i) := by
  rw [hM, Finset.sum_image hinj, Finset.sum_product, Finset.sum_mul_sum]
  exact Finset.sum_congr rfl (fun b _ => Finset.sum_congr rfl (fun u _ => mul_pow b u i))

/-! ### The two clauses -/

variable {ζ : F} {e : ℕ} {B M : Finset F}

/-- **Clause 1: automatic vanishing.**  `e ∤ i ⟹ p_i(M) = 0`.  This is what
`Condensate` and `CosetVanishing` each prove separately. -/
theorem fold_powerSum_of_not_dvd (hζ : IsPrimitiveRoot ζ e) (he : 0 < e)
    (hM : M = (B ×ˢ (range e).image (fun j => ζ ^ j)).image (fun p => p.1 * p.2))
    (hinj : ∀ p ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      ∀ q ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      (fun p : F × F => p.1 * p.2) p = (fun p : F × F => p.1 * p.2) q → p = q)
    {i : ℕ} (hdvd : ¬ e ∣ i) :
    ∑ x ∈ M, x ^ i = 0 := by
  rw [powerSum_cosetDecomp hM hinj i]
  have hH : ∑ u ∈ (range e).image (fun j => ζ ^ j), u ^ i = 0 := by
    rw [Finset.sum_image (fun a _ b _ hab => hζ.pow_inj (mem_range.mp ‹_›)
      (mem_range.mp ‹_›) hab)]
    rw [sum_pow_rootsOfUnity hζ he, if_neg hdvd]
  rw [hH, mul_zero]

/-- **Clause 2: the fold.**  `p_{et}(M) = e·∑_b (b^e)^t` — the clause that makes
the fiber recursive, and the one neither existing module has. -/
theorem fold_powerSum_dvd (hζ : IsPrimitiveRoot ζ e) (he : 0 < e)
    (hM : M = (B ×ˢ (range e).image (fun j => ζ ^ j)).image (fun p => p.1 * p.2))
    (hinj : ∀ p ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      ∀ q ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      (fun p : F × F => p.1 * p.2) p = (fun p : F × F => p.1 * p.2) q → p = q)
    (t : ℕ) :
    ∑ x ∈ M, x ^ (e * t) = (e : F) * ∑ b ∈ B, (b ^ e) ^ t := by
  rw [powerSum_cosetDecomp hM hinj (e * t)]
  have hH : ∑ u ∈ (range e).image (fun j => ζ ^ j), u ^ (e * t) = (e : F) := by
    rw [Finset.sum_image (fun a _ b _ hab => hζ.pow_inj (mem_range.mp ‹_›)
      (mem_range.mp ‹_›) hab)]
    rw [sum_pow_rootsOfUnity hζ he, if_pos ⟨t, rfl⟩]
  rw [hH, mul_comm]
  congr 1
  exact Finset.sum_congr rfl (fun b _ => by rw [← pow_mul])

/-! ### The recursion

`e ∣ s ∣ p − 1`, so `e` is invertible in `𝔽_p`.  That is what turns the fold
identity into an *equivalence of problems*: the `w` conditions on `M` collapse to
`⌊w/e⌋` conditions on `{c_l}`, which is the same problem for `(s/e, j/e, ⌊w/e⌋)`.
This is the step `notes/zero_fiber_recursion.md` uses and the reason the fiber is
recursive rather than merely stratified. -/

/-- With `e` invertible, a single folded condition is equivalent to its
unfolded counterpart. -/
theorem fold_condition_iff (hζ : IsPrimitiveRoot ζ e) (he : 0 < e)
    (hM : M = (B ×ˢ (range e).image (fun j => ζ ^ j)).image (fun p => p.1 * p.2))
    (hinj : ∀ p ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      ∀ q ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      (fun p : F × F => p.1 * p.2) p = (fun p : F × F => p.1 * p.2) q → p = q)
    (hchar : (e : F) ≠ 0) (t : ℕ) :
    ∑ x ∈ M, x ^ (e * t) = 0 ↔ ∑ b ∈ B, (b ^ e) ^ t = 0 := by
  rw [fold_powerSum_dvd hζ he hM hinj t, mul_eq_zero]
  simp [hchar]

/-- **The fold, as an equivalence of problems.**  `M` satisfies `p_1 = … = p_w =
0` iff its folded labels `{b^e}` satisfy `p_1 = … = p_{⌊w/e⌋} = 0`.

The `w − ⌊w/e⌋` conditions that disappear are exactly the `e ∤ i` ones, which
hold automatically by clause 1 — that is the sense in which a `μ_e`-invariant `M`
is *partially structured*: `⌊w/e⌋` genuine conditions instead of `w`. -/
theorem fold_conditions_iff (hζ : IsPrimitiveRoot ζ e) (he : 0 < e)
    (hM : M = (B ×ˢ (range e).image (fun j => ζ ^ j)).image (fun p => p.1 * p.2))
    (hinj : ∀ p ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      ∀ q ∈ B ×ˢ (range e).image (fun j => ζ ^ j),
      (fun p : F × F => p.1 * p.2) p = (fun p : F × F => p.1 * p.2) q → p = q)
    (hchar : (e : F) ≠ 0) (w : ℕ) :
    (∀ i, 1 ≤ i → i ≤ w → ∑ x ∈ M, x ^ i = 0)
      ↔ (∀ t, 1 ≤ t → t ≤ w / e → ∑ b ∈ B, (b ^ e) ^ t = 0) := by
  constructor
  · intro hall t ht htw
    rw [← fold_condition_iff hζ he hM hinj hchar t]
    refine hall (e * t) (Nat.one_le_iff_ne_zero.mpr ?_) ?_
    · exact Nat.mul_ne_zero he.ne' (Nat.one_le_iff_ne_zero.mp ht)
    · calc e * t = t * e := Nat.mul_comm _ _
        _ ≤ (w / e) * e := Nat.mul_le_mul_right e htw
        _ ≤ w := Nat.div_mul_le_self w e
  · intro hall i hi hiw
    by_cases hdvd : e ∣ i
    · obtain ⟨t, rfl⟩ := hdvd
      rw [fold_condition_iff hζ he hM hinj hchar t]
      refine hall t (Nat.one_le_iff_ne_zero.mpr ?_) ?_
      · rintro rfl; simp at hi
      · exact (Nat.le_div_iff_mul_le he).mpr (by rw [Nat.mul_comm t e]; exact hiw)
    · exact fold_powerSum_of_not_dvd hζ he hM hinj hdvd

/-! ### What this does and does not give

**Gives.**  The stratification of `notes/zero_fiber_recursion.md`: a
`μ_e`-invariant `M` lies in the fiber over `0` for `(s, j, w)` exactly when its
folded labels lie in the fiber for `(s/e, j/e, ⌊w/e⌋)`.  Combined with
`CondensateCount.card_saturated` (the subsets-to-labels bijection) this is the
`X(0) = ∑_{e ∣ gcd(j,s)} T(s/e, j/e, ⌊w/e⌋)` decomposition, and it re-derives the
condensate lower bound structurally — the condensate is the `⌊w/e⌋ = 0` part,
where the folded problem has *no* conditions.

**Does not give.**  Equality of `X(0)` with the condensate over `𝔽_p`.  That is
open and false in general; see `condensate_measurement.md` §8 #8 and the
`(32,6,2)` counterexample.  Nothing here bounds the `e ≤ w` strata — the gas,
pure (`e = 1`) or partially structured (`1 < e ≤ w`) — which is where the
difficulty lives. -/

end Proxigap
