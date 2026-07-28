/-
# Proxigap.Domain.Coupling — the facet that couples spheres, and why it is not enough

`G-TERWILLIGER` asked for a facet of the base-pointed polytope of
`Proxigap/Domain/Terwilliger.lean` that couples **different spheres** of the
profile `a_i = #{c ∈ Λ : d(f,c) = i}` — a joint constraint on `a_i` and `a_j`,
which no sum of single-sphere constraints can express.  This module finds it,
proves it in its sharpest (integral) form, and then proves that it cannot move
the answer.

## The facet

The coupling comes from the **covering multiplicity**

```text
        N(x)  =  #{ c ∈ Λ : c(x) = f(x) }
```

because `Σ_x N(x) = Σ_{c ∈ Λ} |agree(f,c)| = Σ_i a_i·(n − i) =: S` weights each
sphere by its own radius, where the list size `L = Σ_i a_i` does not.  Double
counting the square gives the upper half,

```text
        Σ_x N(x)²  =  Σ_{c,c' ∈ Λ} |A_c ∩ A_{c'}|  ≤  S + L(L−1)(k−1) ,
```

(`sum_covMult_sq`, `sum_covMult_sq_le`) and *any* lower bound on `Σ_x N(x)²` in
terms of `S` closes the loop.  Two of them:

```text
  (C)  Cauchy–Schwarz   Σ_x N(x)²  ≥  S²/n                    → the Johnson bound
  (I)  integrality      Σ_x N(x)²  ≥  (2q+1)·S − n·q(q+1)     for every q : ℕ
```

`(I)` is `sum_sq_add_le`, and it is elementary in a way worth naming: it is the
termwise fact that `(N − q)(N − q − 1) ≥ 0` for **integers**, summed.  Taking
`q = ⌊S/n⌋` makes it beat `(C)` by exactly `r(1 − r/n)` with `r = S − qn` — the
Johnson–Schönheim **floor** mechanism, arithmetic rather than metric, which is
the kind of improvement `JOHNSON.THREE.CONSTRAINTS` says is required.

`coupling_facet` is the resulting constraint and `coupling_facet_profile` writes
it on the profile, where the coupling is visible: `S` and `L` are different
linear functionals of `a`, and the constraint relates them nonlinearly.

## Why it does not move the answer

Measured (`experiments/coupling_facet_gain.py`, exact integers — the effect is
`O(1)` against `L ≈ 2^128` and floats cannot see it): at `ρ = 1/2` and
`ε*·|F| = 2^128`, the integral facet buys **one codeword and zero grid steps**,
at every `n` from `2^4` to `2^20`.

`no_additive_gain_moves_johnson` says why, and it is structural rather than
numerical.  Written out, the constraint is

```text
        L²·m²  +  n·G   ≤   n·L·m  +  n·L(L−1)·κ ,      m = n − e,  κ = k − 1,
```

where `G ≥ 0` is whatever the lower bound on `Σ_x N(x)²` gains over `S²/n`.
`G` enters the **constant** term.  The radius at which the method dies is where
the coefficient of `L²` changes sign, `m² = n·κ` — the Johnson radius — and an
additive correction, *of any size whatever*, cannot move a sign change.  The
theorem is exactly that: once `m² ≤ n·κ`, the constraint is satisfied by
arbitrarily large `L` for **every** `G`.

That also explains the shape of the measurement in
`experiments/johnson_budget_insensitive.py` from a second direction.  The
certified list size does not creep up to `ε*|F|` and cross it; it **jumps**,
from `302 930` to unbounded in one grid step at `n = 2^20`.  A budget cannot
move a sign change either, which is why the budget was measured to be worth
exactly zero grid steps there.

## What this leaves

To move the lower end one must improve the **coefficient of `L²`**, i.e. the
pairwise bound `|A_c ∩ A_{c'}| ≤ k − 1` itself — not the moment inequality
wrapped around it.  That bound is exact for *arbitrary* point sets, so any
improvement must come from the arithmetic of `μ_n`: from the fact that
`A_c ∩ A_{c'}` is the zero set of a low-degree polynomial **on a multiplicative
subgroup**, which `Proxigap/Domain/Vanishing.lean` knows things about and this
module does not use.  That is the residue of `G-TERWILLIGER`, and it is a
sharper question than the one the gap started with.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Terwilliger

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. The arithmetic lemma: integrality beats Cauchy–Schwarz -/

section Integral

variable {ι : Type*} [Fintype ι]

/-- **`(N − q)(N − q − 1) ≥ 0` for integers, summed.**

For every natural `q`,

```text
        (2q+1)·Σ_x N(x)   ≤   Σ_x N(x)²  +  n·q(q+1) .
```

At `q = ⌊S/n⌋` this is strictly stronger than Cauchy–Schwarz's
`Σ N² ≥ S²/n`, by `r(1 − r/n)` with `r = S − qn` — the Johnson–Schönheim floor.
Nothing here is metric: the only input is that `N(x)` is an *integer*, so the
two consecutive integers `N − q` and `N − q − 1` cannot straddle zero. -/
theorem sum_sq_add_le (N : ι → ℕ) (q : ℕ) :
    (2 * q + 1) * (∑ x, N x) ≤ (∑ x, N x ^ 2) + Fintype.card ι * (q * (q + 1)) := by
  have key : ∀ x : ι, ((2 * q + 1 : ℤ)) * (N x : ℤ) ≤ (N x : ℤ) ^ 2 + (q : ℤ) * (q + 1) := by
    intro x
    have h : (0 : ℤ) ≤ ((N x : ℤ) - q) * ((N x : ℤ) - q - 1) := by
      rcases le_or_gt ((N x : ℤ)) (q : ℤ) with h1 | h1
      · nlinarith
      · have h2 : (q : ℤ) + 1 ≤ (N x : ℤ) := h1
        nlinarith
    nlinarith
  have hsum : ∑ _x : ι, ((q : ℤ) * (q + 1)) = (Fintype.card ι : ℤ) * ((q : ℤ) * (q + 1)) := by
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  have := Finset.sum_le_sum (fun x (_ : x ∈ (univ : Finset ι)) => key x)
  rw [← Finset.mul_sum, Finset.sum_add_distrib, hsum] at this
  exact_mod_cast this

end Integral

namespace Smooth

variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α] [Fintype α]

/-! ## 2. The covering multiplicity, and its two moments -/

/-- `N(x)` — how many words of `Λ` agree with the base point at position `x`.
This is the object that sees the sphere grading: `Σ_x N(x)` weights each
codeword by its *own* agreement, which is what `Σ_i a_i` does not. -/
def covMult (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) (x : ↥D.pts) : ℕ :=
  (Λ.filter fun c => f x = c x).card

omit [Fintype F] [Fintype α] in
/-- **First moment.**  `Σ_x N(x) = Σ_{c ∈ Λ} |agree(f,c)|` — pure double
counting of the pairs `(x, c)` with `c(x) = f(x)`. -/
theorem sum_covMult (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) :
    ∑ x, D.covMult Λ f x = ∑ c ∈ Λ, (D.agreementSet f c).card := by
  classical
  simp only [covMult, agreementSet, Finset.card_filter]
  exact Finset.sum_comm

omit [Fintype F] [Fintype α] in
/-- **Second moment, exactly.**  `Σ_x N(x)² = Σ_{c,c' ∈ Λ} |A_c ∩ A_{c'}|`. -/
theorem sum_covMult_sq (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) :
    ∑ x, D.covMult Λ f x ^ 2
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, (D.agreementSet f c ∩ D.agreementSet f c').card := by
  classical
  have hpt : ∀ x : ↥D.pts, D.covMult Λ f x ^ 2
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, (if f x = c x then 1 else 0) * (if f x = c' x then 1 else 0) := by
    intro x
    rw [sq, covMult, Finset.card_filter, Finset.sum_mul_sum]
  have hinner : ∀ c c' : ↥D.pts → α,
      ∑ x, (if f x = c x then 1 else 0) * (if f x = c' x then (1 : ℕ) else 0)
        = (D.agreementSet f c ∩ D.agreementSet f c').card := by
    intro c c'
    rw [agreementSet, agreementSet, ← Finset.filter_and, Finset.card_filter]
    exact Finset.sum_congr rfl fun x _ => by
      by_cases h1 : f x = c x <;> by_cases h2 : f x = c' x <;> simp [h1, h2]
  calc ∑ x, D.covMult Λ f x ^ 2
      = ∑ x, ∑ c ∈ Λ, ∑ c' ∈ Λ,
          (if f x = c x then 1 else 0) * (if f x = c' x then (1 : ℕ) else 0) :=
        Finset.sum_congr rfl fun x _ => hpt x
    _ = ∑ c ∈ Λ, ∑ c' ∈ Λ, ∑ x,
          (if f x = c x then 1 else 0) * (if f x = c' x then (1 : ℕ) else 0) := by
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun c _ => Finset.sum_comm
    _ = ∑ c ∈ Λ, ∑ c' ∈ Λ, (D.agreementSet f c ∩ D.agreementSet f c').card :=
        Finset.sum_congr rfl fun c _ => Finset.sum_congr rfl fun c' _ => hinner c c'

omit [Fintype F] [Fintype α] in
/-- **The upper half of the sandwich.**  Splitting the double sum into its
diagonal (`A_c ∩ A_c = A_c`) and off-diagonal parts, and using the metric fact
that distinct codewords agree with `f` on sets meeting in `< k` points:

```text
        Σ_x N(x)²  ≤  S  +  L(L−1)(k−1) ,      S = Σ_{c ∈ Λ} |agree(f,c)| .
```
-/
theorem sum_covMult_sq_le (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) {k : ℕ}
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card < k) :
    ∑ x, D.covMult Λ f x ^ 2
      ≤ (∑ c ∈ Λ, (D.agreementSet f c).card) + Λ.card * (Λ.card - 1) * (k - 1) := by
  classical
  have hconst : Λ.card * (Λ.card - 1) * (k - 1)
      = ∑ _c ∈ Λ, (Λ.card - 1) * (k - 1) := by
    rw [Finset.sum_const, smul_eq_mul, mul_assoc]
  rw [D.sum_covMult_sq Λ f, hconst, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun c hc => ?_
  have hsplit : ∑ c' ∈ Λ, (D.agreementSet f c ∩ D.agreementSet f c').card
      = (D.agreementSet f c).card
        + ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card := by
    rw [← Finset.add_sum_erase _ _ hc, Finset.inter_self]
  have hoff : ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ (Λ.card - 1) * (k - 1) := by
    calc ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
        ≤ ∑ _c' ∈ Λ.erase c, (k - 1) := by
          refine Finset.sum_le_sum fun c' hc' => ?_
          have hne : c ≠ c' := fun h => (Finset.mem_erase.mp hc').1 h.symm
          have := hag c hc c' (Finset.mem_of_mem_erase hc') hne
          omega
      _ = (Λ.erase c).card * (k - 1) := by rw [Finset.sum_const, smul_eq_mul]
      _ = (Λ.card - 1) * (k - 1) := by rw [Finset.card_erase_of_mem hc]
  rw [hsplit]
  omega

/-! ## 3. The coupling facet -/

omit [Fintype F] [Fintype α] in
/-- **The facet that couples spheres** (`G-TERWILLIGER`).

For every `q : ℕ`,

```text
        (2q+1)·S  ≤  S + L(L−1)(k−1) + n·q(q+1) ,      S = Σ_{c ∈ Λ} |agree(f,c)| .
```

`S` and `L` are *different* linear functionals of the sphere profile — `S`
weights sphere `i` by `n − i`, `L` weights it by `1` — so this relates `a_i` and
`a_j` jointly, which is exactly what `Terwilliger.lean`'s two facets could not
do.  At `q = ⌊S/n⌋` it is the Johnson second moment sharpened by the
Johnson–Schönheim floor. -/
theorem coupling_facet (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) {k : ℕ} (q : ℕ)
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card < k) :
    (2 * q + 1) * (∑ c ∈ Λ, (D.agreementSet f c).card)
      ≤ (∑ c ∈ Λ, (D.agreementSet f c).card) + Λ.card * (Λ.card - 1) * (k - 1)
        + D.n * (q * (q + 1)) := by
  classical
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
  have h1 := sum_sq_add_le (D.covMult Λ f) q
  rw [hcardι, D.sum_covMult Λ f] at h1
  have h2 := D.sum_covMult_sq_le Λ f hag
  omega

/-- **The facet on the profile.**  `S = Σ_i a_i·(n − i)`, so the constraint is a
statement about the base-pointed distance distribution — with the spheres
coupled through `S`. -/
theorem sum_agreement_eq_profile (C : Set (↥D.pts → α)) (δ : ℚ) (f : ↥D.pts → α) :
    ∑ c ∈ D.listFinset C δ f, (D.agreementSet f c).card
      = ∑ i ∈ range (D.n + 1), D.sphereCount C δ f i * (D.n - i) := by
  classical
  have hfib := Finset.sum_fiberwise_of_maps_to
    (s := D.listFinset C δ f) (t := range (D.n + 1))
    (g := fun c => hammingDist f c)
    (fun c _ => mem_range.mpr (Nat.lt_succ_of_le (D.hammingDist_le_n f c)))
    (fun c => (D.agreementSet f c).card)
  rw [← hfib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [sphereCount, Finset.card_eq_sum_ones, Finset.sum_mul, one_mul]
  exact Finset.sum_congr rfl fun c hc => by
    rw [D.card_agreementSet_eq, (Finset.mem_filter.mp hc).2]

/-- **The coupling facet, on the profile, for Reed–Solomon.**  Everything the
base-pointed frame knows once the spheres are allowed to talk to each other. -/
theorem coupling_facet_profile {k : ℕ} (δ : ℚ) (f : ↥D.pts → F) (q : ℕ) :
    (2 * q + 1) * (∑ i ∈ range (D.n + 1),
        D.sphereCount (Proxigap.RSCode F D.pts k) δ f i * (D.n - i))
      ≤ (∑ i ∈ range (D.n + 1),
          D.sphereCount (Proxigap.RSCode F D.pts k) δ f i * (D.n - i))
        + (D.listFinset (Proxigap.RSCode F D.pts k) δ f).card
            * ((D.listFinset (Proxigap.RSCode F D.pts k) δ f).card - 1) * (k - 1)
        + D.n * (q * (q + 1)) := by
  have h := D.coupling_facet (D.listFinset (Proxigap.RSCode F D.pts k) δ f) f q
    (fun c hc c' hc' hne => D.card_inter_agreementSet_lt f
      (D.mem_listFinset.mp hc).1 (D.mem_listFinset.mp hc').1 hne)
  rwa [D.sum_agreement_eq_profile] at h

end Smooth

/-! ## 4. The no-go: an additive gain cannot move a sign change -/

/-- **No additive strengthening of the second moment moves the Johnson radius.**

The constraint the method produces is, with `m = n − e` the agreement and
`κ = k − 1` the pairwise cap,

```text
        L²·m²  +  n·G   ≤   n·L·m  +  n·L(L−1)·κ ,
```

where `G` is whatever the lower bound on `Σ_x N(x)²` gains over `S²/n`.  `G`
enters the **constant** term; the radius where the method dies is where the
coefficient of `L²` changes sign, namely `m² = n·κ`.  So once `m² ≤ n·κ` the
constraint holds for arbitrarily large `L` — **for every `G`**, however large.

This is why `experiments/coupling_facet_gain.py` measures the integral facet at
one codeword and zero grid steps: it improves `G`, and `G` is the one thing that
cannot help.  Moving the lower end requires improving `κ` — the pairwise bound
`|A_c ∩ A_{c'}| ≤ k − 1` — which is exact for arbitrary point sets and can only
be beaten using the arithmetic of `μ_n`. -/
theorem no_additive_gain_moves_johnson {n m κ G : ℕ} (hJ : m ^ 2 ≤ n * κ)
    (hmκ : κ < m) (B : ℕ) :
    ∃ L, B < L ∧ L ^ 2 * m ^ 2 + n * G ≤ n * L * m + n * (L * (L - 1) * κ) := by
  refine ⟨max (B + 1) G, lt_of_lt_of_le (Nat.lt_succ_self B) (le_max_left _ _), ?_⟩
  set L := max (B + 1) G with hL
  have hL1 : 1 ≤ L := le_trans (Nat.succ_le_succ (Nat.zero_le B)) (le_max_left _ _)
  have hLG : G ≤ L := le_max_right _ _
  -- `L²m² ≤ L²·n·κ = n·L(L−1)·κ + n·L·κ`
  have hstep : L ^ 2 * m ^ 2 ≤ n * (L * (L - 1) * κ) + n * (L * κ) := by
    have h1 : L ^ 2 * m ^ 2 ≤ L ^ 2 * (n * κ) := Nat.mul_le_mul_left _ hJ
    have h2 : L ^ 2 * (n * κ) = n * (L * (L - 1) * κ) + n * (L * κ) := by
      have hLL : L * L = L * (L - 1) + L := by
        have hsub : L - 1 + 1 = L := Nat.sub_add_cancel hL1
        calc L * L = L * ((L - 1) + 1) := by rw [hsub]
          _ = L * (L - 1) + L := by ring
      rw [sq]
      calc L * L * (n * κ) = (L * (L - 1) + L) * (n * κ) := by rw [hLL]
        _ = n * (L * (L - 1) * κ) + n * (L * κ) := by ring
    omega
  -- and `n·L·κ + n·G ≤ n·L·m`, since `κ < m` and `G ≤ L`
  have hstep2 : n * (L * κ) + n * G ≤ n * L * m := by
    have : L * κ + G ≤ L * m := by
      have hκ : L * κ + L ≤ L * m := by
        have : L * (κ + 1) ≤ L * m := Nat.mul_le_mul_left _ hmκ
        nlinarith
      omega
    calc n * (L * κ) + n * G = n * (L * κ + G) := by ring
      _ ≤ n * (L * m) := Nat.mul_le_mul_left _ this
      _ = n * L * m := by ring
  calc L ^ 2 * m ^ 2 + n * G
      ≤ (n * (L * (L - 1) * κ) + n * (L * κ)) + n * G := Nat.add_le_add_right hstep _
    _ = n * (L * (L - 1) * κ) + (n * (L * κ) + n * G) := by ring
    _ ≤ n * (L * (L - 1) * κ) + n * L * m := Nat.add_le_add_left hstep2 _
    _ = n * L * m + n * (L * (L - 1) * κ) := by ring

end Proxigap.Domain
