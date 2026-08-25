/-
# TerminalLean.Chain.Transfer — THE_PROOF §5: the fold preserves the gap

**What this file says, in plain mathematics.**  `THE_PROOF.md` §5 is the step
that makes the whole descent work, and it says it takes two lines:

> The gap's `a−1` conditions become the **truncated band stack** of the coprime
> pair `(A_U, B_U)` acting on the shared locator.  A row dependency is a pair
> `(p, q)` of bounded degrees with `pB_U + qA_U = 0`; coprimality (`Res ≠ 0`)
> forces `A_U ∣ p` with `deg p < deg A_U`, so `p = q = 0`:
> **full row rank at every truncation — two lines.**

Here are the two lines.  `no_row_dependency` is the statement; the coprimality
it consumes is `Chain/Polyphase.isRelPrime_polyphase_gen` (pair-freeness ⟹ the
halves are relatively prime), whose own mechanism — a common factor squares into
the Pell form, and pair-freeness makes that form squarefree — is §3's antichain.

| THE_PROOF | statement | Lean |
|---|---|---|
| §5 | a bounded row dependency of a coprime pair is trivial | `no_row_dependency` |
| §5 | hence the polyphase pair of a pair-free carry word has none | `polyphase_no_row_dependency` |

**Why "the gap transfers".**  The `a−1` gap conditions, written against the
level-down (shared) locator, are the rows of a band stack whose entries are the
carry word's two polyphase halves.  A dependency among those rows is exactly a
bounded `(p,q)` with `pB + qA = 0`; there is none, so the stack has full row
rank and the gap descends **intact** onto the half-length locator — *the same
problem, one level down, half the mass.*  The certificate rides along as the
next coefficient.

*All rungs are rigid because the same resultant is nonzero at every rung:
`no_row_dependency` does not know what `a` is.*
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Polyphase

namespace TerminalLean.Chain

open Polynomial

variable {F : Type*} [Field F]

/-- **§5's two lines.**  For a relatively prime pair `(A, B)` with `A ≠ 0`, the
only degree-bounded row dependency is the trivial one: if `p·B + q·A = 0` and
`deg p < deg A`, then `p = 0` and `q = 0`.

*`A ∣ p·B` and `IsRelPrime A B` give `A ∣ p`; the degree bound then forces
`p = 0`, and `A ≠ 0` forces `q = 0`.* -/
theorem no_row_dependency {A B p q : F[X]} (hAB : IsRelPrime A B) (hA : A ≠ 0)
    (hdep : p * B + q * A = 0) (hdeg : p.degree < A.degree) :
    p = 0 ∧ q = 0 := by
  -- `A` divides `p·B`
  have hdvd : A ∣ p * B := ⟨-q, by linear_combination hdep⟩
  -- so `A ∣ p`, and a nonzero `p` would have degree at least `deg A`
  have hAp : A ∣ p := hAB.dvd_of_dvd_mul_right hdvd
  have hp : p = 0 := by
    by_contra hp0
    exact absurd (Polynomial.degree_le_of_dvd hAp hp0) (not_le.2 hdeg)
  refine ⟨hp, ?_⟩
  -- with `p = 0` the dependency reads `q·A = 0`
  rw [hp, zero_mul, zero_add] at hdep
  rcases mul_eq_zero.1 hdep with h | h
  · exact h
  · exact absurd h hA

/-- **The polyphase pair has no bounded row dependency** — §5 for the object it
is about.  For a pair-free carry word `U` (no two points equal or antipodal, all
nonzero), the halves of `D_U` admit only the trivial dependency, so every
truncation of the band stack has full row rank and the gap transfers. -/
theorem polyphase_no_row_dependency {ι : Type*} [DecidableEq ι] (α : ι → F) (U : Finset ι)
    (h0 : ∀ u ∈ U, α u ≠ 0)
    (hpf : ∀ u ∈ U, ∀ v ∈ U, u ≠ v → (α u) ^ 2 ≠ (α v) ^ 2)
    (hA : evenHalf (gen α U) ≠ 0) {p q : F[X]}
    (hdep : p * oddHalf (gen α U) + q * evenHalf (gen α U) = 0)
    (hdeg : p.degree < (evenHalf (gen α U)).degree) :
    p = 0 ∧ q = 0 :=
  no_row_dependency (isRelPrime_polyphase_gen α U h0 hpf) hA hdep hdeg

end TerminalLean.Chain
