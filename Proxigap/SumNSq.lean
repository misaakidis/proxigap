/-
Proxigap: the `Σ N²` identity.

`notes/handoff_targetE_layer2_2026-07-20.md` next-action 3 asks to bank in Lean
"the cubic-pencil reduction and the `Σ N²` identity (elementary, like the
already-Lean'd `R₃ ≤ 2s⁴`)".  This is the second of those.

`notes/targetE_proofs.md` Theorem 2 uses it as: *grouping ordered triple-pairs by
their common `(e₁,e₂)` gives `R₃ = Σ_{u,v} N(u,v)²`*, with `N(u,v)` the number of
triples having that pair of elementary symmetric functions.

**It is not about `(e₁,e₂)`, or triples.**  It is the general statement that
counting *pairs agreeing under any map* equals the sum of squared fibre sizes:

    #{(x,y) : f x = f y}  =  Σ_b (#f⁻¹(b))².

That single lemma covers both uses in this project — `R₃ = Σ N²` here, and
`D₃ = Σ_M ord(M)²` (the diagonal term of the same theorem), which is
`D3Assembly.D₃_eq_sum_fibre` re-grouped.  Proving it once in that generality is
the point.

**Status.**  Builds; zero `sorry`.
-/
import Proxigap.TargetEBound

namespace Proxigap

open Finset

variable {α β : Type*} [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β]

/-- The fibre of `f` over `b`. -/
def fib (f : α → β) (b : β) : Finset α := univ.filter (fun a => f a = b)

/-- **`Σ N²`, in general.**  The number of ordered pairs agreeing under `f` is
the sum of the squares of the fibre sizes. -/
theorem card_pairs_eq_sum_sq (f : α → β) :
    (univ.filter (fun p : α × α => f p.1 = f p.2)).card
      = ∑ b : β, (fib f b).card ^ 2 := by
  classical
  rw [Finset.card_eq_sum_card_fiberwise
    (f := fun p : α × α => f p.1) (t := univ) (fun _ _ => mem_univ _)]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  have hset : (univ.filter (fun p : α × α => f p.1 = f p.2)).filter (fun p => f p.1 = b)
      = (fib f b) ×ˢ (fib f b) := by
    ext p
    simp only [mem_filter, mem_univ, true_and, fib, mem_product]
    constructor
    · rintro ⟨heq, hb⟩; exact ⟨hb, hb ▸ heq.symm⟩
    · rintro ⟨h1, h2⟩; exact ⟨h1.trans h2.symm, h1⟩
  rw [hset, Finset.card_product, sq]

/-! ### The two uses in this project

| use | `α` | `f` |
|---|---|---|
| `R₃ = Σ_{u,v} N(u,v)²` (`targetE_proofs.md` Thm 2) | triples from `S` | `a ↦ (Σa, Σa²)` |
| `D₃ = Σ_M ord(M)²` (the diagonal of the same theorem) | triples | `a ↦ multiset of a` |

The first is instantiated below against `TargetEBound.Sol`, the object
`card_Sol_le` already bounds. -/

section Triples

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

open scoped Classical in
/-- Triples drawn from `S`. -/
noncomputable def fromS (S : Finset F) : Finset (Fin 3 → F) :=
  univ.filter (fun a => ∀ i, a i ∈ S)

open scoped Classical in
/-- The two power sums, as the grouping invariant. -/
noncomputable def pow12 (a : Fin 3 → F) : F × F := (∑ i, a i, ∑ i, (a i) ^ 2)

open scoped Classical in
/-- **`R₃ = Σ N²` for the object `TargetEBound.card_Sol_le` bounds.**  `Sol S`
counts ordered pairs of triples from `S` agreeing in the first two power sums;
that is `Σ` over `(u,v)` of the squared count of triples with those power sums. -/
theorem card_Sol_eq_sum_sq (S : Finset F) :
    (Sol S).card
      = ∑ c : F × F, ((fromS S).filter (fun a => pow12 a = c)).card ^ 2 := by
  classical
  have hSol : Sol S
      = (univ.filter (fun q : (Fin 3 → F) × (Fin 3 → F) =>
          (∀ i, q.1 i ∈ S) ∧ (∀ i, q.2 i ∈ S) ∧ pow12 q.1 = pow12 q.2)) := by
    ext q
    simp only [Sol, pow12, mem_filter, mem_univ, true_and, Prod.mk.injEq]
  rw [hSol, Finset.card_eq_sum_card_fiberwise
    (f := fun q : (Fin 3 → F) × (Fin 3 → F) => pow12 q.1) (t := univ) (fun _ _ => mem_univ _)]
  refine Finset.sum_congr rfl (fun c _ => ?_)
  have hset : (univ.filter (fun q : (Fin 3 → F) × (Fin 3 → F) =>
        (∀ i, q.1 i ∈ S) ∧ (∀ i, q.2 i ∈ S) ∧ pow12 q.1 = pow12 q.2)).filter
        (fun q => pow12 q.1 = c)
      = ((fromS S).filter (fun a => pow12 a = c)) ×ˢ ((fromS S).filter (fun a => pow12 a = c)) := by
    ext q
    simp only [mem_filter, mem_univ, true_and, fromS, mem_product]
    constructor
    · rintro ⟨⟨h1, h2, heq⟩, hc⟩; exact ⟨⟨h1, hc⟩, ⟨h2, heq ▸ hc⟩⟩
    · rintro ⟨⟨h1, hc1⟩, ⟨h2, hc2⟩⟩; exact ⟨⟨h1, h2, hc1.trans hc2.symm⟩, hc1⟩
  rw [hset, Finset.card_product, sq]

end Triples

end Proxigap
