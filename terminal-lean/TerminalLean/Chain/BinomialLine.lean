/-
# TerminalLean.Chain.BinomialLine — B6, the binomial lines in error-support form

**What this file says, in plain mathematics.**  CHAIN B6 is *the bridge*: A9's
locator dictionary evaluated at monomials.  For the rung-`a` **binomial line**
`(x^{s−1+j}, x^κ)` on the smooth domain (`Z_𝒟 = x^n − 1`):

> a set `S` is a witness iff `e_j(T) = e_{j+1}(T) = ⋯ = e_{j+a−2}(T) = 0`,
> and then `cert(S) = (−1)^{j+a} e_{j+a−1}(T)`,

`T = 𝒟 ∖ S` the error support.  Two readings, both CHAIN's: at `a = 1` there is
**no condition** — every set fires, which is the attack; at `a = 2` there is
exactly one, `e_j(T) = 0`, with `cert = (−1)^j e_{j+1}(T)`.  And **MCA at rung
`a` is the list problem at rung `a−1` with the freed coordinate as the
challenge**.

**Why it is true.**  `V_T·x^{s−1+j}` has degree `n−1+j`, so reducing mod
`x^n − 1` folds its top `j` coefficients down to degrees `< j` — *below* the
syndrome window `[n−a, n−1]`, which therefore reads the unreduced product.
There, Vieta turns the coefficient at `n−1−u` into `±e_{j+u}(T)`.  The direction
word `x^κ` contributes `1` at the bottom of the window (`V_T x^κ` has degree
exactly `n−a` and is monic) and nothing above it — CHAIN's "*syndrome
`(0,…,0,1)` at every `S`*", which is why the pair never agrees and every
certified challenge is bad.

**Parametrization.**  The rung is written `a = b + 1` throughout, so that no
statement needs truncated subtraction: `b = 0` is rung 1 (the attack), `b = 1`
is rung 2 (the answer point).  In the window, position `n−1−u` is written
`m + κ + v` with `u + v = b`.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Locator
import TerminalLean.Chain.Esymm
import Mathlib.RingTheory.Polynomial.Vieta

namespace TerminalLean.Chain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### Vieta: the locator's coefficients are the symmetric functions -/

/-- `e_l(T) = 0` beyond the size of `T`: there are no `l`-subsets. -/
theorem esymmOn_eq_zero_of_card_lt {ι R : Type*} [CommRing R]
    (α : ι → R) {T : Finset ι} {l : ℕ} (h : T.card < l) : esymmOn α T l = 0 := by
  rw [esymmOn, Finset.powersetCard_eq_empty.2 h, Finset.sum_empty]

omit [DecidableEq F] in
/-- **Vieta.**  `[x^k] V_T = (−1)^l e_l(T)` whenever `k + l = |T|`: the locator's
coefficients *are* the elementary symmetric functions of the error support, up
to the alternating sign.  This is the identification that lets Part B be written
in `e_j` at all. -/
theorem coeff_vanish {T : Finset F} {k l : ℕ} (hkl : k + l = T.card) :
    (vanish T).coeff k = (-1) ^ l * esymmOn id T l := by
  have hk : k ≤ Multiset.card T.val := by simpa using Nat.le.intro hkl
  have hcard : Multiset.card T.val - k = l := by
    have : Multiset.card T.val = T.card := rfl
    omega
  have h : vanish T = (T.val.map fun t => Polynomial.X - C t).prod := rfl
  rw [h, Multiset.prod_X_sub_C_coeff T.val hk, hcard]
  congr 1
  have := Finset.esymm_map_val (id : F → F) T l
  simpa [esymmOn, Multiset.map_id] using this

/-! ### The wrap: reducing mod `x^n − 1` does not touch the syndrome window -/

omit [DecidableEq F] in
/-- **The window is wrap-free.**  If `deg P < n + w` then `P mod (x^n − 1)`
agrees with `P` on every coefficient of degree in `[w, n)`: the reduction folds
degrees `n, …, n+w−1` down to `0, …, w−1`, and nothing else moves.

Applied to `P = V_T·f̂` with `f̂` a binomial line's member, `w = j ≤ m`, so the
syndrome window `[n−a, n−1]` is untouched. -/
theorem coeff_modByMonic_X_pow_sub_one {n w : ℕ} (hn : 0 < n) {P : F[X]}
    (hP : P.degree < ((n + w : ℕ) : WithBot ℕ)) {i : ℕ} (hwi : w ≤ i) (hin : i < n) :
    (P %ₘ ((Polynomial.X : F[X]) ^ n - 1)).coeff i = P.coeff i := by
  have hZm : ((Polynomial.X : F[X]) ^ n - 1).Monic := by
    simpa using monic_X_pow_sub_C (1 : F) hn.ne'
  have hZd : ((Polynomial.X : F[X]) ^ n - 1).natDegree = n := by
    have := degree_X_pow_sub_C (R := F) hn 1
    rw [map_one] at this
    exact natDegree_eq_of_degree_eq_some this
  set q : F[X] := P /ₘ ((Polynomial.X : F[X]) ^ n - 1) with hq
  -- The quotient has degree `< w`.
  have hqdeg : q.degree < (w : WithBot ℕ) := by
    rcases eq_or_ne q 0 with h0 | h0
    · simp [h0]
    have hP0 : P ≠ 0 := by
      intro h; rw [hq, h, Polynomial.zero_divByMonic] at h0; exact h0 rfl
    have hPn : ¬ P.degree < ((Polynomial.X : F[X]) ^ n - 1).degree := by
      intro hlt
      exact h0 (by rw [hq]; exact (Polynomial.divByMonic_eq_zero_iff hZm).2 hlt)
    have hnd : n ≤ P.natDegree := by
      by_contra hcon
      exact hPn (by
        rw [Polynomial.degree_eq_natDegree hP0,
          Polynomial.degree_eq_natDegree hZm.ne_zero, hZd]
        exact_mod_cast Nat.lt_of_not_le hcon)
    have hPd : P.natDegree < n + w := by
      have := Polynomial.degree_eq_natDegree hP0 ▸ hP
      exact_mod_cast this
    rw [Polynomial.degree_eq_natDegree h0, hq, Polynomial.natDegree_divByMonic P hZm, hZd]
    exact_mod_cast (by omega : P.natDegree - n < w)
  -- `P %ₘ Z = P − Z·q`, and `Z·q = X^n·q − q` misses the window entirely.
  rw [Polynomial.modByMonic_eq_sub_mul_div P ((Polynomial.X : F[X]) ^ n - 1),
    Polynomial.coeff_sub, ← hq]
  have hzero : (((Polynomial.X : F[X]) ^ n - 1) * q).coeff i = 0 := by
    rw [sub_mul, one_mul, Polynomial.coeff_sub, Polynomial.coeff_X_pow_mul',
      if_neg (by omega), (Polynomial.degree_lt_iff_coeff_zero q w).1 hqdeg i hwi, sub_zero]
  rw [hzero, sub_zero]

/-! ### The two coefficient computations in the window -/

omit [DecidableEq F] in
/-- The **shifted locator** in the window: `[x^{m+κ+v}](V_T·x^{κ+u+v+j}) =
(−1)^{j+u} e_{j+u}(T)`, in every case (when `j + u > m` both sides vanish). -/
theorem coeff_vanish_mul_X_pow {T : Finset F} {m κ u v j : ℕ} (hm : T.card = m) :
    ((vanish T) * Polynomial.X ^ (κ + u + v + j)).coeff (m + κ + v)
      = (-1) ^ (j + u) * esymmOn id T (j + u) := by
  rw [Polynomial.coeff_mul_X_pow']
  by_cases h : κ + u + v + j ≤ m + κ + v
  · rw [if_pos h]
    have hsub : m + κ + v - (κ + u + v + j) = m - (j + u) := by omega
    rw [hsub, coeff_vanish (l := j + u) (by omega)]
  · rw [if_neg h, esymmOn_eq_zero_of_card_lt _ (by omega : T.card < j + u), mul_zero]

omit [DecidableEq F] in
/-- The **direction word** `x^κ` has syndrome `(0, …, 0, 1)`: it contributes `1`
at the bottom of the window and nothing above.  CHAIN B6: *"the pair never
agrees and every certified challenge is bad"* — this is why the binomial line
sits in the rank-1 stratum at every `S` (A10). -/
theorem coeff_vanish_mul_X_pow_kappa {T : Finset F} {m κ v : ℕ} (hm : T.card = m) :
    ((vanish T) * Polynomial.X ^ κ).coeff (m + κ + v) = if v = 0 then 1 else 0 := by
  rw [Polynomial.coeff_mul_X_pow', if_pos (by omega)]
  have hsub : m + κ + v - κ = m + v := by omega
  rw [hsub]
  by_cases h : v = 0
  · subst h
    rw [if_pos rfl, add_zero]
    have := (vanish_monic T).leadingCoeff
    rwa [Polynomial.leadingCoeff, natDegree_vanish, hm] at this
  · rw [if_neg h]
    exact Polynomial.coeff_eq_zero_of_natDegree_lt
      (by rw [natDegree_vanish, hm]; omega)

/-! ### B6 -/

set_option maxHeartbeats 1000000 in
/-- **B6 · the binomial lines, in error-support form.**  On a smooth domain
(`Z_𝒟 = x^n − 1`), for the rung-`a` binomial line `(x^{s−1+j}, x^κ)` written
with `a = b + 1`, `s = κ + b + 1`:

> `S` is a witness for the challenge `γ`  ⟺  `e_{j+u}(T) = 0` for every `u < b`,
> **and** `γ = (−1)^{j+b+1} e_{j+b}(T)`.

At `b = 0` (rung 1) the left conjunct is empty — *every* set of size `s` fires,
and the certificate is `−(−1)^j e_j(T)`: this is the attack.  At `b = 1` (rung 2,
the answer point) there is exactly one condition, `e_j(T) = 0`, with
`cert = (−1)^j e_{j+1}(T)`.  And the rung-`a` MCA condition is the rung-`(a−1)`
list condition with the last coordinate freed as the challenge. -/
theorem binomial_line_witness
    {D S : Finset F} (hSD : S ⊆ D) {n κ b j : ℕ}
    (hn : D.card = n) (hS : S.card = κ + b + 1)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hj : j ≤ (D \ S).card) (γ : F) :
    (∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
        ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + b + j) + C γ * Polynomial.X ^ κ).eval x
          = c.eval x)
      ↔ ((∀ u, u < b → esymmOn id (D \ S) (j + u) = 0) ∧
          γ = (-1) ^ (j + b + 1) * esymmOn id (D \ S) (j + b)) := by
  classical
  set T : Finset F := D \ S with hT
  set m : ℕ := T.card with hm
  set f : F[X] := (Polynomial.X : F[X]) ^ (κ + b + j) + C γ * Polynomial.X ^ κ with hf
  set P : F[X] := vanish T * f with hP
  have hmn : m + (κ + b + 1) = n := by
    rw [hm, hT, ← hS, Finset.card_sdiff_add_card_eq_card hSD, hn]
  have hn0 : 0 < n := by omega
  -- Step 1: A9.
  rw [locator_dictionary hSD (by omega : κ ≤ S.card) f]
  -- Step 2: the syndrome window is `[m+κ, n)`, and `P` has degree `< n + j`.
  have hdeg1 : (vanish T * Polynomial.X ^ (κ + b + j)).degree
      = ((m + (κ + b + j) : ℕ) : WithBot ℕ) := by
    rw [Polynomial.degree_mul, degree_vanish, Polynomial.degree_X_pow, ← hm, ← Nat.cast_add]
  have hdeg2 : (vanish T * (C γ * Polynomial.X ^ κ)).degree ≤ ((m + κ : ℕ) : WithBot ℕ) := by
    refine le_trans (Polynomial.degree_mul_le _ _) ?_
    rw [degree_vanish, ← hm, Nat.cast_add]
    exact add_le_add le_rfl (Polynomial.degree_C_mul_X_pow_le κ γ)
  have hdegP : P.degree < ((n + j : ℕ) : WithBot ℕ) := by
    rw [hP, hf, mul_add]
    refine lt_of_le_of_lt (Polynomial.degree_add_le _ _) (max_lt ?_ ?_)
    · rw [hdeg1]; exact_mod_cast (by omega : m + (κ + b + j) < n + j)
    · exact lt_of_le_of_lt hdeg2 (by exact_mod_cast (by omega : m + κ < n + j))
  -- Step 3: the degree clause is the vanishing of the window's `b+1` coefficients.
  have hwrap : ∀ v, v ≤ b →
      (P %ₘ ((Polynomial.X : F[X]) ^ n - 1)).coeff (m + κ + v) = P.coeff (m + κ + v) := by
    intro v hv
    exact coeff_modByMonic_X_pow_sub_one (n := n) (w := j) (P := P) (i := m + κ + v)
      hn0 hdegP (by omega) (by omega)
  have hwindow : (P %ₘ vanish D).degree < ((m + κ : ℕ) : WithBot ℕ)
      ↔ ∀ v, v ≤ b → P.coeff (m + κ + v) = 0 := by
    rw [Polynomial.degree_lt_iff_coeff_zero]
    constructor
    · intro h v hv
      rw [← hwrap v hv, ← hcyc]
      exact h _ (by omega)
    · intro h i hi
      by_cases hin : i < n
      · obtain ⟨v, hvb, rfl⟩ : ∃ v, v ≤ b ∧ i = m + κ + v := ⟨i - (m + κ), by omega, by omega⟩
        rw [hcyc, hwrap v hvb]
        exact h v hvb
      · have hdD : (vanish D).degree = ((n : ℕ) : WithBot ℕ) := by rw [degree_vanish, hn]
        refine Polynomial.coeff_eq_zero_of_degree_lt (lt_of_lt_of_le ?_
          (by exact_mod_cast Nat.le_of_not_lt hin : ((n : ℕ) : WithBot ℕ) ≤ (i : ℕ)))
        rw [← hdD]
        exact Polynomial.degree_modByMonic_lt P (vanish_monic D)
  rw [hwindow]
  -- Step 4: compute each window coefficient.
  have hcoeff : ∀ v, v ≤ b → P.coeff (m + κ + v)
      = (-1) ^ (j + (b - v)) * esymmOn id T (j + (b - v)) + γ * (if v = 0 then 1 else 0) := by
    intro v hv
    have hexp : κ + b + j = κ + (b - v) + v + j := by omega
    rw [hP, hf, mul_add, Polynomial.coeff_add, hexp,
      coeff_vanish_mul_X_pow (κ := κ) (u := b - v) (v := v) (j := j) hm.symm]
    congr 1
    rw [show vanish T * (C γ * Polynomial.X ^ κ) = C γ * (vanish T * Polynomial.X ^ κ) by ring,
      Polynomial.coeff_C_mul, coeff_vanish_mul_X_pow_kappa hm.symm]
  constructor
  · intro h
    constructor
    · intro u hu
      have hv : b - u ≤ b := by omega
      have := h (b - u) hv
      rw [hcoeff (b - u) hv, if_neg (by omega : ¬ b - u = 0), mul_zero, add_zero,
        show b - (b - u) = u by omega] at this
      exact (mul_eq_zero.1 this).resolve_left (pow_ne_zero _ (by norm_num))
    · have := h 0 (by omega)
      rw [hcoeff 0 (by omega), if_pos rfl, mul_one, Nat.sub_zero] at this
      linear_combination this
  · rintro ⟨hcond, hγ⟩ v hv
    rw [hcoeff v hv]
    by_cases hv0 : v = 0
    · subst hv0
      rw [if_pos rfl, mul_one, Nat.sub_zero, hγ]
      ring
    · rw [if_neg hv0, mul_zero, add_zero, hcond (b - v) (by omega), mul_zero]

/-! ### The two readings, and the list/MCA shift -/

/-- **Rung 1 (`b = 0`): there is no condition.**  *Every* set of size
`s = κ + 1` is a witness — for the single challenge `(−1)^{j+1} e_j(T)`.  This
is CHAIN A11/A12's "a line always meets a hyperplane", made explicit: at rung 1
the syndrome is one scalar equation in `γ`, always solvable.  It is the reason
the answer point cannot be at rung 1, and the engine of C6's attack. -/
theorem binomial_line_rung_one
    {D S : Finset F} (hSD : S ⊆ D) {n κ j : ℕ}
    (hn : D.card = n) (hS : S.card = κ + 1)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hj : j ≤ (D \ S).card) (γ : F) :
    (∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
        ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + j) + C γ * Polynomial.X ^ κ).eval x = c.eval x)
      ↔ γ = (-1) ^ (j + 1) * esymmOn id (D \ S) j := by
  have h := binomial_line_witness (b := 0) hSD hn (by simpa using hS) hcyc hj γ
  simpa using h

/-- **Rung 2 (`b = 1`): exactly one condition.**  `S` is a witness iff
`e_j(T) = 0`, and then the certified challenge is `cert(S) = (−1)^j e_{j+1}(T)`
— CHAIN B6's second reading, at the answer point `a = 2`. -/
theorem binomial_line_rung_two
    {D S : Finset F} (hSD : S ⊆ D) {n κ j : ℕ}
    (hn : D.card = n) (hS : S.card = κ + 2)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hj : j ≤ (D \ S).card) (γ : F) :
    (∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
        ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + 1 + j) + C γ * Polynomial.X ^ κ).eval x
          = c.eval x)
      ↔ (esymmOn id (D \ S) j = 0 ∧ γ = (-1) ^ j * esymmOn id (D \ S) (j + 1)) := by
  have h := binomial_line_witness (b := 1) hSD hn (by omega) hcyc hj γ
  rw [h]
  constructor
  · rintro ⟨hc, hγ⟩
    refine ⟨by simpa using hc 0 (by omega), ?_⟩
    rw [hγ]
    ring
  · rintro ⟨hc, hγ⟩
    refine ⟨fun u hu => ?_, ?_⟩
    · obtain rfl : u = 0 := by omega
      simpa using hc
    · rw [hγ]; ring

/-- **MCA at rung `a` is the list problem at rung `a−1`** (CHAIN B6's closing
sentence, and C14).  Forgetting *which* challenge is certified, a set of size
`s = κ + b + 1` witnesses **some** challenge exactly when the `b` list
conditions `e_j(T) = ⋯ = e_{j+b−1}(T) = 0` hold: the last coordinate of the
syndrome is not a condition at all, it is *the challenge*. -/
theorem binomial_line_exists_challenge
    {D S : Finset F} (hSD : S ⊆ D) {n κ b j : ℕ}
    (hn : D.card = n) (hS : S.card = κ + b + 1)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hj : j ≤ (D \ S).card) :
    (∃ γ : F, ∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
        ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + b + j) + C γ * Polynomial.X ^ κ).eval x
          = c.eval x)
      ↔ ∀ u, u < b → esymmOn id (D \ S) (j + u) = 0 := by
  constructor
  · rintro ⟨γ, hγ⟩
    exact ((binomial_line_witness hSD hn hS hcyc hj γ).1 hγ).1
  · intro hcond
    exact ⟨(-1) ^ (j + b + 1) * esymmOn id (D \ S) (j + b),
      (binomial_line_witness hSD hn hS hcyc hj _).2 ⟨hcond, rfl⟩⟩

end TerminalLean.Chain
