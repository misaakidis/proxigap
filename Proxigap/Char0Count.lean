/-
Proxigap: `E_ℂ` in closed form — the char-0 count, no primes.

`notes/char0_E_exact.md` retires the `min`-over-6-primes estimator for `E_ℂ`
(it fails the `p`-independence test a structural count must pass) and replaces
it with an exact count.  For `s = 2^v`, a vanishing sum of `s`-th roots of unity
is exactly an antipodal cancellation — `ζ^{k+h} = −ζ^k` with `h = s/2`, and
`{ζ^k}_{k<h}` is a ℤ-basis — so with `x ↦ (x mod h, x ≥ h)` identifying
`ℤ/s ≅ Fin h × Bool`,

    Σ_i ζ^{a_i} = Σ_j ζ^{b_j}   ⟺   the 6 items pair off antipodally.

Hence `E_ℂ(s) = #{x : Fin 6 → Fin h × Bool | the multiset of x is a union of
three antipodal pairs}` — `Balanced` below.  Counting it by the multiset of
pair-types gives

    E_ℂ = 720·#{3 distinct types} + 180·#{one doubled} + 20·#{one tripled}
        = 120·|Inj3| + 60·|Two3| + 20·|Const3|      (over `Fin h`)

which is **the same three-way partition** `Proxigap/D3Assembly.lean` uses for
`D₃`, so `card_Inj3`, `card_Const3`, `card_Two3_add` and `descFactorial_three`
all apply unchanged.  The arithmetic then closes to

    E_ℂ + 45·s²  =  15·s³ + 40·s,    i.e.  E_ℂ(s) = 5s(3s² − 9s + 8).

Verified numerically at `s = 4, 8, 16, 32, 64, 128` and **pre-registered and
confirmed at `s = 256`** (`248719360`) — `experiments/char0_E_exact.py`.

**Status.**  DONE.  `E_closed_form_of_split`'s hypothesis is discharged in
`Proxigap/Char0Assembly.lean`, so `Char0Assembly.E_closed_form` is
unconditional.  The route was: `Char0Fibre` for the fibre values
`720 / 180 / 20`, then the assembly — which, unlike `D3Assembly`'s, has to
divide out the `6 / 3 / 1` many `y` naming the same multiset (done by
cancellation, never `ℕ`-division).
-/
import Proxigap.D3Assembly

namespace Proxigap

open Finset

/-- `ℤ/s` for `s = 2h`, split as (residue mod `h`, upper/lower half).  The
antipode `x ↦ x + h` is `(k, b) ↦ (k, !b)`. -/
abbrev Elt (h : ℕ) := Fin h × Bool

/-- The multiset of a 6-tuple. -/
def tri6 {α : Type*} (x : Fin 6 → α) : Multiset α :=
  {x 0, x 1, x 2, x 3, x 4, x 5}

/-- The multiset of three antipodal pairs named by `y`: the three "upper" items
together with the three "lower" ones.  Grouping by `Bool` rather than
interleaving costs nothing and makes the fibre computation in
`Proxigap/Char0Fibre.lean` land directly on `Multiset.replicate`. -/
def pairMultiset {h : ℕ} (y : Fin 3 → Fin h) : Multiset (Elt h) :=
  Multiset.map (fun i => (y i, true)) (univ : Finset (Fin 3)).val
    + Multiset.map (fun i => (y i, false)) (univ : Finset (Fin 3)).val

open scoped Classical in
/-- **The char-0 count.**  6-tuples whose multiset is a union of three antipodal
pairs — equivalently, by the antipodal criterion, pairs `(A,B) ∈ μ_s³ × μ_s³`
with `Σa = Σb` in `ℤ[ζ_s]`. -/
noncomputable def Balanced (h : ℕ) : Finset (Fin 6 → Elt h) :=
  univ.filter (fun x => ∃ y : Fin 3 → Fin h, triN x = pairMultiset y)

/-- The closed form, subtraction-free. -/
def E_closed (s : ℕ) : ℕ := 15 * s ^ 3 + 40 * s

/-- **`E_ℂ` in closed form, conditional on the fibre count.**

`hsplit` is the partition identity delivered by the `720 / 180 / 20` orderings
of a 6-multiset of type "three distinct pair-types / one doubled / one tripled",
divided by the `6 / 3 / 1` many `y : Fin 3 → Fin h` naming the same multiset —
i.e. `E = 120|Inj3| + 60|Two3| + 20|Const3|`, stated additively so that no
`ℕ`-subtraction appears.

Given it, the closed form follows from `D3Assembly`'s cards and
`descFactorial_three`. -/
theorem E_closed_form_of_split (h : ℕ) (E : ℕ)
    (hsplit : E + 60 * ((Inj3 (Fin h)).card + (Const3 (Fin h)).card)
        = 120 * (Inj3 (Fin h)).card + 60 * h ^ 3 + 20 * (Const3 (Fin h)).card) :
    E + 45 * (2 * h) ^ 2 = E_closed (2 * h) := by
  classical
  rw [card_Inj3, card_Const3, Fintype.card_fin] at hsplit
  have harith := descFactorial_three h
  unfold E_closed
  ring_nf
  ring_nf at hsplit harith
  omega

/-- Sanity: the closed form reproduces the computed values.  These are instances
of the arithmetic, not enumerations — `Balanced` is far too large to `decide`
(`(2h)^6` tuples; `1.6·10^14` already at `s = 128`). -/
example : E_closed 4 = 15 * 4 ^ 3 + 40 * 4 := rfl
example : E_closed 4 - 45 * 4 ^ 2 = 400 := rfl
example : E_closed 256 - 45 * 256 ^ 2 = 248719360 := by norm_num [E_closed]

end Proxigap
