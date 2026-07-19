/-
Proxigap: the diagonal count `D₃` in closed form.

`D₃(s)` is the number of ordered pairs of triples `(a, b) ∈ α³ × α³`, `|α| = s`,
with `b` a permutation of `a` — equivalently `{a₀,a₁,a₂} = {b₀,b₁,b₂}` as
multisets.  It is the "diagonal" term of

    R₃ = #{(a,b) ∈ μ_s³ × μ_s³ : Σaᵢ = Σbᵢ, Σaᵢ² = Σbᵢ²},

and `notes/route1a_char0_theorem.md` proves `R₃(ℂ) = D₃ + [3∣s](4s² − 12s)`.
**Every "excess" number measured in this program is `R₃(𝔽_p) − D₃ − …`,** so an
error in `D₃` would silently corrupt all of them.  Hence this file.

The usual form `6s(s−1)(s−2) + 9s(s−1) + s` involves truncated subtraction in ℕ.
Expanding gives `6s³ − 9s² + 4s`, so the statement is phrased additively as

    D₃(s) + 9 * s² = 6 * s³ + 4 * s,

which is subtraction-free and therefore honest about `s = 0, 1, 2`.

**Status.**  Builds; **zero `sorry`**.  The closed form is *kernel-verified by
`decide`* for `s = 0,1,2,3,4`.  The general-`s` theorem is deliberately **not
stated** (see the section at the end) because it is not proved here.  Intended
route:

    D₃ = 6·|T₃| + 3·|T₂| + 1·|T₁|,   |T₃| = s.descFactorial 3,   |T₁| = s,
    |T₂| = s³ − |T₃| − |T₁| = 3s(s−1),

whence `D₃ = 3·s.descFactorial 3 + 3s³ − 2s = 6s³ − 9s² + 4s` by `ring`.  The
multiplicities `6/3/1` are `6/|Stab a|` for the `S₃`-action by precomposition,
`|Stab a|` being `1/2/6` on the three types.
-/
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Multiset.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.Tactic.Ring

namespace Proxigap

open Finset

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The multiset underlying a triple. -/
def tri (a : Fin 3 → α) : Multiset α := {a 0, a 1, a 2}

/-- `D₃` — ordered pairs of triples with the same underlying multiset. -/
def D₃ (α : Type*) [Fintype α] [DecidableEq α] : ℕ :=
  (univ.filter fun p : (Fin 3 → α) × (Fin 3 → α) => tri p.1 = tri p.2).card

/-- The closed form, as a subtraction-free identity in `ℕ`. -/
def D₃closed (s : ℕ) : ℕ := 6 * s ^ 3 + 4 * s

section Verification

/-! ### Machine verification at small `s`

These are the checks that answer "are we sure about the formula?".  Each is a
complete enumeration of `(Fin s)³ × (Fin s)³`, i.e. `s⁶` pairs. -/

example : D₃ (Fin 0) + 9 * 0 ^ 2 = D₃closed 0 := by decide
example : D₃ (Fin 1) + 9 * 1 ^ 2 = D₃closed 1 := by decide
example : D₃ (Fin 2) + 9 * 2 ^ 2 = D₃closed 2 := by decide
example : D₃ (Fin 3) + 9 * 3 ^ 2 = D₃closed 3 := by decide

/-! `s = 4`: `4⁶ = 4096` pairs.  `D₃(4) = 6·64 − 9·16 + 16 = 256`. -/
set_option maxRecDepth 40000 in
example : D₃ (Fin 4) + 9 * 4 ^ 2 = D₃closed 4 := by decide

/-!
`s = 5` (`5⁶ = 15625` pairs) is **not** attempted.  Kernel `decide` on `Multiset`
equality does not scale past `s = 4` here in acceptable time, and `native_decide`
would move the check outside the kernel — which defeats the purpose of doing it
in Lean.  `s ≤ 4` plus the general theorem is the right split.
-/

/-! Spot-check against the value used in the notes: `D₃(8) = 2528`, which is the
`s = 8` entry of the `R₃(ℂ)` table in `route1a_char0_theorem.md` (there
`3 ∤ 8`, so `R₃(ℂ) = D₃`). -/
example : D₃closed 8 = 2528 + 9 * 8 ^ 2 := by norm_num [D₃closed]

/-! And `D₃(12) = 9120`, the `s = 12` entry (there `3 ∣ 12`, and the note's
`R₃(ℂ)(12) = 9552 = 9120 + (4·144 − 12·12)`). -/
example : D₃closed 12 = 9120 + 9 * 12 ^ 2 := by norm_num [D₃closed]

example : (9120 : ℕ) + (4 * 12 ^ 2 - 12 * 12) = 9552 := by norm_num

end Verification

/-! ### The general theorem — deliberately NOT stated here

`D₃(s) + 9s² = 6s³ + 4s` for all `s` is **not** proved in this file, so it is not
stated: a `sorry` would be a claim this file cannot back.  What is machine-checked
above is `s ≤ 4`; the general case is verified numerically to `s = 72` in
`experiments/route1_char0_excess.py` and proved on paper in
`notes/route1a_char0_theorem.md`.

The Lean route, for whoever picks it up:

    D₃ = 6·|T₃| + 3·|T₂| + 1·|T₁|
    |T₃| = s.descFactorial 3          (injective `Fin 3 → α`; `Fintype.card_embedding_eq`)
    |T₁| = s                          (constant triples)
    |T₂| = s³ − |T₃| − |T₁| = 3s(s−1)
  ⟹ D₃ = 3·s.descFactorial 3 + 3s³ − 2s = 6s³ − 9s² + 4s        (`ring`)

The multiplicities `6/3/1` are `6/|Stab a|` for the `S₃`-action on `Fin 3 → α` by
precomposition, `|Stab a|` being `1/2/6` on the three types.  The fiddly step is
`#{b : tri b = tri a} = 6/|Stab a|`, i.e. orbit–stabiliser for this action.
-/

/-! ### Reducing `D₃` to a single combinatorial input

The general-`s` closed form is not proved here (see the section above), but it can
be *reduced* to one clearly-stated lemma, in the pattern the programme already
uses for the interior bound (Weil carried as a named hypothesis, all surrounding
structure proved).

Split triples by how many distinct entries they have.  The fibre
`#{b : tri b = tri a}` depends only on that type — `6`, `3`, `1` — and **that is
the one fact left open**.  Everything else is proved below. -/

/-- Triples with pairwise distinct entries. -/
def Inj3 (α : Type*) [Fintype α] [DecidableEq α] : Finset (Fin 3 → α) :=
  univ.filter (fun a => Function.Injective a)

/-- Constant triples. -/
def Const3 (α : Type*) [Fintype α] [DecidableEq α] : Finset (Fin 3 → α) :=
  univ.filter (fun a => a 0 = a 1 ∧ a 1 = a 2)

/-- **`|Inj3| = s·(s−1)·(s−2)`**, via `Equiv.subtypeInjectiveEquivEmbedding` and
`Fintype.card_embedding_eq`. -/
theorem card_Inj3 (α : Type*) [Fintype α] [DecidableEq α] :
    (Inj3 α).card = (Fintype.card α).descFactorial 3 := by
  classical
  have h : (Inj3 α).card = Fintype.card {f : Fin 3 → α // Function.Injective f} := by
    rw [Fintype.card_subtype]; rfl
  rw [h, Fintype.card_congr (Equiv.subtypeInjectiveEquivEmbedding (Fin 3) α),
      Fintype.card_embedding_eq]
  simp

/-- **`|Const3| = s`.**  Constant triples are the image of `α` under `x ↦ const x`. -/
theorem card_Const3 (α : Type*) [Fintype α] [DecidableEq α] :
    (Const3 α).card = Fintype.card α := by
  classical
  have himg : Const3 α = univ.image (fun x : α => (fun _ => x : Fin 3 → α)) := by
    ext a
    simp only [Const3, mem_filter, mem_univ, true_and, mem_image]
    constructor
    · rintro ⟨h01, h12⟩
      refine ⟨a 0, ?_⟩
      funext i
      match i with
      | 0 => rfl
      | 1 => exact h01
      | 2 => exact h01.trans h12
    · rintro ⟨x, rfl⟩
      exact ⟨rfl, rfl⟩
  rw [himg, Finset.card_image_of_injective _ (fun x y hxy => congrFun hxy 0),
      Finset.card_univ]

/-- **The `descFactorial` identity, subtraction-free.**
`s·(s−1)·(s−2) + 3s² = s³ + 2s`, stated so that truncated `ℕ`-subtraction never
appears (it is honest at `s = 0, 1, 2`, where `descFactorial` is `0`). -/
theorem descFactorial_three (s : ℕ) :
    s.descFactorial 3 + 3 * s ^ 2 = s ^ 3 + 2 * s := by
  match s with
  | 0 => rfl
  | 1 => rfl
  | 2 => rfl
  | (n + 3) => simp [Nat.descFactorial]; ring

/-- **`D₃` in closed form, conditional on the fibre count.**

`hsplit` is the partition identity — stated additively, so no `ℕ`-subtraction
appears — and is what the fibre count `6 / 3 / 1` delivers:

    D₃ + 3·(|Inj3| + |Const3|)  =  6·|Inj3| + 3·s³ + |Const3|.

Given it, the closed form follows.  The only open input is the fibre count
itself; `card_Inj3` and `card_Const3` are proved above, and the arithmetic is
`descFactorial_three`. -/
theorem D₃_closed_form_of_split (α : Type*) [Fintype α] [DecidableEq α]
    (hsplit : D₃ α + 3 * ((Inj3 α).card + (Const3 α).card)
        = 6 * (Inj3 α).card + 3 * Fintype.card α ^ 3 + (Const3 α).card) :
    D₃ α + 9 * Fintype.card α ^ 2 = D₃closed (Fintype.card α) := by
  classical
  rw [card_Inj3, card_Const3] at hsplit
  have harith := descFactorial_three (Fintype.card α)
  unfold D₃closed
  omega

end Proxigap
