/-
# Proxigap.Domain.UniqueTrace — the Born rule is forced, not postulated

`SVN.SCHUR.COMMUTANT.IS.SCALAR` gives, with double commutant, that the observable
algebra of an irreducible clock–shift pair is **all of** `M_n(F)`.  The double
commutant step is now `IsWeylPair.adjoin_eq_top` in `DoubleCommutant.lean`
(Weyl words `AⁱBʲ` form a basis of `End`).  This file supplies the second half
of the Born derivation:

```text
        the tracial state on M_n(F) is UNIQUE, and it is the NORMALIZED TRACE
```

so once the algebra is pinned there is **no freedom left in the state**.  "Born =
counting" is then not an accident of the combinatorics — it is uniqueness of the trace.

## The physics reading

`R48` records the Born rule as "NOT APPLICABLE": every configuration is a subset
`M ⊆ μ_n`, so amplitudes are uniform `|M|^(-1/2)` and Born reduces to counting.  That
was stated as an *observation about this model*.  With this theorem it becomes a
*consequence*: any state on the observable algebra which cannot distinguish `AB` from
`BA` — i.e. which is blind to the order of operations, which is what makes it a state
on an algebra rather than on a basis — is forced to be the uniform one.

The corresponding stability statement across the fold tower is the UHF one: the
pullback embeddings `M_1 → M_2 → M_4 → ⋯` are the standard multiplicity-2 inclusions
of a UHF(2^∞) system, whose tracial state is unique, so the tower carries **one** state
rather than one per level.  That is **not** proved here — mathlib has no inductive
limits of C\*-algebras — and the finite-level theorem below is what the argument
actually leans on.  `univ.Completeness.l2Sq_pullback` is the same normalization fact
in norm form: the embedding scales by exactly the multiplicity.

## What is proved

* `tracial_state_unique` — if `φ : M_n(F) →ₗ[F] F` satisfies `φ(AB) = φ(BA)` and
  `φ 1 = 1`, then `φ A = trace A / n`, for any field `F` with `(n : F) ≠ 0`.

The proof is three lines of matrix-unit algebra and is the standard one: `φ` kills
off-diagonal units because each is a commutator with a diagonal idempotent
(`E_ii E_ij = E_ij` while `E_ij E_ii = 0`); it takes the same value on all diagonal
units because `E_ij E_ji = E_ii` and `E_ji E_ij = E_jj`; and `Σ E_ii = 1` normalizes
that common value to `1/n`.

## Scope

Field-agnostic — no `ℂ` appears, so this module stays outside the analysis quarantine.
The hypothesis `(n : F) ≠ 0` is exactly what the conclusion needs (it fails in
characteristic `p ∣ n`, where no tracial state exists at all, `φ 1 = 1` being
inconsistent with `Σ φ(E_ii) = n · φ(E_11) = 0`).  Linearity plus the trace property
is assumed, not positivity: this is the *algebraic* uniqueness statement, which is the
one the Born argument uses.  Nothing here bears on `harith`.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: follows `SVN.SCHUR.COMMUTANT.IS.SCALAR`; supplies the second half of
`CHAR.P.CIRCLE…`'s item (3).*
-/
import Mathlib.Data.Matrix.Basis
import Mathlib.LinearAlgebra.Matrix.Trace

namespace Proxigap.Domain

open Matrix

variable {F : Type*} [Field F] {n : ℕ}

/-- **THE TRACIAL STATE IS UNIQUE, AND IT IS THE NORMALIZED TRACE.**  Any linear
functional on `M_n(F)` that is blind to the order of a product and normalized at the
identity is `trace / n`.  With `SVN.SCHUR.COMMUTANT.IS.SCALAR` and
`IsWeylPair.adjoin_eq_top` — which together make the observable algebra all of
`M_n(F)` — this leaves **no freedom in the state**, so the
uniform ("counting") state is forced rather than postulated. -/
theorem tracial_state_unique (hn : (n : F) ≠ 0)
    (φ : Matrix (Fin n) (Fin n) F →ₗ[F] F)
    (htr : ∀ A B : Matrix (Fin n) (Fin n) F, φ (A * B) = φ (B * A))
    (hunit : φ 1 = 1) (A : Matrix (Fin n) (Fin n) F) :
    φ A = Matrix.trace A / n := by
  -- Off-diagonal units are commutators, so `φ` kills them.
  have hoff : ∀ i j : Fin n, i ≠ j → φ (single i j (1 : F)) = 0 := by
    intro i j hij
    have h1 : single i i (1 : F) * single i j (1 : F) = single i j (1 : F) := by
      rw [single_mul_single_same]; simp
    have h2 : single i j (1 : F) * single i i (1 : F) = 0 := by
      simp [Ne.symm hij]
    calc φ (single i j (1 : F)) = φ (single i i (1 : F) * single i j (1 : F)) := by rw [h1]
      _ = φ (single i j (1 : F) * single i i (1 : F)) := htr _ _
      _ = φ 0 := by rw [h2]
      _ = 0 := map_zero φ
  -- All diagonal units get the same value, since `E_ij E_ji = E_ii` and `E_ji E_ij = E_jj`.
  have hdiag : ∀ i j : Fin n, φ (single i i (1 : F)) = φ (single j j (1 : F)) := by
    intro i j
    by_cases hij : i = j
    · rw [hij]
    · have h1 : single i j (1 : F) * single j i (1 : F) = single i i (1 : F) := by
        rw [single_mul_single_same]; simp
      have h2 : single j i (1 : F) * single i j (1 : F) = single j j (1 : F) := by
        rw [single_mul_single_same]; simp
      rw [← h1, ← h2]
      exact htr _ _
  -- `Σ E_ii = 1` normalizes that common value to `1/n`.
  have hsum : ∑ i : Fin n, φ (single i i (1 : F)) = 1 := by
    rw [← map_sum, Matrix.sum_single_one, hunit]
  have hval : ∀ i : Fin n, φ (single i i (1 : F)) = 1 / n := by
    intro i
    -- built forward: rewriting `1` backwards would also hit the `1` inside `single i i 1`
    have hcount : ∑ j : Fin n, φ (single j j (1 : F)) = (n : F) * φ (single i i (1 : F)) := by
      rw [Finset.sum_congr rfl (fun j _ => hdiag j i), Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
    have hmul : (n : F) * φ (single i i (1 : F)) = 1 := hcount.symm.trans hsum
    rw [eq_div_iff hn, mul_comm]
    exact hmul
  -- Expand `A` in matrix units; only the diagonal survives.
  have hterm : ∀ i j : Fin n,
      φ (single i j (A i j)) = if i = j then A i i / n else 0 := by
    intro i j
    have hs : single i j (A i j) = (A i j) • single i j (1 : F) := by
      rw [Matrix.smul_single]; simp
    rw [hs, map_smul, smul_eq_mul]
    by_cases hij : i = j
    · subst hij; rw [hval i, if_pos rfl]; ring
    · rw [hoff i j hij, if_neg hij, mul_zero]
  have hrow : ∀ i : Fin n, φ (∑ j : Fin n, single i j (A i j)) = A i i / n := by
    intro i
    rw [map_sum, Finset.sum_congr rfl (fun j _ => hterm i j), Finset.sum_ite_eq]
    simp
  -- expand only the LHS: `matrix_eq_sum_single` would otherwise rewrite the `A`
  -- sitting inside `trace A` on the right as well
  have hexp : φ A = ∑ i : Fin n, A i i / (n : F) := by
    conv_lhs => rw [Matrix.matrix_eq_sum_single A]
    rw [map_sum, Finset.sum_congr rfl (fun i _ => hrow i)]
  rw [hexp, Matrix.trace]
  simp only [Matrix.diag_apply, div_eq_mul_inv, ← Finset.sum_mul]

end Proxigap.Domain
