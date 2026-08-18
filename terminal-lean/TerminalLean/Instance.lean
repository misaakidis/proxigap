/-
# TerminalLean.Instance — the campaign's prize instance

**What this file says.**  The grand challenges are *per code*, over the
regime {smooth `L`, rate ∈ {1/2, 1/4, 1/8, 1/16}, `k ≤ 2^40`,
`|F| < 2^256`} ([ABF26] p. 5; re-verified in round R332 §1 item 3).  The
campaign's instance is the critical scale:

* the field is `F_p = ZMod p` for an *admissible prime* `p` — 255-bit and
  `≡ 1 (mod 256)`, so that the 256th roots of unity exist in `F_p`;
* the evaluation domain is `μ₂₅₆`, those 256 roots of unity;
* the code is `RS[F_p, μ₂₅₆, 128]` — rate 1/2;
* the error target is `ε* = 2^{-128}`, so the *allowance* — the count that
  every challenge compares against — is `ε*·|F| = p/2^128`, kept here in
  exact integer form: `count ≤ ε*·|F| ⟺ 2^128 · count ≤ p`.

Three facts about the instance are *stated as named obligations* rather than
proved (a `def … : Prop` names a statement; proving it is future work):
`MuCard` (`|μ₂₅₆| = 256`), `MuSmooth` (the domain is smooth), and
`PrizeFieldInhabited` (an admissible prime exists).
-/
import TerminalLean.RS
import TerminalLean.List
import TerminalLean.MCA
import Mathlib.Data.ZMod.Basic

namespace TerminalLean

open Finset

/-- An admissible prize field: a 255-bit prime `p ≡ 1 (mod 256)`.  The prize
regime allows any `|F| < 2^256`; the campaign fixes the design scale
`2^254 < p < 2^256` (so that `ε*·|F| ≈ 2^127`).  A `structure` bundles the
number with the four facts about it; a `PrizeField` is any such bundle. -/
structure PrizeField where
  p : ℕ
  prime : p.Prime
  mod256 : p % 256 = 1
  lower : 2 ^ 254 < p
  upper : p < 2 ^ 256

/-- Admissible prize fields exist (255-bit primes `≡ 1 (mod 256)` are
plentiful by the prime number theorem in progressions, and every FRI
deployment names one), but the library does not yet *exhibit* one:
kernel-certifying a 255-bit prime needs a Pratt/Pocklington certificate.
Until then, every `P`-statement below is per-instance.  Third stated proof
obligation. -/
def PrizeFieldInhabited : Prop := Nonempty PrizeField

namespace PrizeField

-- The two instance lines make the standard facts about `p` available to
-- Lean's typeclass machinery: `p` is prime (so `ZMod p` is a *field*) and
-- `p ≠ 0` (so `ZMod p` is *finite*).
instance factPrime (P : PrizeField) : Fact P.p.Prime := ⟨P.prime⟩

instance neZero (P : PrizeField) : NeZero P.p := ⟨P.prime.ne_zero⟩

/-- The prize field `F_p` (the integers modulo `p`). -/
abbrev Fp (P : PrizeField) := ZMod P.p

variable (P : PrizeField)

/-- The evaluation domain `μ₂₅₆ ⊂ F_p^×`: the 256th roots of unity, i.e.
the field elements with `x^256 = 1`.  Nonempty (`1` qualifies); of size
exactly 256 by `mod256` — which is `MuCard` below.  (`0` is excluded
automatically: `0^256 = 0 ≠ 1`.) -/
def mu : Finset (Fp P) := univ.filter fun x => x ^ (256 : ℕ) = 1

/-- The domain as a type (the index set `ι` of all Basic-layer notions):
`↥` turns the finite set `μ₂₅₆` into a type whose elements are "a field
element together with the fact that it is a 256th root of unity". -/
abbrev Domain := ↥(P.mu)

/-- `|μ₂₅₆| = 256`: provable from `mod256` via cyclicity of `(ZMod p)ˣ`
(in a field, the number of `n`-th roots of unity is `gcd(n, p-1)`).
**First proof obligation** — every rung constant in `Obligations` means its
rung only given this. -/
def MuCard : Prop := P.mu.card = 256

/-- The domain is smooth in the sense of Definition 2.12 — `μ₂₅₆` is itself
a two-power-order subgroup of `F_p^×` (a coset with `a = 1`).  The grand
challenges are stated for smooth domains only.  **Second proof obligation**
(with `MuCard`). -/
def MuSmooth : Prop := IsSmoothDomain P.mu

/-- The prize code: `RS[F_p, μ₂₅₆, 128]` — evaluations of degree-`< 128`
polynomials at the 256 roots of unity; rate 1/2 once `MuCard` holds.  (The
evaluation map sends a domain element to its underlying field element.) -/
noncomputable def code : Submodule (Fp P) (P.Domain → Fp P) :=
  RS (fun x => (x : Fp P)) 128

/-- `count ≤ ε*·|F|` with `ε* = 2^{-128}` and `|F| = p`, in exact integer
form (`2^128·count ≤ p ⟺ count ≤ p/2^128`): the *safety* side of either
challenge. -/
def WithinAllowance (count : ℕ) : Prop := 2 ^ 128 * count ≤ P.p

/-- `count > ε*·|F|`: the *attack* side of either challenge.  Exactly the
negation of `WithinAllowance` (the integers `2^128·count` and `p` are
totally ordered). -/
def ExceedsAllowance (count : ℕ) : Prop := P.p < 2 ^ 128 * count

end PrizeField

end TerminalLean
