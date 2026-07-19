/-
Proxigap: the condensate half of the two-fluid split.

`condensate_measurement.md` §1-2 pins the fiber of `E_w` over `z = 0` to an
exact, `p`-independent count, and §7.2 names its mechanism as a Lean target:

> the statement "μ_d-coset unions with `d > w` have `E_w = 0`" is elementary
> (a geometric-series identity per coset), and would machine-check the
> condensate half of the two-fluid split.

That is this file.  The content is one line of algebra — for a `d`-th root of
unity `ζ` and any `i` not divisible by `d`,

    ∑_{j < d} (c·ζ^j)^i  =  c^i · ∑_{j < d} (ζ^i)^j  =  0,

because `ζ^i ≠ 1` while `(ζ^i)^d = 1` — but it is the step that makes the
condensate count structural rather than fitted, so it is worth having checked.

Combined with Newton-Girard (`Proxigap/PowerSumRigidity.lean`), a union of
`μ_d`-cosets with `d > w` has `p_1 = … = p_w = 0` and hence `E_w = 0`: this is
the Lam-Leung/Sivek structural vanishing that `condensate_measurement.md` §2
identifies as fixing the count "with no free parameter".

**Status.**  Builds; zero `sorry`.
-/
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Tactic

namespace Proxigap

open Finset

variable {R : Type*} [CommRing R] [IsDomain R]

/-- **The per-coset geometric identity.**  If `ζ` is a primitive `d`-th root of
unity and `d ∤ i`, the `i`-th power sum over the coset `c·μ_d` vanishes. -/
theorem powerSum_coset_eq_zero {ζ c : R} {d i : ℕ} (hζ : IsPrimitiveRoot ζ d)
    (hd : 0 < d) (hdi : ¬ (d ∣ i)) :
    ∑ j ∈ range d, (c * ζ ^ j) ^ i = 0 := by
  have hne : ζ ^ i ≠ 1 := by
    intro h
    exact hdi ((IsPrimitiveRoot.pow_eq_one_iff_dvd hζ i).mp h)
  have hone : (ζ ^ i) ^ d = 1 := by
    rw [← pow_mul, Nat.mul_comm, pow_mul, hζ.pow_eq_one, one_pow]
  -- `∑_{j<d} (ζ^i)^j = 0` since `(ζ^i - 1) · ∑ = (ζ^i)^d - 1 = 0` and `ζ^i ≠ 1`
  have hgeom : ∑ j ∈ range d, (ζ ^ i) ^ j = 0 := by
    have hmul : (ζ ^ i - 1) * ∑ j ∈ range d, (ζ ^ i) ^ j = 0 := by
      rw [mul_comm, geom_sum_mul, hone, sub_self]
    rcases mul_eq_zero.mp hmul with h | h
    · exact absurd (sub_eq_zero.mp h) hne
    · exact h
  calc ∑ j ∈ range d, (c * ζ ^ j) ^ i
      = ∑ j ∈ range d, c ^ i * (ζ ^ i) ^ j := by
        refine Finset.sum_congr rfl (fun j _ => ?_)
        rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm]
    _ = c ^ i * ∑ j ∈ range d, (ζ ^ i) ^ j := by rw [Finset.mul_sum]
    _ = 0 := by rw [hgeom, mul_zero]

/-- **All low power sums of a coset vanish.**  For `1 ≤ i ≤ w < d`, `d ∤ i`
automatically, so every power sum the `E_w` test inspects vanishes on a single
`μ_d`-coset.  This is the `d > w` hypothesis doing its work. -/
theorem powerSum_coset_eq_zero_of_le {ζ c : R} {d w i : ℕ}
    (hζ : IsPrimitiveRoot ζ d) (hw : w < d) (hi : 0 < i) (hiw : i ≤ w) :
    ∑ j ∈ range d, (c * ζ ^ j) ^ i = 0 := by
  have hd : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  refine powerSum_coset_eq_zero hζ hd (fun hdvd => ?_)
  have : d ≤ i := Nat.le_of_dvd hi hdvd
  omega

/-- **A union of cosets.**  Power sums are additive over a disjoint union, so a
union of `μ_d`-cosets indexed by any finite `S` also has vanishing `i`-th power
sum for `1 ≤ i ≤ w < d`.  This is the form `condensate_measurement.md` §2 uses:
*"a union of `μ_d`-cosets has `p_i = 0` for every `i` not divisible by `d`"*. -/
theorem powerSum_cosetUnion_eq_zero {ζ : R} {d w i : ℕ} {ι : Type*}
    (S : Finset ι) (c : ι → R) (hζ : IsPrimitiveRoot ζ d)
    (hw : w < d) (hi : 0 < i) (hiw : i ≤ w) :
    ∑ t ∈ S, ∑ j ∈ range d, (c t * ζ ^ j) ^ i = 0 :=
  Finset.sum_eq_zero fun t _ => powerSum_coset_eq_zero_of_le hζ hw hi hiw

end Proxigap
