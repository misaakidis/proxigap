/-
TerminalLean.RS: Reed–Solomon codes and smooth domains.

Definitions 2.11 and 2.12 of [ABF26].  `RS v k` is packaged as a *submodule*
(the image of `degreeLT F k` under coordinate-wise evaluation), because the
terminal chain's base lemma (331-A1) uses linearity and nothing else.
-/
import TerminalLean.Basic
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Algebra.Polynomial.Eval.SMul
import Mathlib.LinearAlgebra.Pi
import Mathlib.Algebra.Group.Subgroup.Basic

namespace TerminalLean

open Polynomial

variable {F : Type*} [Field F] {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Definition 2.11 of [ABF26]: the Reed–Solomon code with evaluation points
`v : ι → F` and message length `k`, as the submodule of evaluations of
polynomials of degree `< k`. -/
noncomputable def RS (v : ι → F) (k : ℕ) : Submodule F (ι → F) :=
  (Polynomial.degreeLT F k).map (LinearMap.pi fun i => Polynomial.leval (v i))

omit [Fintype ι] [DecidableEq ι] in
/-- Membership in `RS v k` is the paper's own clause: agreement with a
polynomial of degree `< k` at every evaluation point. -/
theorem mem_RS_iff {v : ι → F} {k : ℕ} {f : ι → F} :
    f ∈ RS v k ↔
      ∃ q : Polynomial F, q.degree < (k : WithBot ℕ) ∧ ∀ i, f i = q.eval (v i) := by
  constructor
  · intro h
    obtain ⟨q, hq, rfl⟩ := Submodule.mem_map.mp h
    exact ⟨q, Polynomial.mem_degreeLT.mp hq, fun _ => rfl⟩
  · rintro ⟨q, hq, hf⟩
    exact Submodule.mem_map.mpr
      ⟨q, Polynomial.mem_degreeLT.mpr hq, funext fun i => (hf i).symm⟩

/-- Definition 2.12 of [ABF26]: a *smooth* evaluation domain — a
multiplicative coset of a subgroup of `Fˣ` of two-power order.  The grand
challenges refer exclusively to such domains. -/
def IsSmoothDomain [DecidableEq F] (L : Finset F) : Prop :=
  ∃ (H : Subgroup Fˣ) (a : Fˣ) (t : ℕ),
    Nat.card H = 2 ^ t ∧
    (L : Set F) = (fun h : Fˣ => ((a * h : Fˣ) : F)) '' (H : Set Fˣ)

end TerminalLean
