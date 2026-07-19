/-
Proxigap: the locator correspondence — max-fiber = RS list size, with equality
(`locator_correspondence.md`).

The list grand challenge and the max-fiber problem `Λ_max = max_z X_z` are the same
count.  The bridge is the **locator correspondence**: fixing the truncated
symmetric data `E_w(M) = z` fixes the top `w` coefficients of the locator
`σ_M = ∏_{a∈M}(X − a)`, leaving exactly `k = m − w` free — which is precisely a
degree-`<k` message polynomial.  Writing `T` for the prescribed degree-`m` prefix
and taking the received word `f := −T`, the message `R := σ_M − T` agrees with `f`
on **exactly** `M`.

This module machine-checks that bridge:

* `locator_eval_eq_zero_iff` — `σ_M(b) = 0 ↔ b ∈ M`.
* `locator_agreement_eq` — **the identity**: the agreement set of `σ_M − T` with
  `−T` on any domain `D ⊇ M` is exactly `M`.  No hypothesis on `T`.
* `locator_sub_degree_lt` — degree bookkeeping: if `T` matches `σ_M` in every
  coefficient of index `≥ k` (the fiber condition `E_w(M)=z`), then `σ_M − T` is a
  degree-`<k` message.
* `agreement_card_le` — the converse half: against a monic degree-`m` prefix, no
  degree-`<m` message agrees on more than `m` points.

Together: every fiber member yields a codeword at agreement exactly `m`, and no
codeword beats `m` — the two halves of `X_z = |L(f_z, δ)|`.  Verified numerically
both ways in `experiments/verify_locator_correspondence.py`.

Standard axioms.  Import-light (`Proxigap.Basic`).
-/
import Proxigap.Basic

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-- The locator (vanishing) polynomial `σ_M = ∏_{a∈M}(X − a)` of a finite set. -/
noncomputable def locator (M : Finset F) : Polynomial F := ∏ a ∈ M, (X - C a)

omit [DecidableEq F] in
/-- `σ_M` vanishes exactly on `M`. -/
theorem locator_eval_eq_zero_iff (M : Finset F) (b : F) :
    (locator M).eval b = 0 ↔ b ∈ M := by
  simp [locator, eval_prod, Finset.prod_eq_zero_iff, sub_eq_zero]

/-- **The locator agreement identity.**  For *any* prefix `T`, the message
`σ_M − T` agrees with the received word `−T` on exactly `M`.  This is the
"no slack" content of the correspondence: the agreement set is not merely large,
it is `M` on the nose. -/
theorem locator_agreement_eq (D M : Finset F) (hMD : M ⊆ D) (T : Polynomial F) :
    D.filter (fun b => (locator M - T).eval b = -(T.eval b)) = M := by
  ext b
  simp only [mem_filter, eval_sub]
  constructor
  · rintro ⟨-, h⟩
    rw [sub_eq_iff_eq_add] at h
    exact (locator_eval_eq_zero_iff M b).mp (by simpa using h)
  · intro hb
    refine ⟨hMD hb, ?_⟩
    rw [(locator_eval_eq_zero_iff M b).mpr hb, zero_sub]

/-- Cardinality form: the agreement is exactly `|M|`. -/
theorem locator_agreement_card (D M : Finset F) (hMD : M ⊆ D) (T : Polynomial F) :
    (D.filter (fun b => (locator M - T).eval b = -(T.eval b))).card = M.card := by
  rw [locator_agreement_eq D M hMD T]

omit [DecidableEq F] in
/-- **Degree bookkeeping.**  If the prefix `T` matches the locator in every
coefficient of index `≥ k` — which is exactly the fiber condition `E_w(M) = z`
with `k = m − w` — then `σ_M − T` is a legitimate degree-`<k` message. -/
theorem locator_sub_degree_lt (M : Finset F) (T : Polynomial F) (k : ℕ)
    (h : ∀ i, k ≤ i → (locator M).coeff i = T.coeff i) :
    (locator M - T).degree < (k : WithBot ℕ) := by
  rw [degree_lt_iff_coeff_zero]
  intro i hi
  have hik : k ≤ i := by exact_mod_cast hi
  simp [coeff_sub, h i hik]

/-- **The converse half.**  Against a monic degree-`m` prefix `T`, a message `R` of
degree `< deg T` can agree with the word `−T` on at most `m` points: the agreement
set is the root set of the monic degree-`m` polynomial `T + R`. -/
theorem agreement_card_le (D : Finset F) (T R : Polynomial F)
    (hT : T.Monic) (hR : R.degree < T.degree) :
    (D.filter (fun b => R.eval b = -(T.eval b))).card ≤ T.natDegree := by
  classical
  have hTR : (T + R).Monic := hT.add_of_left hR
  have hdeg : (T + R).natDegree = T.natDegree := by
    have := Polynomial.degree_add_eq_left_of_degree_lt hR
    simp [Polynomial.natDegree, this]
  have hne : T + R ≠ 0 := hTR.ne_zero
  -- the agreement set injects into the roots of `T + R`
  have hsub : D.filter (fun b => R.eval b = -(T.eval b)) ⊆ (T + R).roots.toFinset := by
    intro b hb
    rw [mem_filter] at hb
    have : (T + R).eval b = 0 := by
      rw [eval_add, hb.2]; ring
    simpa [Multiset.mem_toFinset, mem_roots, hne] using this
  calc (D.filter (fun b => R.eval b = -(T.eval b))).card
      ≤ (T + R).roots.toFinset.card := Finset.card_le_card hsub
    _ ≤ Multiset.card (T + R).roots := (T + R).roots.toFinset_card_le
    _ ≤ (T + R).natDegree := (T + R).card_roots'
    _ = T.natDegree := hdeg

end Proxigap
