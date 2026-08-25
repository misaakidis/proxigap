/-
# TerminalLean.Chain.Census — the composition: cell-closed sets *are* witnesses

**What this file says, in plain mathematics.**  The other `Chain/` modules
prove CHAIN's items one at a time.  This one **composes** them, which is the
only way to see that the formalized pieces fit:

> On the smooth domain, at the answer point (rung 2), **every cell-closed
> configuration is a witness at every odd index `j`**, and its certified
> challenge is `(−1)^j e_{j+1}(T)`.

Three modules meet here.  `Chain/Locator`'s **A9** turns agreement into a
statement about `V_T·f̂ mod Z_𝒟`; `Chain/BinomialLine`'s **B6** reads that off
as `e_j(T) = 0`; `Chain/Digital`'s **B15** supplies `e_j(T) = 0` for free on the
antipodal stratum, by the symmetry `T = −T`.  Nothing else is used.

This is CHAIN B15's operative role — *"its size `Ξ₀ = C(h, m/2)` is therefore
contained in every odd family: the family census is tight from below — no
argument can push the family count down"* — with the containment now machine
checked rather than asserted.  (The **count** `Ξ₀ = C(h, m/2)` is a separate
combinatorial statement, proved in the cell model as
`Chain/Crystal.card_crystal`; what is proved *here* is that every member of the
antipodal stratum really does fire.)

**A scope warning, which the composition makes visible.**  B15 needs only
`2 ≠ 0` and no zero divisors, so it holds over the code's field `𝔽_p` and
composes with B6 directly, as below.  **B10 does not**: it needs a ring
homomorphism to `𝔽₂`, which `𝔽_p` has only in characteristic 2 — where `μ_{2^k}`
is trivial and there is no domain.  So the digital theorem and the binomial-line
formula live over *different rings* and cannot be composed without CHAIN C1's
reduction principle and C2's cleanness, neither of which is formalized.  That
is not a gap in the Lean; it is CHAIN A18 ("digital blindness: the division of
labour is forced") showing up as a type error.

*Measured, at `(p, n, κ) = (97, 16, 4)`, `m = 10`:* in characteristic zero the
families at `j = 2` and `j = 8` are **empty**, exactly as B10 predicts
(`C(10,2) = 45` is odd); over `𝔽₉₇` each has **32** members.  Those 32 are
CHAIN's *accidents*, and `97 < (n/4)^{n/4} = 256` is below C4's weight floor, so
they are expected.  The theorem below is stated over the field and is
unaffected; `digital_theorem` is stated over a ring with a `𝔽₂`-point and does
not apply to `𝔽₉₇` — which is why it stays true.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.BinomialLine
import TerminalLean.Chain.Digital

namespace TerminalLean.Chain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-- **The antipodal stratum fires.**  Let `𝒟` be a smooth domain
(`Z_𝒟 = x^n − 1`), `S ⊆ 𝒟` of size `s = κ + 2` — the answer point's threshold —
and suppose the error support `T = 𝒟 ∖ S` is **cell-closed**: closed under the
antipodal map `x ↦ −x`.  Then for every **odd** `j ≤ |T|`, `S` is a witness for
the rung-2 binomial line at index `j`, certifying the challenge

`γ = (−1)^j · e_{j+1}(T)`.

A9 → B6 → B15, composed.  The characteristic hypothesis `2 ≠ 0` is B15's (and
CHAIN's Part B scope: `[P]` away from characteristic two). -/
theorem antipodal_is_witness
    {D S : Finset F} (hSD : S ⊆ D) {n κ j : ℕ}
    (hn : D.card = n) (hS : S.card = κ + 2)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hj : j ≤ (D \ S).card) (hodd : Odd j) (h2 : (2 : F) ≠ 0)
    (hclosed : ∀ x ∈ D \ S, -x ∈ D \ S) :
    ∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
      ∀ x ∈ S,
        ((Polynomial.X : F[X]) ^ (κ + 1 + j)
            + C ((-1) ^ j * esymmOn id (D \ S) (j + 1)) * Polynomial.X ^ κ).eval x
          = c.eval x := by
  -- B15: the antipodal symmetry kills every odd `e_j` on a cell-closed support.
  have hzero : esymmOn id (D \ S) j = 0 :=
    esymmOn_antipodal_odd_eq_zero h2 (α := id) (σ := fun x : F => -x)
      hclosed (fun c _ => neg_neg c) (fun _ _ => rfl) hodd
  -- B6 at rung 2: that single condition is exactly witness-hood.
  exact (binomial_line_rung_two hSD hn hS hcyc hj _).2 ⟨hzero, rfl⟩

/-- The same statement in "some challenge is certified" form — the shape the
census counts.  Every cell-closed set contributes to the bad-challenge image at
every odd index. -/
theorem antipodal_certifies
    {D S : Finset F} (hSD : S ⊆ D) {n κ j : ℕ}
    (hn : D.card = n) (hS : S.card = κ + 2)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hj : j ≤ (D \ S).card) (hodd : Odd j) (h2 : (2 : F) ≠ 0)
    (hclosed : ∀ x ∈ D \ S, -x ∈ D \ S) :
    ∃ γ : F, ∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
      ∀ x ∈ S,
        ((Polynomial.X : F[X]) ^ (κ + 1 + j) + C γ * Polynomial.X ^ κ).eval x = c.eval x :=
  ⟨_, antipodal_is_witness hSD hn hS hcyc hj hodd h2 hclosed⟩

end TerminalLean.Chain
