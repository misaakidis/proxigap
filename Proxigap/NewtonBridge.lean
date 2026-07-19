/-
Proxigap: discharging the `newton_majorization` recursion hypothesis from
mathlib's Newton identities — the "future work" gap named in `Majorization.lean`.

`Majorization.lean` proves the abstract majorant core: any real sequence `M`
with `M 0 ≤ 1` obeying `m·M m ≤ β·∑_{j<m} M j` is bounded by `binom(β+m-1, m)`.
It takes the recursion inequality (`hrec`) as a hypothesis.  Here we DISCHARGE
`hrec` for the actual elementary symmetric functions of concrete points, via
`MvPolynomial.mul_esymm_eq_sum` (Newton's identity, Weil-side β on the power
sums), yielding the end-to-end analytic bound of `majorization.md`:

  `esymm_norm_le_major` :  if the evaluated power sums satisfy
  `‖∑_a (f a)^i‖ ≤ β` for every `i ≥ 1`, then the `m`-th evaluated elementary
  symmetric function obeys `‖e_m(f)‖ ≤ major β m = binom(β+m-1, m)`.

Applied with `f a = z_a` the unit-circle points of `majorization.md §reduction`
and `β = w√p` (Weil), this is `|Ŝ(ξ)| = |e_m| ≤ binom(w√p+m-1, m)` — the
prize-half bound, now with the Newton-identity step machine-checked rather than
on paper.  The Weil bound `β ≤ w√p` itself is the remaining documented input.

Narrow-import module (`Majorization` + mathlib Newton identities + ℂ), per the
targeted-import build discipline; root-wired via `Proxigap.lean`.

Distinct from `Proxigap.PowerSumRigidity`, which also evaluates
`mul_esymm_eq_sum` at concrete points but for the opposite purpose: there the
identity is *inverted* (divide by `k`, needing `1,…,w` invertible) to prove
exact rigidity `p₁..p_w ⟹ e₁..e_w ⟹ equal multisets`.  Here it is only
*estimated* (triangle inequality, no division, no characteristic hypothesis) to
feed a quantitative majorant.  The only shared content is the one-line
`aeval_psum` helper, deliberately duplicated to keep the Vieta imports out of
this file's dependency cone.
-/
import Proxigap.Majorization
import Mathlib.RingTheory.MvPolynomial.Symmetric.NewtonIdentities
import Mathlib.Analysis.SpecialFunctions.Complex.Circle

namespace Proxigap

open Finset MvPolynomial

variable {σ : Type*} [Fintype σ]

/-- **Newton-identity discharge of `hrec`.**  For concrete points `f : σ → ℂ`,
the evaluated elementary symmetric functions `E j := ‖(aeval f) (esymm σ ℂ j)‖`
satisfy the Newton recursion inequality driving `newton_majorization`, provided
the evaluated power sums are bounded: `‖(aeval f) (psum σ ℂ i)‖ ≤ β` for `i ≥ 1`.
Hence `‖(aeval f) (esymm σ ℂ m)‖ ≤ major β m = binom(β+m-1, m)`. -/
theorem esymm_norm_le_major (f : σ → ℂ) {β : ℝ} (hβ : 0 ≤ β)
    (hP : ∀ i : ℕ, 1 ≤ i → ‖(aeval f) (psum σ ℂ i)‖ ≤ β) (m : ℕ) :
    ‖(aeval f) (esymm σ ℂ m)‖ ≤ major β m := by
  classical
  refine newton_majorization hβ (M := fun j => ‖(aeval f) (esymm σ ℂ j)‖) ?_ ?_ m
  · -- base: ‖e₀‖ = ‖1‖ = 1 ≤ 1
    rw [esymm_zero, map_one, norm_one]
  · -- recursion: k·‖e_k‖ ≤ β·∑_{j<k} ‖e_j‖
    intro k _
    -- Newton's identity in ℂ, obtained by evaluating the MvPolynomial identity
    have key : (k : ℂ) * (aeval f) (esymm σ ℂ k)
        = (-1 : ℂ) ^ (k + 1) * ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            (-1 : ℂ) ^ a.1 * (aeval f) (esymm σ ℂ a.1) * (aeval f) (psum σ ℂ a.2) := by
      have h := congrArg (fun p => (aeval f) p) (mul_esymm_eq_sum σ ℂ k)
      simpa only [map_mul, map_natCast, map_pow, map_neg, map_one, map_sum] using h
    -- reindex the filtered antidiagonal by its first coordinate onto range k
    have hinj : ∀ x ∈ (antidiagonal k).filter (fun a => a.1 < k),
        ∀ y ∈ (antidiagonal k).filter (fun a => a.1 < k), x.1 = y.1 → x = y := by
      intro x hx y hy hxy
      simp only [mem_filter, Finset.mem_antidiagonal] at hx hy
      apply Prod.ext hxy
      omega
    have himg : ((antidiagonal k).filter (fun a => a.1 < k)).image (fun a => a.1)
        = range k := by
      ext j
      simp only [mem_image, mem_filter, Finset.mem_antidiagonal, mem_range]
      constructor
      · rintro ⟨a, ⟨_, hlt⟩, rfl⟩; exact hlt
      · intro hj; exact ⟨(j, k - j), ⟨by omega, hj⟩, rfl⟩
    have reindex : ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
          ‖(aeval f) (esymm σ ℂ a.1)‖
        = ∑ j ∈ range k, ‖(aeval f) (esymm σ ℂ j)‖ := by
      rw [← himg, Finset.sum_image hinj]
    -- the norm chain
    calc (k : ℝ) * ‖(aeval f) (esymm σ ℂ k)‖
        = ‖(k : ℂ) * (aeval f) (esymm σ ℂ k)‖ := by
          rw [norm_mul, Complex.norm_natCast]
      _ = ‖(-1 : ℂ) ^ (k + 1) * ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            (-1 : ℂ) ^ a.1 * (aeval f) (esymm σ ℂ a.1) * (aeval f) (psum σ ℂ a.2)‖ := by
          rw [key]
      _ = ‖∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            (-1 : ℂ) ^ a.1 * (aeval f) (esymm σ ℂ a.1) * (aeval f) (psum σ ℂ a.2)‖ := by
          rw [norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul]
      _ ≤ ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            ‖(-1 : ℂ) ^ a.1 * (aeval f) (esymm σ ℂ a.1) * (aeval f) (psum σ ℂ a.2)‖ :=
          norm_sum_le _ _
      _ = ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            ‖(aeval f) (esymm σ ℂ a.1)‖ * ‖(aeval f) (psum σ ℂ a.2)‖ := by
          refine Finset.sum_congr rfl (fun a _ => ?_)
          rw [norm_mul, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul]
      _ ≤ ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            ‖(aeval f) (esymm σ ℂ a.1)‖ * β := by
          refine Finset.sum_le_sum (fun a ha => ?_)
          refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
          have h2 : 1 ≤ a.2 := by
            simp only [mem_filter, Finset.mem_antidiagonal] at ha
            omega
          exact hP a.2 h2
      _ = β * ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            ‖(aeval f) (esymm σ ℂ a.1)‖ := by
          rw [← Finset.sum_mul, mul_comm]
      _ = β * ∑ j ∈ range k, ‖(aeval f) (esymm σ ℂ j)‖ := by rw [reindex]

/-- Evaluating the `MvPolynomial` power sum at concrete points is the concrete
power sum `∑_a (f a)^i`. -/
theorem aeval_psum (f : σ → ℂ) (i : ℕ) :
    (aeval f) (psum σ ℂ i) = ∑ a, (f a) ^ i := by
  simp only [MvPolynomial.psum, map_sum, map_pow, aeval_X]

/-- **Newton majorization for a point family** (the `majorization.md` form).
For `z_a = f a`, `a ∈ σ`, the elementary symmetric function
`e_m(z) = (Multiset.map f univ.val).esymm m` obeys `‖e_m(z)‖ ≤ binom(β+m-1, m)`
whenever the concrete power sums `p_i(z) = ∑_a z_a^i` satisfy `‖p_i(z)‖ ≤ β` for
every `i ≥ 1`.  This is `esymm_norm_le_major` with both sides read as honest
symmetric functions of the points `z_a` — the statement of `majorization.md`'s
Lemma, now machine-checked (Weil bound `β ≤ w√p` still the documented input). -/
theorem esymm_norm_le_major_family (f : σ → ℂ) {β : ℝ} (hβ : 0 ≤ β)
    (hP : ∀ i : ℕ, 1 ≤ i → ‖∑ a, (f a) ^ i‖ ≤ β) (m : ℕ) :
    ‖(Multiset.map f univ.val).esymm m‖ ≤ major β m := by
  rw [← aeval_esymm_eq_multiset_esymm σ ℂ m f]
  refine esymm_norm_le_major f hβ (fun i hi => ?_) m
  rw [aeval_psum]
  exact hP i hi

/-- **Bound on the list-challenge Fourier coefficient `Ŝ(ξ)`** (the
`majorization.md` reduction).  `Ŝ(ξ) = ∑_{|M|=m} ∏_{a∈M} z_a` — the exponential
sum over `m`-subsets, which factors to this product form once
`ψ(ξ·E_w(M)) = ∏_{a∈M} z_a` with `z_a = ψ(φ(a))` (the documented pointwise step)
— is exactly the `m`-th elementary symmetric function of the points (mathlib's
`Finset.esymm_map_val`: `esymm = ∑_{t ∈ powersetCard m} ∏ z`).  Hence, whenever
the element-level subgroup power sums `p_i = ∑_a z_a^i` obey `‖p_i‖ ≤ β`
(`i ≥ 1`; the Weil bound `β ≤ w√p` is the remaining analytic input),

  `‖Ŝ(ξ)‖ = ‖∑_{|M|=m} ∏_{a∈M} z_a‖ ≤ binom(β+m-1, m)`.

Feeding `β ≤ w√p` and Fourier inversion `X_z ≤ A + max_{ξ≠0}‖Ŝ(ξ)‖` (documented,
not in Lean) gives the prize-half `Λ_max ≤ A + binom(w√p+m-1, m)`. -/
theorem powersetCard_prod_norm_le_major (z : σ → ℂ) {β : ℝ} (hβ : 0 ≤ β)
    (hP : ∀ i : ℕ, 1 ≤ i → ‖∑ a, (z a) ^ i‖ ≤ β) (m : ℕ) :
    ‖∑ t ∈ (univ : Finset σ).powersetCard m, ∏ a ∈ t, z a‖ ≤ major β m := by
  rw [← Finset.esymm_map_val z univ m]
  exact esymm_norm_le_major_family z hβ hP m

end Proxigap
