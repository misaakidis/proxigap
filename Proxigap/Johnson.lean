/-
Proxigap: the worst-case (combinatorial) Johnson list-size bound.

For any code with minimum distance `d = δ_min·n`, any Hamming ball of radius
`e = δ·n` with `δ` below the Johnson radius `J(δ_min) = 1 − √(1 − δ_min)`
contains at most a *constant* number of codewords.  This is the rigorous
**lower envelope** for the Proximity Prize's `δ*` — lists stay small below
Johnson — matching (with `Proxigap.Cartography`'s upper envelope) to bracket
`δ*` in `[J(δ_min), capacity − Θ(1/log|𝔽|))`.

The core bound `L·(a² − n·b) ≤ n·(a − b)` (with `a = n − e`, `b = n − d`,
valid when `a² > n·b`) is exactly Theorem 1 of Cassuto–Bruck, *A
Combinatorial Bound on the List Size* — i.e. `L ≤ n(d−e)/(e²−2ne+dn)`.  The
proof is a square-root-free double count of the agreement matrix plus
discrete Cauchy–Schwarz (`Finset.sq_sum_le_card_mul_sum_sq`); the
agreement-set formulation bounds interior codewords directly.
-/
import Proxigap.Basic

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {α : Type*} [DecidableEq α]

/-- Agreement count of `c` with the received word `r`, as a rational. -/
def agreeQ (r c : ι → α) : ℚ := ((univ.filter fun i => c i = r i).card : ℚ)

/-- Count of positions where `c` and `c'` *both* agree with `r`. -/
def interQ (r c c' : ι → α) : ℚ :=
  ((univ.filter fun i => c i = r i ∧ c' i = r i).card : ℚ)

omit [DecidableEq ι] in
/-- `agreeQ` as a sum of `0/1` indicators. -/
theorem agreeQ_eq_sum (r c : ι → α) :
    agreeQ r c = ∑ i, (if c i = r i then (1 : ℚ) else 0) := by
  rw [agreeQ, Finset.sum_boole]

omit [DecidableEq ι] in
/-- `interQ` as a sum of products of indicators. -/
theorem interQ_eq_sum (r c c' : ι → α) :
    interQ r c c'
      = ∑ i, (if c i = r i then (1 : ℚ) else 0) * (if c' i = r i then 1 else 0) := by
  rw [interQ, ← Finset.sum_boole]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h1 : c i = r i <;> by_cases h2 : c' i = r i <;> simp [h1, h2]

omit [DecidableEq ι] in
/-- **Combinatorial Johnson bound** (Cassuto–Bruck, Thm 1).  A finset `S` of
words that all agree with `r` in `≥ a` positions and pairwise co-agree with
`r` in `≤ b` positions has size bounded by `n(a−b)/(a²−nb)`, stated in the
division-free form.  With `a = (1−δ)n`, `b = (1−δ_min)n` this is the
list-size bound at radius `δ` for a code of minimum distance `δ_min`. -/
theorem johnson_card_bound (r : ι → α) (S : Finset (ι → α)) (a b : ℚ)
    (hn : 0 < Fintype.card ι) (hb : 0 ≤ b) (hba : b ≤ a)
    (h1 : ∀ c ∈ S, a ≤ agreeQ r c)
    (h2 : ∀ c ∈ S, ∀ c' ∈ S, c ≠ c' → interQ r c c' ≤ b)
    (hJ : (Fintype.card ι : ℚ) * b < a ^ 2) :
    (S.card : ℚ) * (a ^ 2 - Fintype.card ι * b) ≤ Fintype.card ι * (a - b) := by
  classical
  set n : ℚ := (Fintype.card ι : ℚ) with hndef
  have hn0 : 0 < n := by rw [hndef]; exact_mod_cast hn
  have ha0 : 0 ≤ a := le_trans hb hba
  set L : ℚ := (S.card : ℚ) with hLdef
  have hL0 : 0 ≤ L := by positivity
  -- indicator
  set g : (ι → α) → ι → ℚ := fun c i => if c i = r i then 1 else 0 with hg
  -- t i = number of words of S agreeing with r at coordinate i
  set t : ι → ℚ := fun i => ∑ c ∈ S, g c i with ht
  -- T = ∑ agreements, Q = ∑ t²
  -- (1) T = ∑_{c∈S} agreeQ r c
  have hTsum : ∑ i, t i = ∑ c ∈ S, agreeQ r c := by
    simp_rw [ht, agreeQ_eq_sum, hg]
    rw [Finset.sum_comm]
  -- (2) T ≥ L·a
  have hT_ge : L * a ≤ ∑ i, t i := by
    rw [hTsum]
    calc L * a = ∑ _c ∈ S, a := by rw [Finset.sum_const, hLdef, nsmul_eq_mul]
      _ ≤ ∑ c ∈ S, agreeQ r c := Finset.sum_le_sum h1
  -- (3) Q = ∑_{c,c'∈S} interQ r c c'
  have hQeq : ∑ i, (t i) ^ 2 = ∑ c ∈ S, ∑ c' ∈ S, interQ r c c' := by
    calc ∑ i, (t i) ^ 2
        = ∑ i, ∑ c ∈ S, ∑ c' ∈ S, g c i * g c' i := by
          simp_rw [ht, sq, Finset.sum_mul_sum]
      _ = ∑ c ∈ S, ∑ i, ∑ c' ∈ S, g c i * g c' i := by rw [Finset.sum_comm]
      _ = ∑ c ∈ S, ∑ c' ∈ S, ∑ i, g c i * g c' i := by
          refine Finset.sum_congr rfl fun c _ => ?_; rw [Finset.sum_comm]
      _ = ∑ c ∈ S, ∑ c' ∈ S, interQ r c c' := by
          refine Finset.sum_congr rfl fun c _ => Finset.sum_congr rfl fun c' _ => ?_
          rw [interQ_eq_sum]
  -- (4) diagonal of interQ is agreeQ
  have hdiag : ∀ c, interQ r c c = agreeQ r c := by
    intro c
    rw [interQ_eq_sum, agreeQ_eq_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases h : c i = r i <;> simp [h]
  -- (5) Q ≤ T + L(L-1)b
  have hQ_le : ∑ i, (t i) ^ 2 ≤ (∑ i, t i) + L * (L - 1) * b := by
    rw [hQeq, hTsum]
    have hrow : ∀ c ∈ S, (∑ c' ∈ S, interQ r c c') ≤ agreeQ r c + (L - 1) * b := by
      intro c hc
      rw [← Finset.add_sum_erase S (fun c' => interQ r c c') hc, hdiag]
      gcongr
      calc ∑ c' ∈ S.erase c, interQ r c c'
          ≤ ∑ _c' ∈ S.erase c, b :=
            Finset.sum_le_sum fun c' hc' =>
              h2 c hc c' (Finset.mem_of_mem_erase hc') (Finset.ne_of_mem_erase hc').symm
        _ = (L - 1) * b := by
            rw [Finset.sum_const, nsmul_eq_mul, Finset.card_erase_of_mem hc]
            congr 1
            rw [hLdef, Nat.cast_sub (Finset.card_pos.mpr ⟨c, hc⟩), Nat.cast_one]
    calc ∑ c ∈ S, ∑ c' ∈ S, interQ r c c'
        ≤ ∑ c ∈ S, (agreeQ r c + (L - 1) * b) := Finset.sum_le_sum hrow
      _ = (∑ c ∈ S, agreeQ r c) + L * (L - 1) * b := by
          rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hLdef]; ring
  -- (6) Cauchy–Schwarz: T² ≤ n·Q
  have hCS : (∑ i, t i) ^ 2 ≤ n * ∑ i, (t i) ^ 2 := by
    have := sq_sum_le_card_mul_sum_sq (s := (univ : Finset ι)) (f := t)
    rwa [Finset.card_univ, ← hndef] at this
  -- combine into the master polynomial inequality  T² ≤ nT + nL(L-1)b
  set T : ℚ := ∑ i, t i with hTdef
  have hmaster : T ^ 2 ≤ n * T + n * (L * (L - 1) * b) := by
    calc T ^ 2 ≤ n * ∑ i, (t i) ^ 2 := hCS
      _ ≤ n * (T + L * (L - 1) * b) := by
          apply mul_le_mul_of_nonneg_left _ hn0.le; rw [hTdef]; exact hQ_le
      _ = n * T + n * (L * (L - 1) * b) := by ring
  -- final algebra
  rcases eq_or_lt_of_le hL0 with hL0' | hLpos
  · -- S empty
    rw [← hL0', zero_mul]
    exact mul_nonneg hn0.le (by linarith)
  · have hL1 : 1 ≤ L := by
      rw [hLdef] at hLpos ⊢; exact_mod_cast hLpos
    have hTge : L * a ≤ T := by rw [hTdef]; exact hT_ge
    have hcond : 0 < a ^ 2 - n * b := by linarith
    rcases lt_or_ge (2 * (L * a)) n with hcase | hcase
    · -- Case A: 2La < n, so 2a < n; the bound follows directly.
      have hapos : 0 < a := by nlinarith [hcond, mul_nonneg hn0.le hb, ha0]
      have h2a : 2 * a < n := by
        nlinarith [hcase, mul_le_mul_of_nonneg_right hL1 ha0]
      nlinarith [mul_nonneg (by linarith : (0 : ℚ) ≤ n - 2 * (L * a)) hcond.le,
                 mul_nonneg (by linarith : (0 : ℚ) ≤ n - 2 * a) hb,
                 hapos, hcond, hb, sq_nonneg a, ha0]
    · -- Case B: n ≤ 2La.  f(T) ≥ f(La) via (T-La)(T+La-n) ≥ 0.
      have hfmono : (L * a) ^ 2 - n * (L * a) ≤ T ^ 2 - n * T := by
        have h0 : 0 ≤ (T - L * a) * (T + L * a - n) :=
          mul_nonneg (by linarith) (by nlinarith)
        nlinarith [h0]
      have key : L * (L * (a ^ 2 - n * b)) ≤ L * (n * (a - b)) := by
        nlinarith [hmaster, hfmono, hLpos, hb]
      exact le_of_mul_le_mul_left key hLpos

omit [DecidableEq ι] in
/-- The list-size form of the Johnson bound for a code of minimum relative
distance `δ_min`: a finset `S` of codewords all within relative distance `δ`
of a received word, pairwise `≥ δ_min` apart, has

    `|S| · ((1−δ)² − (1−δ_min)) ≤ δ_min − δ`,

hence `|S| ≤ (δ_min − δ)/((1−δ)² − (1−δ_min))`, a **constant independent of
`n`**, whenever `1 − δ_min < (1 − δ)²` — i.e. `δ < J(δ_min) = 1 − √(1−δ_min)`.
This is the worst-case Johnson list-decoding bound; it applies to
Reed–Solomon codes with `δ_min = (n−k+1)/n`. -/
theorem johnson_listBound (rr : ι → α) (S : Finset (ι → α)) (δ δmin : ℚ)
    (hn : 0 < Fintype.card ι)
    (_hδ0 : 0 ≤ δ) (hδδ : δ ≤ δmin) (hδmin1 : δmin ≤ 1)
    (h1 : ∀ c ∈ S, relDist rr c ≤ δ)
    (h2 : ∀ c ∈ S, ∀ c' ∈ S, c ≠ c' → δmin ≤ relDist c c')
    (hJ : 1 - δmin < (1 - δ) ^ 2) :
    (S.card : ℚ) * ((1 - δ) ^ 2 - (1 - δmin)) ≤ δmin - δ := by
  classical
  set n : ℚ := (Fintype.card ι : ℚ) with hndef
  have hn0 : 0 < n := by rw [hndef]; exact_mod_cast hn
  have hne0 : n ≠ 0 := ne_of_gt hn0
  -- card of an agreement set = n − relDist·n
  have hcompl : ∀ u v : ι → α,
      ((univ.filter fun i => u i = v i).card : ℚ) = n - relDist u v * n := by
    intro u v
    have hpart : ((univ.filter fun i => u i ≠ v i).card : ℚ)
        + ((univ.filter fun i => u i = v i).card : ℚ) = n := by
      rw [hndef]; exact_mod_cast card_ne_add_card_eq u v
    rw [relDist_eq_div, ← hndef, div_mul_cancel₀ _ hne0]
    linarith [hpart]
  have hAg : ∀ c, agreeQ rr c = n - relDist rr c * n := by
    intro c
    have hset : (univ.filter fun i => c i = rr i) = (univ.filter fun i => rr i = c i) :=
      Finset.filter_congr fun i _ => eq_comm
    show ((univ.filter fun i => c i = rr i).card : ℚ) = n - relDist rr c * n
    rw [hset]; exact hcompl rr c
  have hInter : ∀ c c', interQ rr c c' ≤ n - relDist c c' * n := by
    intro c c'
    have hsub : (univ.filter fun i => c i = rr i ∧ c' i = rr i)
        ⊆ (univ.filter fun i => c i = c' i) := by
      intro i hi
      rw [Finset.mem_filter] at hi ⊢
      exact ⟨hi.1, hi.2.1.trans hi.2.2.symm⟩
    have hle : interQ rr c c' ≤ ((univ.filter fun i => c i = c' i).card : ℚ) := by
      rw [interQ]; exact_mod_cast Finset.card_le_card hsub
    rw [hcompl c c'] at hle; exact hle
  -- apply the core bound with a = (1−δ)n, b = (1−δmin)n
  have hcore := johnson_card_bound rr S ((1 - δ) * n) ((1 - δmin) * n) hn
    (by nlinarith [hn0]) (by nlinarith [hn0])
    (fun c hc => by rw [hAg c]; nlinarith [h1 c hc, hn0])
    (fun c hc c' hc' hne => by
      have := hInter c c'; nlinarith [this, h2 c hc c' hc' hne, hn0])
    (by rw [← hndef]; nlinarith [hJ, mul_pos hn0 hn0])
  rw [show ((1 - δ) * n) ^ 2 - (Fintype.card ι : ℚ) * ((1 - δmin) * n)
        = n ^ 2 * ((1 - δ) ^ 2 - (1 - δmin)) by rw [← hndef]; ring,
      show (Fintype.card ι : ℚ) * ((1 - δ) * n - (1 - δmin) * n)
        = n ^ 2 * (δmin - δ) by rw [← hndef]; ring,
      show (S.card : ℚ) * (n ^ 2 * ((1 - δ) ^ 2 - (1 - δmin)))
        = n ^ 2 * ((S.card : ℚ) * ((1 - δ) ^ 2 - (1 - δmin))) by ring] at hcore
  exact le_of_mul_le_mul_left hcore (by positivity)

end Proxigap
