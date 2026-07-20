/-
Proxigap: char-0 vacuity of the `R_3` excess on the 2-power (prize) domain.

`notes/thmL_N0_computation.md` proves computationally that the fixed 4-fold
`V = {∑ a_i = ∑ b_i, ∑ a_i² = ∑ b_i²} ⊂ 𝔾_m^6` has NO isolated torsion points, and
that its only non-diagonal torsion locus is the ζ₃-triple coset — which requires `3 ∣ n`.
Hence on the prize domain `n = 2^v` (`3 ∤ 2^v`), the char-0 excess is **exactly 0**.

This module formalizes that 2-power vacuity for triples (`κ = 3`).  Represent the two
triples by their multiplicity vectors `cA, cB : ℕ → ℤ` (each a nonnegative, range-bounded
vector of total mass 3).  Agreement in the first two power sums
`∑_k c_k ζ^k` (= `∑ a_i`) and `∑_k c_k ζ^{2k}` (= `∑ a_i²`) forces `cA = cB`.

Proof route (no Conway–Jones, as identified in the note): the multiplicity difference
`d = cA − cB` gives two vanishing sums of `2^{v+2}`-th roots of unity; the banked
2-power lemma `Converse.vanishing_iff` applied to the linear sum gives period `2^{v+1}`,
and applied to the squared sum (whose frequencies live in `μ_{2^{v+1}}` via `ζ ↦ ζ²`)
gives period `2^v`.  Together `d` is constant on the 4-orbits `{r, r+2^v, r+2·2^v, r+3·2^v}`,
and per orbit `4·d_r = (∑ cA over orbit) − (∑ cB over orbit) ∈ [−3, 3]` forces `d_r = 0`.

Standard axioms.  Targeted imports (this repo OOMs on `import Mathlib`); reuses
`Proxigap.ConverseBase`.  Not root-wired.
-/
import Proxigap.ConverseBase

namespace Proxigap

open Polynomial Finset

variable {K : Type*} [Field K] [CharZero K]

/-- **Char-0 excess vanishes on the 2-power (prize) domain.**  Two size-3 multiplicity
vectors `cA, cB` of `2^(v+2)`-th roots of unity that agree in the first two power sums
`∑ ζ^{a_i}` and `∑ ζ^{2 a_i}` are equal.  Equivalently: the 4-fold
`V = {∑a=∑b, ∑a²=∑b²}` has no off-diagonal torsion point of 2-power order — the
prize-domain char-0 excess is `0` (`notes/thmL_N0_computation.md`).  Uses only the
2-power vanishing lemma `Converse.vanishing_iff`; no Conway–Jones. -/
theorem char0_excess_vanishes {v : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 2)))
    (cA cB : ℕ → ℤ)
    (hA0 : ∀ k, 0 ≤ cA k) (hB0 : ∀ k, 0 ≤ cB k)
    (hAsupp : ∀ k, 2 ^ (v + 2) ≤ k → cA k = 0)
    (hBsupp : ∀ k, 2 ^ (v + 2) ≤ k → cB k = 0)
    (hA3 : ∑ k ∈ range (2 ^ (v + 2)), cA k = 3)
    (hB3 : ∑ k ∈ range (2 ^ (v + 2)), cB k = 3)
    (he1 : ∑ k ∈ range (2 ^ (v + 2)), (cA k : K) * ζ ^ k
         = ∑ k ∈ range (2 ^ (v + 2)), (cB k : K) * ζ ^ k)
    (he2 : ∑ k ∈ range (2 ^ (v + 2)), (cA k : K) * ζ ^ (2 * k)
         = ∑ k ∈ range (2 ^ (v + 2)), (cB k : K) * ζ ^ (2 * k)) :
    ∀ k, cA k = cB k := by
  classical
  set d : ℕ → ℤ := fun k => cA k - cB k with hd_def
  -- both power-sum differences vanish
  have hd1 : ∑ k ∈ range (2 ^ (v + 2)), (d k : K) * ζ ^ k = 0 := by
    have hstep : ∀ k, (d k : K) * ζ ^ k
        = (cA k : K) * ζ ^ k - (cB k : K) * ζ ^ k := by
      intro k; simp only [hd_def]; push_cast; ring
    simp_rw [hstep, Finset.sum_sub_distrib, he1, sub_self]
  have hd2 : ∑ k ∈ range (2 ^ (v + 2)), (d k : K) * ζ ^ (2 * k) = 0 := by
    have hstep : ∀ k, (d k : K) * ζ ^ (2 * k)
        = (cA k : K) * ζ ^ (2 * k) - (cB k : K) * ζ ^ (2 * k) := by
      intro k; simp only [hd_def]; push_cast; ring
    simp_rw [hstep, Finset.sum_sub_distrib, he2, sub_self]
  -- App 1 of `vanishing_iff`: the linear sum ⇒ period `2^(v+1)`
  have dA : ∀ k < 2 ^ (v + 1), d k = d (k + 2 ^ (v + 1)) :=
    (Proxigap.Converse.vanishing_iff (v := v + 1) hζ d).mp hd1
  -- `ζ^2` is a primitive `2^(v+1)`-th root
  have hζ2 : IsPrimitiveRoot (ζ ^ 2) (2 ^ (v + 1)) :=
    hζ.pow (by positivity) (by rw [pow_succ]; ring)
  -- rewrite the squared sum in `(ζ^2)^k` form
  have hd2p : ∑ k ∈ range (2 ^ (v + 2)), (d k : K) * (ζ ^ 2) ^ k = 0 := by
    have hstep : ∀ k, (d k : K) * (ζ ^ 2) ^ k = (d k : K) * ζ ^ (2 * k) := by
      intro k; rw [pow_mul]
    simp_rw [hstep]; exact hd2
  -- fold `range (2^(v+2))` onto `range (2^(v+1))` using `(ζ^2)^(2^(v+1)) = 1` and period `2^(v+1)`
  have hz1 : (ζ ^ 2) ^ (2 ^ (v + 1)) = 1 := by
    rw [← pow_mul]
    have h : 2 * 2 ^ (v + 1) = 2 ^ (v + 2) := by rw [pow_succ]; ring
    rw [h, hζ.pow_eq_one]
  have hfold : ∑ k ∈ range (2 ^ (v + 2)), (d k : K) * (ζ ^ 2) ^ k
      = (2 : K) * ∑ k ∈ range (2 ^ (v + 1)), (d k : K) * (ζ ^ 2) ^ k := by
    have h2m : (2 : ℕ) ^ (v + 2) = 2 ^ (v + 1) + 2 ^ (v + 1) := by ring
    rw [h2m, Finset.sum_range_add]
    have hhalf : ∑ k ∈ range (2 ^ (v + 1)),
          (d (2 ^ (v + 1) + k) : K) * (ζ ^ 2) ^ (2 ^ (v + 1) + k)
        = ∑ k ∈ range (2 ^ (v + 1)), (d k : K) * (ζ ^ 2) ^ k := by
      apply Finset.sum_congr rfl
      intro k hk
      have hk' := mem_range.mp hk
      have hz : (ζ ^ 2) ^ (2 ^ (v + 1) + k) = (ζ ^ 2) ^ k := by
        rw [pow_add, hz1, one_mul]
      have hdk : d (2 ^ (v + 1) + k) = d k := by
        rw [add_comm]; exact (dA k hk').symm
      rw [hz, hdk]
    rw [hhalf, two_mul]
  have h2S : (2 : K) * ∑ k ∈ range (2 ^ (v + 1)), (d k : K) * (ζ ^ 2) ^ k = 0 := by
    rw [← hfold]; exact hd2p
  have hS : ∑ k ∈ range (2 ^ (v + 1)), (d k : K) * (ζ ^ 2) ^ k = 0 :=
    (mul_eq_zero.mp h2S).resolve_left two_ne_zero
  -- App 2 of `vanishing_iff`: the squared sum ⇒ period `2^v`
  have dB : ∀ k < 2 ^ v, d k = d (k + 2 ^ v) :=
    (Proxigap.Converse.vanishing_iff (v := v) hζ2 d).mp hS
  -- combinatorial finish
  set m : ℕ := 2 ^ v with hm
  have hmpos : 0 < m := by positivity
  have hm1 : (2 : ℕ) ^ (v + 1) = 2 * m := by rw [hm, pow_succ]; ring
  have hm2 : (2 : ℕ) ^ (v + 2) = 4 * m := by rw [hm, pow_succ, pow_succ]; ring
  -- `d` is constant on each 4-orbit `{r, r+m, r+2m, r+3m}` (`r < m`)
  have orbit_eq : ∀ r, r < m → ∀ j, j < 4 → d (r + j * m) = d r := by
    intro r hr j hj
    interval_cases j
    · simp
    · simp only [one_mul]; exact (dB r hr).symm
    · have hlt : r < 2 ^ (v + 1) := by rw [hm1]; omega
      have h := dA r hlt; rw [hm1] at h; rw [h]
    · have hlt : r + m < 2 ^ (v + 1) := by rw [hm1]; omega
      have hA := dA (r + m) hlt; rw [hm1] at hA
      have hB := dB r hr
      rw [show r + 3 * m = r + m + 2 * m by ring, ← hA, ← hB]
  -- per orbit: `4 d_r = (∑ cA over orbit) − (∑ cB over orbit) ∈ [−3,3]` ⇒ `d_r = 0`
  have hd0small : ∀ r, r < m → d r = 0 := by
    intro r hr
    have o1 := orbit_eq r hr 1 (by omega)
    have o2 := orbit_eq r hr 2 (by omega)
    have o3 := orbit_eq r hr 3 (by omega)
    simp only [one_mul] at o1
    have hsub : ({r, r + m, r + 2 * m, r + 3 * m} : Finset ℕ) ⊆ range (2 ^ (v + 2)) := by
      intro i hi
      simp only [Finset.mem_insert, Finset.mem_singleton] at hi
      rw [mem_range, hm2]; rcases hi with h | h | h | h <;> omega
    have hdist : r ∉ ({r + m, r + 2 * m, r + 3 * m} : Finset ℕ) ∧
        r + m ∉ ({r + 2 * m, r + 3 * m} : Finset ℕ) ∧
        r + 2 * m ∉ ({r + 3 * m} : Finset ℕ) := by
      refine ⟨?_, ?_, ?_⟩ <;>
        simp only [Finset.mem_insert, Finset.mem_singleton] <;> omega
    have hexpandA : ∑ i ∈ ({r, r + m, r + 2 * m, r + 3 * m} : Finset ℕ), cA i
        = cA r + cA (r + m) + cA (r + 2 * m) + cA (r + 3 * m) := by
      rw [Finset.sum_insert hdist.1, Finset.sum_insert hdist.2.1,
          Finset.sum_insert hdist.2.2, Finset.sum_singleton]; ring
    have hexpandB : ∑ i ∈ ({r, r + m, r + 2 * m, r + 3 * m} : Finset ℕ), cB i
        = cB r + cB (r + m) + cB (r + 2 * m) + cB (r + 3 * m) := by
      rw [Finset.sum_insert hdist.1, Finset.sum_insert hdist.2.1,
          Finset.sum_insert hdist.2.2, Finset.sum_singleton]; ring
    have hAle : cA r + cA (r + m) + cA (r + 2 * m) + cA (r + 3 * m) ≤ 3 := by
      rw [← hexpandA, ← hA3]
      exact Finset.sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => hA0 i)
    have hBle : cB r + cB (r + m) + cB (r + 2 * m) + cB (r + 3 * m) ≤ 3 := by
      rw [← hexpandB, ← hB3]
      exact Finset.sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => hB0 i)
    have hA0' := hA0 r; have hA1' := hA0 (r + m)
    have hA2' := hA0 (r + 2 * m); have hA3' := hA0 (r + 3 * m)
    have hB0' := hB0 r; have hB1' := hB0 (r + m)
    have hB2' := hB0 (r + 2 * m); have hB3' := hB0 (r + 3 * m)
    -- goal `d r = 0`; unfold so `omega` links `d r` to `cA r - cB r`
    simp only [hd_def]
    -- `4 (cA r − cB r) = (∑ cA over orbit) − (∑ cB over orbit)` (orbit values all equal `d r`)
    have hkey : 4 * (cA r - cB r)
        = (cA r + cA (r + m) + cA (r + 2 * m) + cA (r + 3 * m))
        - (cB r + cB (r + m) + cB (r + 2 * m) + cB (r + 3 * m)) := by
      have hsum : d r + d (r + m) + d (r + 2 * m) + d (r + 3 * m) = 4 * d r := by
        rw [o1, o2, o3]; ring
      simp only [hd_def] at hsum
      omega
    omega
  -- extend to all `k` via residues mod `m`
  have hd0 : ∀ k, d k = 0 := by
    intro k
    by_cases hk : k < 2 ^ (v + 2)
    · have hr : k % m < m := Nat.mod_lt k hmpos
      have hj : k / m < 4 := by
        rw [Nat.div_lt_iff_lt_mul hmpos]; rw [hm2] at hk; omega
      have hdm := Nat.div_add_mod k m
      have hkeq : k = k % m + k / m * m := by rw [Nat.mul_comm]; omega
      have := orbit_eq (k % m) hr (k / m) hj
      rw [hkeq, this]
      exact hd0small (k % m) hr
    · simp only [hd_def]
      rw [hAsupp k (by omega), hBsupp k (by omega)]; ring
  intro k
  have hk := hd0 k
  simp only [hd_def] at hk
  omega

end Proxigap
