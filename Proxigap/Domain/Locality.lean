/-
# Proxigap.Domain.Locality — the locality degeneracy that retires concentration

`ROUTES.md` §R14.1.  The formal object behind mode 11 (local–global degeneracy at
linear degree): the anchored partner count `Λ(M)` is a sum of *local* counts, and
double counting forces some single point to carry a `2t/n` share of it.

```text
        ∑_{x} D(M,x)  =  2t · Λ(M) ,        hence   max_x D(M,x) ≥ (2t/n)·Λ(M) ,
```

where `D(M,x)` counts the anchored pairs *through* `x`.  The proof is one line of
double counting — each anchored pair `π` contributes exactly `|A_π ∪ B_π| = 2t`
— followed by pigeonhole over the `n` points.

**Why it retires angles 1–3.**  Every bounded-differences / Lipschitz /
martingale device needs a transposition constant `c` dominating
`max_{M,x} D(M,x)`.  This lemma says that constant is at least `(2t/n)·Λ(M)`, so
it *grows with the very quantity being bounded*: the concentration inequality
degenerates before it can be applied.  No arithmetic of the instance enters —
the statement is general over any family of disjoint equal-size pairs.

`[Nonempty α]` is needed and is not in the ROUTES statement: on an empty domain
there is no `x` to exhibit.  It is free in every instance.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R14, `ANCHORED.TWOBRANCH.THM` (sibling).*
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Proxigap.Domain

open Finset

/-- **THE LOCALITY LEMMA.**  For any family `Π` of disjoint equal-size pairs and
any `M`, some point carries a `2t/n` share of the anchored count.

`Fintype.card α · D(M,x) ≥ 2t · Λ(M)` for some `x` — stated multiplicatively so
that no division appears. -/
theorem exists_local_ge {α : Type*} [DecidableEq α] [Fintype α] [Nonempty α] (t : ℕ)
    (Pi : Finset (Finset α × Finset α))
    (hA : ∀ p ∈ Pi, p.1.card = t) (hB : ∀ p ∈ Pi, p.2.card = t)
    (hd : ∀ p ∈ Pi, Disjoint p.1 p.2) (M : Finset α) :
    ∃ x : α, 2 * t * (Pi.filter fun p => p.1 ⊆ M ∧ Disjoint p.2 M).card
        ≤ Fintype.card α * (Pi.filter fun p =>
            (p.1 ⊆ M ∧ Disjoint p.2 M) ∧ x ∈ p.1 ∪ p.2).card := by
  classical
  set Anch : Finset (Finset α × Finset α) :=
    Pi.filter (fun p => p.1 ⊆ M ∧ Disjoint p.2 M) with hAnch
  -- the goal's filter is a filter of the anchored set
  have hrefold : ∀ x : α, (Pi.filter fun p =>
      (p.1 ⊆ M ∧ Disjoint p.2 M) ∧ x ∈ p.1 ∪ p.2)
        = Anch.filter (fun p => x ∈ p.1 ∪ p.2) := by
    intro x
    rw [hAnch, Finset.filter_filter]
  -- **the double count**: each anchored pair contributes `|A ∪ B| = 2t`
  have hcount : ∑ x : α, (Anch.filter fun p => x ∈ p.1 ∪ p.2).card
      = 2 * t * Anch.card := by
    have hswap : ∑ x : α, (Anch.filter fun p => x ∈ p.1 ∪ p.2).card
        = ∑ p ∈ Anch, ((Finset.univ : Finset α).filter fun x => x ∈ p.1 ∪ p.2).card := by
      simp only [Finset.card_filter]
      exact Finset.sum_comm
    rw [hswap]
    have hterm : ∀ p ∈ Anch, ((Finset.univ : Finset α).filter fun x => x ∈ p.1 ∪ p.2).card
        = 2 * t := by
      intro p hp
      have hpPi : p ∈ Pi := (Finset.mem_filter.mp (hAnch ▸ hp)).1
      rw [Finset.filter_mem_eq_inter, Finset.univ_inter,
        Finset.card_union_of_disjoint (hd p hpPi), hA p hpPi, hB p hpPi]
      exact (two_mul t).symm
    rw [Finset.sum_const_nat hterm, Nat.mul_comm]
  -- **pigeonhole**: take the point maximising the local count
  have hmax := Finset.exists_max_image (Finset.univ : Finset α)
    (fun x : α => (Anch.filter fun p => x ∈ p.1 ∪ p.2).card) Finset.univ_nonempty
  obtain ⟨x₀, -, hx₀⟩ := hmax
  refine ⟨x₀, ?_⟩
  rw [hrefold x₀, ← hcount]
  calc ∑ x : α, (Anch.filter fun p => x ∈ p.1 ∪ p.2).card
      ≤ ∑ _x : α, (Anch.filter fun p => x₀ ∈ p.1 ∪ p.2).card :=
        Finset.sum_le_sum fun x _ => hx₀ x (Finset.mem_univ x)
    _ = Fintype.card α * (Anch.filter fun p => x₀ ∈ p.1 ∪ p.2).card := by
        rw [Finset.sum_const_nat (fun _ _ => rfl), Finset.card_univ]

end Proxigap.Domain
