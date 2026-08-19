/-
# TerminalLean.R125 — O1: the product-fibre word, machine-checked

**What this file says.**  Obligation O1 (`R125FamilyCount`) asks for a word
whose list at agreement 129 has size at least `2^136`.  The word is the
evaluation of `X^{255} + X^{128}` on `μ₂₅₆`.  Complements `T ⊂ μ₂₅₆` of
size 127 with `∏ T = 1` each interpolate a unique codeword of degree `< 128`
on their 129-point complement (the remainder of that polynomial modulo the
vanishing polynomial of the complement has degree `< 128` precisely when
the top coefficient `1 - ∏ T` vanishes).  Distinct such complements give
distinct codewords, because a collision would be a degree-`< 128`
agreement on at least 130 points, and the coefficient of `X^{|T|+128}` in
`Z_T · (X^{255}+X^{128})` is identically 1 for `|T| ≤ 126`.  The fibre of
the product map has size `C(256,127)/256`, which is at least `2^136` by
the central-binomial bound `C(256,128) ≥ 2^{256}/257`.

This discharges O1 for every admissible field.  It does not prove T2, T3,
T4, T5, or the prize.
-/
import TerminalLean.Obligations
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Polynomial.Cyclotomic.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Finset.Powerset
import Mathlib.GroupTheory.OrderOfElement

namespace TerminalLean

open Polynomial Finset

namespace PrizeField

variable (P : PrizeField)

/-! ### Domain arithmetic -/

/-- Every domain element is a 256th root of unity. -/
theorem coe_pow_eq_one (x : P.Domain) : (x : Fp P) ^ (256 : ℕ) = 1 :=
  (mem_filter.mp x.property).2

/-- No domain element is zero (`0^{256} ≠ 1`). -/
theorem coe_ne_zero (x : P.Domain) : (x : Fp P) ≠ 0 := by
  intro h
  have hx := coe_pow_eq_one P x
  rw [h, zero_pow (by decide : (256 : ℕ) ≠ 0)] at hx
  exact zero_ne_one hx

theorem mem_mu_of_pow_eq_one {x : Fp P} (hx : x ^ (256 : ℕ) = 1) : x ∈ P.mu := by
  simp only [mu, mem_filter, mem_univ, true_and]
  exact hx

theorem one_mem_mu : (1 : Fp P) ∈ P.mu :=
  mem_mu_of_pow_eq_one P (one_pow 256)

theorem inv_mem_mu {x : Fp P} (hx : x ∈ P.mu) : x⁻¹ ∈ P.mu := by
  have hx1 : x ^ (256 : ℕ) = 1 := (mem_filter.mp hx).2
  refine mem_mu_of_pow_eq_one P ?_
  rw [inv_pow, hx1, inv_one]

theorem pow_mem_mu {x : Fp P} (hx : x ∈ P.mu) (n : ℕ) : x ^ n ∈ P.mu := by
  have hx1 : x ^ (256 : ℕ) = 1 := (mem_filter.mp hx).2
  refine mem_mu_of_pow_eq_one P ?_
  rw [← pow_mul, mul_comm n, pow_mul, hx1, one_pow]

/-! ### The word -/

/-- The R125 polynomial: `X^{n-1} + X^k` at the prize parameters, as monomials
(so Lean never unfolds the polynomial power `X^{255}`). -/
noncomputable def r125Poly : Polynomial (Fp P) :=
  monomial 255 (1 : Fp P) + monomial 128 1

/-- The R125 word: evaluation of `r125Poly` on `μ₂₅₆`. -/
def r125Word : P.Domain → Fp P :=
  fun x => (x : Fp P) ^ 255 + (x : Fp P) ^ 128

theorem eval_r125Poly (x : P.Domain) :
    eval (x : Fp P) (r125Poly P) = r125Word P x := by
  unfold r125Poly r125Word
  rw [eval_add, eval_monomial, eval_monomial, one_mul, one_mul]

theorem natDegree_r125Poly : (r125Poly P).natDegree = 255 := by
  unfold r125Poly
  have h255 : (monomial 255 (1 : Fp P)).natDegree = 255 :=
    natDegree_monomial_eq 255 (one_ne_zero : (1 : Fp P) ≠ 0)
  have h128 : (monomial 128 (1 : Fp P)).natDegree = 128 :=
    natDegree_monomial_eq 128 (one_ne_zero : (1 : Fp P) ≠ 0)
  have hlt : (monomial 128 (1 : Fp P)).natDegree <
      (monomial 255 (1 : Fp P)).natDegree := by
    rw [h255, h128]; decide
  rw [natDegree_add_eq_left_of_natDegree_lt hlt, h255]

/-! ### Vanishing polynomials of subsets of the domain -/

/-- `∏_{x ∈ S} (X - x)`, as a polynomial over `F_p`. -/
noncomputable def vanishing (S : Finset P.Domain) : Polynomial (Fp P) :=
  ∏ x ∈ S, (X - C (x : Fp P))

theorem vanishing_monic (S : Finset P.Domain) : (vanishing P S).Monic :=
  monic_prod_X_sub_C (fun x : P.Domain => (x : Fp P)) S

theorem natDegree_vanishing (S : Finset P.Domain) :
    (vanishing P S).natDegree = S.card := by
  rw [vanishing, natDegree_prod_of_monic (s := S)
    (f := fun x => X - C (x : Fp P)) (fun _ _ => monic_X_sub_C _)]
  simp only [natDegree_X_sub_C, sum_const, smul_eq_mul, mul_one]

theorem vanishing_ne_one {S : Finset P.Domain} (hS : S.Nonempty) :
    vanishing P S ≠ 1 := by
  intro h
  have hdeg : (vanishing P S).natDegree = 0 := by rw [h, natDegree_one]
  rw [natDegree_vanishing] at hdeg
  exact hS.card_ne_zero hdeg

theorem coeff_zero_vanishing (S : Finset P.Domain) :
    (vanishing P S).coeff 0 = (-1) ^ S.card * ∏ t ∈ S, (t : Fp P) := by
  rw [vanishing, coeff_zero_prod]
  have hcoeff : ∀ t ∈ S, (X - C (t : Fp P)).coeff 0 = -(t : Fp P) := fun t _ => by
    rw [coeff_sub, coeff_X_zero, coeff_C_zero, zero_sub]
  rw [prod_congr rfl hcoeff]
  have hneg : ∀ t ∈ S, -(t : Fp P) = (-1) * (t : Fp P) := fun t _ => neg_eq_neg_one_mul _
  rw [prod_congr rfl hneg, prod_mul_distrib, prod_const]

theorem vanishing_eval (S : Finset P.Domain) (y : Fp P) :
    eval y (vanishing P S) = ∏ x ∈ S, (y - (x : Fp P)) := by
  simp only [vanishing, eval_prod, eval_sub, eval_X, eval_C]

theorem vanishing_eval_mem {S : Finset P.Domain} {x : P.Domain} (hx : x ∈ S) :
    eval (x : Fp P) (vanishing P S) = 0 := by
  rw [vanishing_eval, prod_eq_zero hx]
  simp only [sub_self]

theorem vanishing_insert {a : P.Domain} {T : Finset P.Domain} (ha : a ∉ T) :
    vanishing P (insert a T) = (X - C (a : Fp P)) * vanishing P T := by
  rw [vanishing, vanishing, prod_insert ha]

/-- `μ₂₅₆` is the finset of 256th roots of unity. -/
theorem mu_eq_nthRoots : P.mu = nthRootsFinset 256 (1 : Fp P) := by
  ext x
  rw [mem_nthRootsFinset (by decide : 0 < 256)]
  simp only [mu, mem_filter, mem_univ, true_and]

theorem vanishing_univ :
    vanishing P (univ : Finset P.Domain) = X ^ 256 - 1 := by
  obtain ⟨ζ, hζ⟩ := P.exists_primitiveRoot
  have hprod := X_pow_sub_one_eq_prod (n := 256) (by decide) hζ
  unfold vanishing
  rw [univ_eq_attach, prod_attach (s := P.mu) (fun z => X - C z), mu_eq_nthRoots P, hprod]

theorem vanishing_mul_sdiff (T : Finset P.Domain) :
    vanishing P T * vanishing P (univ \ T) = X ^ 256 - 1 := by
  have hT : T ⊆ (univ : Finset P.Domain) := subset_univ T
  rw [← vanishing_univ, vanishing, vanishing, vanishing, ← prod_union disjoint_sdiff,
    union_sdiff_of_subset hT]

/-- If `p` vanishes on `S`, then `Z_S` divides `p`. -/
theorem vanishing_dvd_of_eval_eq_zero {p : Polynomial (Fp P)} {S : Finset P.Domain}
    (h : ∀ x ∈ S, eval (x : Fp P) p = 0) : vanishing P S ∣ p := by
  classical
  induction S using Finset.induction with
  | empty =>
    simp only [vanishing, prod_empty, one_dvd]
  | insert a T ha ih =>
    rw [vanishing_insert P ha]
    have hT : ∀ x ∈ T, eval (x : Fp P) p = 0 :=
      fun x hx => h x (mem_insert_of_mem hx)
    obtain ⟨q, hq⟩ := ih hT
    have hZa : eval (a : Fp P) (vanishing P T) ≠ 0 := by
      rw [vanishing_eval]
      refine prod_ne_zero_iff.mpr fun x hx h0 => ?_
      have hval : (a : Fp P) = (x : Fp P) := sub_eq_zero.mp h0
      exact ha ((Subtype.ext hval).symm ▸ hx)
    have hqroot : eval (a : Fp P) q = 0 := by
      have hroot : eval (a : Fp P) p = 0 := h a (mem_insert_self a T)
      have : eval (a : Fp P) (vanishing P T) * eval (a : Fp P) q = 0 := by
        rw [← eval_mul, ← hq, hroot]
      exact (mul_eq_zero.mp this).resolve_left hZa
    obtain ⟨r, hr⟩ := (dvd_iff_isRoot.mpr hqroot : (X - C (a : Fp P)) ∣ q)
    refine ⟨r, ?_⟩
    rw [hq, hr]
    ring

/-! ### Leading coefficients of `Z_T · r125Poly` -/

theorem coeff_vanishing_card (T : Finset P.Domain) :
    (vanishing P T).coeff T.card = 1 := by
  have hm : (vanishing P T).Monic := vanishing_monic P T
  have hdeg := natDegree_vanishing P T
  have hlead : (vanishing P T).leadingCoeff = 1 := hm
  rw [leadingCoeff, hdeg] at hlead
  exact hlead

/-- Coefficient of a product against a monomial of coefficient 1. -/
theorem coeff_mul_monomial_one (p : Polynomial (Fp P)) (n d : ℕ) :
    (p * monomial n (1 : Fp P)).coeff d =
      if n ≤ d then p.coeff (d - n) else 0 := by
  have hmon : monomial n (1 : Fp P) = (X : Polynomial (Fp P)) ^ n := by
    rw [← C_mul_X_pow_eq_monomial, C_1, one_mul]
  rw [hmon, coeff_mul_X_pow']

/-- For `|T| ≤ 126`, the coefficient of `X^{|T|+128}` in `Z_T · (X^{255}+X^{128})`
is the leading coefficient of `Z_T`, hence `1`. -/
theorem coeff_vanishing_mul_r125Poly_card_add_128
    (T : Finset P.Domain) (hT : T.card ≤ 126) :
    (vanishing P T * r125Poly P).coeff (T.card + 128) = 1 := by
  unfold r125Poly
  rw [mul_add, coeff_add, coeff_mul_monomial_one, coeff_mul_monomial_one]
  have hle : 128 ≤ T.card + 128 := Nat.le_add_left _ _
  have hnle : ¬ 255 ≤ T.card + 128 := by omega
  simp only [if_pos hle, if_neg hnle, Nat.add_sub_cancel, coeff_vanishing_card P T, zero_add]

/-- At `|T| = 127` the coefficient of `X^{255}` in `Z_T · r125Poly` is `1 - ∏ T`. -/
theorem coeff_vanishing_mul_r125Poly_255 (T : Finset P.Domain)
    (hT : T.card = 127) :
    (vanishing P T * r125Poly P).coeff 255 =
      1 - ∏ t ∈ T, (t : Fp P) := by
  unfold r125Poly
  rw [mul_add, coeff_add, coeff_mul_monomial_one, coeff_mul_monomial_one]
  have hle128 : 128 ≤ 255 := by decide
  have hle255 : 255 ≤ 255 := le_rfl
  simp only [if_pos hle128, if_pos hle255]
  have h127 : (255 - 128 : ℕ) = 127 := by decide
  have h0 : (255 - 255 : ℕ) = 0 := by decide
  rw [h127, h0, ← hT, coeff_vanishing_card, coeff_zero_vanishing, hT]
  have hodd : ((-1 : Fp P) ^ (127 : ℕ)) = -1 := Odd.neg_one_pow (by decide : Odd 127)
  rw [hodd]
  ring

/-! ### The remainder interpolant -/

/-- The unique remainder of `r125Poly` modulo the vanishing polynomial of `S`. -/
noncomputable def interpolant (S : Finset P.Domain) : Polynomial (Fp P) :=
  r125Poly P %ₘ vanishing P S

theorem eval_interpolant_mem {S : Finset P.Domain} {x : P.Domain} (hx : x ∈ S) :
    eval (x : Fp P) (interpolant P S) = r125Word P x := by
  have hroot : eval (x : Fp P) (vanishing P S) = 0 := vanishing_eval_mem P hx
  unfold interpolant
  rw [modByMonic_eq_sub_mul_div, eval_sub, eval_mul, hroot, zero_mul, sub_zero,
    eval_r125Poly]

theorem natDegree_interpolant_lt {S : Finset P.Domain} (hS : S.Nonempty) :
    (interpolant P S).natDegree < S.card := by
  unfold interpolant
  rw [← natDegree_vanishing P S]
  exact natDegree_modByMonic_lt _ (vanishing_monic P S) (vanishing_ne_one P hS)

/-- **Interpolability at agreement 129.**  If `|T| = 127` and `∏ T = 1`,
the remainder interpolant of the complement has degree `< 128`. -/
theorem interpolant_degree_lt_of_prod_eq_one {T : Finset P.Domain}
    (hT : T.card = 127) (hprod : (∏ t ∈ T, (t : Fp P)) = 1) :
    (interpolant P (univ \ T)).degree < (128 : WithBot ℕ) := by
  set A := (univ : Finset P.Domain) \ T
  have hAcard : A.card = 129 := by
    rw [card_sdiff_of_subset (subset_univ T), card_univ, P.card_domain, hT]
  have hAne : A.Nonempty := card_pos.mp (by rw [hAcard]; decide)
  set r := interpolant P A
  set q := r125Poly P /ₘ vanishing P A
  have hdiv : r + vanishing P A * q = r125Poly P := by
    simpa [r, interpolant, q] using modByMonic_add_div (r125Poly P) (vanishing P A)
  have hmul :
      vanishing P T * r + (X ^ 256 - 1) * q = vanishing P T * r125Poly P := by
    calc
      vanishing P T * r + (X ^ 256 - 1) * q
          = vanishing P T * r + vanishing P T * vanishing P A * q := by
            rw [vanishing_mul_sdiff]
      _ = vanishing P T * (r + vanishing P A * q) := by ring
      _ = vanishing P T * r125Poly P := by rw [hdiv]
  have hqdeg : q.natDegree ≤ 126 := by
    change (r125Poly P /ₘ vanishing P A).natDegree ≤ 126
    rw [natDegree_divByMonic (r125Poly P) (vanishing_monic P A),
      natDegree_r125Poly P, natDegree_vanishing, hAcard]
  have hshift : ((X ^ 256 - 1) * q).coeff 255 = 0 := by
    rw [sub_mul, coeff_sub, one_mul, coeff_X_pow_mul']
    have : ¬ 256 ≤ 255 := by decide
    simp only [if_neg this, zero_sub, neg_eq_zero]
    exact coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt hqdeg (by decide : 126 < 255))
  have h255r : (vanishing P T * r).coeff 255 = (vanishing P T * r125Poly P).coeff 255 := by
    have h := congrArg (fun p => p.coeff 255) hmul
    rw [coeff_add, hshift, add_zero] at h
    exact h
  have h255 : (vanishing P T * r125Poly P).coeff 255 = 0 := by
    rw [coeff_vanishing_mul_r125Poly_255 P T hT, hprod, sub_self]
  have h255r0 : (vanishing P T * r).coeff 255 = 0 := by rw [h255r, h255]
  have hrlt : r.natDegree < 128 := by
    by_contra hge
    have hrbound : r.natDegree < 129 := by
      change (interpolant P A).natDegree < 129
      have := natDegree_interpolant_lt P hAne
      rwa [hAcard] at this
    have hr128 : r.natDegree = 128 := by omega
    have hr0 : r ≠ 0 := by
      intro hr
      rw [hr, natDegree_zero] at hr128
      exact (by decide : ¬ (0 = 128)) hr128
    have hmuldeg : (vanishing P T * r).natDegree = 255 := by
      rw [(vanishing_monic P T).natDegree_mul' hr0, natDegree_vanishing, hT, hr128]
    have hlead : (vanishing P T * r).coeff 255 ≠ 0 := by
      have hcoeff : (vanishing P T * r).coeff 255 = (vanishing P T * r).leadingCoeff := by
        rw [leadingCoeff, hmuldeg]
      rw [hcoeff]
      exact mt leadingCoeff_eq_zero.mp (mul_ne_zero (vanishing_monic P T).ne_zero hr0)
    exact hlead h255r0
  rcases eq_or_ne r 0 with hr0 | hr0
  · rw [hr0, degree_zero]
    exact WithBot.bot_lt_coe _
  · exact (natDegree_lt_iff_degree_lt hr0).mp hrlt

/-- The evaluation of the interpolant is a codeword of the prize code. -/
theorem interpolant_mem_code {T : Finset P.Domain}
    (hT : T.card = 127) (hprod : (∏ t ∈ T, (t : Fp P)) = 1) :
    (fun i : P.Domain => eval (i : Fp P) (interpolant P (univ \ T))) ∈ P.code :=
  mem_RS_iff.mpr ⟨interpolant P (univ \ T),
    interpolant_degree_lt_of_prod_eq_one P hT hprod, fun _ => rfl⟩

theorem interpolant_mem_listAt {T : Finset P.Domain}
    (hT : T.card = 127) (hprod : (∏ t ∈ T, (t : Fp P)) = 1) :
    (fun i : P.Domain => eval (i : Fp P) (interpolant P (univ \ T))) ∈
      listAt (P.code : Set (P.Domain → Fp P)) sAttack (r125Word P) := by
  refine ⟨interpolant_mem_code P hT hprod, ?_⟩
  have hsubset :
      (univ \ T : Finset P.Domain) ⊆
        agreeSet (r125Word P)
          (fun i : P.Domain => eval (i : Fp P) (interpolant P (univ \ T))) := by
    intro x hx
    simp only [agreeSet, mem_filter, mem_univ, true_and]
    exact (eval_interpolant_mem P hx).symm
  have hAcard : ((univ : Finset P.Domain) \ T).card = 129 := by
    rw [card_sdiff_of_subset (subset_univ T), card_univ, P.card_domain, hT]
  have : 129 ≤ (agreeSet (r125Word P)
      (fun i : P.Domain => eval (i : Fp P) (interpolant P (univ \ T)))).card :=
    hAcard ▸ card_le_card hsubset
  simpa [sAttack] using this

/-! ### Empty list at agreement 130 (333-A) -/

/-- A polynomial of degree `< 128` cannot agree with `r125Word` on 130 or
more points: the coefficient of `X^{|T|+128}` in `Z_T · (X^{255}+X^{128})`
is 1, and the matching term on the other side of
`Z_T (r125Poly - q) = (X^{256}-1) h` vanishes. -/
theorem not_agrees_r125_of_card_ge_130 {q : Polynomial (Fp P)}
    (hq : q.degree < (128 : WithBot ℕ)) {S : Finset P.Domain}
    (hS : 130 ≤ S.card) (hagree : ∀ x ∈ S, r125Word P x = eval (x : Fp P) q) :
    False := by
  have hdiv : vanishing P S ∣ r125Poly P - q := by
    refine vanishing_dvd_of_eval_eq_zero P fun x hx => ?_
    rw [eval_sub, eval_r125Poly, hagree x hx, sub_self]
  obtain ⟨h, hh⟩ := hdiv
  have hqle : q.natDegree ≤ 127 := by
    rcases eq_or_ne q 0 with h0 | hq0
    · rw [h0, natDegree_zero]; exact Nat.zero_le _
    · have hlt : q.natDegree < 128 := (natDegree_lt_iff_degree_lt hq0).mpr hq
      have : q.natDegree < 127 + 1 := hlt
      exact Nat.lt_succ_iff.mp this
  have hsubdeg : (r125Poly P - q).natDegree = 255 := by
    have hlt : q.natDegree < (r125Poly P).natDegree := by
      rw [natDegree_r125Poly P]
      exact lt_of_le_of_lt hqle (by decide : 127 < 255)
    rw [natDegree_sub_eq_left_of_natDegree_lt hlt, natDegree_r125Poly P]
  have hSle : S.card ≤ Fintype.card P.Domain := card_le_univ S
  rw [P.card_domain] at hSle
  set T := (univ : Finset P.Domain) \ S
  have hTcard : T.card = 256 - S.card := by
    rw [card_sdiff_of_subset (subset_univ S), card_univ, P.card_domain]
  have hTle : T.card ≤ 126 := by omega
  have hSne : S.Nonempty := card_pos.mp (by omega)
  have hhdeg : h.natDegree = 255 - S.card := by
    have hne : r125Poly P - q ≠ 0 := by
      intro h0
      rw [h0, natDegree_zero] at hsubdeg
      exact (by decide : ¬ (0 = 255)) hsubdeg
    have hh0 : h ≠ 0 := fun hh0 => by
      rw [hh0, mul_zero] at hh
      exact hne hh
    have : (vanishing P S * h).natDegree = 255 := by rw [← hh, hsubdeg]
    rw [(vanishing_monic P S).natDegree_mul' hh0, natDegree_vanishing] at this
    omega
  have hmul' :
      vanishing P T * (r125Poly P - q) = (X ^ 256 - 1) * h := by
    have hTS : univ \ T = S := by
      simp only [T, sdiff_sdiff_right_self, inf_eq_inter, univ_inter]
    calc
      vanishing P T * (r125Poly P - q)
          = vanishing P T * (vanishing P S * h) := by rw [hh]
      _ = vanishing P T * vanishing P S * h := by rw [mul_assoc]
      _ = vanishing P T * vanishing P (univ \ T) * h := by rw [hTS]
      _ = (X ^ 256 - 1) * h := by rw [vanishing_mul_sdiff]
  have hleft :
      (vanishing P T * (r125Poly P - q)).coeff (T.card + 128) = 1 := by
    rw [mul_sub, coeff_sub, coeff_vanishing_mul_r125Poly_card_add_128 P T hTle]
    have hqt : (vanishing P T * q).coeff (T.card + 128) = 0 := by
      refine coeff_eq_zero_of_natDegree_lt ?_
      rcases eq_or_ne q 0 with rfl | hq0
      · simp only [mul_zero, natDegree_zero]; omega
      · have : (vanishing P T * q).natDegree ≤ T.card + 127 := by
          rw [(vanishing_monic P T).natDegree_mul' hq0, natDegree_vanishing]
          omega
        omega
    rw [hqt, sub_zero]
  have hright : ((X ^ 256 - 1) * h).coeff (T.card + 128) = 0 := by
    rw [sub_mul, coeff_sub, one_mul, coeff_X_pow_mul']
    have hnle : ¬ 256 ≤ T.card + 128 := by omega
    simp only [if_neg hnle, zero_sub, neg_eq_zero]
    refine coeff_eq_zero_of_natDegree_lt ?_
    have : h.natDegree = T.card - 1 := by
      rw [hhdeg, hTcard]
      omega
    omega
  have h10 : (vanishing P T * (r125Poly P - q)).coeff (T.card + 128) = 0 := by
    rw [hmul', hright]
  rw [hleft] at h10
  exact one_ne_zero h10

/-! ### The product fibre and its size -/

/-- The 127-subsets of the domain with product `1`. -/
noncomputable def productFibre : Finset (Finset P.Domain) :=
  ((univ : Finset P.Domain).powersetCard 127).filter
    fun T => (∏ t ∈ T, (t : Fp P)) = 1

/-- Multiplication by a domain element stays in the domain. -/
def mulDomain (ζ t : P.Domain) : P.Domain :=
  ⟨(ζ : Fp P) * (t : Fp P),
    mem_mu_of_pow_eq_one P (by rw [mul_pow, coe_pow_eq_one, coe_pow_eq_one, one_mul])⟩

theorem mulDomain_injective (ζ : P.Domain) :
    Function.Injective (mulDomain P ζ) := by
  intro x y h
  have : (ζ : Fp P) * x = (ζ : Fp P) * y := congrArg Subtype.val h
  exact Subtype.ext (mul_left_cancel₀ (coe_ne_zero P ζ) this)

def invDomain (ζ : P.Domain) : P.Domain :=
  ⟨(ζ : Fp P)⁻¹, inv_mem_mu P ζ.property⟩

def oneDomain : P.Domain := ⟨1, one_mem_mu P⟩

theorem mulDomain_one (t : P.Domain) : mulDomain P (oneDomain P) t = t := by
  apply Subtype.ext
  dsimp [mulDomain, oneDomain]
  exact one_mul (t : Fp P)

theorem mulDomain_assoc (ζ η t : P.Domain) :
    mulDomain P ζ (mulDomain P η t) = mulDomain P (mulDomain P ζ η) t := by
  apply Subtype.ext
  dsimp [mulDomain]
  exact (mul_assoc (ζ : Fp P) (η : Fp P) (t : Fp P)).symm

theorem mulDomain_inv_mul (ζ t : P.Domain) :
    mulDomain P (invDomain P ζ) (mulDomain P ζ t) = t := by
  apply Subtype.ext
  dsimp [mulDomain, invDomain]
  exact inv_mul_cancel_left₀ (coe_ne_zero P ζ) (t : Fp P)

/-- Scaling a 127-set by `ζ ∈ μ₂₅₆`. -/
noncomputable def smulSet (ζ : P.Domain) (T : Finset P.Domain) : Finset P.Domain :=
  T.map ⟨mulDomain P ζ, mulDomain_injective P ζ⟩

theorem card_smulSet (ζ : P.Domain) (T : Finset P.Domain) :
    (smulSet P ζ T).card = T.card :=
  card_map _

theorem prod_smulSet (ζ : P.Domain) (T : Finset P.Domain) :
    (∏ t ∈ smulSet P ζ T, (t : Fp P)) =
      (ζ : Fp P) ^ T.card * ∏ t ∈ T, (t : Fp P) := by
  simp only [smulSet, prod_map, Function.Embedding.coeFn_mk, mulDomain,
    prod_mul_distrib, prod_const]

theorem smulSet_smulSet (ζ η : P.Domain) (T : Finset P.Domain) :
    smulSet P ζ (smulSet P η T) = smulSet P (mulDomain P ζ η) T := by
  ext x
  simp only [smulSet, mem_map, Function.Embedding.coeFn_mk]
  constructor
  · rintro ⟨y, ⟨z, hz, rfl⟩, rfl⟩
    exact ⟨z, hz, (mulDomain_assoc P ζ η z).symm⟩
  · rintro ⟨z, hz, rfl⟩
    exact ⟨mulDomain P η z, ⟨z, hz, rfl⟩, mulDomain_assoc P ζ η z⟩

theorem smulSet_one (T : Finset P.Domain) : smulSet P (oneDomain P) T = T := by
  ext x
  simp only [smulSet, mem_map, Function.Embedding.coeFn_mk]
  constructor
  · rintro ⟨t, ht, rfl⟩
    rwa [mulDomain_one]
  · intro hx
    exact ⟨x, hx, mulDomain_one P x⟩

theorem smulSet_inv_smul (ζ : P.Domain) (T : Finset P.Domain) :
    smulSet P (invDomain P ζ) (smulSet P ζ T) = T := by
  rw [smulSet_smulSet]
  have : mulDomain P (invDomain P ζ) ζ = oneDomain P :=
    Subtype.ext (inv_mul_cancel₀ (coe_ne_zero P ζ))
  rw [this, smulSet_one]

/-- `x ↦ x^{127}` as a self-map of the domain. -/
def pow127 (x : P.Domain) : P.Domain :=
  ⟨(x : Fp P) ^ (127 : ℕ), pow_mem_mu P x.property 127⟩

/-- `x ↦ x^{127}` is injective on `μ₂₅₆` (`gcd(127,256) = 1`). -/
theorem pow127_injective : Function.Injective (pow127 P) := by
  intro x y h
  have hval : (x : Fp P) ^ (127 : ℕ) = (y : Fp P) ^ (127 : ℕ) :=
    congrArg Subtype.val h
  set u := (x : Fp P) * (y : Fp P)⁻¹
  have hu127 : u ^ (127 : ℕ) = 1 := by
    unfold u
    rw [mul_pow, inv_pow, hval, mul_inv_cancel₀ (pow_ne_zero 127 (coe_ne_zero P y))]
  have hu256 : u ^ (256 : ℕ) = 1 := by
    unfold u
    rw [mul_pow, inv_pow, coe_pow_eq_one, coe_pow_eq_one, inv_one, mul_one]
  have hord :=
    Nat.dvd_gcd (orderOf_dvd_of_pow_eq_one hu127) (orderOf_dvd_of_pow_eq_one hu256)
  have hgcd : Nat.gcd 127 256 = 1 := by decide
  rw [hgcd] at hord
  have hu1 : u = 1 := orderOf_eq_one_iff.mp (Nat.dvd_one.mp hord)
  exact Subtype.ext ((mul_inv_eq_one₀ (coe_ne_zero P y)).mp hu1)

theorem pow127_bijective : Function.Bijective (pow127 P) :=
  ⟨pow127_injective P, Finite.injective_iff_surjective.mp (pow127_injective P)⟩

theorem prod_mem_mu (T : Finset P.Domain) : (∏ t ∈ T, (t : Fp P)) ∈ P.mu := by
  refine mem_mu_of_pow_eq_one P ?_
  rw [← prod_pow]
  exact prod_eq_one fun t _ => coe_pow_eq_one P t

/-- Every 127-set is a unique scale of a unique fibre element: the map
`(T, ζ) ↦ ζ • T` is a bijection `productFibre × μ₂₅₆ ≃ {127-subsets}`. -/
theorem card_productFibre :
    (productFibre P).card * 256 = Nat.choose 256 127 := by
  classical
  let ψ : ↥(productFibre P) × P.Domain →
      ↥((univ : Finset P.Domain).powersetCard 127) := fun p =>
    ⟨smulSet P p.2 p.1.1, by
      have hT : p.1.1.card = 127 :=
        (mem_powersetCard.mp (mem_filter.mp p.1.2).1).2
      exact mem_powersetCard.mpr ⟨subset_univ _, by rw [card_smulSet, hT]⟩⟩
  have hinj : Function.Injective ψ := by
    rintro ⟨⟨T₁, hT₁⟩, ζ₁⟩ ⟨⟨T₂, hT₂⟩, ζ₂⟩ h
    have hset : smulSet P ζ₁ T₁ = smulSet P ζ₂ T₂ := congrArg Subtype.val h
    have hP₁ : (∏ t ∈ T₁, (t : Fp P)) = 1 := (mem_filter.mp hT₁).2
    have hP₂ : (∏ t ∈ T₂, (t : Fp P)) = 1 := (mem_filter.mp hT₂).2
    have hTcard₁ : T₁.card = 127 :=
      (mem_powersetCard.mp (mem_filter.mp hT₁).1).2
    have hTcard₂ : T₂.card = 127 :=
      (mem_powersetCard.mp (mem_filter.mp hT₂).1).2
    have hprod :=
      congrArg (fun s : Finset P.Domain => ∏ t ∈ s, (t : Fp P)) hset
    rw [prod_smulSet, prod_smulSet, hTcard₁, hTcard₂, hP₁, hP₂, mul_one, mul_one] at hprod
    have hζ : ζ₁ = ζ₂ := by
      apply pow127_injective P
      exact Subtype.ext hprod
    subst hζ
    have hT : T₁ = T₂ := by
      have := congrArg (smulSet P (invDomain P ζ₁)) hset
      simpa [smulSet_inv_smul] using this
    subst hT
    rfl
  have hsurj : Function.Surjective ψ := by
    intro T
    have hTcard : T.1.card = 127 := (mem_powersetCard.mp T.2).2
    let c : P.Domain := ⟨∏ t ∈ T.1, (t : Fp P), prod_mem_mu P T.1⟩
    obtain ⟨ζ, hζ⟩ := (pow127_bijective P).surjective c
    have hζval : (ζ : Fp P) ^ (127 : ℕ) = ∏ t ∈ T.1, (t : Fp P) :=
      congrArg Subtype.val hζ
    have hmem : smulSet P (invDomain P ζ) T.1 ∈ productFibre P := by
      simp only [productFibre, mem_filter, mem_powersetCard, subset_univ, card_smulSet,
        hTcard, true_and, prod_smulSet]
      have hc0 : (∏ t ∈ T.1, (t : Fp P)) ≠ 0 := by
        intro h0
        have := prod_mem_mu P T.1
        have hpow : (∏ t ∈ T.1, (t : Fp P)) ^ (256 : ℕ) = 1 := (mem_filter.mp this).2
        rw [h0, zero_pow (by decide : (256 : ℕ) ≠ 0)] at hpow
        exact zero_ne_one hpow
      -- `(ζ⁻¹)^{127} * ∏ T = (ζ^{127})⁻¹ * ∏ T = 1`.
      change ((ζ : Fp P)⁻¹) ^ (127 : ℕ) * ∏ t ∈ T.1, (t : Fp P) = 1
      rw [inv_pow, hζval, inv_mul_cancel₀ hc0]
    refine ⟨⟨⟨smulSet P (invDomain P ζ) T.1, hmem⟩, ζ⟩, ?_⟩
    apply Subtype.ext
    change smulSet P ζ (smulSet P (invDomain P ζ) T.1) = T.1
    rw [smulSet_smulSet]
    have hone : mulDomain P ζ (invDomain P ζ) = oneDomain P :=
      Subtype.ext (mul_inv_cancel₀ (coe_ne_zero P ζ))
    rw [hone, smulSet_one]
  have hψ : Function.Bijective ψ := ⟨hinj, hsurj⟩
  have hcardψ := Fintype.card_congr (Equiv.ofBijective ψ hψ)
  have hleft : Fintype.card (↥(productFibre P) × P.Domain) =
      (productFibre P).card * 256 := by
    rw [Fintype.card_prod, Fintype.card_coe, P.card_domain]
  have hright : Fintype.card ↥((univ : Finset P.Domain).powersetCard 127) =
      Nat.choose 256 127 := by
    rw [Fintype.card_coe, card_powersetCard, card_univ, P.card_domain]
  omega

/-! ### Binomial bound: `C(256,127) ≥ 2^{144}` -/

private theorem nat_sub_256_127 : 256 - 127 = 129 :=
  Nat.sub_eq_of_eq_add (rfl : 256 = 127 + 129)

set_option maxRecDepth 4096 in
private theorem choose_256_128_mul_128 :
    Nat.choose 256 128 * 128 = Nat.choose 256 127 * 129 :=
  nat_sub_256_127 ▸ Nat.choose_succ_right_eq 256 127

set_option exponentiation.threshold 400 in
theorem choose_256_127_ge_two_pow_144 : 2 ^ 144 ≤ Nat.choose 256 127 := by
  have hsum := Nat.sum_range_choose (n := 256)
  have hmax : ∀ k ∈ range 257, Nat.choose 256 k ≤ Nat.choose 256 128 :=
    fun k _ => Nat.choose_le_middle k 256
  have hle := sum_le_sum hmax
  have hcentral : 2 ^ 256 ≤ 257 * Nat.choose 256 128 := by
    have hconst :
        ∑ k ∈ range 257, Nat.choose 256 128 =
          (range 257).card * Nat.choose 256 128 := by
      rw [sum_const, nsmul_eq_mul, Nat.cast_id]
    calc
      2 ^ 256 = ∑ k ∈ range 257, Nat.choose 256 k := hsum.symm
      _ ≤ ∑ k ∈ range 257, Nat.choose 256 128 := hle
      _ = (range 257).card * Nat.choose 256 128 := hconst
      _ = 257 * Nat.choose 256 128 := by rw [card_range]
  have hid := choose_256_128_mul_128
  have hbig : 2 ^ 256 * 128 ≤ 257 * Nat.choose 256 127 * 129 := by
    have hmul := Nat.mul_le_mul_right 128 hcentral
    have hr : 257 * Nat.choose 256 128 * 128 = 257 * Nat.choose 256 127 * 129 := by
      rw [mul_assoc, hid, mul_assoc]
    rw [hr] at hmul
    exact hmul
  have hcmp : 257 * 129 * 2 ^ 144 ≤ 2 ^ 256 * 128 := by
    have h1 : 257 * 129 ≤ 2 ^ 16 := by decide
    have h2 : 257 * 129 * 2 ^ 144 ≤ 2 ^ 16 * 2 ^ 144 := Nat.mul_le_mul_right _ h1
    have h3 : 2 ^ 16 * 2 ^ 144 = 2 ^ 160 := (pow_add 2 16 144).symm
    have h4 : 2 ^ 256 * 128 = 2 ^ 256 * 2 ^ 7 := by
      rw [show (128 : ℕ) = 2 ^ 7 from rfl]
    have h5 : 2 ^ 160 ≤ 2 ^ 256 * 2 ^ 7 := by
      have : 2 ^ 160 ≤ 2 ^ (256 + 7) :=
        Nat.pow_le_pow_right (by decide : 0 < 2) (by decide : 160 ≤ 256 + 7)
      rwa [pow_add] at this
    calc
      257 * 129 * 2 ^ 144 ≤ 2 ^ 16 * 2 ^ 144 := h2
      _ = 2 ^ 160 := h3
      _ ≤ 2 ^ 256 * 2 ^ 7 := h5
      _ = 2 ^ 256 * 128 := h4.symm
  have hmul : (257 * 129) * (2 ^ 144) ≤ (257 * 129) * Nat.choose 256 127 := by
    have h1 : 257 * 129 * 2 ^ 144 ≤ 257 * Nat.choose 256 127 * 129 :=
      le_trans hcmp hbig
    have h2 : 257 * Nat.choose 256 127 * 129 = 257 * 129 * Nat.choose 256 127 := by
      rw [mul_assoc, mul_comm (Nat.choose 256 127), ← mul_assoc]
    rw [h2] at h1
    exact h1
  exact Nat.le_of_mul_le_mul_left hmul (by decide : 0 < 257 * 129)

theorem card_productFibre_ge : 2 ^ 136 ≤ (productFibre P).card := by
  have h := card_productFibre P
  have hge := choose_256_127_ge_two_pow_144
  have h1 : 2 ^ 144 ≤ (productFibre P).card * 256 := by
    rw [h]
    exact hge
  have h256 : (256 : ℕ) = 2 ^ 8 := by decide
  rw [h256] at h1
  have hpow : 2 ^ 136 * 2 ^ 8 = 2 ^ 144 := by rw [← pow_add]
  rw [← hpow] at h1
  exact Nat.le_of_mul_le_mul_right h1 (pow_pos (by decide) 8)

/-! ### O1 -/

/-- **O1 holds**: the R125 word has at least `2^{136}` list elements at
agreement 129. -/
theorem r125FamilyCount : P.R125FamilyCount := by
  classical
  refine ⟨r125Word P, ?_⟩
  let f : Finset P.Domain → (P.Domain → Fp P) := fun T =>
    fun i => eval (i : Fp P) (interpolant P (univ \ T))
  have hf : ∀ T ∈ productFibre P,
      f T ∈ listAt (P.code : Set (P.Domain → Fp P)) sAttack (r125Word P) := by
    intro T hT
    obtain ⟨hmem, hprod⟩ := mem_filter.mp hT
    have hcard : T.card = 127 := (mem_powersetCard.mp hmem).2
    exact interpolant_mem_listAt P hcard hprod
  have hinj : Set.InjOn f (productFibre P : Set (Finset P.Domain)) := by
    intro T₁ hT₁ T₂ hT₂ hf12
    by_contra hne
    have hcard₁ : T₁.card = 127 :=
      (mem_powersetCard.mp (mem_filter.mp hT₁).1).2
    have hcard₂ : T₂.card = 127 :=
      (mem_powersetCard.mp (mem_filter.mp hT₂).1).2
    have hprod₁ : (∏ t ∈ T₁, (t : Fp P)) = 1 := (mem_filter.mp hT₁).2
    set q := interpolant P (univ \ T₁)
    have hq : q.degree < (128 : WithBot ℕ) :=
      interpolant_degree_lt_of_prod_eq_one P hcard₁ hprod₁
    have hsubset :
        ((univ \ T₁) ∪ (univ \ T₂) : Finset P.Domain) ⊆
          agreeSet (r125Word P) (f T₁) := by
      intro x hx
      cases mem_union.mp hx with
      | inl hx =>
        simp only [agreeSet, mem_filter, mem_univ, true_and]
        exact (eval_interpolant_mem P hx).symm
      | inr hx =>
        simp only [agreeSet, mem_filter, mem_univ, true_and]
        change r125Word P x = eval (x : Fp P) (interpolant P (univ \ T₁))
        have heq : eval (x : Fp P) (interpolant P (univ \ T₁)) =
            eval (x : Fp P) (interpolant P (univ \ T₂)) := congrFun hf12 x
        rw [heq]
        exact (eval_interpolant_mem P hx).symm
    have hU : 130 ≤ ((univ \ T₁) ∪ (univ \ T₂) : Finset P.Domain).card := by
      have hcap : (T₁ ∩ T₂).card ≤ 126 := by
        have hne' : T₁ ∩ T₂ ≠ T₁ := by
          intro heq
          have hsub : T₁ ⊆ T₂ := by
            rw [← heq]
            exact inter_subset_right
          have heq12 : T₁ = T₂ :=
            eq_of_subset_of_card_le hsub (by rw [hcard₁, hcard₂])
          exact hne heq12
        have hlt : (T₁ ∩ T₂).card < T₁.card :=
          card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨inter_subset_left, hne'⟩)
        omega
      have : ((univ \ T₁) ∪ (univ \ T₂)) = univ \ (T₁ ∩ T₂) := by
        ext x; simp only [mem_union, mem_sdiff, mem_inter, mem_univ, true_and]
        constructor <;> intro h <;> tauto
      rw [this, card_sdiff_of_subset (subset_univ _), card_univ, P.card_domain]
      omega
    have hge : 130 ≤ (agreeSet (r125Word P) (f T₁)).card :=
      le_trans hU (card_le_card hsubset)
    exact not_agrees_r125_of_card_ge_130 P hq hge fun x hx =>
      (mem_filter.mp hx).2
  have hcount :
      (productFibre P).card ≤
        listSizeAt (P.code : Set (P.Domain → Fp P)) sAttack (r125Word P) := by
    have hncard := Set.ncard_le_ncard_of_injOn (s := (productFibre P : Set _))
      (t := listAt (P.code : Set (P.Domain → Fp P)) sAttack (r125Word P))
      f hf hinj (Set.toFinite _)
    simpa [listSizeAt, Set.ncard_coe_finset] using hncard
  exact le_trans (card_productFibre_ge P) hcount

/-- **T1 holds**, by composing O1 with `T1_of_R125FamilyCount`. -/
theorem t1 : P.T1 := T1_of_R125FamilyCount P (r125FamilyCount P)

end PrizeField

end TerminalLean
