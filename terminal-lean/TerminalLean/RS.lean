/-
# TerminalLean.RS — Reed–Solomon codes and smooth domains

**What this file says.**  Definitions 2.11 and 2.12 of [ABF26].  The
Reed–Solomon code with evaluation points `v` and message length `k` is the
set of words obtained by evaluating a polynomial of degree `< k` at every
point.  We package it as a *submodule* (= linear subspace) of the word
space, because linearity is the only property the terminal chain's base
lemma (331-A1) uses.  `mem_RS_iff` then proves that membership in this
packaged object is the paper's own clause, word for word.

Lean note: `Polynomial.degreeLT F k` is the subspace of polynomials of
degree `< k`; `Polynomial.leval x` is "evaluate at `x`" viewed as a linear
map; `LinearMap.pi` assembles one evaluation per position into a single
linear map into the word space; `.map` takes the image of a subspace under
a linear map.  So the definition below reads: *the image of the degree-< k
polynomials under coordinate-wise evaluation* — which is verbatim the
mathematical definition.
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
`v : ι → F` and message length `k` — the image of the degree-`< k`
polynomials under coordinate-wise evaluation.  (The instance's `v` is
injective; the general definition does not require it.) -/
noncomputable def RS (v : ι → F) (k : ℕ) : Submodule F (ι → F) :=
  (Polynomial.degreeLT F k).map (LinearMap.pi fun i => Polynomial.leval (v i))

omit [Fintype ι] [DecidableEq ι] in
/-- Membership in `RS v k` is the paper's own clause: `f` agrees with a
polynomial of degree `< k` at every evaluation point.
**Proof.**  Unfold the image: `f` is in it iff `f` is the evaluation of some
degree-`< k` polynomial — which is the clause, up to turning a function
equality into position-wise equalities.  ∎ -/
theorem mem_RS_iff {v : ι → F} {k : ℕ} {f : ι → F} :
    f ∈ RS v k ↔
      ∃ q : Polynomial F, q.degree < (k : WithBot ℕ) ∧ ∀ i, f i = q.eval (v i) := by
  constructor
  · -- From the image: the witnessing polynomial evaluates to `f`.
    intro h
    obtain ⟨q, hq, rfl⟩ := Submodule.mem_map.mp h
    exact ⟨q, Polynomial.mem_degreeLT.mp hq, fun _ => rfl⟩
  · -- Conversely, a polynomial matching `f` everywhere exhibits `f` in the
    -- image (`funext`: two functions equal at every point are equal).
    rintro ⟨q, hq, hf⟩
    exact Submodule.mem_map.mpr
      ⟨q, Polynomial.mem_degreeLT.mpr hq, funext fun i => (hf i).symm⟩

/-- Definition 2.12 of [ABF26]: a *smooth* evaluation domain — a
multiplicative coset `a·H` of a subgroup `H` of the unit group `Fˣ` whose
order is a power of two.  These are the FFT-friendly domains deployed by
STARKs, and the domains to which the grand challenges refer. -/
def IsSmoothDomain [DecidableEq F] (L : Finset F) : Prop :=
  ∃ (H : Subgroup Fˣ) (a : Fˣ) (t : ℕ),
    Nat.card H = 2 ^ t ∧
    (L : Set F) = (fun h : Fˣ => ((a * h : Fˣ) : F)) '' (H : Set Fˣ)

end TerminalLean
