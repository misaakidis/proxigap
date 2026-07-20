/-
Proxigap: the Wick / diagonal-polynomial algebra layer (two-day campaign consolidation).

Pure ℤ algebra, deterministic complement of the `μ_excess = 0` conjecture:
  (1a) the fold-rung diagonal identity  `64·D₃(m) − D₃(2m) = 42s³ − 135s² + 124s`  (s = 2m);
  (1b) the rung-residual definitional split  (signed moment) − (signed diagonal);
  (1c) rationality: the diagonal tower `D₃(2^v)` and condensate tower `E_ℂ(2^v)` satisfy the
       order-3 linear recurrence with characteristic roots {8,4,2}
       (`x³ − 14x² + 56x − 64 = (x−8)(x−4)(x−2)`), the exact statement that their generating
       functions are rational with poles `{1/8,1/4,1/2}` (dominant `1/8`).

`E_ℂ(s) = 15s³ − 45s² + 40s` is already Lean'd as `Proxigap.E_closed` (`Char0Count.lean`);
`D₃(s) = 6s³ − 9s² + 4s` as `Proxigap.D₃closed` (`DiagonalCount.lean`).  This module adds the
tower/rung algebra on top.  No `sorry`.  Targeted imports (repo OOMs on full Mathlib).
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Proxigap.WickLayer

/-- The diagonal count as an integer polynomial `D₃(s) = 6s³ − 9s² + 4s`. -/
def D3 (s : ℤ) : ℤ := 6 * s ^ 3 - 9 * s ^ 2 + 4 * s

/-- The char-0 condensate count `E_ℂ(s) = 15s³ − 45s² + 40s`. -/
def Ec (s : ℤ) : ℤ := 15 * s ^ 3 - 45 * s ^ 2 + 40 * s

/-! ### (1a) The fold-rung diagonal identity -/

/-- **Fold-rung diagonal identity.**  With `s = 2m` (so `m = s/2`),
`64·D₃(s/2) − D₃(s) = 42 s³ − 135 s² + 124 s`.  This is the exact closed-form value of the
Wick + κ₄κ₂ part of the signed rung `64·R₃(μ_{s/2}) − R₃(μ_s)` (`connected_lag_parseval.md §3`). -/
theorem foldRung_diag (m : ℤ) :
    64 * D3 m - D3 (2 * m) = 42 * (2 * m) ^ 3 - 135 * (2 * m) ^ 2 + 124 * (2 * m) := by
  unfold D3; ring

/-! ### (1b) The rung residual, definitionally -/

/-- **Rung-residual split.**  For any ℤ-valued moment `R` and diagonal `D`, the signed rung
of the excess `E = R − D` splits exactly as (signed moment) − (signed diagonal):
`64·E(m) − E(2m) = (64·R(m) − R(2m)) − (64·D(m) − D(2m))`.  With `D = D3`, the second bracket
is the closed form `42s³−135s²+124s` (1a), so the residual `res(n) := 64·E(n/2) − E(n)` equals
`SIGNED₃ − (42s³−135s²+124s)` = the connected `κ₆` lag-sum. -/
theorem rung_residual_split (R D : ℤ → ℤ) (m : ℤ) :
    64 * (R m - D m) - (R (2 * m) - D (2 * m))
      = (64 * R m - R (2 * m)) - (64 * D m - D (2 * m)) := by
  ring

/-! ### (1c) Rationality: the order-3 recurrence with roots {8,4,2} -/

/-- Diagonal tower measure `D₃(2^v) = 6·8^v − 9·4^v + 4·2^v`. -/
def D3tower (v : ℕ) : ℤ := 6 * 8 ^ v - 9 * 4 ^ v + 4 * 2 ^ v

/-- Condensate tower measure `E_ℂ(2^v) = 15·8^v − 45·4^v + 40·2^v`. -/
def Ectower (v : ℕ) : ℤ := 15 * 8 ^ v - 45 * 4 ^ v + 40 * 2 ^ v

/-- **Rationality of the diagonal tower measure.**  `D₃(2^v)` satisfies the order-3 linear
recurrence with characteristic polynomial `x³ − 14x² + 56x − 64 = (x−8)(x−4)(x−2)`; hence its
generating function `Σ_v D₃(2^v) T^v` is rational with poles `{1/8,1/4,1/2}`, dominant `1/8`. -/
theorem D3tower_rec (v : ℕ) :
    D3tower (v + 3) = 14 * D3tower (v + 2) - 56 * D3tower (v + 1) + 64 * D3tower v := by
  unfold D3tower
  simp only [pow_add]
  ring

/-- **Rationality of the condensate tower measure.**  `E_ℂ(2^v)` satisfies the same order-3
recurrence (roots `{8,4,2}`); its generating function is rational, dominant pole `1/8`. -/
theorem Ectower_rec (v : ℕ) :
    Ectower (v + 3) = 14 * Ectower (v + 2) - 56 * Ectower (v + 1) + 64 * Ectower v := by
  unfold Ectower
  simp only [pow_add]
  ring

/-- The characteristic polynomial factors over `{8,4,2}` (the recurrence's roots). -/
theorem char_poly_factor (x : ℤ) :
    x ^ 3 - 14 * x ^ 2 + 56 * x - 64 = (x - 8) * (x - 4) * (x - 2) := by
  ring

/-! ### Finite sanity checks (closed-form values) -/

example : D3tower 1 = 6 * 8 - 9 * 4 + 4 * 2 := by norm_num [D3tower]
example : D3tower 4 = D3 (2 ^ 4) := by norm_num [D3tower, D3]
example : Ectower 4 = Ec (2 ^ 4) := by norm_num [Ectower, Ec]
example : Ectower 8 = Ec (2 ^ 8) := by norm_num [Ectower, Ec]
example : Ec (256 : ℤ) = 248719360 := by norm_num [Ec]      -- pre-registered value, char0_E_exact.md
example : D3 (256 : ℤ) = 100074496 := by norm_num [D3]

end Proxigap.WickLayer
