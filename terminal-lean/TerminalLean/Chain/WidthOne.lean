/-
# TerminalLean.Chain.WidthOne — the `t = 1` renormalization: condition *and* certificate

**What this file says, in plain mathematics.**  `CHAIN_PAPER` item 67a grades
the family by the carry index `t` and proves three regimes.  Its `t = 1` bullet
is the one the whole census turns on, because it is the only regime where the
chain can *see* its own fibres:

> **`t = 1`** (width 1, the band is a **unit** and divides out):
> `e_j(T) = 0 ⟺ e_{(j−1)/2}(πP) = 0`, and then `cert = e_{(j+1)/2}(πP)` —
> *verbatim the rung-2 middle pencil at order `n/2`*.
> **This is the abundance mechanism with nothing left over: the free placement
> of the unpaired pair is invisible to the certificate.**

`Chain/Carry.descent_iff` proves the **condition** half (CHAIN B17).  This file
proves the **certificate** half and the collision statement it implies, which is
what item 67a actually uses:

| statement | Lean |
|---|---|
| `e_{2i+2}(T) = (−1)^{i+1}e_{i+1}(P̄) + α_{u₁}α_{u₂}·(−1)^i e_i(P̄)` — exact, unconditional | `certificate_widthOne` |
| on the family (`e_i(P̄) = 0`): `cert = (−1)^{i+1}e_{i+1}(P̄)` — **the unpaired pair drops out** | `certificate_widthOne_of_family` |
| condition **and** certificate together: one level down, both | `widthOne_renormalization` |
| **abundance**: two width-1 configurations over the same paired part have the *same* certificate | `cert_eq_of_family` |

**The mechanism.**  There is no new one: it is the same factorization
`E_T(z) = G(z²)·D_U(z)` that gives B17, read at the *even* index instead of the
odd one.  With `|U| = 2` the carry word is `D_U(z) = 1 + e₁z + e₂z²`, so its two
polyphase halves (`Chain/Polyphase`'s `evenHalf`, `oddHalf`) are `η = 1 + e₂y`
and `ν = e₁` — and `ν` is a **scalar**, nonzero exactly by the non-degeneracy
B17 already assumes (`α_{u₁} + α_{u₂} ≠ 0`).  Item 67a's "the band is a unit and
divides out" is exactly that: the odd half is a scalar, so it cannot mix the
level-down coefficients, and the even half's only surviving term on the family
is the one the condition did not kill.

**Why this is the frontier's best case.**  Item 68 asks *how far `⟨η(U), w⟩`
moves as `w` ranges over `ν(U)^⊥`.*  At `t = 1` that question has the answer
proved here: `ν(U)^⊥` is cut by a single scalar equation, `η(U)`'s correction
term rides the coefficient the condition annihilates, and the certificate is the
level-down certificate **on the nose** — so the fibre is the whole free choice
of the unpaired pair (`4·C(f,2)` configurations, item 67a's measured `240` at
`n = 16` and `70,560` at `n = 32`).  Widths `≥ 2` are open precisely because
`ν` stops being a unit (`Chain/Polyphase.polyphase_not_proportional` is the
statement that it never degenerates back).

**The domain model** is `Chain/Carry`'s: `K × Bool`, one cell per `k`, carrying
`β k` and `−β k`; `P̄` is the fold `{β_k²}` on the half-size domain.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Carry
import Mathlib.Data.ZMod.Basic

namespace TerminalLean.Chain

open Finset Polynomial

variable {K : Type*} [DecidableEq K] {R : Type*} [CommRing R]

/-- Reading a coefficient of `A(z)·(1 + e₁z + e₂z²)`: the carry word of a
width-1 stratum contributes exactly three terms. -/
private theorem coeff_mul_quad (A : R[X]) (e₁ e₂ : R) (n : ℕ) :
    (A * (1 + C e₁ * X + C e₂ * X ^ 2)).coeff (n + 2)
      = A.coeff (n + 2) + e₁ * A.coeff (n + 1) + e₂ * A.coeff n := by
  have h : A * (1 + C e₁ * X + C e₂ * X ^ 2)
      = A + C e₁ * (A * X ^ 1) + C e₂ * (A * X ^ 2) := by
    rw [pow_one]; ring
  have h1 : n + 2 - 1 = n + 1 := by omega
  have h2 : n + 2 - 2 = n := by omega
  rw [h, Polynomial.coeff_add, Polynomial.coeff_add, Polynomial.coeff_C_mul,
    Polynomial.coeff_C_mul, Polynomial.coeff_mul_X_pow' A 1 (n + 2),
    Polynomial.coeff_mul_X_pow' A 2 (n + 2), if_pos (by omega : 1 ≤ n + 2),
    if_pos (by omega : 2 ≤ n + 2), h1, h2]

/-- **The certificate at the `t = 1` stratum, exactly.**  For
`T = P ⊎ {u₁, u₂}` with the two unpaired points in distinct cells outside `P`:

`e_{2i+2}(T) = (−1)^{i+1}·e_{i+1}(P̄) + α_{u₁}α_{u₂}·(−1)^i·e_i(P̄)`.

Unconditional, in any commutative ring — the companion of
`Chain/Carry.descent` at the *even* index.  Note what the unpaired pair can
reach: **only** the coefficient that the family condition annihilates. -/
theorem certificate_widthOne (β : K → R) (P : Finset K) (k₁ k₂ : K) (b₁ b₂ : Bool) (i : ℕ)
    (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P) :
    esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 2)
      = (-1) ^ (i + 1) * esymmOn (fun k => (β k) ^ 2) P (i + 1)
        + (ptOf β (k₁, b₁) * ptOf β (k₂, b₂)) * ((-1) ^ i * esymmOn (fun k => (β k) ^ 2) P i) := by
  classical
  set A : R[X] := gen (ptOf β) (fullCells P) with hA
  set e₁ : R := ptOf β (k₁, b₁) + ptOf β (k₂, b₂) with he₁
  set e₂ : R := ptOf β (k₁, b₁) * ptOf β (k₂, b₂) with he₂
  have hne : (k₁, b₁) ≠ (k₂, b₂) := fun h => hk (congrArg Prod.fst h)
  have hdisj : Disjoint (fullCells P) ({(k₁, b₁), (k₂, b₂)} : Finset (K × Bool)) := by
    refine Finset.disjoint_right.2 fun x hx hxP => ?_
    rw [Finset.mem_insert, Finset.mem_singleton] at hx
    rw [fullCells, Finset.mem_product] at hxP
    rcases hx with rfl | rfl
    · exact h₁ hxP.1
    · exact h₂ hxP.1
  -- `E_T = A · (1 + e₁z + e₂z²)`: the paired part times the carry word
  have hgen : gen (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)})
      = A * (1 + C e₁ * Polynomial.X + C e₂ * Polynomial.X ^ 2) := by
    rw [gen, Finset.prod_union hdisj, ← gen, ← hA, Finset.prod_insert (by simpa using hne),
      Finset.prod_singleton, he₁, he₂]
    simp only [map_add, map_mul]
    ring
  rw [← coeff_gen, hgen, show 2 * i + 2 = 2 * i + 2 from rfl, coeff_mul_quad, hA]
  simp only [coeff_gen, esymmOn_fullCells]
  -- the paired part has no odd coefficient, and its even ones descend
  rw [if_pos (by omega : 2 ∣ 2 * i + 2), if_neg (by omega : ¬ (2 ∣ 2 * i + 1)),
    if_pos (by omega : 2 ∣ 2 * i), show (2 * i + 2) / 2 = i + 1 by omega,
    show (2 * i) / 2 = i by omega]
  ring

/-- **The certificate is a level-down certificate** (item 67a's `t = 1` line).
On the family — `e_i(P̄) = 0`, which by `Chain/Carry.descent_iff` *is* the
family condition at `2i+1` — the unpaired pair drops out entirely:

`cert(T) = e_{2i+2}(T) = (−1)^{i+1}·e_{i+1}(P̄)`.

*The only thing the certificate sees of the carry word is a unit.* -/
theorem certificate_widthOne_of_family (β : K → R) (P : Finset K) (k₁ k₂ : K) (b₁ b₂ : Bool)
    (i : ℕ) (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P)
    (hfam : esymmOn (fun k => (β k) ^ 2) P i = 0) :
    esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 2)
      = (-1) ^ (i + 1) * esymmOn (fun k => (β k) ^ 2) P (i + 1) := by
  rw [certificate_widthOne β P k₁ k₂ b₁ b₂ i hk h₁ h₂, hfam, mul_zero, mul_zero, add_zero]

/-- **The width-1 renormalization, both halves in one statement** (item 67a,
`t = 1`).  With the unpaired pair non-degenerate (`α_{u₁} + α_{u₂} ≠ 0`, i.e.
the two points are not antipodal — automatic for distinct cells on `μ_n`):

* the **condition** at `2i+1` upstairs is the condition at `i` downstairs, and
* on it, the **certificate** at `2i+2` upstairs is `±` the certificate at
  `i+1` downstairs.

So the `t = 1` stratum of the rung-2 family at order `n` is the *whole* rung-2
problem at order `n/2`, condition and image together — the recursion the census
telescopes along. -/
theorem widthOne_renormalization [NoZeroDivisors R] [Nontrivial R]
    (β : K → R) (P : Finset K) (k₁ k₂ : K) (b₁ b₂ : Bool) (i : ℕ)
    (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P)
    (hnd : ptOf β (k₁, b₁) + ptOf β (k₂, b₂) ≠ 0) :
    (esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 1) = 0
        ↔ esymmOn (fun k => (β k) ^ 2) P i = 0)
      ∧ (esymmOn (fun k => (β k) ^ 2) P i = 0 →
          esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 2)
            = (-1) ^ (i + 1) * esymmOn (fun k => (β k) ^ 2) P (i + 1)) :=
  ⟨descent_iff β P k₁ k₂ b₁ b₂ i hk h₁ h₂ hnd,
    certificate_widthOne_of_family β P k₁ k₂ b₁ b₂ i hk h₁ h₂⟩

/-- **Abundance, as a theorem.**  Two width-1 configurations sharing a paired
part that solves the level-down condition have **the same certificate**,
whatever the unpaired pair and whichever antipode of each is taken.  This is
item 67a's fibre statement — `fibre(1)_n = 4·C(f,2)·fibre_{n/2}`, the factor
`4·C(f,2)` being exactly the free data quantified over here — and the only
place in the chain where a fibre is *proved* rather than measured. -/
theorem cert_eq_of_family (β : K → R) (P : Finset K) (i : ℕ)
    {k₁ k₂ k₁' k₂' : K} {b₁ b₂ b₁' b₂' : Bool}
    (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P)
    (hk' : k₁' ≠ k₂') (h₁' : k₁' ∉ P) (h₂' : k₂' ∉ P)
    (hfam : esymmOn (fun k => (β k) ^ 2) P i = 0) :
    esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 2)
      = esymmOn (ptOf β) (fullCells P ∪ {(k₁', b₁'), (k₂', b₂')}) (2 * i + 2) := by
  rw [certificate_widthOne_of_family β P k₁ k₂ b₁ b₂ i hk h₁ h₂ hfam,
    certificate_widthOne_of_family β P k₁' k₂' b₁' b₂' i hk' h₁' h₂' hfam]


/-! ### Non-vacuity: two configurations, one certificate

The fibre statement is only interesting if its hypothesis — a paired part that
*solves* the level-down condition — can be met, and over `ℚ` it cannot at
`i = 1` (a sum of squares vanishes only trivially).  Over `𝔽₉₇`, where `−1 = 22²`,
it can: the cells `{0,1}` with `β = (1, 22)` give `e₁(P̄) = 1 + (−1) = 0`.  The
two configurations below differ in *which antipode* the unpaired point takes,
and `cert_eq_of_family` says they carry the **same** certificate — the collision
the census lives on, exhibited. -/

private def βZ : Fin 4 → ZMod 97 := ![1, 22, 3, 5]

private def PZ : Finset (Fin 4) := {0, 1}

example :
    esymmOn (ptOf βZ) (fullCells PZ ∪ {((2 : Fin 4), false), ((3 : Fin 4), false)}) (2 * 1 + 2)
      = esymmOn (ptOf βZ) (fullCells PZ ∪ {((2 : Fin 4), true), ((3 : Fin 4), false)}) (2 * 1 + 2) := by
  have hfam : esymmOn (fun k => (βZ k) ^ 2) PZ 1 = 0 := by
    rw [esymmOn_one_eq_sum, PZ, Finset.sum_insert (by decide), Finset.sum_singleton]
    decide
  exact cert_eq_of_family βZ PZ 1 (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) hfam

end TerminalLean.Chain
