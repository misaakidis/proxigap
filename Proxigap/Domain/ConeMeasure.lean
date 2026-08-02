/-
# Proxigap.Domain.ConeMeasure — C1's shape factors are a probability measure, and the
# moment method that certifies a perfect hash

Two small, self-contained theorems, both `ℕ`-only, supporting the `w = 2` sporadic-sector
analysis (`notes/CONTEXT_w2_sporadic_sector.md`).

## 1. The cone identity

`STATUS_convolution_residual_inequality.md` §3 states C1 as, for every `z ≠ 0`,

```text
        Σ_{j≥1} N_{4j}(z) · C(N−j−1, K−j)  ≤  C(N,K) = Λ₀ ,    N = n/4, K = m/4
```

Dividing by `Λ₀` turns the weights into **shape factors** `f_j = C(N−j−1,K−j)/C(N,K)`, and
the measured fact — verified to ten decimals at `(n,m) = (32,8), (32,16), (64,8), (64,32),
(256,64)` — is that they sum to exactly `m/n = K/N`, so `f_j/(K/N)` is a probability measure
on shells and C1 reads `E_π[N_{4j}(z)] ≤ n/m`.  That is where the corpus's bound
`(n/4 − m/4 + 1)/(m/4)` comes from.

**This file proves the identity.**  Reindexing by `t = K − j` and writing `N = e+k+2`,
`K = k+1` (so `e = N−K−1 ≥ 0`) removes every truncated subtraction:

```text
        Σ_{t<K} C(N−K−1+t, t) = C(N−1, K−1)        `cone_sum`      [hockey stick]
        N · C(N−1, K−1) = K · C(N,K)               `cone_absorb`   [absorption]
        N · Σ_{t<K} C(N−K−1+t, t) = K · C(N,K)     `cone_measure`  [the identity]
```

so the shape factors sum to `K/N` in the only sense a `ℕ`-statement can say it: the
cross-multiplied form.  No division, no subtraction, no field.

## 2. The moment bound

The perfect-hash reading of `(R)`: the syndrome map sends `C(n,m)` keys into `p²` buckets,
and `Λ_max = max_z N_m(z)` is the maximum load.  The tool is

```text
        max_z N_m(z) ≤ (Σ_z N_m(z)^k)^{1/k}
```

whose contrapositive is what a proof would actually use — bound the `k`-th moment, conclude
every fibre is small.  `moment_lt` is that statement, and `pow_le_moment` the direct form.
Both are stated for an arbitrary `Finset` and an arbitrary `ℕ`-valued function, so they apply
verbatim to fibre counts, orbit counts, or any other load.

Nothing here bounds `Λ_max`, `Exc` or `N_sp`.  The cone identity is a binomial fact; the
moment bound is a proof *technique*, and supplying the moment it consumes — at the order
`k > 2 log p / log ρ` that the measurements indicate — is exactly the open problem.

**BIT-GAIN ON `harith`: ZERO.**

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: supports the cone-measure identity in `notes/CONTEXT_w2_sporadic_sector.md` §F2 and
the moment method in §D/§B of the same note.*
-/
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Proxigap.Domain

open Finset

/-! ## 1. The cone identity -/

/-- **HOCKEY STICK.**  `Σ_{t ≤ k} C(e+t, t) = C(e+k+1, k)`.

This is the reindexed left-hand side of C1's weighted sum: putting `N = e+k+2` and
`K = k+1`, the substitution `t = K − j` sends `C(N−j−1, K−j)` to `C(e+t, t)`, so the sum
over shells `j = 1..K` becomes this sum over `t < K`. -/
theorem cone_sum (e : ℕ) : ∀ k : ℕ,
    ∑ t ∈ range (k + 1), Nat.choose (e + t) t = Nat.choose (e + k + 1) k := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
      have h1 : e + (k + 1) = e + k + 1 := by omega
      rw [Finset.sum_range_succ, ih, h1]
      -- what remains is Pascal at `(e+k+1, k)`
      exact (Nat.choose_succ_succ (e + k + 1) k).symm

/-- **ABSORPTION.**  `N · C(N−1, K−1) = K · C(N, K)`, in the subtraction-free form
`(e+k+2) · C(e+k+1, k) = (k+1) · C(e+k+2, k+1)`.  This is `Nat.add_one_mul_choose_eq`. -/
theorem cone_absorb (e k : ℕ) :
    (e + k + 2) * Nat.choose (e + k + 1) k = (k + 1) * Nat.choose (e + k + 2) (k + 1) := by
  have h := Nat.add_one_mul_choose_eq (e + k + 1) k
  -- `(e+k+1+1) * C(e+k+1, k) = C(e+k+1+1, k+1) * (k+1)`
  simpa [Nat.add_assoc, Nat.mul_comm] using h

/-- **THE CONE IDENTITY.**  With `N = e+k+2` and `K = k+1`, C1's shape factors
`f_j = C(N−j−1, K−j)/C(N,K)` sum to exactly `K/N = m/n`.

Stated over `ℕ` in cross-multiplied form, which is the strongest way to say it without
leaving the semiring: `N · Σ_j C(N−j−1, K−j) = K · C(N,K)`.  Hence `f_j / (K/N)` is a
probability measure on shells — the geometric **cone measure** — and C1 reads
`E_π[N_{4j}(z)] ≤ n/m`. -/
theorem cone_measure (e k : ℕ) :
    (e + k + 2) * (∑ t ∈ range (k + 1), Nat.choose (e + t) t)
      = (k + 1) * Nat.choose (e + k + 2) (k + 1) := by
  rw [cone_sum e k]; exact cone_absorb e k

/-! ## 2. The moment bound -/

variable {α : Type*}

/-- **THE MOMENT BOUND, direct form.**  Every load is dominated by the `k`-th moment:
`N(a)^k ≤ Σ_z N(z)^k`.  Taking `k`-th roots gives `max_z N(z) ≤ (Σ_z N(z)^k)^{1/k}`, the
inequality the perfect-hash argument runs on. -/
theorem pow_le_moment (s : Finset α) (f : α → ℕ) (k : ℕ) {a : α} (ha : a ∈ s) :
    f a ^ k ≤ ∑ i ∈ s, f i ^ k :=
  Finset.single_le_sum (f := fun i => f i ^ k) (fun _ _ => Nat.zero_le _) ha

/-- **THE MOMENT BOUND, the form a proof would use.**  If the `k`-th moment is below `c^k`
then *every* fibre is below `c`.

This is the whole perfect-hash technique: bound one moment, conclude uniform smallness of
the maximum load.  What it does not do is supply the moment — at the order
`k > 2 log p / log ρ` indicated by measurement, that is the open problem, and it is why the
residual is a single logarithm. -/
theorem moment_lt (s : Finset α) (f : α → ℕ) (k c : ℕ)
    (h : ∑ i ∈ s, f i ^ k < c ^ k) : ∀ i ∈ s, f i < c := by
  intro i hi
  by_contra hle
  push Not at hle
  have h1 : c ^ k ≤ f i ^ k := Nat.pow_le_pow_left hle k
  have h2 : f i ^ k ≤ ∑ j ∈ s, f j ^ k := pow_le_moment s f k hi
  omega

end Proxigap.Domain
