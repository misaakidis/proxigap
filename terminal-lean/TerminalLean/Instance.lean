/-
TerminalLean.Instance: the campaign's prize instance.

The grand challenges are per-code, over the regime {smooth L, ρ ∈ {1/2, 1/4,
1/8, 1/16}, k ≤ 2^40, |F| < 2^256} ([ABF26] p. 5; verified in R332 §1
item 3).  The campaign's instance is the critical scale: `F = ZMod p` for an
admissible prime `p` (255-bit, `p ≡ 1 (mod 256)`), domain `μ₂₅₆` the 256th
roots of unity, `k = 128`, `ε* = 2^{-128}`.  The allowance `ε*·|F|` is kept
in exact integer form: `count ≤ ε*·|F| ⟺ 2^128 · count ≤ p`.
-/
import TerminalLean.RS
import TerminalLean.List
import TerminalLean.MCA
import Mathlib.Data.ZMod.Basic

namespace TerminalLean

open Finset

/-- An admissible prize field: a 255-bit prime `p ≡ 1 (mod 256)`.  The prize
regime allows any `|F| < 2^256`; the campaign fixes the design scale
`2^254 < p < 2^256` (so that `ε*·|F| ≈ 2^127`). -/
structure PrizeField where
  p : ℕ
  prime : p.Prime
  mod256 : p % 256 = 1
  lower : 2 ^ 254 < p
  upper : p < 2 ^ 256

namespace PrizeField

instance factPrime (P : PrizeField) : Fact P.p.Prime := ⟨P.prime⟩

instance neZero (P : PrizeField) : NeZero P.p := ⟨P.prime.ne_zero⟩

/-- The prize field `F_p`. -/
abbrev Fp (P : PrizeField) := ZMod P.p

variable (P : PrizeField)

/-- The evaluation domain `μ₂₅₆ ⊂ F_p^×`: the 256th roots of unity.
Nonempty since `1 ∈ μ₂₅₆`; of size 256 by `mod256` (stated as `MuCard`
below, the scaffold's first proof obligation). -/
def mu : Finset (Fp P) := univ.filter fun x => x ^ (256 : ℕ) = 1

/-- The domain as a type (the index set `ι` of all Basic-layer notions). -/
abbrev Domain := ↥(P.mu)

/-- `|μ₂₅₆| = 256`: provable from `mod256` via cyclicity of `(ZMod p)ˣ`.
First proof obligation of the scaffold — every rung constant below assumes
it. -/
def MuCard : Prop := P.mu.card = 256

/-- The domain is smooth in the sense of Definition 2.12 — `μ₂₅₆` is itself a
two-power-order subgroup of `F_p^×` (a coset with `a = 1`).  The grand
challenges are stated for smooth domains only; second stated proof
obligation (with `MuCard`). -/
def MuSmooth : Prop := IsSmoothDomain P.mu

/-- The prize code: `RS[F_p, μ₂₅₆, 128]`, rate 1/2 once `MuCard` holds. -/
noncomputable def code : Submodule (Fp P) (P.Domain → Fp P) :=
  RS (fun x => (x : Fp P)) 128

/-- `count ≤ ε*·|F|` with `ε* = 2^{-128}`, `|F| = p`, in exact integer form. -/
def WithinAllowance (count : ℕ) : Prop := 2 ^ 128 * count ≤ P.p

/-- `count > ε*·|F|`, the attack side of either challenge. -/
def ExceedsAllowance (count : ℕ) : Prop := P.p < 2 ^ 128 * count

end PrizeField

end TerminalLean
