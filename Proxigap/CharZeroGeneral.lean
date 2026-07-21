/-
Proxigap: the characteristic-zero classification at **general `(m, w)`** on the
2-power (prize) domain — `notes/char0_general_mw.md`, Theorem 1.

`CharZeroVacuity.lean` is the special case `m = 3, w = 2` (there `d₀ = 4 > 3`, so
no collisions exist at all).  This module proves the general statement, for every
`w`, and reuses exactly the same engine: the banked 2-power vanishing lemma
`Proxigap.Converse.vanishing_iff` (`ConverseBase.lean`).

## The theorem, and the correspondence with the paper statement

`notes/char0_general_mw.md` states it for two `m`-subsets `M, M'` of `μ_n`,
`n = 2^v`:  they **collide at level `w`** (`e_j(M) = e_j(M')`, equivalently
`p_j(M) = p_j(M')`, for `j = 1..w`) **iff** `M'` is obtained from `M` by
exchanging complete `μ_{d₀}`-cosets, where `d₀` is the least power of `2`
exceeding `w`.

Passing to the indicator difference `d = 𝟙_M − 𝟙_{M'} : ℤ/n → {−1,0,1}` and
Fourier-transforming, the collision conditions are literally
`d̂(j) = ∑_k d_k ζ^{jk} = 0` for `j = 0,…,w` (`j = 0` encoding `|M| = |M'|`), and
"coset exchange" is literally "`∑ d = 0` and `d` is invariant under translation by
`n/d₀`".  So the paper's Theorem 1 is the equivalence

    d̂(j) = 0 for j = 0..w   ⟺   ∑ d = 0  and  d is (n/d₀)-periodic.

**`main` below is exactly that**, written with `n = 2^(T+u)`, `d₀ = 2^T`,
`n/d₀ = 2^u`, and `d : ℕ → ℤ` an `n`-periodic function (i.e. a function on `ℤ/n`).
Two deliberate points about faithfulness:

* The hypotheses `w < 2^T` and `∀ t < T, 2^t ≤ w` say precisely "`2^T` is the
  least power of two exceeding `w`", i.e. `2^T = d₀`.  (From the more familiar
  `2^T ≤ 2w` the second follows at once: `t < T ⟹ 2^(t+1) ≤ 2^T ≤ 2w`.)
* **The theorem is proved for arbitrary integer `d`, not only `{−1,0,1}`-valued
  `d`.**  This is a strengthening, not a weakening: the paper proof never uses the
  bound, and neither does this one.  `collide_iff_sets` below specializes back to
  honest indicator differences of two subsets, and `eq_of_collide_of_card_lt`
  derives the paper's Corollary 2 vacuity clause (`m < d₀ ⟹ no collisions`),
  which contains `CharZeroVacuity.char0_excess_vanishes`'s conclusion as the case
  `m = 3 < 4 = d₀`.

## Proof

Exactly the note's induction, in coefficient form.  `tower` runs it: at depth `t`
the datum is that `d` has period `n/2^t`; folding `d̂(2^t) = 0` over residues mod
`n/2^t` collapses it to `2^t · ∑_{r < n/2^t} d_r (ζ^{2^t})^r = 0`, and since
`ζ^{2^t}` is a primitive `(n/2^t)`-th root, `Converse.vanishing_iff` halves the
period.  The largest usable `t` is `⌊log₂ w⌋`, i.e. `T − 1` — which is why the
answer depends on `w` only through `⌊log₂ w⌋`.  Only `j = 0` and the dyadic
`j = 2^t` are consumed; all other `j ≤ w` are redundant.

The easy direction is a geometric-series cancellation (`twisted_fold` with
`q = ζ^{j·n/d₀} ≠ 1`).

Standard axioms, no `sorry`.  Targeted imports (this repo OOMs on
`import Mathlib`).  Not root-wired.
-/
import Proxigap.ConverseBase
import Mathlib.Algebra.Ring.GeomSum

namespace Proxigap.CharZeroGeneral

open Polynomial Finset

variable {K : Type*} [Field K] [CharZero K]

/-! ### Generic folding and periodicity utilities -/

omit [CharZero K] in
/-- Iterating a twisted period: `f (b * P + k) = q ^ b * f k`. -/
theorem twist_iterate {P : ℕ} {q : K} {f : ℕ → K} (hf : ∀ k, f (k + P) = q * f k) :
    ∀ b k : ℕ, f (b * P + k) = q ^ b * f k := by
  intro b
  induction b with
  | zero => intro k; simp
  | succ b ih =>
      intro k
      have hrw : (b + 1) * P + k = (b * P + k) + P := by ring
      rw [hrw, hf, ih, pow_succ]
      ring

omit [CharZero K] in
/-- **Twisted folding.**  If `f (k + P) = q · f k` then a sum over `range (B * P)`
collapses to a geometric factor times the sum over one period.  With `q = 1` this is
plain folding of a periodic function; with `q ≠ 1` a root of unity it is the
cancellation that kills the sum. -/
theorem twisted_fold {P : ℕ} {q : K} {f : ℕ → K} (hf : ∀ k, f (k + P) = q * f k) (B : ℕ) :
    ∑ k ∈ range (B * P), f k = (∑ i ∈ range B, q ^ i) * ∑ k ∈ range P, f k := by
  induction B with
  | zero => simp
  | succ B ih =>
      have hrw : (B + 1) * P = B * P + P := by ring
      rw [hrw, Finset.sum_range_add, ih, Finset.sum_range_succ]
      have : ∑ i ∈ range P, f (B * P + i) = q ^ B * ∑ i ∈ range P, f i := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => twist_iterate hf B i
      rw [this]
      ring

/-- **Halving a period.**  A `2P`-periodic function whose values agree under the
half-shift on the first half-period is `P`-periodic. -/
theorem period_halve {α : Type*} (d : ℕ → α) {P : ℕ} (hP : 0 < P)
    (h2 : ∀ k, d (k + 2 * P) = d k) (hh : ∀ r < P, d r = d (r + P)) :
    ∀ k, d (k + P) = d k := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    rcases lt_or_ge k P with hk | hk
    · exact (hh k hk).symm
    rcases lt_or_ge k (2 * P) with hk2 | hk2
    · -- `k = r + P` with `r < P`
      obtain ⟨r, rfl⟩ : ∃ r, k = r + P := ⟨k - P, by omega⟩
      have hr : r < P := by omega
      have e1 : d (r + P + P) = d r := by
        have : r + P + P = r + 2 * P := by ring
        rw [this, h2]
      rw [e1, ← hh r hr]
    · -- `k ≥ 2P`: shift down by a full `2P`
      obtain ⟨r, rfl⟩ : ∃ r, k = r + 2 * P := ⟨k - 2 * P, by omega⟩
      have e1 : d (r + 2 * P + P) = d (r + P) := by
        have : r + 2 * P + P = (r + P) + 2 * P := by ring
        rw [this, h2]
      rw [e1, h2, ih r (by omega)]

/-- Iterating a period: `d (k + i * P) = d k`. -/
theorem shift_iterate {α : Type*} (d : ℕ → α) {P : ℕ} (h : ∀ k, d (k + P) = d k) :
    ∀ (i k : ℕ), d (k + i * P) = d k := by
  intro i
  induction i with
  | zero => intro k; simp
  | succ i ih =>
      intro k
      have hrw : k + (i + 1) * P = (k + i * P) + P := by ring
      rw [hrw, h, ih]

/-- A `P`-periodic function is determined by residues mod `P`. -/
theorem periodic_mod {α : Type*} (d : ℕ → α) {P : ℕ} (hP : 0 < P)
    (h : ∀ k, d (k + P) = d k) : ∀ k, d k = d (k % P) := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    rcases lt_or_ge k P with hk | hk
    · rw [Nat.mod_eq_of_lt hk]
    · have e1 : d k = d (k - P) := by
        conv_lhs => rw [show k = (k - P) + P by omega]
        rw [h]
      rw [e1, ih (k - P) (by omega), Nat.mod_eq_sub_mod hk]

/-! ### The tower: dyadic Fourier vanishing forces the period to halve -/

/-- **The induction of `notes/char0_general_mw.md`, Theorem 1 (⟹).**  If the dyadic
Fourier coefficients `d̂(2^t)` vanish for `t < T`, then an `n`-periodic integer
vector on `ℤ/n` (`n = 2^(T+u)`) has period `n / 2^T = 2^u`.

Base `t = 0`: `d̂(1) = 0` gives period `n/2` by `Converse.vanishing_iff`.  Step:
fold `d̂(2^t) = 0` over the current period and apply the lemma one level down. -/
theorem tower : ∀ (T u : ℕ) (ζ : K), IsPrimitiveRoot ζ (2 ^ (T + u)) →
    ∀ d : ℕ → ℤ, (∀ k, d (k + 2 ^ (T + u)) = d k) →
    (∀ t, t < T → ∑ k ∈ range (2 ^ (T + u)), (d k : K) * ζ ^ (2 ^ t * k) = 0) →
    ∀ k, d (k + 2 ^ u) = d k := by
  intro T
  induction T with
  | zero => intro u ζ _ d hper _; simpa using hper
  | succ T ih =>
      intro u ζ hζ d hper hvan
      have harith : T + 1 + u = T + (u + 1) := by omega
      rw [harith] at hζ hper hvan
      -- inductive hypothesis one level up: period `2^(u+1)`
      have hP : ∀ k, d (k + 2 ^ (u + 1)) = d k :=
        ih (u + 1) ζ hζ d hper (fun t ht => hvan t (by omega))
      -- `η = ζ^(2^T)` is a primitive `2^(u+1)`-th root of unity
      have hη : IsPrimitiveRoot (ζ ^ (2 ^ T)) (2 ^ (u + 1)) := by
        refine hζ.pow (by positivity) ?_
        rw [← pow_add]
      have hηone : (ζ ^ (2 ^ T)) ^ (2 ^ (u + 1)) = 1 := hη.pow_eq_one
      -- the `j = 2^T` condition, written in `η`
      have hvT : ∑ k ∈ range (2 ^ (T + (u + 1))), (d k : K) * (ζ ^ (2 ^ T)) ^ k = 0 := by
        have h := hvan T (by omega)
        simpa [pow_mul] using h
      -- fold it onto one period (`q = 1`)
      have hf : ∀ k, ((d (k + 2 ^ (u + 1)) : K) * (ζ ^ (2 ^ T)) ^ (k + 2 ^ (u + 1)))
          = 1 * ((d k : K) * (ζ ^ (2 ^ T)) ^ k) := by
        intro k
        rw [hP k, pow_add, hηone, one_mul, mul_one]
      have hrange : (2 : ℕ) ^ (T + (u + 1)) = 2 ^ T * 2 ^ (u + 1) := by
        rw [← pow_add]
      have hfold := twisted_fold (f := fun k => (d k : K) * (ζ ^ (2 ^ T)) ^ k) hf (2 ^ T)
      rw [← hrange] at hfold
      rw [hvT] at hfold
      simp only [one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at hfold
      have h2ne : ((2 ^ T : ℕ) : K) ≠ 0 := Nat.cast_ne_zero.mpr (by positivity)
      have hS : ∑ k ∈ range (2 ^ (u + 1)), (d k : K) * (ζ ^ (2 ^ T)) ^ k = 0 :=
        (mul_eq_zero.mp hfold.symm).resolve_left h2ne
      -- one application of the banked 2-power lemma halves the period
      have hhalf : ∀ k < 2 ^ u, d k = d (k + 2 ^ u) :=
        (Proxigap.Converse.vanishing_iff (v := u) hη d).mp hS
      refine period_halve d (by positivity) ?_ hhalf
      intro k
      have : k + 2 * 2 ^ u = k + 2 ^ (u + 1) := by rw [pow_succ]; ring
      rw [this, hP]

/-! ### The classification -/

/-- **Theorem 1 of `notes/char0_general_mw.md`, in Fourier form.**

Let `n = 2^(T+u)`, let `ζ` be a primitive `n`-th root of unity in a characteristic-zero
field, and let `d : ℕ → ℤ` be `n`-periodic (i.e. a function on `ℤ/n`).  Assume `2^T`
is the least power of two exceeding `w` (`hw : w < 2^T`, `hmin : ∀ t < T, 2^t ≤ w`),
i.e. `2^T = d₀`.  Then

    d̂(j) = 0  for all j = 0, …, w
      ↔  ∑_{k<n} d_k = 0  and  d is invariant under translation by n/d₀ = 2^u.

Via `d = 𝟙_M − 𝟙_{M'}` this is precisely: two `m`-subsets of `μ_n` collide at
level `w` iff they differ by an exchange of complete `μ_{d₀}`-cosets. -/
theorem main {T u w : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    (d : ℕ → ℤ) (hper : ∀ k, d (k + 2 ^ (T + u)) = d k)
    (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w) :
    (∀ j, j ≤ w → ∑ k ∈ range (2 ^ (T + u)), (d k : K) * ζ ^ (j * k) = 0)
      ↔ ((∑ k ∈ range (2 ^ (T + u)), d k = 0) ∧ ∀ k, d (k + 2 ^ u) = d k) := by
  constructor
  · intro hvan
    refine ⟨?_, tower T u ζ hζ d hper (fun t ht => hvan (2 ^ t) (hmin t ht))⟩
    -- the `j = 0` coefficient is the mass condition
    have h0 := hvan 0 (Nat.zero_le w)
    simp only [Nat.zero_mul, pow_zero, mul_one] at h0
    have : ((∑ k ∈ range (2 ^ (T + u)), d k : ℤ) : K) = ((0 : ℤ) : K) := by
      push_cast
      simpa using h0
    exact_mod_cast this
  · rintro ⟨hsum, hinv⟩ j hj
    rcases Nat.eq_zero_or_pos j with rfl | hj1
    · simp only [Nat.zero_mul, pow_zero, mul_one]
      have : ((∑ k ∈ range (2 ^ (T + u)), d k : ℤ) : K) = 0 := by rw [hsum]; simp
      push_cast at this
      simpa using this
    · -- `q = ζ^(j·2^u)` is a nontrivial `2^T`-th root of unity, so the fold vanishes
      set q : K := ζ ^ (j * 2 ^ u) with hq
      have hqpow : q ^ (2 ^ T) = 1 := by
        rw [hq, ← pow_mul]
        have : j * 2 ^ u * 2 ^ T = 2 ^ (T + u) * j := by rw [pow_add]; ring
        rw [this, pow_mul, hζ.pow_eq_one, one_pow]
      have hqne : q ≠ 1 := by
        intro h
        rw [hq, hζ.pow_eq_one_iff_dvd] at h
        have hdvd : 2 ^ T ∣ j := by
          have h' : 2 ^ T * 2 ^ u ∣ j * 2 ^ u := by
            rw [← pow_add]; exact h
          exact (mul_dvd_mul_iff_right (show ((2 : ℕ) ^ u) ≠ 0 by positivity)).mp h'
        have := Nat.le_of_dvd hj1 hdvd
        omega
      have hgeom : ∑ i ∈ range (2 ^ T), q ^ i = 0 := by
        have hmul := geom_sum_mul q (2 ^ T)
        rw [hqpow, sub_self] at hmul
        rcases mul_eq_zero.mp hmul with h | h
        · exact h
        · exact absurd (sub_eq_zero.mp h) hqne
      have hf : ∀ k, ((d (k + 2 ^ u) : K) * ζ ^ (j * (k + 2 ^ u)))
          = q * ((d k : K) * ζ ^ (j * k)) := by
        intro k
        rw [hinv k, hq, Nat.mul_add, pow_add]
        ring
      have hrange : (2 : ℕ) ^ (T + u) = 2 ^ T * 2 ^ u := by rw [← pow_add]
      have hfold := twisted_fold (f := fun k => (d k : K) * ζ ^ (j * k)) hf (2 ^ T)
      rw [← hrange, hgeom, zero_mul] at hfold
      exact hfold

/-! ### Back to sets: collisions are coset exchanges -/

section Sets

variable {T u w : ℕ} {ζ : K}

/-- The indicator difference `𝟙_A − 𝟙_B` of two subsets of `range n`, extended
`n`-periodically to `ℕ` (i.e. regarded as a function on `ℤ/n`). -/
noncomputable def ind (n : ℕ) (A B : Finset ℕ) (k : ℕ) : ℤ :=
  (if k % n ∈ A then 1 else 0) - (if k % n ∈ B then 1 else 0)

theorem ind_periodic (n : ℕ) (A B : Finset ℕ) (k : ℕ) :
    ind n A B (k + n) = ind n A B k := by
  simp [ind, Nat.add_mod_right]

theorem ind_of_lt {n : ℕ} (A B : Finset ℕ) {k : ℕ} (hk : k < n) :
    ind n A B k = (if k ∈ A then 1 else 0) - (if k ∈ B then 1 else 0) := by
  simp [ind, Nat.mod_eq_of_lt hk]

omit [CharZero K] in
/-- The `j`-th power sum of the roots indexed by `A` is the `𝟙_A`-weighted Fourier sum. -/
theorem sum_indicator_eq {n : ℕ} {A : Finset ℕ} (hA : A ⊆ range n) (j : ℕ) :
    ∑ k ∈ range n, ((if k ∈ A then (1 : ℤ) else 0) : K) * ζ ^ (j * k)
      = ∑ a ∈ A, ζ ^ (j * a) := by
  classical
  have hstep : ∀ k ∈ range n, ((if k ∈ A then (1 : ℤ) else 0) : K) * ζ ^ (j * k)
      = if k ∈ A then ζ ^ (j * k) else 0 := by
    intro k _
    by_cases hk : k ∈ A <;> simp [hk]
  rw [Finset.sum_congr rfl hstep, Finset.sum_ite_mem, Finset.inter_eq_right.mpr hA]

/-- **Theorem 1, set form.**  Two subsets `A, B ⊆ ℤ/n` of the same size have equal
power sums `p_1, …, p_w` (equivalently, by Newton, equal `e_1, …, e_w`) iff their
indicator difference is invariant under translation by `n/d₀ = 2^u` — i.e. iff `B`
is obtained from `A` by exchanging complete `μ_{d₀}`-cosets. -/
theorem collide_iff_sets (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A B : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u))) (hB : B ⊆ range (2 ^ (T + u)))
    (hcard : A.card = B.card) (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w) :
    (∀ j, 1 ≤ j → j ≤ w → ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b))
      ↔ ∀ k, ind (2 ^ (T + u)) A B (k + 2 ^ u) = ind (2 ^ (T + u)) A B k := by
  classical
  set n := 2 ^ (T + u) with hn
  set d : ℕ → ℤ := ind n A B with hd
  have hdper : ∀ k, d (k + n) = d k := ind_periodic n A B
  -- the Fourier sums of `d` are the power-sum differences
  have hFourier : ∀ j : ℕ, ∑ k ∈ range n, (d k : K) * ζ ^ (j * k)
      = (∑ a ∈ A, ζ ^ (j * a)) - ∑ b ∈ B, ζ ^ (j * b) := by
    intro j
    have hstep : ∀ k ∈ range n, (d k : K) * ζ ^ (j * k)
        = ((if k ∈ A then (1 : ℤ) else 0) : K) * ζ ^ (j * k)
          - ((if k ∈ B then (1 : ℤ) else 0) : K) * ζ ^ (j * k) := by
      intro k hk
      rw [hd, ind_of_lt A B (mem_range.mp hk)]
      push_cast
      ring
    rw [Finset.sum_congr rfl hstep, Finset.sum_sub_distrib,
      sum_indicator_eq (ζ := ζ) hA j, sum_indicator_eq (ζ := ζ) hB j]
  -- the mass condition is `|A| = |B|`
  have hmass : ∑ k ∈ range n, d k = 0 := by
    have : ∑ k ∈ range n, d k
        = (∑ k ∈ range n, if k ∈ A then (1 : ℤ) else 0)
          - ∑ k ∈ range n, if k ∈ B then (1 : ℤ) else 0 := by
      rw [← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun k hk => by rw [hd, ind_of_lt A B (mem_range.mp hk)]
    rw [this]
    have hAc : (∑ k ∈ range n, if k ∈ A then (1 : ℤ) else 0) = (A.card : ℤ) := by
      rw [Finset.sum_ite_mem, Finset.inter_eq_right.mpr hA, Finset.sum_const,
        nsmul_eq_mul, mul_one]
    have hBc : (∑ k ∈ range n, if k ∈ B then (1 : ℤ) else 0) = (B.card : ℤ) := by
      rw [Finset.sum_ite_mem, Finset.inter_eq_right.mpr hB, Finset.sum_const,
        nsmul_eq_mul, mul_one]
    rw [hAc, hBc, hcard, sub_self]
  have hmain := main (K := K) (w := w) hζ d hdper hw hmin
  constructor
  · intro h
    refine (hmain.mp ?_).2
    intro j hj
    rcases Nat.eq_zero_or_pos j with rfl | hj1
    · rw [hFourier]
      simp only [Nat.zero_mul, pow_zero]
      have h1 : ∑ _a ∈ A, (1 : K) = (A.card : K) := by simp
      have h2 : ∑ _b ∈ B, (1 : K) = (B.card : K) := by simp
      rw [h1, h2, hcard, sub_self]
    · rw [hFourier, h j hj1 hj, sub_self]
  · intro h j hj1 hj
    have := (hmain.mpr ⟨hmass, h⟩) j hj
    rw [hFourier] at this
    exact sub_eq_zero.mp this

omit [CharZero K] in
/-- A `0/1`-indicator sum over `S` counts `S ∩ A`. -/
theorem sum_ind_eq_card (S A : Finset ℕ) :
    ∑ x ∈ S, (if x ∈ A then (1 : ℤ) else 0) = ((S ∩ A).card : ℤ) := by
  classical
  rw [Finset.sum_ite_mem, Finset.sum_const, nsmul_eq_mul, mul_one]

/-- **Corollary 2 of `notes/char0_general_mw.md`, coset form.**  If `A` and `B`
collide at level `w`, then `A \ B` is a union of complete `μ_{d₀}`-cosets: an index
`k` lying in `A` but not `B` drags its whole orbit under translation by
`n/d₀ = 2^u` along with it. -/
theorem coset_closed (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A B : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u))) (hB : B ⊆ range (2 ^ (T + u)))
    (hcard : A.card = B.card) (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w)
    (hcol : ∀ j, 1 ≤ j → j ≤ w → ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b))
    {k : ℕ} (hk : k < 2 ^ (T + u)) (hkA : k ∈ A) (hkB : k ∉ B) (i : ℕ) :
    (k + i * 2 ^ u) % 2 ^ (T + u) ∈ A ∧ (k + i * 2 ^ u) % 2 ^ (T + u) ∉ B := by
  classical
  have hinv := (collide_iff_sets (w := w) hζ hA hB hcard hw hmin).mp hcol
  have h1 : ind (2 ^ (T + u)) A B k = 1 := by
    rw [ind_of_lt A B hk]; simp [hkA, hkB]
  have h2 : ind (2 ^ (T + u)) A B (k + i * 2 ^ u) = 1 := by
    rw [shift_iterate _ hinv i k]; exact h1
  constructor
  · by_contra hrA
    by_cases hrB : (k + i * 2 ^ u) % 2 ^ (T + u) ∈ B <;> simp [ind, hrA, hrB] at h2
  · intro hrB
    by_cases hrA : (k + i * 2 ^ u) % 2 ^ (T + u) ∈ A <;> simp [ind, hrA, hrB] at h2

/-- **Corollary 2, vacuity clause.**  If `m = |A| = |B| < d₀ = 2^T`, then `A`
cannot contain a full `μ_{d₀}`-coset, so there are **no collisions at all**:
colliding sets of size `< d₀` are equal.

For `w = 2` (so `d₀ = 4`) and `m = 3` this is the statement of
`CharZeroVacuity.char0_excess_vanishes`, now obtained for every `(m, w)` with
`m < d₀` instead of only `(3, 2)`. -/
theorem eq_of_collide_of_card_lt (hζ : IsPrimitiveRoot ζ (2 ^ (T + u)))
    {A B : Finset ℕ} (hA : A ⊆ range (2 ^ (T + u))) (hB : B ⊆ range (2 ^ (T + u)))
    (hcard : A.card = B.card) (hw : w < 2 ^ T) (hmin : ∀ t, t < T → 2 ^ t ≤ w)
    (hsmall : A.card < 2 ^ T)
    (hcol : ∀ j, 1 ≤ j → j ≤ w → ∑ a ∈ A, ζ ^ (j * a) = ∑ b ∈ B, ζ ^ (j * b)) :
    A = B := by
  classical
  have hinv := (collide_iff_sets (w := w) hζ hA hB hcard hw hmin).mp hcol
  set n := 2 ^ (T + u) with hn
  set d : ℕ → ℤ := ind n A B with hd
  -- `d` vanishes on one period `[0, 2^u)`
  have hzero : ∀ r, r < 2 ^ u → d r = 0 := by
    intro r hr
    set S := (range (2 ^ T)).image (fun i => r + i * 2 ^ u) with hS
    have hinjOn : ∀ x ∈ range (2 ^ T), ∀ y ∈ range (2 ^ T),
        r + x * 2 ^ u = r + y * 2 ^ u → x = y := by
      intro x _ y _ hxy
      have h2u : 0 < 2 ^ u := by positivity
      have : x * 2 ^ u = y * 2 ^ u := by omega
      exact Nat.eq_of_mul_eq_mul_right h2u this
    have hSsub : S ⊆ range n := by
      intro x hx
      rw [hS, Finset.mem_image] at hx
      obtain ⟨i, hi, rfl⟩ := hx
      have hi' := mem_range.mp hi
      rw [mem_range, hn, pow_add]
      have hexp : (i + 1) * 2 ^ u = i * 2 ^ u + 2 ^ u := by ring
      have hle : (i + 1) * 2 ^ u ≤ 2 ^ T * 2 ^ u := Nat.mul_le_mul_right _ (by omega)
      omega
    -- the sum of `d` over the orbit is `2^T · d r`
    have hsumd : ∑ x ∈ S, d x = (2 ^ T : ℤ) * d r := by
      rw [hS, Finset.sum_image hinjOn]
      have : ∀ i ∈ range (2 ^ T), d (r + i * 2 ^ u) = d r :=
        fun i _ => shift_iterate d hinv i r
      rw [Finset.sum_congr rfl this, Finset.sum_const, Finset.card_range,
        nsmul_eq_mul]
      norm_num
    -- and it is a difference of two indicator counts, each in `[0, m]`
    have hsplit : ∑ x ∈ S, d x
        = ((S ∩ A).card : ℤ) - ((S ∩ B).card : ℤ) := by
      rw [← sum_ind_eq_card S A, ← sum_ind_eq_card S B, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun x hx => by
        rw [hd, ind_of_lt A B (mem_range.mp (hSsub hx))]
    have hAle : ((S ∩ A).card : ℤ) ≤ (A.card : ℤ) :=
      Int.ofNat_le.mpr (Finset.card_le_card Finset.inter_subset_right)
    have hBle : ((S ∩ B).card : ℤ) ≤ (B.card : ℤ) :=
      Int.ofNat_le.mpr (Finset.card_le_card Finset.inter_subset_right)
    have hAnn : (0 : ℤ) ≤ ((S ∩ A).card : ℤ) := Int.natCast_nonneg _
    have hBnn : (0 : ℤ) ≤ ((S ∩ B).card : ℤ) := Int.natCast_nonneg _
    have hkey : (2 ^ T : ℤ) * d r = ((S ∩ A).card : ℤ) - ((S ∩ B).card : ℤ) := by
      rw [← hsumd, hsplit]
    have hm : (A.card : ℤ) < (2 ^ T : ℤ) := by exact_mod_cast hsmall
    have hm' : (B.card : ℤ) < (2 ^ T : ℤ) := by rw [← hcard]; exact hm
    have hpos : (0 : ℤ) < (2 ^ T : ℤ) := by positivity
    rcases lt_trichotomy (d r) 0 with h | h | h
    · exfalso
      have h1 : d r ≤ -1 := by omega
      nlinarith
    · exact h
    · exfalso
      have h1 : 1 ≤ d r := by omega
      nlinarith
  -- hence everywhere, hence `A = B`
  have hzero' : ∀ k, d k = 0 := by
    intro k
    rw [periodic_mod d (by positivity) hinv k]
    exact hzero _ (Nat.mod_lt _ (by positivity))
  ext x
  by_cases hx : x < n
  · have := hzero' x
    rw [hd, ind_of_lt A B hx] at this
    by_cases hxA : x ∈ A <;> by_cases hxB : x ∈ B <;> simp_all
  · constructor
    · intro h; exact absurd (mem_range.mp (hA h)) hx
    · intro h; exact absurd (mem_range.mp (hB h)) hx

end Sets

end Proxigap.CharZeroGeneral
