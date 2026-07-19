/-
Proxigap: the converse of half (a) — `E_w = 0` forces μ_d-invariance, on 2-power
domains.

`Condensate.lean` proves half (a) (μ_d-invariant ⟹ `E_w = 0`) and
`CondensateCount.lean` proves half (b) (there are `C(s/d, j/d)` such subsets),
together giving `X(0) ≥ C(s/d₀, j/d₀)`.  **This module supplies the converse**,
upgrading that to an equality — which `condensate_measurement.md` §1 had only
measured.

The proof (`notes/converse_condensate_2power.md`) is an induction on fold depth,
in three pieces:

* `fiber_card` — on a `μ_{2^t}`-invariant `M`, every fiber of `x ↦ x^(2^t)` is a
  full `μ_{2^t}`-coset, so has exactly `2^t` elements;
* `step` — hence `p_{2^t}(M) = 2^t · ∑_{b ∈ image} b`, so `p_{2^t} = 0` makes the
  image a set of roots of unity summing to zero; `ConverseBase.neg_mem_of_sum_eq_zero`
  makes that image stable under negation, and negation-stability downstairs is
  exactly `μ_{2^(t+1)}`-invariance upstairs;
* `tower` / `converse` — iterate along `p_1, p_2, p_4, …, p_{2^(T−1)}`.

Note only the *dyadic* power sums are used; `hsums` supplies `p_1 … p_w` and the
tower consumes the powers of two among them.  The hypothesis `2^T ≤ 2w` is the
minimality condition `2^(T−1) ≤ w` — for `d = 2^T` the least power of two
exceeding `w`, this holds, so the statement subsumes the note's.

**This is a 2-power statement and cannot be improved.**  The converse is *false*
for general `s`: it holds iff `s` is a prime power or squarefree with two primes.
At `s = 30`, `M = {ζ⁰,ζ¹,ζ¹⁰,ζ¹⁶,ζ²⁰}` is a μ₃-coset union a **disjoint**
μ₂-coset — `p₁ = 0` but `M` is invariant under no subgroup.  See the note.

Standard axioms only.  Not root-wired.
-/
import Proxigap.ConverseBase

namespace Proxigap.Converse

open Polynomial Finset

variable {K : Type*} [Field K] [CharZero K] [DecidableEq K]

section Step

variable {t u : ℕ} {ζ : K}

/-- The generator of `μ_{2^t}` inside `μ_{2^(t+u+1)}`. -/
local notation "g" => ζ ^ (2 ^ (u + 1))

/-- `g` is a primitive `2^t`-th root of unity. -/
theorem g_primitive (hζ : IsPrimitiveRoot ζ (2 ^ (t + u + 1))) :
    IsPrimitiveRoot (ζ ^ (2 ^ (u + 1))) (2 ^ t) := by
  refine hζ.pow (by positivity) ?_
  rw [← pow_add]
  ring_nf

/-- The fiber of `x ↦ x^(2^t)` through a point of a `μ_{2^t}`-invariant set is a full
`μ_{2^t}`-coset, hence has exactly `2^t` elements. -/
theorem fiber_card (hζ : IsPrimitiveRoot ζ (2 ^ (t + u + 1)))
    {M : Finset K} (hM : ∀ a ∈ M, a ^ (2 ^ (t + u + 1)) = 1)
    (hinv : ∀ a ∈ M, ζ ^ (2 ^ (u + 1)) * a ∈ M) {a₀ : K} (ha₀ : a₀ ∈ M) :
    #{a ∈ M | a ^ (2 ^ t) = a₀ ^ (2 ^ t)} = 2 ^ t := by
  have hgp := g_primitive (t := t) (u := u) hζ
  have hζ0 : ζ ≠ 0 := hζ.ne_zero (by positivity)
  have ha₀0 : a₀ ≠ 0 := by
    intro h; rw [h] at ha₀; have := hM 0 ha₀; simp at this
  have hgpow : (ζ ^ (2 ^ (u + 1))) ^ (2 ^ t) = 1 := hgp.pow_eq_one
  -- the fiber is the image of `range (2^t)` under `k ↦ g^k * a₀`
  have hset : {a ∈ M | a ^ (2 ^ t) = a₀ ^ (2 ^ t)}
      = (range (2 ^ t)).image (fun k => (ζ ^ (2 ^ (u + 1))) ^ k * a₀) := by
    ext a
    simp only [mem_filter, mem_image, mem_range]
    constructor
    · rintro ⟨haM, hpow⟩
      have hdiv : (a / a₀) ^ (2 ^ t) = 1 := by
        rw [div_pow, hpow, div_self (pow_ne_zero _ ha₀0)]
      obtain ⟨k, hk, hka⟩ := hgp.eq_pow_of_pow_eq_one hdiv
      exact ⟨k, hk, by rw [hka]; field_simp⟩
    · rintro ⟨k, hk, rfl⟩
      refine ⟨?_, ?_⟩
      · clear hk
        induction k with
        | zero => simpa using ha₀
        | succ n ih => rw [pow_succ', mul_assoc]; exact hinv _ ih
      · rw [mul_pow, ← pow_mul, mul_comm k (2 ^ t), pow_mul, hgpow, one_pow, one_mul]
  rw [hset, Finset.card_image_of_injOn, card_range]
  intro x hx y hy hxy
  have := mul_right_cancel₀ ha₀0 hxy
  exact hgp.pow_inj (mem_range.mp hx) (mem_range.mp hy) this

/-- **The induction step.**  If `M ⊆ μ_{2^(t+u+1)}` is `μ_{2^t}`-invariant and its
`2^t`-th power sum vanishes, then `M` is `μ_{2^(t+1)}`-invariant.

This is the step of `notes/converse_condensate_2power.md`: the fibers of `x ↦ x^(2^t)`
on `M` are full `μ_{2^t}`-cosets, so the power sum is `2^t` times the sum over the
image; that image is a set of `2^(u+1)`-th roots of unity summing to zero, hence
stable under negation by `neg_mem_of_sum_eq_zero`; and negation-stability downstairs
is exactly `μ_{2^(t+1)}`-invariance upstairs. -/
theorem step (hζ : IsPrimitiveRoot ζ (2 ^ (t + u + 1)))
    {M : Finset K} (hM : ∀ a ∈ M, a ^ (2 ^ (t + u + 1)) = 1)
    (hinv : ∀ a ∈ M, ζ ^ (2 ^ (u + 1)) * a ∈ M)
    (hsum : ∑ a ∈ M, a ^ (2 ^ t) = 0) :
    ∀ a ∈ M, ζ ^ (2 ^ u) * a ∈ M := by
  have hgp := g_primitive (t := t) (u := u) hζ
  set N := M.image (fun a => a ^ (2 ^ t)) with hN
  -- ζ^(2^t) is a primitive 2^(u+1)-th root, and N consists of such roots
  have hξ : IsPrimitiveRoot (ζ ^ (2 ^ t)) (2 ^ (u + 1)) := by
    refine hζ.pow (by positivity) ?_
    rw [← pow_add]; ring_nf
  have hNroot : ∀ b ∈ N, b ^ (2 ^ (u + 1)) = 1 := by
    intro b hb
    obtain ⟨a, haM, rfl⟩ := mem_image.mp hb
    rw [← pow_mul, ← pow_add]
    exact hM a haM
  -- the power sum is 2^t times the sum over N
  have hfactor : ∑ a ∈ M, a ^ (2 ^ t) = (2 ^ t : ℕ) • ∑ b ∈ N, b := by
    rw [hN, Finset.smul_sum]
    rw [Finset.sum_comp (fun b => b) (fun a => a ^ (2 ^ t))]
    refine Finset.sum_congr rfl fun b hb => ?_
    obtain ⟨a₀, ha₀, rfl⟩ := mem_image.mp hb
    rw [fiber_card hζ hM hinv ha₀]
  have hNsum : ∑ b ∈ N, b = 0 := by
    rw [hfactor] at hsum
    have h2 : ((2 ^ t : ℕ) : K) ≠ 0 := Nat.cast_ne_zero.mpr (by positivity)
    rw [nsmul_eq_mul] at hsum
    exact (mul_eq_zero.mp hsum).resolve_left h2
  have hneg := neg_mem_of_sum_eq_zero hξ hNroot hNsum
  -- transfer negation-stability downstairs back up
  intro a ha
  have hbN : a ^ (2 ^ t) ∈ N := mem_image_of_mem _ ha
  obtain ⟨a', ha'M, ha'⟩ := mem_image.mp (hneg _ hbN)
  -- (ζ^(2^u) * a)^(2^t) = -a^(2^t) = a'^(2^t)
  have hhalf : (ζ ^ (2 ^ u)) ^ (2 ^ t) = -1 := by
    have : (ζ ^ (2 ^ u)) ^ (2 ^ t) = ζ ^ (2 ^ (t + u)) := by
      rw [← pow_mul, ← pow_add]; ring_nf
    rw [this]
    exact pow_eq_neg_one (v := t + u) hζ
  have hkey : (ζ ^ (2 ^ u) * a) ^ (2 ^ t) = a' ^ (2 ^ t) := by
    rw [mul_pow, hhalf, ha', neg_one_mul]
  -- so the two differ by an element of μ_{2^t}, under which M is invariant
  have ha'0 : a' ≠ 0 := by
    intro h; rw [h] at ha'M; have := hM 0 ha'M; simp at this
  have hdiv : ((ζ ^ (2 ^ u) * a) / a') ^ (2 ^ t) = 1 := by
    rw [div_pow, hkey, div_self (pow_ne_zero _ ha'0)]
  obtain ⟨k, hk, hka⟩ := hgp.eq_pow_of_pow_eq_one hdiv
  have : ζ ^ (2 ^ u) * a = (ζ ^ (2 ^ (u + 1))) ^ k * a' := by
    rw [hka]; field_simp
  rw [this]
  clear hk hka this
  induction k with
  | zero => simpa using ha'M
  | succ n ih => rw [pow_succ', mul_assoc]; exact hinv _ ih

end Step



section Tower

/-- **The tower.**  Iterating `step`: if the power sums `p_1, p_2, p_4, …, p_{2^(T−1)}`
all vanish on `M ⊆ μ_{2^(T+u)}`, then `M` is `μ_{2^T}`-invariant. -/
theorem tower : ∀ (T u : ℕ) (ζ : K), IsPrimitiveRoot ζ (2 ^ (T + u)) →
    ∀ (M : Finset K), (∀ a ∈ M, a ^ (2 ^ (T + u)) = 1) →
    (∀ i < T, ∑ a ∈ M, a ^ (2 ^ i) = 0) →
    ∀ a ∈ M, ζ ^ (2 ^ u) * a ∈ M := by
  intro T
  induction T with
  | zero =>
      intro u ζ hζ M _ _ a ha
      rw [Nat.zero_add] at hζ
      rw [hζ.pow_eq_one, one_mul]
      exact ha
  | succ T ih =>
      intro u ζ hζ M hM hsums
      have harith : T + 1 + u = T + (u + 1) := by omega
      rw [harith] at hζ hM
      -- IH at (T, u+1) gives μ_{2^T}-invariance
      have hinv := ih (u + 1) ζ hζ M hM (fun i hi => hsums i (by omega))
      exact step hζ hM hinv (hsums T (by omega))

/-- **The converse of half (a), on 2-power domains.**  If the first `w` power sums of
`M ⊆ μ_{2^V}` vanish and `2^T > w`, then `M` is `μ_{2^T}`-invariant.

This is the theorem of `notes/converse_condensate_2power.md`.  Together with
`Condensate.lean` (half (a)) and `CondensateCount.lean` (half (b)) it makes
`X(0) = C(s/d₀, j/d₀)` an equality rather than a lower bound. -/
theorem converse {T u w : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {M : Finset K} (hM : ∀ a ∈ M, a ^ (2 ^ (T + u)) = 1)
    (hminimal : 2 ^ T ≤ 2 * w)
    (hsums : ∀ i, 1 ≤ i → i ≤ w → ∑ a ∈ M, a ^ i = 0) :
    ∀ a ∈ M, ζ ^ (2 ^ u) * a ∈ M := by
  refine tower T u ζ hζ M hM (fun i hi => hsums (2 ^ i) (Nat.one_le_two_pow) ?_)
  -- `i < T` and `2^T ≤ 2w` give `2^i ≤ w`
  have h1 : 2 ^ i * 2 ≤ 2 ^ T := by
    rw [← pow_succ]
    exact Nat.pow_le_pow_right (by omega) (by omega)
  omega

end Tower

end Proxigap.Converse
