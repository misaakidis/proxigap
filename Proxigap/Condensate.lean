/-
Proxigap: the condensate lies in the fiber over zero.

`condensate_measurement.md` §1–2 pins the structural fiber at `z = 0` to

    X(0) = C(s/d₀, j/d₀),   d₀ = least divisor of gcd(j,s) exceeding w,

measured exactly and `p`-independently (16 for `(s,j,w) = (64,4,2)` across a 35×
range in `λ`; `s/4` at `s = 16,32,64,128`).  The formula has two halves:

  (a) every `μ_d`-invariant subset with `d > w` satisfies `E_w = 0`;
  (b) there are exactly `C(s/d, j/d)` such subsets of size `j`.

**This module proves (a)** — the load-bearing identity, and the reason the
condensate sits at `z = 0` at all.  It needs no roots-of-unity machinery:

> If `M` is invariant under `x ↦ g·x`, then
> `S = ∑_{a∈M} aⁱ = ∑_{a∈M} (g·a)ⁱ = gⁱ·S`, so `(1 − gⁱ)·S = 0`, hence `S = 0`
> whenever `gⁱ ≠ 1`.

Taking `g` of order `d > w` kills every `i ≤ w` simultaneously, which is exactly
`E_w(M) = 0`.  This is the Lam–Leung/Sivek structural vanishing in the only form
the condensate count uses — a union of `μ_d`-cosets is `μ_d`-invariant, so the
theorem applies to it directly.

**(b) is not proved here.**  It is a counting bijection ("`μ_d`-invariant
`j`-subsets ↔ `(j/d)`-subsets of the `s/d` cosets") rather than an arithmetic
fact, and needs coset-space bookkeeping; it is left as the remaining piece.
Note also that the *converse* of (a) — that these are the **only** subsets with
`E_w = 0` in characteristic zero — is **not** claimed here.  It is proved on
paper in `notes/converse_condensate_2power.md` for `s = 2^v`, using only the
single-prime case of Lam–Leung (`Φ_{2^v} = X^{s/2}+1`); it is not yet formalized.

Standard axioms only.  Imports `Proxigap.Rigidity` for `Ew`; not root-wired.
-/
import Proxigap.Rigidity

namespace Proxigap.Condensate

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- **The invariance identity.**  If `M` is stable under multiplication by `g`
and `gⁱ ≠ 1`, then the `i`-th power sum over `M` vanishes.  Proof: rescaling by
`g` permutes `M`, so `S = gⁱ·S`. -/
theorem sum_pow_eq_zero_of_invariant {M : Finset F} {g : F} (hg : g ≠ 0)
    (hM : M.image (fun x => g * x) = M) {i : ℕ} (hgi : g ^ i ≠ 1) :
    ∑ a ∈ M, a ^ i = 0 := by
  have key : ∑ a ∈ M, a ^ i = g ^ i * ∑ a ∈ M, a ^ i := by
    conv_lhs => rw [← hM]
    rw [Finset.sum_image (fun x _ y _ h => mul_left_cancel₀ hg h), Finset.mul_sum]
    exact Finset.sum_congr rfl (fun a _ => by rw [mul_pow])
  have h1 : (1 - g ^ i) * (∑ a ∈ M, a ^ i) = 0 := by
    rw [sub_mul, one_mul, ← key, sub_self]
  exact (mul_eq_zero.mp h1).resolve_left (sub_ne_zero.mpr (Ne.symm hgi))

/-- **The condensate lies in the fiber over `0`.**  If `M` is invariant under
multiplication by `g`, and `g` kills no exponent in `[1, w]`, then every one of
the first `w` power sums of `M` vanishes: `E_w(M) = 0`. -/
theorem Ew_eq_zero_of_invariant {M : Finset F} {g : F} (hg : g ≠ 0)
    (hM : M.image (fun x => g * x) = M) (w : ℕ)
    (hord : ∀ i, 1 ≤ i → i ≤ w → g ^ i ≠ 1) :
    Rigidity.Ew w M = 0 := by
  funext j
  simp only [Rigidity.Ew, Pi.zero_apply]
  exact sum_pow_eq_zero_of_invariant hg hM
    (hord ((j : ℕ) + 1) (by omega) (by omega))

/-- **The `μ_d`-coset form.**  A subset invariant under an element of order
`d > w` has `E_w = 0`.  Unions of `μ_d`-cosets are exactly such subsets, so this
is the statement the condensate count `C(s/d, j/d)` rests on. -/
theorem Ew_eq_zero_of_lt_orderOf {M : Finset F} {g : F} (hg : g ≠ 0)
    (hM : M.image (fun x => g * x) = M) (w : ℕ) (hw : w < orderOf g) :
    Rigidity.Ew w M = 0 := by
  refine Ew_eq_zero_of_invariant hg hM w (fun i hi1 hiw hpow => ?_)
  -- `gⁱ = 1` forces `orderOf g ∣ i`, hence `orderOf g ≤ i ≤ w`, contradicting `w < orderOf g`
  have hdvd : orderOf g ∣ i := orderOf_dvd_iff_pow_eq_one.mpr hpow
  have : orderOf g ≤ i := Nat.le_of_dvd (by omega) hdvd
  omega

end Proxigap.Condensate
