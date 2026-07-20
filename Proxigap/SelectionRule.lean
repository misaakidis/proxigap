/-
Proxigap: the selection rule, once.

The same lemma has now appeared three times in this project under three names:

* `layer1_m2_selection_rule.md` §3 — `m₂ ≈ m` when `ρ` is trivial on
  `μ_{gcd(i,k,p−1)}`, and the trace function vanishes identically when it is not;
* `layer1_ik_A05_theorem.md` §3 — `B_χ = 0` unless `ρ^{j−j'}χ^k` is trivial on
  `μ_{gcd(i,p−1)}`;
* `Proxigap/FoldIdentity.lean` — `sum_pow_rootsOfUnity`, the case where the
  character is `ζ ↦ ζ^i`.

All three are one statement: **a character summed over a finite group is `|G|` if
it is trivial and `0` otherwise.** Proving it once, in that generality, is the
consolidation.

Mathlib has `MulChar.sum_eq_zero_of_ne_one`, but that sums over a finite *ring*;
the version needed here sums over a finite *group* (`μ_e` inside `Fˣ`). The proof
is the same trick — translate by an element where the character is nontrivial —
so this is the group analogue, not a duplicate.

**Status.**  Builds; zero `sorry`.
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Tactic

namespace Proxigap

open Finset

variable {G R : Type*} [Group G] [Fintype G] [CommRing R] [IsDomain R]

/-- **A nontrivial character sums to zero over a finite group.**  If `χ b ≠ 1`,
translating the sum by `b` multiplies it by `χ b` and leaves it fixed. -/
theorem sum_monoidHom_eq_zero (χ : G →* R) (h : χ ≠ 1) : ∑ g : G, χ g = 0 := by
  classical
  obtain ⟨b, hb⟩ : ∃ b : G, χ b ≠ 1 := by
    by_contra hc
    push_neg at hc
    exact h (MonoidHom.ext fun g => by simpa using hc g)
  have hshift : χ b * ∑ g : G, χ g = ∑ g : G, χ g := by
    rw [Finset.mul_sum]
    have : ∀ g : G, χ b * χ g = χ (b * g) := fun g => (map_mul χ b g).symm
    simp only [this]
    exact Fintype.sum_bijective (b * ·) (Group.mulLeft_bijective b) _ _ (fun _ => rfl)
  have := sub_eq_zero.mpr hshift
  rw [← sub_one_mul] at this
  rcases mul_eq_zero.mp this with h1 | h1
  · exact absurd (sub_eq_zero.mp h1) hb
  · exact h1

/-- The trivial character sums to `|G|`. -/
theorem sum_monoidHom_eq_card (χ : G →* R) (h : χ = 1) :
    ∑ g : G, χ g = (Fintype.card G : R) := by
  subst h
  simp only [MonoidHom.one_apply]
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]

/-- **The selection rule.**  `∑_{g∈G} χ g = |G|·[χ trivial]`. -/
theorem sum_monoidHom (χ : G →* R) [Decidable (χ = 1)] :
    ∑ g : G, χ g = if χ = 1 then (Fintype.card G : R) else 0 := by
  by_cases h : χ = 1
  · rw [if_pos h, sum_monoidHom_eq_card χ h]
  · rw [if_neg h, sum_monoidHom_eq_zero χ h]

/-! ### The three uses

Each is `sum_monoidHom` for a different `G` and `χ`:

| use | `G` | `χ` |
|---|---|---|
| `m₂` selection rule | `μ_{gcd(i,k,p−1)}` | `ρ` restricted |
| `A0(5)` Layer 2 | `μ_{gcd(i,p−1)}` | `ρ^{j−j'}χ^k` restricted |
| `FoldIdentity` | `μ_e` | `ζ ↦ ζ^i` |

The three specialisations are recorded here as a map, **not** formally derived —
deriving them needs the `μ_e ≤ Fˣ` coercion bookkeeping, which is not done. What
is proved is the general statement they all instantiate. -/

end Proxigap
