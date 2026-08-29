/-
Proxigap: the sharp curve constant `ℓ(⌊δn⌋+1)` does **not** survive to the
full unique-decoding radius — a machine-checked counterexample.

`Proxigap.CurveAgreement.card_le_of_forall_curveCloseTo_sharp` caps the good
challenges of a *far* tuple at `ℓ·(⌊δn⌋+1)`, under the hypothesis
`(ℓ+2)·δ < δ_min`.  `Proxigap.CurveUniqueDecoding` removes that hypothesis
from the *radius* — reaching `δ < δ_min/2` — but pays a factor `k+2` in the
constant.  The obvious conjecture is that the sharp constant survives.

**It does not.**  This module exhibits a tuple over the smooth domain
`μ₄ ⊆ 𝔽₉₇` at `k = 2`, `δ = 1/4`:

* `δ < δ_min/2 = 3/8`, so it is inside the full unique-decoding radius;
* `(ℓ+2)·δ = 3/4 = δ_min`, so it is *just* outside the elementary band;
* the tuple is **not** `δ`-close to the interleaved code;
* yet **four** challenges carry the curve into the code, against the
  elementary sharp constant `ℓ·(⌊δn⌋+1) = 2`.

So `ε_ca^{(ℓ)} ≥ 4/97` where the sharp constant would give `2/97`: the
constant of `card_le_of_forall_curveCloseTo_sharp` is **exactly** as strong as
its hypothesis, and the `k`-factor in `Proxigap.CurveUDCard` is not merely
proof slack — some loss is forced.

The mechanism is visible in the witness: the single error position *moves*
with the challenge (it visits all four points of `μ₄` as `γ` runs over the
four good challenges), so no single codeword curve explains them.  That is
precisely the configuration a fixed codeword tuple cannot produce, and it is
what the incidence double count of `card_fold_curve_close_le_sharp` — which
is stated relative to a *fixed* codeword curve — cannot see.
-/
import Proxigap.CurveUDCard

namespace Proxigap

open Finset Polynomial

/-! ### Two small helpers -/

section Helpers

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {α : Type*} [DecidableEq α]

omit [DecidableEq ι] in
/-- A bound on the number of disagreements is a bound on `relDist`. -/
theorem relDist_le_of_card_le (f g : ι → α) (m : ℕ)
    (h : (univ.filter fun i => f i ≠ g i).card ≤ m) :
    relDist f g ≤ (m : ℚ) / (Fintype.card ι : ℚ) := by
  rw [relDist_eq_div]
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · simp [hn]
  · have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    gcongr

variable {F : Type*} [Field F] [DecidableEq F]

omit [DecidableEq F] in
/-- **Three points on a degree-`< 2` graph are collinear.**  The determinant
form, which is what makes the counterexample decidable. -/
theorem collinear_of_degree_lt_two {p : F[X]} (hp : p.degree < (2 : ℕ))
    (x₁ x₂ x₃ : F) :
    (x₃ - x₂) * p.eval x₁ + (x₁ - x₃) * p.eval x₂ + (x₂ - x₁) * p.eval x₃ = 0 := by
  have h1 : p.natDegree ≤ 1 := by
    rcases eq_or_ne p 0 with rfl | h0
    · simp
    · have := (natDegree_lt_iff_degree_lt h0).mpr hp
      omega
  obtain ⟨a, b, rfl⟩ : ∃ a b : F, p = Polynomial.C a + Polynomial.C b * Polynomial.X := by
    refine ⟨p.coeff 0, p.coeff 1, ?_⟩
    ext m
    match m with
    | 0 => simp
    | 1 => simp
    | (n + 2) =>
      have : p.coeff (n + 2) = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
      simp [this]
  simp only [eval_add, eval_mul, eval_C, eval_X]
  ring

end Helpers

/-! ### The witness: `μ₄ ⊆ 𝔽₉₇`, `k = 2`, `δ = 1/4` -/

namespace Mu4

abbrev F : Type := ZMod 97

/-- The order-`4` subgroup of `𝔽₉₇ˣ` — a smooth domain of size `2²`. -/
def L : Finset F := {1, 22, 75, 96}

theorem L_card : L.card = 4 := by decide
theorem card_coe : Fintype.card ↥L = 4 := by rw [Fintype.card_coe, L_card]
theorem L_pow_four : ∀ x ∈ L, x ^ 4 = 1 := by decide

/-- The counterexample tuple.  `u₀` is the indicator of `96`; `u₁` is the
indicator of `{75, 96}`. -/
def u : Fin 2 → (↥L → F) :=
  ![fun x => if (x : F) = 96 then 1 else 0,
    fun x => if (x : F) = 75 then 1 else if (x : F) = 96 then 1 else 0]

/-- The collinearity functional of three evaluation points. -/
def det3 (w : ↥L → F) (a b c : ↥L) : F :=
  ((c : F) - (b : F)) * w a + ((a : F) - (c : F)) * w b + ((b : F) - (a : F)) * w c

/-- **The combinatorial heart, decided.**  No three distinct points of `μ₄`
see both coefficient words on a common degree-`< 2` graph. -/
theorem no_common_line : ∀ a b c : ↥L, a ≠ b → a ≠ c → b ≠ c →
    ¬ (det3 (u 0) a b c = 0 ∧ det3 (u 1) a b c = 0) := by decide

/-! ### The tuple is far -/

theorem u_far : ¬ TupleCloseTo (RSCode F L 2) (1 / 4) u := by
  classical
  rintro ⟨c, hc, hd⟩
  obtain ⟨S, hScard, hSag⟩ := exists_agreeSet_of_relDist_le hd
  rw [card_coe] at hScard
  have h3 : 3 ≤ S.card := by
    have : (3 : ℚ) ≤ (S.card : ℚ) := by norm_num at hScard ⊢; linarith
    exact_mod_cast this
  obtain ⟨T, hTS, hT3⟩ := Finset.exists_subset_card_eq (s := S) (n := 3) h3
  obtain ⟨a, b, cc, hab, hac, hbc, rfl⟩ := Finset.card_eq_three.mp hT3
  have hmem : ∀ i ∈ ({a, b, cc} : Finset ↥L), ∀ j, u j i = c j i := by
    intro i hi j
    have := hSag i (hTS hi)
    have h' := congrFun this j
    exact h'
  -- each coefficient word agrees with a degree-`< 2` polynomial at `a, b, cc`
  have key : ∀ j : Fin 2, det3 (u j) a b cc = 0 := by
    intro j
    obtain ⟨p, hpdeg, hpev⟩ := hc j
    have ha := hmem a (by simp) j
    have hb := hmem b (by simp) j
    have hc' := hmem cc (by simp) j
    have hcol := collinear_of_degree_lt_two hpdeg (a : F) (b : F) (cc : F)
    rw [det3, ha, hb, hc', hpev a, hpev b, hpev cc]
    exact hcol
  exact no_common_line a b cc hab hac hbc ⟨key 0, key 1⟩

/-! ### Four good challenges -/

/-- The codeword `a + b·x` of `RS[𝔽₉₇, μ₄, 2]`. -/
def cw (a b : F) : ↥L → F := fun x => a + b * (x : F)

theorem cw_mem (a b : F) : cw a b ∈ RSCode F L 2 := by
  refine ⟨Polynomial.C b * Polynomial.X + Polynomial.C a, ?_, fun x => ?_⟩
  · exact lt_of_le_of_lt (Polynomial.degree_linear_le) (by norm_num)
  · simp [cw, add_comm]

/-- One good challenge, from an explicit codeword and a decided error count. -/
theorem closeTo_of_card (γ a b : F)
    (h : (univ.filter fun i : ↥L => curveEval u γ i ≠ cw a b i).card ≤ 1) :
    CloseTo (RSCode F L 2) (1 / 4) (curveEval u γ) := by
  refine ⟨cw a b, cw_mem a b, ?_⟩
  have h2 := relDist_le_of_card_le (curveEval u γ) (cw a b) 1 h
  rw [card_coe] at h2
  simpa using h2

theorem good_0  : CloseTo (RSCode F L 2) (1 / 4) (curveEval u 0)  :=
  closeTo_of_card 0 0 0 (by decide)
theorem good_21 : CloseTo (RSCode F L 2) (1 / 4) (curveEval u 21) :=
  closeTo_of_card 21 59 37 (by decide)
theorem good_22 : CloseTo (RSCode F L 2) (1 / 4) (curveEval u 22) :=
  closeTo_of_card 22 60 37 (by decide)
theorem good_96 : CloseTo (RSCode F L 2) (1 / 4) (curveEval u 96) :=
  closeTo_of_card 96 0 0 (by decide)

/-! ### The refutation -/

theorem badFrac_ge : (4 : ℚ) / 97 ≤ curveCABadFrac (RSCode F L 2) (1 / 4) (1 / 4) u := by
  classical
  unfold curveCABadFrac
  set B : Finset F := univ.filter fun γ : F =>
    CloseTo (RSCode F L 2) (1 / 4) (curveEval u γ) ∧
      ¬ TupleCloseTo (RSCode F L 2) (1 / 4) u with hB
  have hsub : ({0, 21, 22, 96} : Finset F) ⊆ B := by
    intro γ hγ
    have hγ' : γ = 0 ∨ γ = 21 ∨ γ = 22 ∨ γ = 96 := by
      simpa using hγ
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_, u_far⟩
    rcases hγ' with rfl | rfl | rfl | rfl
    exacts [good_0, good_21, good_22, good_96]
  have h4 : (4 : ℕ) ≤ B.card := by
    have h := Finset.card_le_card hsub
    rwa [show ({0, 21, 22, 96} : Finset F).card = 4 from by decide] at h
  have hFcard : (Fintype.card F : ℚ) = 97 := by
    rw [ZMod.card]; norm_num
  rw [hFcard]
  refine div_le_div_of_nonneg_right ?_ (by norm_num) |>.trans_eq rfl
  exact_mod_cast h4

/-- **The sharp curve constant `ℓ·(⌊δn⌋+1)` fails above the elementary band.**
On the smooth domain `μ₄ ⊆ 𝔽₉₇` at `k = 2` and `δ = 1/4`, the constant
`ℓ·(⌊δn⌋+1) = 1·(1+1) = 2` is **not** a curve correlated-agreement bound —
even though `δ = 1/4 < δ_min/2 = 3/8`, i.e. `δ` is inside the full
unique-decoding radius of `Proxigap.CurveUDCard`.

So `curveCAErrorLE_ud_sharp`'s constant is exactly as strong as its
hypothesis `(ℓ+2)·δ < δ_min` (here `(ℓ+2)·δ = 3/4 = δ_min`, so the hypothesis
just fails), and the `k`-factor in `curveCAErrorLE_uniqueDecode` cannot be
removed by any argument: at these parameters the true bad fraction is `4/97`,
which is `ℓ·n/|𝔽|`, not `ℓ·(⌊δn⌋+1)/|𝔽|`. -/
theorem sharp_constant_fails_at_full_radius :
    ¬ CurveCAErrorLE (RSCode F L 2) 1 (1 / 4) (1 / 4) ((2 : ℚ) / 97) := by
  intro h
  have := le_trans badFrac_ge (h u)
  norm_num at this

/-- The same statement in positive form: the curve correlated-agreement error
at these parameters is at least `ℓ·n/|𝔽| = 4/97`. -/
theorem curveCAErrorGE_four :
    CurveCAErrorGE (RSCode F L 2) 1 (1 / 4) (1 / 4) ((4 : ℚ) / 97) :=
  ⟨u, badFrac_ge⟩

end Mu4

end Proxigap


