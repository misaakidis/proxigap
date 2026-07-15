/-
Proxigap: codes, interleaving, list sizes, Reed–Solomon codes, smooth domains.

Formalizes Definitions 2.8, 2.9, 2.11, 2.12 of [ABF26] (ePrint 2026/680).
-/
import Proxigap.Basic

namespace Proxigap

open Finset Polynomial

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α]

/-! ### Interleaved codes and list sizes -/

/-- Definition 2.9 of [ABF26]: the `m`-interleaved code `C^{≡m}`, whose words
are `m × n` matrices (here: functions `ι → (Fin m → α)`) each of whose rows
is a codeword of `C`.  Its alphabet is `α^m`. -/
def interleave (C : Set (ι → α)) (m : ℕ) : Set (ι → Fin m → α) :=
  {u | ∀ j : Fin m, (fun i => u i j) ∈ C}

@[inherit_doc] notation:max C "^≡" m => interleave C m

/-- Definition 2.8 of [ABF26]: `|Λ(C, δ, f)|`, the number of codewords of `C`
within fractional distance `δ` of `f`. -/
noncomputable def listSize (C : Set (ι → α)) (δ : ℚ) (f : ι → α) : ℕ :=
  Set.ncard {c ∈ C | relDist f c ≤ δ}

/-- `|Λ(C, δ)| ≤ L`: the list-decoding bound of `C` at radius `δ` is at
most `L` (Definition 2.8 of [ABF26], stated as a predicate). -/
def ListBoundLE (C : Set (ι → α)) (δ : ℚ) (L : ℕ) : Prop :=
  ∀ f : ι → α, listSize C δ f ≤ L

/-! ### Reed–Solomon codes -/

variable (F : Type*) [Field F] [DecidableEq F]

/-- Definition 2.11 of [ABF26]: the Reed–Solomon code `RS[F, L, k]` of all
functions `L → F` which agree with a polynomial of degree `< k` on `L`.
Its block length is `n = |L|` and its rate is `ρ = k / n`. -/
def RSCode (L : Finset F) (k : ℕ) : Set (↥L → F) :=
  {f | ∃ p : Polynomial F, p.degree < (k : WithBot ℕ) ∧ ∀ x : L, f x = p.eval (x : F)}

/-- Definition 2.12 of [ABF26]: `L ⊆ F` is *smooth* if it is a multiplicative
coset of a subgroup of `Fˣ` whose order is a power of two.  These are the
FFT-friendly evaluation domains used by STARKs, and the domains to which the
grand challenges refer. -/
def IsSmoothDomain (L : Finset F) : Prop :=
  ∃ (H : Subgroup Fˣ) (a : Fˣ) (t : ℕ),
    Nat.card H = 2 ^ t ∧
    (L : Set F) = (fun h : Fˣ => ((a * h : Fˣ) : F)) '' (H : Set Fˣ)

end Proxigap
