/-
# TerminalLean.Chain.Corner — THE_PROOF §7: corners or emptiness

**What this file says, in plain mathematics.**  `THE_PROOF.md` §7 ("*the slack
law: corners or emptiness*") says every telescope terminates in one of exactly
two places.  With `σ = m − a` the slack (mass minus rung), the gap
`e_1 = ⋯ = e_{a−1} = 0`:

> at `σ = 0` — the **corner**, `V = X^a + c`, a coset `t·μ_a`, its value a
> torsor coordinate; or at `σ < 0` — **overshoot**, `V = X^{m'}`, roots off the
> domain: **empty**.

Both are three-line consequences of Vieta once the gap is in hand:

| THE_PROOF | statement | Lean |
|---|---|---|
| §7 corner | at `m = a` the gap flattens the locator: `V_T = X^a + (−1)^a e_a(T)` | `locator_corner` |
| §7 corner | hence any two points differ by an `a`-th root of unity — **the coset** | `corner_coset` |
| §7 overshoot | a gap longer than the mass forces a domain point to be `0` — **empty** | `overshoot_empty` |

**The mechanism.**  Vieta (`Chain/BinomialLine.coeff_vanish`): the locator's
coefficient at `X^{m−l}` is `±e_l(T)`.  A gap is precisely the statement that
the middle coefficients vanish; at the corner there is nothing left but the two
ends, and `X^a + c` is a coset because `x^a = y^a` for any two of its roots.
Overshoot is the same reading one step further: if the gap runs past the mass it
reaches `e_m(T) = ∏_{x∈T} x`, and a vanishing product on a domain that omits `0`
is a contradiction.

*This is the terminal case analysis of the whole descent: §7's "every lie
telescopes, in `log₂` many folds, to a coset or to nothing".*
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.BinomialLine
import TerminalLean.Chain.Polyphase

namespace TerminalLean.Chain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

omit [DecidableEq F] in
/-- The field-side vanishing polynomial is the identity-weighted locator: the
two names in this library are one object. -/
theorem vanish_eq_locator (T : Finset F) : vanish T = locator id T := rfl

/-- **The corner theorem** (THE_PROOF §7).  At the corner — mass equal to rung,
`|T| = a` — a gap `e_1 = ⋯ = e_{a−1} = 0` flattens the locator completely:

`V_T = X^a + (−1)^a·e_a(T)`.

*Maximal gap ⟹ binomial locator.*  (At `a = 0` there is nothing to say and the
statement is false as written — `vanish ∅ = 1`, not `2` — so the rung is
positive, as it always is.) -/
theorem locator_corner {T : Finset F} {a : ℕ} (ha : 0 < a) (hcard : T.card = a)
    (hgap : ∀ j, 1 ≤ j → j < a → esymmOn id T j = 0) :
    vanish T = X ^ a + C ((-1) ^ a * esymmOn id T a) := by
  set c : F := (-1) ^ a * esymmOn id T a with hc
  ext k
  simp only [Polynomial.coeff_add, Polynomial.coeff_X_pow, Polynomial.coeff_C]
  rcases lt_trichotomy k a with hk | hk | hk
  · -- below the degree
    rcases Nat.eq_zero_or_pos k with rfl | hk0
    · -- the constant term is the certificate
      rw [coeff_vanish (l := a) (by omega), hc]
      split_ifs with h1 h2 <;> first | omega | ring
    · -- a middle coefficient, killed by the gap
      rw [coeff_vanish (l := a - k) (by omega), hgap (a - k) (by omega) (by omega), mul_zero]
      split_ifs with h1 h2 <;> first | omega | ring
  · -- the leading coefficient: monic
    subst hk
    rw [coeff_vanish (l := 0) (by omega)]
    split_ifs with h1 h2 <;> first | omega | simp
  · -- past the degree
    rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [natDegree_vanish, hcard]; omega)]
    split_ifs with h1 h2 <;> first | omega | ring

/-- **The corner is a coset** (THE_PROOF §7).  At the corner any two points of
`T` differ by an `a`-th root of unity: `T` is a `μ_a`-coset, and its certificate
is that coset's torsor coordinate. -/
theorem corner_coset {T : Finset F} {a : ℕ} (ha : 0 < a) (hcard : T.card = a)
    (hgap : ∀ j, 1 ≤ j → j < a → esymmOn id T j = 0)
    {x y : F} (hx : x ∈ T) (hy : y ∈ T) (hy0 : y ≠ 0) :
    (x / y) ^ a = 1 := by
  have hcorner := locator_corner ha hcard hgap
  have hxe : x ^ a + (-1) ^ a * esymmOn id T a = 0 := by
    have := vanish_eval_eq_zero hx
    rw [hcorner] at this
    simpa using this
  have hye : y ^ a + (-1) ^ a * esymmOn id T a = 0 := by
    have := vanish_eval_eq_zero hy
    rw [hcorner] at this
    simpa using this
  have hxy : x ^ a = y ^ a := by linear_combination hxe - hye
  rw [div_pow, hxy, div_self (pow_ne_zero a hy0)]

omit [DecidableEq F] in
/-- **Overshoot is empty** (THE_PROOF §7).  A gap that runs past the mass —
`σ < 0` — is impossible on a domain that omits `0`: it reaches
`e_m(T) = ∏_{x∈T}x`, whose vanishing puts `0` in `T`. -/
theorem overshoot_empty {T : Finset F} {m : ℕ} (hcard : T.card = m) (hm : 0 < m)
    (h0 : (0 : F) ∉ T) (hgap : ∀ j, 1 ≤ j → j ≤ m → esymmOn id T j = 0) : False := by
  have hprod : ∏ x ∈ T, (id x : F) = 0 := by
    rw [← esymmOn_card id T, hcard]
    exact hgap m hm le_rfl
  obtain ⟨x, hxT, hx0⟩ := Finset.prod_eq_zero_iff.1 hprod
  simp only [id] at hx0
  exact h0 (hx0 ▸ hxT)


/-! ### The corner theorem, live

THE_PROOF §2¾ closes with: "*specializing to the monomial pair it re-derives the
gap `e_1=⋯=e_{a−1}=0` with certificate `±e_a(T)`, and at the corner the
admissible `T` are exactly the `μ_a`-cosets — §7's corner theorem, live.*"

Here is that sentence, composed: `Chain/BinomialLine`'s witness criterion (B6)
feeding `locator_corner` and `corner_coset`. -/

/-- **The corner theorem, live** (THE_PROOF §2¾ ∘ §7).  Take the rung-`a`
binomial line with `a = b+1`, at the pencil `j = 1`, and let the mass equal the
rung — `|T| = a`, the corner.  Then any set `S` that witnesses a challenge has
error support a **`μ_a`-coset**: any two of its points differ by an `a`-th root
of unity.

*The gap comes from B6; the coset comes from Vieta.* -/
theorem corner_witness_coset {D S : Finset F} (hSD : S ⊆ D) {n κ b : ℕ}
    (hn : D.card = n) (hS : S.card = κ + b + 1)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hcorner : (D \ S).card = b + 1) {γ : F}
    (hwit : ∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
      ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + b + 1) + C γ * Polynomial.X ^ κ).eval x = c.eval x)
    {x y : F} (hx : x ∈ D \ S) (hy : y ∈ D \ S) (hy0 : y ≠ 0) :
    (x / y) ^ (b + 1) = 1 := by
  -- B6 at `j = 1`: the witness gives the gap `e_1 = ⋯ = e_b = 0`
  obtain ⟨hgap, -⟩ :=
    (binomial_line_witness hSD hn hS hcyc (by rw [hcorner]; omega) γ).1 hwit
  refine corner_coset (a := b + 1) (by omega) hcorner ?_ hx hy hy0
  intro j hj1 hjb
  have := hgap (j - 1) (by omega)
  rwa [show 1 + (j - 1) = j by omega] at this

/-- **The corner's certificate is the coset's product** (THE_PROOF §7's "*its
value a torsor coordinate `±t^a`*").  At the corner the certified challenge is
`±e_a(T) = ±∏_{x∈T} x`, which for a coset `t·μ_a` is `±t^a`. -/
theorem corner_cert_eq_prod {D S : Finset F} (hSD : S ⊆ D) {n κ b : ℕ}
    (hn : D.card = n) (hS : S.card = κ + b + 1)
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1)
    (hcorner : (D \ S).card = b + 1) {γ : F}
    (hwit : ∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
      ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + b + 1) + C γ * Polynomial.X ^ κ).eval x = c.eval x) :
    γ = (-1) ^ (b + 2) * ∏ x ∈ D \ S, x := by
  obtain ⟨-, hγ⟩ :=
    (binomial_line_witness hSD hn hS hcyc (by rw [hcorner]; omega) γ).1 hwit
  rw [hγ, show 1 + b + 1 = b + 2 by omega]
  congr 1
  rw [show 1 + b = b + 1 by omega, ← hcorner, esymmOn_card]
  rfl

end TerminalLean.Chain
