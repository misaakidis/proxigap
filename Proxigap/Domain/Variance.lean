/-
# Proxigap.Domain.Variance — the two indices, and the two contractions

Everything in this directory is a contraction of **one** object: the incidence
matrix of the list,

```text
        M[x, c]  =  [ c(x) = f(x) ] ,        x ∈ μ_n ,  c ∈ Λ .
```

`M` carries **two index types**, and they are not interchangeable:

* the **position** index `x ∈ μ_n` — the evaluation domain, the codeword space
  `F^{μ_n}`;
* the **codeword** index `c ∈ Λ` — the message space `P_{<k}`.

In the vocabulary of variance: a codeword is a vector in `F^{μ_n}` and pushes
forward; a parity check is a covector and pulls back.  `M` is mixed, one index of
each kind, and a bound is obtained by contracting it — but **which index you
contract over decides which bound you get**.

## The two contractions

`Coupling.sum_covMult_sq` contracts over **positions**:

```text
        Σ_x N(x)²  =  Σ_{c,c' ∈ Λ} |A_c ∩ A_{c'}|          (Mᵀ M, summed)
```

and `sum_agreement_sq` here contracts over **codewords**:

```text
        Σ_{c ∈ Λ} |A_c|²  =  Σ_{x,x' ∈ μ_n} #{c : c(x) = f(x) ∧ c(x') = f(x')}
                                                            (M Mᵀ, summed)
```

Same tensor, two traces.  Neither identity is deeper than the other; what differs
is what one can then *bound*, and that is where the two indices stop being
symmetric:

* contracting over positions leaves pairs of **codewords**, bounded by the metric
  fact `|A_c ∩ A_{c'}| ≤ k − 1` — this route is Johnson and its refinements
  (`Coupling`, `Extremal`, `Embedding`, `Triple`);
* contracting over codewords leaves pairs — and more generally `k`-subsets — of
  **positions**, bounded by "`k` points determine a codeword" — this route is the
  packing bound (`WorstCase`) and its peeling form (`Depth`).

`DEPTH.DIMENSION.SHARP` proved the peeling recursion telescopes to
`C(n,k)/C(n−e,k)` exactly, so the position-side route is *closed*: it has one
answer and we have it.  The codeword-side route is the open one.

**Neither dominates.**  At `ρ = 1/2`, `δ = 0.2` Johnson gives a constant while
packing is exponential; at `δ = 0.4` Johnson is vacuous while packing gives
`2^{0.61n}`.  They are genuinely different bounds because they contract different
indices, not because one is weaker.

## The metric that would relate them

Variance becomes index-raising only when there is a metric.  Here the map between
the two index types is the evaluation map `P_{<k} → F^{μ_n}` — the Vandermonde on
`μ_n`, which is the **DFT**.  So "raising an index" is the Fourier transform, and
`Domain/Weyl.lean`'s Plancherel identity is precisely the statement that this
metric is an isometry.  That is why `FirstMoment.lean` (the `w = 0` term) and
`Delsarte.lean` sit on the position side and `Coupling.lean` on the codeword side
and still talk to each other.

**A caution recorded rather than discovered later**: `Domain/Duality.lean`'s
`Λ_max(m,w) = Λ_max(n−m,w)` is a *third* pairing — code against dual code — and is
not the covariant/contravariant duality of this module.  The two must not be run
together.

## What is proved here

Only `sum_agreement_sq`: the codeword-side contraction, the missing half of the
pair.  It is the exact analogue of `Coupling.sum_covMult_sq` with the roles of the
two indices exchanged, and having both in Lean is what makes the statement "our
bounds are the two contractions of one tensor" checkable rather than rhetorical.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Triple

namespace Proxigap.Domain

open Finset

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α]

omit [Fintype F] in
/-- **The codeword-side contraction.**

```text
        Σ_{c ∈ Λ} |A_c|²  =  Σ_{x,x'} #{c ∈ Λ : c(x) = f(x) ∧ c(x') = f(x')} .
```

The mirror of `Coupling.sum_covMult_sq`, contracting the incidence matrix over the
**codeword** index instead of the position index.  Where that identity leaves
pairs of codewords — bounded by `|A_c ∩ A_{c'}| ≤ k−1`, the Johnson route — this
one leaves pairs of positions, bounded by "`k` points determine a codeword", the
packing route. -/
theorem sum_agreement_sq (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) :
    ∑ c ∈ Λ, (D.agreementSet f c).card ^ 2
      = ∑ x, ∑ x', (Λ.filter fun c => f x = c x ∧ f x' = c x').card := by
  classical
  have hpt : ∀ c : ↥D.pts → α, (D.agreementSet f c).card ^ 2
      = ∑ x, ∑ x', (if f x = c x then 1 else 0) * (if f x' = c x' then (1 : ℕ) else 0) := by
    intro c
    rw [sq, agreementSet, Finset.card_filter, Finset.sum_mul_sum]
  have hinner : ∀ x x' : ↥D.pts,
      ∑ c ∈ Λ, (if f x = c x then 1 else 0) * (if f x' = c x' then (1 : ℕ) else 0)
        = (Λ.filter fun c => f x = c x ∧ f x' = c x').card := by
    intro x x'
    rw [Finset.card_filter]
    refine Finset.sum_congr rfl fun c _ => ?_
    by_cases h1 : f x = c x <;> by_cases h2 : f x' = c x' <;> simp [h1, h2]
  calc ∑ c ∈ Λ, (D.agreementSet f c).card ^ 2
      = ∑ c ∈ Λ, ∑ x, ∑ x',
          (if f x = c x then 1 else 0) * (if f x' = c x' then (1 : ℕ) else 0) :=
        Finset.sum_congr rfl fun c _ => hpt c
    _ = ∑ x, ∑ x', ∑ c ∈ Λ,
          (if f x = c x then 1 else 0) * (if f x' = c x' then (1 : ℕ) else 0) := by
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun x _ => Finset.sum_comm
    _ = ∑ x, ∑ x', (Λ.filter fun c => f x = c x ∧ f x' = c x').card :=
        Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun x' _ => hinner x x'

end Smooth

end Proxigap.Domain
