/-
# TerminalLean.Pencil — the quotient pencil: T2's engine, machine-checked

**What this file says.**  Round 331-C's MCA attack works through one pencil,
built from any word `w` with a large list.  Fix a point `z` outside the
evaluation domain and consider the line with

  first word `f₁ = w/(x - z)`   and   direction `f₂ = 1/(x - z)`.

Two facts make it an attack, and both are proved here:

* **The deep hole** (`not_agreesOn_inv_sub`): the direction `1/(x - z)`
  never agrees with a codeword on more than `k` points — if it did, the
  polynomial `(X - z)·q - 1` of degree `≤ k` would vanish at more than `k`
  distinct points, hence identically, yet it evaluates to `-1` at `z`.
  So the *pair* never jointly agrees, and Definition 4.3's mutual clause
  never deletes a witness.
* **The transfer** (`quotient_transfer`): every list element of `w` — a
  polynomial `q` of degree `< k` agreeing with `w` on a set `S` of at least
  `s > k` positions — hands the pencil the bad challenge `γ = -q(z)`:
  the member `f₁ + γ·f₂ = (w - q(z))/(x - z)` agrees on all of `S` with the
  codeword `(q - q(z))/(X - z)` (a polynomial of degree `< k`, since `z` is
  a root of the numerator).

Consequently (`quotient_badValues_subset`, `ncard_badValues_le`), the
pencil's bad-challenge count dominates the number of *distinct values*
`-q(z)` over the list.  What remains of T2 after this file is analytic, not
algebraic: choosing `z` so that many list elements take distinct values
([ABF26] Claim B.1's averaging), and instantiating `w` with T1's word.

This module needs no finiteness of the index set and no size hypotheses
beyond `k < s`: the algebra is uniform in the domain.
-/
import TerminalLean.RS
import TerminalLean.List
import TerminalLean.MCA
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.Roots

namespace TerminalLean

open Polynomial

variable {F : Type*} [Field F] [DecidableEq F] {ι : Type*}
variable {v : ι → F} {z : F} {k s : ℕ}

/-- **The deep hole.**  If the evaluation points are distinct and avoid `z`,
the word `i ↦ (v i - z)⁻¹` agrees with no codeword of `RS v k` on any set of
more than `k` positions.

**Paper proof.**  Suppose a polynomial `q` of degree `< k` matches
`(v i - z)⁻¹` on `S`.  Then `r := (X - z)·q - 1` vanishes at the `|S| > k`
distinct points `v i`, `i ∈ S`, while `deg r ≤ k` — so `r = 0`.  But
`r(z) = -1 ≠ 0`.  ∎ -/
theorem not_agreesOn_inv_sub (hv : Function.Injective v) (hz : ∀ i, v i ≠ z)
    {S : Finset ι} (hS : k < S.card) :
    ¬ AgreesOn (RS v k : Set (ι → F)) S (fun i => (v i - z)⁻¹) := by
  rintro ⟨c, hc, hfc⟩
  obtain ⟨q, hq, hcq⟩ := mem_RS_iff.mp hc
  -- Rule out the zero polynomial: it would force `(v i - z)⁻¹ = 0`.
  rcases eq_or_ne q 0 with rfl | hq0
  · obtain ⟨i, hi⟩ := Finset.card_pos.mp (Nat.lt_of_le_of_lt (Nat.zero_le k) hS)
    have h0 : (v i - z)⁻¹ = 0 := by
      have h1 : (v i - z)⁻¹ = c i := hfc i hi
      rw [hcq i, Polynomial.eval_zero] at h1
      exact h1
    exact sub_ne_zero.mpr (hz i) (inv_eq_zero.mp h0)
  -- The polynomial that will be zero and nonzero at once:
  set r : Polynomial F := (Polynomial.X - Polynomial.C z) * q - 1 with hrdef
  -- `r` vanishes at every evaluation point of `S` …
  have hre : ∀ x ∈ S.image v, r.eval x = 0 := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    have h1 : (v i - z)⁻¹ = c i := hfc i hi
    rw [hrdef]
    simp only [Polynomial.eval_sub, Polynomial.eval_mul, Polynomial.eval_X,
      Polynomial.eval_C, Polynomial.eval_one]
    rw [← hcq i, ← h1, mul_inv_cancel₀ (sub_ne_zero.mpr (hz i)), sub_self]
  -- … which are more than its degree many distinct points, so `r = 0`.
  have hqd : q.natDegree < k := (Polynomial.natDegree_lt_iff_degree_lt hq0).mpr hq
  have hmul : ((Polynomial.X - Polynomial.C z) * q).natDegree ≤ k := by
    refine le_trans Polynomial.natDegree_mul_le ?_
    rw [Polynomial.natDegree_X_sub_C]
    omega
  have hrdeg : r.natDegree ≤ k := by
    rw [hrdef]
    refine le_trans (Polynomial.natDegree_sub_le _ _) ?_
    simp only [Polynomial.natDegree_one]
    exact max_le hmul (Nat.zero_le k)
  have hr0 : r = 0 := by
    refine Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero' r (S.image v) hre ?_
    rw [Finset.card_image_of_injective _ hv]
    exact Nat.lt_of_le_of_lt hrdeg hS
  -- But `r(z) = -1`.
  have h' := congrArg (Polynomial.eval z) hr0
  rw [hrdef] at h'
  simp only [Polynomial.eval_sub, Polynomial.eval_mul, Polynomial.eval_X,
    Polynomial.eval_C, Polynomial.eval_one, Polynomial.eval_zero, sub_self,
    zero_mul, zero_sub] at h'
  exact one_ne_zero (neg_eq_zero.mp h')

/-- **The quotient transfer** (331-C's engine).  If a polynomial `q` of
degree `< k` agrees with `w` on at least `s > k` positions, then
`γ = -q(z)` is a bad challenge of the quotient pencil at threshold `s`.

**Paper proof.**  Since `z` is a root of `q - q(z)`, the quotient
`h = (q - q(z))/(X - z)` is a polynomial of degree `< k`, i.e. a codeword.
On the agreement set, `f₁ + γ·f₂ = (w - q(z))/(x - z) = (q - q(z))/(x - z)`
evaluates to `h` — so the member agrees on all of `S`; and the pair never
jointly agrees, by the deep hole.  ∎ -/
theorem quotient_transfer (hv : Function.Injective v) (hz : ∀ i, v i ≠ z)
    (hks : k < s) {w : ι → F} {q : Polynomial F} (hq : q.degree < (k : WithBot ℕ))
    {S : Finset ι} (hcard : s ≤ S.card) (hagree : ∀ i ∈ S, w i = q.eval (v i)) :
    (-q.eval z) ∈ mcaBadSet (RS v k : Set (ι → F)) s
      (fun i => w i * (v i - z)⁻¹) (fun i => (v i - z)⁻¹) := by
  -- The codeword the member will match: `h = (q - q(z)) /ₘ (X - z)`.
  set h : Polynomial F :=
    (q - Polynomial.C (q.eval z)) /ₘ (Polynomial.X - Polynomial.C z) with hhdef
  have hroot : (q - Polynomial.C (q.eval z)).IsRoot z := by
    simp [Polynomial.IsRoot]
  have hh : (Polynomial.X - Polynomial.C z) * h = q - Polynomial.C (q.eval z) :=
    Polynomial.mul_divByMonic_eq_iff_isRoot.mpr hroot
  -- `h` has degree `< k` (splitting on whether the numerator is zero).
  have hdeg : h.degree < (k : WithBot ℕ) := by
    rcases eq_or_ne (q - Polynomial.C (q.eval z)) 0 with h0 | h0
    · rw [hhdef, h0, Polynomial.zero_divByMonic, Polynomial.degree_zero]
      exact_mod_cast WithBot.bot_lt_coe k
    · -- `deg h < deg (q - q(z)) ≤ k` by monic division.
      refine lt_of_lt_of_le
        (Polynomial.degree_divByMonic_lt _ _ h0 ?_) ?_
      · rw [Polynomial.degree_X_sub_C]
        exact_mod_cast Nat.zero_lt_one
      · refine le_trans (Polynomial.degree_sub_le _ _)
          (max_le (le_of_lt hq) (le_trans Polynomial.degree_C_le ?_))
        exact_mod_cast Nat.zero_le k
  -- Assemble the badness witness: the set `S` itself.
  refine ⟨S, hcard, ?_, ?_⟩
  · -- The member at `γ = -q(z)` agrees with (the evaluation of) `h` on `S`.
    refine ⟨fun i => h.eval (v i), mem_RS_iff.mpr ⟨h, hdeg, fun _ => rfl⟩,
      fun i hi => ?_⟩
    have hne : v i - z ≠ 0 := sub_ne_zero.mpr (hz i)
    -- Evaluate `(X - z)·h = q - q(z)` at `v i`:
    have hev : (v i - z) * h.eval (v i) = q.eval (v i) - q.eval z := by
      have h' := congrArg (Polynomial.eval (v i)) hh
      simp only [Polynomial.eval_mul, Polynomial.eval_sub, Polynomial.eval_X,
        Polynomial.eval_C] at h'
      exact h'
    -- Position-wise: `(w i - q(z))·(v i - z)⁻¹ = h(v i)`.
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    rw [hagree i hi]
    have hkey : (q.eval (v i) - q.eval z) * (v i - z)⁻¹ = h.eval (v i) := by
      rw [← hev, mul_comm (v i - z) (h.eval (v i)), mul_assoc,
        mul_inv_cancel₀ hne, mul_one]
    linear_combination hkey
  · -- The pair never jointly agrees: the direction is the deep hole.
    intro hpair
    exact not_agreesOn_inv_sub hv hz (Nat.lt_of_lt_of_le hks hcard) hpair.2

/-- The value set the transfer realises, packaged: every value `-q(z)` over
polynomials with an `s`-point agreement is a bad challenge. -/
theorem quotient_badValues_subset (hv : Function.Injective v)
    (hz : ∀ i, v i ≠ z) (hks : k < s) (w : ι → F) :
    {γ : F | ∃ q : Polynomial F, q.degree < (k : WithBot ℕ) ∧
        (∃ S : Finset ι, s ≤ S.card ∧ ∀ i ∈ S, w i = q.eval (v i)) ∧
        γ = -q.eval z} ⊆
      mcaBadSet (RS v k : Set (ι → F)) s
        (fun i => w i * (v i - z)⁻¹) (fun i => (v i - z)⁻¹) := by
  rintro γ ⟨q, hq, ⟨S, hS, hagree⟩, rfl⟩
  exact quotient_transfer hv hz hks hq hS hagree

/-- Counting form: the pencil's bad-challenge count dominates the number of
distinct values `-q(z)`.  (Lower-bounding *that* — [ABF26] Claim B.1's
averaging over `z` — plus instantiating `w` with T1's word is what remains
of T2.) -/
theorem ncard_badValues_le [Fintype F] (hv : Function.Injective v)
    (hz : ∀ i, v i ≠ z) (hks : k < s) (w : ι → F) :
    {γ : F | ∃ q : Polynomial F, q.degree < (k : WithBot ℕ) ∧
        (∃ S : Finset ι, s ≤ S.card ∧ ∀ i ∈ S, w i = q.eval (v i)) ∧
        γ = -q.eval z}.ncard ≤
      mcaBadCount (RS v k : Set (ι → F)) s
        (fun i => w i * (v i - z)⁻¹) (fun i => (v i - z)⁻¹) :=
  Set.ncard_le_ncard (quotient_badValues_subset hv hz hks w) (Set.toFinite _)

/-- Bridge to Definition 2.8: every element of the list of `w` at threshold
`s` supplies the polynomial the transfer consumes — its own interpolant,
with the agreement set as the witness set.  This makes the T2 chain
compositional: `listAt → (q, S) → -q(z) ∈ mcaBadSet`. -/
theorem exists_poly_of_mem_listAt [Fintype ι] [DecidableEq ι] {w c : ι → F}
    (hc : c ∈ listAt (RS v k : Set (ι → F)) s w) :
    ∃ q : Polynomial F, q.degree < (k : WithBot ℕ) ∧
      ∃ S : Finset ι, s ≤ S.card ∧ ∀ i ∈ S, w i = q.eval (v i) := by
  obtain ⟨hcC, hcard⟩ := hc
  obtain ⟨q, hq, hcq⟩ := mem_RS_iff.mp hcC
  refine ⟨q, hq, agreeSet w c, hcard, fun i hi => ?_⟩
  -- On the agreement set, `w` equals `c`, which is the evaluation of `q`.
  have hwi : w i = c i := by simpa [agreeSet] using hi
  rw [hwi, hcq i]

end TerminalLean
