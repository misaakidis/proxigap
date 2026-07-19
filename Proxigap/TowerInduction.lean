/-
Proxigap: the tower-induction scaffold — conditional on the per-level step lemma.

`notes/SESSION_2026-07-19_FINDINGS.md §14.3` proposes the revised proof shape for
the privacy/excess conjecture:

> Formulate privacy per level; induct on `v` (`s = 2^v`). The inductive step needs
> ONE lemma: the lifting rate of excess pairs from level `v−1` to level `v`
> exceeds its expected value by at most an absolute constant `C`, for every prime.
> Then the total excess is `≤ C^{log₂ s}·(base) = poly(s)`.

This module machine-checks **everything except that step lemma**, in the pattern
the program already uses for the interior bound (Weil abstracted as a named
hypothesis, all surrounding structure proved):

* `tower_excess_le_var` — the honest general form: with per-level rates `c i`,
  the level-`v` excess is `≤ (∏_{i<v} c i)·B`.
* `tower_excess_le` — constant-rate corollary: `E v ≤ C^v · B`.
* `tower_excess_poly` — **the §14.3 conclusion**: if `C ≤ 2^d` for a *fixed*
  `d : ℕ`, then `E v ≤ (2^v)^d · B = s^d · B`, i.e. polynomial in `s = 2^v`.
* `tower_growing_rate_superpoly` — **why uniformity is load-bearing**: a rate that
  grows (`c i = 2^i`) makes the product exceed *every* fixed `s^d`. So "each level
  is finite" is not enough; `C` must be absolute.

**On the two inputs this leaves open.**

1. *The step lemma* (`hstep`) is the analytic content and is not formalizable
   here — it is a counting inequality uniform over all primes. `ℚ(ζ_s)/ℚ(ζ_{s/2})`
   being quadratic makes the *mechanism* classical (splitting/inertia, relative
   norm a binary form), but the *claim* is a uniform-in-`p` bound, which is the
   same species of input as the Weil bound in `InteriorBound.lean`: correctly
   carried as a hypothesis, not proved.
2. *The base case* (`hbase : E 0 ≤ B`) is, per §14.3, "a finite check at small
   `s`" — a `native_decide` certificate once the concrete excess function is
   pinned down. It is deliberately left as a hypothesis here rather than invented:
   this module must not fabricate the combinatorial object it is scaffolding.

**The sharp point the statement is designed to expose.** §14.3 says "absolute
constant `C`". The `C ≤ 2^d` form makes the requirement checkable: `d` is a fixed
natural. If instead the rate grows with the level — even doubly-logarithmically,
e.g. `C ~ log s` giving `(log s)^{log₂ s} = s^{log₂ log s}` — the conclusion
degrades to quasi-polynomial and §14.3's poly slack is gone.
`tower_growing_rate_superpoly` is the formal witness that this failure mode is
real, so the §14.4 measurement should falsify *growth in `C`*, not merely confirm
that `C` is small.

Standard axioms only.  Import-light (`Proxigap.Basic`); not wired into the root.
-/
import Proxigap.Basic

namespace Proxigap

open Finset

/-- **Tower induction, general form.**  If the level-`0` excess is at most `B` and
each level lifts by a rate `c v ≥ 0`, then the level-`v` excess is at most
`(∏_{i<v} c i)·B`. -/
theorem tower_excess_le_var {E : ℕ → ℝ} {c : ℕ → ℝ} {B : ℝ}
    (hc : ∀ i, 0 ≤ c i) (hbase : E 0 ≤ B)
    (hstep : ∀ v, E (v + 1) ≤ c v * E v) (v : ℕ) :
    E v ≤ (∏ i ∈ range v, c i) * B := by
  induction v with
  | zero => simpa using hbase
  | succ n ih =>
    calc E (n + 1) ≤ c n * E n := hstep n
      _ ≤ c n * ((∏ i ∈ range n, c i) * B) := mul_le_mul_of_nonneg_left ih (hc n)
      _ = (∏ i ∈ range (n + 1), c i) * B := by rw [Finset.prod_range_succ]; ring

/-- **Constant-rate corollary.**  An absolute per-level constant `C` gives
`E v ≤ C^v · B` — the `C^{log₂ s}` of §14.3, since `s = 2^v`. -/
theorem tower_excess_le {E : ℕ → ℝ} {C B : ℝ}
    (hC : 0 ≤ C) (hbase : E 0 ≤ B)
    (hstep : ∀ v, E (v + 1) ≤ C * E v) (v : ℕ) :
    E v ≤ C ^ v * B := by
  have h := tower_excess_le_var (c := fun _ => C) (fun _ => hC) hbase hstep v
  simpa [Finset.prod_const, Finset.card_range] using h

/-- **The §14.3 conclusion: the tower bound is polynomial in `s = 2^v`.**  If the
absolute per-level constant satisfies `C ≤ 2^d` for a *fixed* `d : ℕ`, then

  `E v ≤ (2^v)^d · B = s^d · B`,

i.e. the excess is polynomial in `s` of degree `d` — "spikes compound
multiplicatively down the tower but only polynomially in total". -/
theorem tower_excess_poly {E : ℕ → ℝ} {C B : ℝ} {d : ℕ}
    (hC : 0 ≤ C) (hCd : C ≤ 2 ^ d) (hB : 0 ≤ B) (hbase : E 0 ≤ B)
    (hstep : ∀ v, E (v + 1) ≤ C * E v) (v : ℕ) :
    E v ≤ ((2 : ℝ) ^ v) ^ d * B := by
  have h1 : E v ≤ C ^ v * B := tower_excess_le hC hbase hstep v
  have h2 : C ^ v ≤ ((2 : ℝ) ^ d) ^ v := pow_le_pow_left₀ hC hCd v
  have h3 : ((2 : ℝ) ^ d) ^ v = ((2 : ℝ) ^ v) ^ d := by
    rw [← pow_mul, ← pow_mul, Nat.mul_comm]
  calc E v ≤ C ^ v * B := h1
    _ ≤ ((2 : ℝ) ^ d) ^ v * B := mul_le_mul_of_nonneg_right h2 hB
    _ = ((2 : ℝ) ^ v) ^ d * B := by rw [h3]

/-- **Uniformity of the per-level constant is load-bearing.**  If the rate grows
with the level — here the concrete witness `c i = 2^i` — then the tower product
`∏_{i<v} c i` exceeds `(2^v)^d = s^d` for *every* fixed degree `d`, once
`v > 2d+1`.  So the §14.3 induction needs `C` genuinely absolute: "each level is
finite" does not suffice, and a rate creeping up with `s` degrades the conclusion
below polynomial.  (This is why the §14.4 measurement must falsify *growth* in the
rate, not merely check that it is small.) -/
theorem tower_growing_rate_superpoly (d v : ℕ) (hv : 2 * d + 1 < v) :
    (2 ^ v) ^ d < ∏ i ∈ range v, 2 ^ i := by
  have hsum : ∏ i ∈ range v, 2 ^ i = 2 ^ (∑ i ∈ range v, i) := by
    rw [Finset.prod_pow_eq_pow_sum]
  have hgauss : (∑ i ∈ range v, i) * 2 = v * (v - 1) := Finset.sum_range_id_mul_two v
  have hlt : v * d < ∑ i ∈ range v, i := by
    obtain ⟨w, rfl⟩ : ∃ w, v = w + 1 := ⟨v - 1, by omega⟩
    simp only [Nat.add_sub_cancel] at hgauss
    have hw : 2 * d < w := by omega
    have hkey : (w + 1) * (2 * d) < (w + 1) * w := mul_lt_mul_of_pos_left hw (by omega)
    have hS : 2 * (∑ i ∈ range (w + 1), i) = (w + 1) * w := by
      rw [Nat.mul_comm]; exact hgauss
    have h2 : 2 * ((w + 1) * d) < 2 * (∑ i ∈ range (w + 1), i) := by
      rw [hS]
      calc 2 * ((w + 1) * d) = (w + 1) * (2 * d) := by ring
        _ < (w + 1) * w := hkey
    exact lt_of_mul_lt_mul_left h2 (by omega)
  rw [hsum, ← pow_mul]
  -- Route through `ℕ`: the goal is in `ℝ`, and applying a `Nat` power lemma to it
  -- directly forces a `MulLeftStrictMono ℝ` instance search that fails under this
  -- module's light imports.  Casting sidesteps it.
  have hnat : (2 : ℕ) ^ (v * d) < (2 : ℕ) ^ (∑ i ∈ range v, i) :=
    Nat.pow_lt_pow_right (by norm_num) hlt
  exact_mod_cast hnat

/-! ### The affine form — forced by measurement

`experiments/tower_product.py` searched 24 primes with `s = 64` and found **12**
with `E(s=32) = 0` but `E(s=64) > 0` (e.g. `p = 7937`, `E = 73728`).  So

    hstep : ∀ v, E (v+1) ≤ C * E v

is **false for every finite `C`**: the left side is positive where the right side
is zero.  `notes/tower_induction_lemma.md` §3 identifies the mechanism — level-`v`
excess can be produced by lifting a *characteristic-zero* level-`(v−1)` match,
which needs only one condition to degenerate mod `p`.  That channel is
inhomogeneous: it does not scale with `E v`.

The corrected recursion is therefore **affine**, `E (v+1) ≤ C · E v + A`, and the
theorems below are the honest replacements for `tower_excess_le` /
`tower_excess_poly` above.  The multiplicative ones remain true as stated; they
are simply vacuous for this `E`, since their hypothesis never holds. -/

/-- **Affine tower bound.**  With an inhomogeneous term `A` at each level,
`E v ≤ C^v · B + A · ∑_{i<v} C^i`. -/
theorem tower_excess_affine {E : ℕ → ℝ} {C B A : ℝ}
    (hC : 0 ≤ C) (hA : 0 ≤ A) (hbase : E 0 ≤ B)
    (hstep : ∀ v, E (v + 1) ≤ C * E v + A) (v : ℕ) :
    E v ≤ C ^ v * B + A * ∑ i ∈ range v, C ^ i := by
  induction v with
  | zero => simpa using hbase
  | succ n ih =>
    have h1 : E (n + 1) ≤ C * E n + A := hstep n
    have h2 : C * E n ≤ C * (C ^ n * B + A * ∑ i ∈ range n, C ^ i) :=
      mul_le_mul_of_nonneg_left ih hC
    have hgeom : C * (A * ∑ i ∈ range n, C ^ i) + A
        = A * ∑ i ∈ range (n + 1), C ^ i := by
      rw [geom_sum_succ]
      ring
    calc E (n + 1) ≤ C * E n + A := h1
      _ ≤ C * (C ^ n * B + A * ∑ i ∈ range n, C ^ i) + A := by linarith
      _ = C ^ (n + 1) * B + (C * (A * ∑ i ∈ range n, C ^ i) + A) := by ring
      _ = C ^ (n + 1) * B + A * ∑ i ∈ range (n + 1), C ^ i := by rw [hgeom]

/-- **The favourable regime: a per-level rate `≤ 1` gives only LOGARITHMIC
accumulation.**  If `C ≤ 1` then `∑_{i<v} C^i ≤ v`, so `E v ≤ B + A·v`.  Since
`v = log₂ s`, this is `E ≤ B + A·log₂ s` — far inside the `poly(s)` budget, and
qualitatively better than the `s^d` of `tower_excess_poly`.

This is the regime the measurement actually supports: `notes/tower_induction_lemma.md`
§8.1 finds the per-level rate has mean and `q90` stabilising near `1` across four
levels.  The obstruction there is the *maximum*, not the typical value — so this
corollary is the one worth trying to establish, and it needs `C ≤ 1` only on
average if the accumulation is handled multiplicatively-in-expectation. -/
theorem tower_excess_affine_log {E : ℕ → ℝ} {C B A : ℝ}
    (hC0 : 0 ≤ C) (hC1 : C ≤ 1) (hA : 0 ≤ A) (hbase : E 0 ≤ B) (hB : 0 ≤ B)
    (hstep : ∀ v, E (v + 1) ≤ C * E v + A) (v : ℕ) :
    E v ≤ B + A * v := by
  have h := tower_excess_affine hC0 hA hbase hstep v
  have hpow : C ^ v ≤ 1 := pow_le_one₀ hC0 hC1
  have hsum : ∑ i ∈ range v, C ^ i ≤ v := by
    calc ∑ i ∈ range v, C ^ i ≤ ∑ _i ∈ range v, (1 : ℝ) :=
          Finset.sum_le_sum (fun i _ => pow_le_one₀ hC0 hC1)
      _ = v := by simp
  calc E v ≤ C ^ v * B + A * ∑ i ∈ range v, C ^ i := h
    _ ≤ 1 * B + A * v := by
        have := mul_le_mul_of_nonneg_right hpow hB
        have := mul_le_mul_of_nonneg_left hsum hA
        linarith
    _ = B + A * v := by ring

/-- **The `C > 1` case: the affine tower is STILL polynomial.**  `tower_excess_affine_log`
covers `C ≤ 1` only, and its own note concedes that "the obstruction is the
*maximum*, not the typical value" — i.e. the primes where the rate exceeds `1` are
exactly the ones left uncovered, and they are the ones that killed the
multiplicative `hstep`.  This closes that gap: for any rate bounded by a *fixed*
`2^d`,

  `E v ≤ (2^v)^d · (B + A·v) = s^d · (B + A·log₂ s)`,

still comfortably `poly(s)`.  So the conjecture does **not** hinge on `C ≤ 1`
holding uniformly — only on the rate being bounded by an absolute constant, which
is the same (weaker, and still open) requirement `tower_excess_poly` isolates.
The `C ≤ 1` regime buys the sharper `log` accumulation; `C > 1` merely costs a
polynomial factor, it does not break the shape. -/
theorem tower_excess_affine_poly {E : ℕ → ℝ} {C B A : ℝ} {d : ℕ}
    (hC1 : 1 ≤ C) (hCd : C ≤ 2 ^ d) (hA : 0 ≤ A) (hB : 0 ≤ B)
    (hbase : E 0 ≤ B) (hstep : ∀ v, E (v + 1) ≤ C * E v + A) (v : ℕ) :
    E v ≤ ((2 : ℝ) ^ v) ^ d * (B + A * v) := by
  have hC0 : (0 : ℝ) ≤ C := le_trans zero_le_one hC1
  have h := tower_excess_affine hC0 hA hbase hstep v
  have hsum : ∑ i ∈ range v, C ^ i ≤ (v : ℝ) * C ^ v := by
    calc ∑ i ∈ range v, C ^ i ≤ ∑ _i ∈ range v, C ^ v :=
          Finset.sum_le_sum (fun i hi =>
            pow_le_pow_right₀ hC1 (le_of_lt (Finset.mem_range.mp hi)))
      _ = (v : ℝ) * C ^ v := by
          simp [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hCv : C ^ v ≤ ((2 : ℝ) ^ v) ^ d := by
    have h2 : C ^ v ≤ ((2 : ℝ) ^ d) ^ v := pow_le_pow_left₀ hC0 hCd v
    have h3 : ((2 : ℝ) ^ d) ^ v = ((2 : ℝ) ^ v) ^ d := by
      rw [← pow_mul, ← pow_mul, Nat.mul_comm]
    rw [h3] at h2; exact h2
  have hBA : (0 : ℝ) ≤ B + A * v :=
    add_nonneg hB (mul_nonneg hA (Nat.cast_nonneg v))
  calc E v ≤ C ^ v * B + A * ∑ i ∈ range v, C ^ i := h
    _ ≤ C ^ v * B + A * ((v : ℝ) * C ^ v) := by
        have := mul_le_mul_of_nonneg_left hsum hA; linarith
    _ = C ^ v * (B + A * v) := by ring
    _ ≤ ((2 : ℝ) ^ v) ^ d * (B + A * v) := mul_le_mul_of_nonneg_right hCv hBA

end Proxigap
