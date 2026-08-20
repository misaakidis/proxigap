/-
# TerminalLean.Chain.Locator — A9, the locator dictionary

**What this file says, in plain mathematics.**  CHAIN A8 turns "does the word
`f` agree with a codeword on the set `S`?" into "is the *syndrome* `R_S(f)`
zero?", where `R_S : 𝔽^n → 𝔽^S/𝒞|_S` and the syndrome length is the **rung**
`a = |S| − κ`.  **A9 makes the syndrome concrete** for a Reed–Solomon code on
*any* evaluation domain `𝒟 ⊆ 𝔽`:

> `R_S(f)` = the top `a` coefficients (degrees `n−1, …, n−a`) of
> `V_T(x)·f̂(x) mod Z_𝒟(x)`, where `T = 𝒟 ∖ S` is the error support,
> `V_T = ∏_{t∈T}(x−t)` its locator, and `Z_𝒟 = ∏_{d∈𝒟}(x−d) = V_S·V_T`.

*Certification is one convolution of the word with its error locator.*  This
is the bridge from Part A (linear algebra, any code) to Part B (symmetric
functions of the error support), and it is the only place in the chain where
the code's Reed–Solomon structure is used before Part C.

**The proof, in two lines** (CHAIN A9 verbatim).  `f` agrees with `c`,
`deg c < κ`, on `S` ⟺ `V_S ∣ (f̂ − c)` ⟺ `V_T f̂ ≡ V_T c (mod Z_𝒟)` with
`deg(V_T c) < n − a`; conversely `Z_𝒟 = V_S V_T` forces `V_T ∣ P` for
`P := V_T f̂ mod Z_𝒟`, and `c := P/V_T` has degree `< κ`.

**Bookkeeping note.**  `n − a = m + κ` where `m = |T|`, so the statements below
are phrased with `m + κ`, which needs no truncated subtraction.  CHAIN's
reserved symbols (Part 0): `κ` the dimension, `a` the rung, `s = κ + a`,
`m = n − s`.

**How to read the Lean.**  `vanish S` is `V_S`; `p %ₘ q` is the remainder of
`p` on division by the *monic* polynomial `q` (Lean's `modByMonic`);
`p.degree < (k : WithBot ℕ)` is "`deg p < k`", with `⊥` the degree of `0`.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import Mathlib.Tactic
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.BigOperators

namespace TerminalLean.Chain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### The vanishing polynomial (the locator) -/

/-- `V_X(x) = ∏_{t ∈ X}(x − t)` — CHAIN's standing notation (Part 0).  With
`X = T` the error support this is the **error locator**; with `X = 𝒟` it is
`Z_𝒟`, the domain's own vanishing polynomial. -/
noncomputable def vanish (X : Finset F) : F[X] := ∏ x ∈ X, (Polynomial.X - C x)

omit [DecidableEq F] in
theorem vanish_monic (X : Finset F) : (vanish X).Monic :=
  monic_prod_X_sub_C _ X

omit [DecidableEq F] in
theorem natDegree_vanish (X : Finset F) : (vanish X).natDegree = X.card := by
  rw [vanish, natDegree_prod_of_monic _ _ fun x _ => monic_X_sub_C x]
  simp

omit [DecidableEq F] in
theorem degree_vanish (X : Finset F) : (vanish X).degree = (X.card : WithBot ℕ) := by
  rw [Polynomial.degree_eq_natDegree (vanish_monic X).ne_zero, natDegree_vanish]

omit [DecidableEq F] in
theorem vanish_eval_eq_zero {X : Finset F} {x : F} (hx : x ∈ X) :
    (vanish X).eval x = 0 := by
  rw [vanish, eval_prod, Finset.prod_eq_zero hx]
  simp

/-- **`Z_𝒟 = V_S · V_T`** — the factorization that drives A9: the domain's
vanishing polynomial splits along a witness set and its error support. -/
theorem vanish_split {S D : Finset F} (hSD : S ⊆ D) :
    vanish D = vanish (D \ S) * vanish S := by
  rw [vanish, vanish, vanish, Finset.prod_sdiff hSD]

/-- A polynomial vanishing on `S` is divisible by `V_S` (the points of a
`Finset` are distinct, so the roots come with multiplicity one). -/
theorem vanish_dvd_of_eval_eq_zero {S : Finset F} {p : F[X]}
    (h : ∀ x ∈ S, p.eval x = 0) : vanish S ∣ p := by
  rcases eq_or_ne p 0 with rfl | hp
  · exact dvd_zero _
  have hmul : vanish S = (S.val.map fun a => Polynomial.X - C a).prod := rfl
  rw [hmul, Multiset.prod_X_sub_C_dvd_iff_le_roots hp,
    Multiset.le_iff_subset S.nodup]
  intro x hx
  exact Multiset.mem_toFinset.1 (by
    simpa [Polynomial.mem_roots, hp, Polynomial.IsRoot] using h x hx)

/-! ### Degree bookkeeping against a monic factor -/

omit [DecidableEq F] in
theorem degree_mul_lt_of_degree_lt {p q : F[X]} {d e : ℕ} (hp : p.degree = (d : WithBot ℕ))
    (hq : q.degree < (e : WithBot ℕ)) : (p * q).degree < ((d + e : ℕ) : WithBot ℕ) := by
  rcases eq_or_ne q 0 with rfl | hq0
  · simp
  have hqnat : q.natDegree < e := by
    rw [Polynomial.degree_eq_natDegree hq0] at hq
    exact_mod_cast hq
  rw [Polynomial.degree_mul, hp, Polynomial.degree_eq_natDegree hq0]
  exact_mod_cast Nat.add_lt_add_left hqnat d

omit [DecidableEq F] in
theorem degree_lt_of_degree_mul_lt {p q : F[X]} {d e : ℕ} (hp : p.degree = (d : WithBot ℕ))
    (h : (p * q).degree < ((d + e : ℕ) : WithBot ℕ)) : q.degree < (e : WithBot ℕ) := by
  rcases eq_or_ne q 0 with rfl | hq0
  · simp
  rw [Polynomial.degree_mul, hp, Polynomial.degree_eq_natDegree hq0] at h
  rw [Polynomial.degree_eq_natDegree hq0]
  have hsum : d + q.natDegree < d + e := by exact_mod_cast h
  exact_mod_cast Nat.lt_of_add_lt_add_left hsum

/-! ### A9 -/

/-- **A9 · the locator dictionary.**  For a Reed–Solomon code of dimension `κ`
on the domain `𝒟`, a witness set `S ⊆ 𝒟` and error support `T = 𝒟 ∖ S`:

> `f̂` agrees on `S` with some codeword  ⟺  `deg (V_T·f̂ mod Z_𝒟) < |T| + κ`,

i.e. exactly the top `a = |S| − κ` coefficients (degrees `n−1, …, n−a`) of the
reduced convolution vanish.  **Certification is one convolution of the word
with its error locator.** -/
theorem locator_dictionary {D S : Finset F} (hSD : S ⊆ D) {κ : ℕ} (hκ : κ ≤ S.card)
    (f : F[X]) :
    (∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧ ∀ x ∈ S, f.eval x = c.eval x)
      ↔ (vanish (D \ S) * f %ₘ vanish D).degree < (((D \ S).card + κ : ℕ) : WithBot ℕ) := by
  classical
  have hZ : vanish D = vanish (D \ S) * vanish S := vanish_split hSD
  have hZmonic : (vanish D).Monic := vanish_monic D
  have hVTmonic : (vanish (D \ S)).Monic := vanish_monic (D \ S)
  have hcard : (D \ S).card + S.card = D.card := Finset.card_sdiff_add_card_eq_card hSD
  -- `m + κ ≤ n`, so a remainder of degree `< m + κ` is already reduced.
  have hle : ((D \ S).card + κ : ℕ) ≤ (D.card : ℕ) := by omega
  constructor
  · -- (⇒) `V_S ∣ f − c`, so `V_T f ≡ V_T c (mod Z_𝒟)`, and `deg (V_T c) < m + κ`.
    rintro ⟨c, hcdeg, hagree⟩
    obtain ⟨g, hg⟩ : vanish S ∣ f - c :=
      vanish_dvd_of_eval_eq_zero fun x hx => by rw [eval_sub, hagree x hx, sub_self]
    have hsub : vanish D ∣ vanish (D \ S) * f - vanish (D \ S) * c := by
      refine ⟨g, ?_⟩
      rw [← mul_sub, hg, hZ]
      ring
    have hdegVTc : (vanish (D \ S) * c).degree < (((D \ S).card + κ : ℕ) : WithBot ℕ) :=
      degree_mul_lt_of_degree_lt (degree_vanish _) hcdeg
    rw [Polynomial.modByMonic_eq_of_dvd_sub hZmonic hsub,
      (Polynomial.modByMonic_eq_self_iff hZmonic).2
        (lt_of_lt_of_le hdegVTc (by rw [degree_vanish]; exact_mod_cast hle))]
    exact hdegVTc
  · -- (⇐) `Z_𝒟 = V_S V_T` forces `V_T ∣ P`; then `c := P / V_T` works.
    intro hdeg
    set P : F[X] := vanish (D \ S) * f %ₘ vanish D with hP
    have hdvdZ : vanish D ∣ P - vanish (D \ S) * f := Polynomial.dvd_modByMonic_sub _ _
    have hdvdVT : vanish (D \ S) ∣ P := by
      obtain ⟨u, hu⟩ := hdvdZ
      refine ⟨vanish S * u + f, ?_⟩
      have : P = vanish D * u + vanish (D \ S) * f := by rw [← hu]; ring
      rw [this, hZ]; ring
    set c : F[X] := P /ₘ vanish (D \ S) with hc
    have hPc : vanish (D \ S) * c = P := by
      have h0 : P %ₘ vanish (D \ S) = 0 :=
        (Polynomial.modByMonic_eq_zero_iff_dvd hVTmonic).2 hdvdVT
      have := Polynomial.modByMonic_add_div P (vanish (D \ S))
      rw [h0, zero_add] at this
      exact this
    refine ⟨c, degree_lt_of_degree_mul_lt (degree_vanish _) (by rw [hPc]; exact hdeg), ?_⟩
    -- `f − c = V_S · q` vanishes on `S`.
    intro x hx
    obtain ⟨q, hq⟩ := hdvdZ
    have hfc : vanish (D \ S) * (f - c) = vanish D * (-q) := by
      rw [mul_sub, hPc]
      have : P = vanish D * q + vanish (D \ S) * f := by rw [← hq]; ring
      rw [this]; ring
    have hVTne : (vanish (D \ S)).eval x ≠ 0 := by
      rw [vanish, eval_prod]
      refine Finset.prod_ne_zero_iff.2 fun y hy h0 => ?_
      have : x = y := by simpa [sub_eq_zero] using h0
      exact (Finset.mem_sdiff.1 hy).2 (this ▸ hx)
    have hev := congrArg (Polynomial.eval x) hfc
    simp only [eval_mul, hZ, vanish_eval_eq_zero hx, mul_zero, zero_mul] at hev
    rcases mul_eq_zero.1 hev with h0 | h0
    · exact absurd h0 hVTne
    · rw [eval_sub, sub_eq_zero] at h0
      exact h0

/-- **The syndrome, coefficient form.**  A9 read as CHAIN states it: the
syndrome of `f` at `S` is the vector of the top `a` coefficients of the reduced
convolution, and it vanishes exactly on witnesses. -/
theorem locator_dictionary_coeff {D S : Finset F} (hSD : S ⊆ D) {κ : ℕ} (hκ : κ ≤ S.card)
    (f : F[X]) :
    (∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧ ∀ x ∈ S, f.eval x = c.eval x)
      ↔ ∀ i : ℕ, (D \ S).card + κ ≤ i →
          (vanish (D \ S) * f %ₘ vanish D).coeff i = 0 := by
  rw [locator_dictionary hSD hκ f, Polynomial.degree_lt_iff_coeff_zero]

end TerminalLean.Chain
