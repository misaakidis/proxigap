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
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.FieldTheory.Finite.Basic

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
**Proved below** (`muCard`); every rung constant in `Obligations` means its
rung through this. -/
def MuCard : Prop := P.mu.card = 256

/-- The domain is smooth in the sense of Definition 2.12 — `μ₂₅₆` is itself
a two-power-order subgroup of `F_p^×` (a coset with `a = 1`).  The grand
challenges are stated for smooth domains only.  **Proved below**
(`muSmooth`). -/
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

/-! ### The instance obligations `MuCard` and `MuSmooth`, discharged

**The mathematics.**  The unit group `(F_p)ˣ` of a finite field is cyclic,
of order `p - 1`.  Since `p ≡ 1 (mod 256)` we have `256 ∣ p - 1`, so a
generator `g` raised to the power `(p-1)/256` has order exactly `256` — a
*primitive 256th root of unity*.  Consequently the group
`rootsOfUnity 256 F_p` (the 256th roots of unity inside the unit group) has
exactly `256` elements, and `μ₂₅₆` is precisely its image in the field:
`|μ₂₅₆| = 256`, and `μ₂₅₆` is itself a two-power-order subgroup — smooth
with coset representative `a = 1`. -/

/-- `256 ∣ p - 1`, from `p ≡ 1 (mod 256)`.  (`omega` closes the integer
arithmetic, including the division by the literal 256.) -/
theorem dvd_sub_one : 256 ∣ P.p - 1 :=
  ⟨(P.p - 1) / 256, by have h := P.mod256; omega⟩

/-- `F_p` contains a primitive 256th root of unity.
**Paper proof.**  Take a generator `g` of the cyclic group `(F_p)ˣ`; its
order is the group order `p - 1 = 256·m`.  Then `g^m` has order
`(256m)/gcd(256m, m) = 256`.  ∎ -/
theorem exists_primitiveRoot : ∃ ζ : Fp P, IsPrimitiveRoot ζ 256 := by
  -- A generator of the cyclic unit group, of order equal to the group order:
  obtain ⟨g, hg⟩ := IsCyclic.exists_ofOrder_eq_natCard (α := (Fp P)ˣ)
  -- The group order is `p - 1`:
  have hcard : Nat.card (Fp P)ˣ = P.p - 1 := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units]
  -- Write `p - 1 = 256·m`; `m > 0` since `p > 1`.
  obtain ⟨m, hm⟩ := P.dvd_sub_one
  have hg' : orderOf g = 256 * m := by rw [hg, hcard, hm]
  have hm0 : 0 < m := by have h1 := P.prime.one_lt; omega
  -- The claimed primitive root is (the field element underlying) `g^m`.
  refine ⟨((g ^ m : (Fp P)ˣ) : Fp P), ?_⟩
  -- "Primitive root of order 256" = "element of order 256" (for units),
  -- and the order of `g^m` is `orderOf g / gcd(orderOf g, m)`:
  rw [IsPrimitiveRoot.coe_units_iff, IsPrimitiveRoot.iff_orderOf, orderOf_pow, hg',
    Nat.gcd_eq_right (dvd_mul_left m 256),
    Nat.mul_div_assoc 256 (dvd_refl m), Nat.div_self hm0, mul_one]

/-- `μ₂₅₆` is the image in `F_p` of the subgroup of 256th roots of unity of
the unit group.
**Paper proof.**  A field element with `x^256 = 1` is invertible (its
inverse is `x^255`), hence lifts to a unit which is a 256th root of unity;
conversely the underlying field element of any such unit satisfies
`x^256 = 1`.  ∎ -/
theorem coe_mu_eq : (P.mu : Set (Fp P)) =
    Units.val '' ((rootsOfUnity 256 (Fp P) : Subgroup (Fp P)ˣ) : Set (Fp P)ˣ) := by
  haveI : NeZero (256 : ℕ) := ⟨by norm_num⟩
  ext x
  constructor
  · -- From `x^256 = 1`, `rootsOfUnity.mkOfPowEq` produces the unit.
    intro hx
    have hx' : x ^ (256 : ℕ) = 1 := by
      simpa [mu, Finset.mem_coe, Finset.mem_filter] using hx
    exact ⟨(rootsOfUnity.mkOfPowEq x hx' : (Fp P)ˣ),
      (rootsOfUnity.mkOfPowEq x hx').prop, rootsOfUnity.coe_mkOfPowEq hx'⟩
  · -- Conversely, a 256th root of unity in the unit group lands in `μ₂₅₆`.
    rintro ⟨u, hu, rfl⟩
    simp only [mu, Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and]
    exact (mem_rootsOfUnity' 256 u).mp hu

/-- **`MuCard` holds**: `|μ₂₅₆| = 256`.
**Paper proof.**  `μ₂₅₆` is the injective image (units embed in the field)
of the group of 256th roots of unity, which has 256 elements because a
primitive 256th root exists.  ∎ -/
theorem muCard : P.MuCard := by
  haveI : NeZero (256 : ℕ) := ⟨by norm_num⟩
  obtain ⟨ζ, hζ⟩ := P.exists_primitiveRoot
  -- The image of the 256-element subgroup has 256 elements:
  have himg : (Units.val ''
      ((rootsOfUnity 256 (Fp P) : Subgroup (Fp P)ˣ) : Set (Fp P)ˣ)).ncard = 256 := by
    rw [Set.ncard_image_of_injective _ Units.val_injective, ← Nat.card_coe_set_eq,
      SetLike.coe_sort_coe]
    exact hζ.card_rootsOfUnity
  -- Transport the count from the set to the finite set `μ₂₅₆`:
  show P.mu.card = 256
  calc P.mu.card = Fintype.card ↥P.mu := (Fintype.card_coe _).symm
    _ = Nat.card ↥P.mu := Nat.card_eq_fintype_card.symm
    _ = (P.mu : Set (Fp P)).ncard := by rw [← Nat.card_coe_set_eq, Finset.coe_sort_coe]
    _ = 256 := by rw [P.coe_mu_eq]; exact himg

/-- **`MuSmooth` holds**: the domain is smooth (Definition 2.12), witnessed
by the subgroup of 256th roots of unity, coset representative `1`, and
`256 = 2^8`.  ∎ -/
theorem muSmooth : P.MuSmooth := by
  haveI : NeZero (256 : ℕ) := ⟨by norm_num⟩
  obtain ⟨ζ, hζ⟩ := P.exists_primitiveRoot
  refine ⟨rootsOfUnity 256 (Fp P), 1, 8, ?_, ?_⟩
  · -- The subgroup's order is `256 = 2^8`.
    rw [hζ.card_rootsOfUnity]; norm_num
  · -- Its coset by `1` is `μ₂₅₆` (the `1·h` is definitionally `h`).
    rw [P.coe_mu_eq]
    exact Set.image_congr fun u _ => by simp

/-- The index set of the prize code has exactly 256 positions — the `n` of
every rung computation in `Obligations`. -/
theorem card_domain : Fintype.card P.Domain = 256 := by
  rw [Fintype.card_coe]; exact P.muCard

/-! ### Satisfiability of the pencil hypotheses (for T2's instantiation)

`Pencil` needs two facts about the instance: the evaluation points are
distinct, and a quotient point `z` off the domain exists.  Both hold. -/

/-- The evaluation map of the prize code is injective — it is the subtype
inclusion of `μ₂₅₆`. -/
theorem val_injective : Function.Injective (fun x : P.Domain => (x : Fp P)) :=
  Subtype.val_injective

/-- A quotient point exists: some field element lies outside the evaluation
domain (the field has more than `2^254` elements, the domain only 256). -/
theorem exists_off_domain : ∃ z : Fp P, ∀ i : P.Domain, (i : Fp P) ≠ z := by
  have hcardF : Fintype.card (Fp P) = P.p := ZMod.card P.p
  have h256 : P.mu.card = 256 := P.muCard
  -- The domain is smaller than the field …
  have hlt : P.mu.card < Fintype.card (Fp P) := by
    rw [hcardF, h256]
    have h1 : (256 : ℕ) < 2 ^ 254 := by norm_num
    exact lt_trans h1 P.lower
  -- … so its complement is nonempty; any of its members serves as `z`.
  have hpos : 0 < P.muᶜ.card := by
    rw [Finset.card_compl]
    omega
  obtain ⟨z, hz⟩ := Finset.card_pos.mp hpos
  refine ⟨z, fun i hiz => ?_⟩
  exact Finset.mem_compl.mp hz (hiz ▸ i.prop)

end PrizeField

end TerminalLean
