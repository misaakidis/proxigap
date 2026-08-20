/-
# TerminalLean.Chain.Carry — B13 and B17: the carry grading and the descent

**What this file says, in plain mathematics.**  CHAIN B13 splits a
configuration by its **carry grade**: `T = P ⊎ U`, `P` the fully-paired cells,
`U` the unpaired points, `t := |U|/2`.  The generating function then factors,

```text
    E_T(z) = G(z²)·D(z),   G(y) = ∏_{c ∈ P}(1 − α_c² y),   D(z) = ∏_{u ∈ U}(1 + α_u z),
```

because a *full* cell contributes `(1 + αz)(1 − αz) = 1 − α²z²` — only even
powers of `z`.  **The unpaired part is the entire support of the condition**
(B14), and at `t = 1` that gives CHAIN B17, the **descent**:

> for `t = 1` and odd `j`,   `e_j(T) = 0  ⟺  e_{(j−1)/2}(P̄) = 0`  on `μ_{n/2}`,

*the same problem one level down* — which is what makes the fold tower, and
whose fixed point `a′ − 2 = (a − 2)/2` derives the answer point (B18).

**The domain model.**  A smooth domain is `h` antipodal **cells**, each holding
a point and its negative.  That is modelled here as `K × Bool` — cell `k`
carries `β k` at `false` and `−β k` at `true` — which makes "paired",
"unpaired" and "one level down" literal rather than encoded.  `P̄` is then the
set of *squares* `β k ²`, living on the half-size domain, exactly as `x ↦ x²`
is the fold (B4).

**Why B17's non-degeneracy hypothesis is the whole content.**  The descent
needs `α_{u₁} + α_{u₂} ≠ 0`: CHAIN's "*vanishing would force `u₂ = u₁+h`, i.e.
a full cell*".  Here that is `hβ` — distinct cells have `β k₁ ≠ ±β k₂` — which
on `μ_n` is just injectivity of the cell labelling.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Esymm
import Mathlib.Algebra.Polynomial.Expand

namespace TerminalLean.Chain

open Finset Polynomial

variable {K : Type*} [DecidableEq K] {R : Type*} [CommRing R]

/-! ### The domain as cells -/

/-- The point at `(k, b)`: cell `k`'s representative `β k`, or its antipode. -/
def ptOf (β : K → R) : K × Bool → R := fun p => if p.2 then -β p.1 else β p.1

omit [DecidableEq K] in
@[simp] theorem ptOf_false (β : K → R) (k : K) : ptOf β (k, false) = β k := rfl
omit [DecidableEq K] in
@[simp] theorem ptOf_true (β : K → R) (k : K) : ptOf β (k, true) = -β k := rfl

/-- The fully-paired part: every cell of `P`, both of its points.  CHAIN's `P`. -/
def fullCells (P : Finset K) : Finset (K × Bool) := P ×ˢ (Finset.univ : Finset Bool)

omit [DecidableEq K] in
theorem card_fullCells (P : Finset K) : (fullCells P).card = 2 * P.card := by
  rw [fullCells, Finset.card_product]
  simp [Nat.mul_comm]

/-! ### B13 — the carry factorization -/

omit [DecidableEq K] in
/-- **B13.**  A full cell contributes only even powers: `E_P(z) = G(z²)` with
`G(y) = ∏_{k ∈ P}(1 − β_k² y)`.  In Lean, `Polynomial.expand R 2` *is* the
substitution `y ↦ z²`. -/
theorem gen_fullCells (β : K → R) (P : Finset K) :
    gen (ptOf β) (fullCells P) = Polynomial.expand R 2 (gen (fun k => -(β k) ^ 2) P) := by
  classical
  rw [fullCells, gen, Finset.prod_product, gen, map_prod]
  refine Finset.prod_congr rfl fun k _ => ?_
  rw [Fintype.prod_bool]
  simp only [ptOf_false, ptOf_true, map_add, map_one, map_mul, Polynomial.expand_C,
    Polynomial.expand_X, map_neg, map_pow]
  ring

/-- **B13, coefficient form.**  On the fully-paired part every *odd* `e_j`
vanishes and every even one is a symmetric function *one level down*:

`e_{2i}(P) = (−1)^i · e_i(P̄)`,  `e_{2i+1}(P) = 0`,  where `P̄ = {β_k²}`.

(The odd half is B15 again; the even half is what the descent consumes.) -/
theorem esymmOn_fullCells (β : K → R) (P : Finset K) (j : ℕ) :
    esymmOn (ptOf β) (fullCells P) j =
      if 2 ∣ j then (-1) ^ (j / 2) * esymmOn (fun k => (β k) ^ 2) P (j / 2) else 0 := by
  classical
  rw [← coeff_gen, gen_fullCells, Polynomial.coeff_expand (by norm_num)]
  by_cases h : 2 ∣ j
  · rw [if_pos h, if_pos h, coeff_gen]
    -- `e_i(−γ) = (−1)^i e_i(γ)`
    rw [esymmOn, esymmOn, Finset.mul_sum]
    refine Finset.sum_congr rfl fun W hW => ?_
    obtain ⟨-, hcard⟩ := Finset.mem_powersetCard.1 hW
    have hstep : ∀ k ∈ W, -(β k) ^ 2 = (-1) * (β k) ^ 2 := fun k _ => by ring
    rw [Finset.prod_congr rfl hstep, Finset.prod_mul_distrib, Finset.prod_const, hcard]
  · rw [if_neg h, if_neg h]

/-! ### B17 — the descent -/

/-- **B17 · the descent.**  Let `T = P ⊎ U` have carry grade `t = 1`: the
paired cells `P`, and exactly two unpaired points `u₁ ≠ u₂` sitting in
*different* cells (`k₁ ≠ k₂`, which is what "unpaired" means).  Then at every
**odd** index `j = 2i+1`,

`e_j(T) = (α_{u₁} + α_{u₂}) · (−1)^i · e_i(P̄)`,

and since the bracket is nonzero (B17's non-degeneracy — two points in
different cells cannot be antipodal),

> `e_j(T) = 0  ⟺  e_i(P̄) = 0`  —  **the same problem one level down.**

This is the mechanism behind the fold tower and, through its fixed point
`a′ − 2 = (a − 2)/2`, behind the answer point itself (B18). -/
theorem descent (β : K → R) (P : Finset K) (k₁ k₂ : K) (b₁ b₂ : Bool) (i : ℕ)
    (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P) :
    esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 1)
      = (ptOf β (k₁, b₁) + ptOf β (k₂, b₂)) * ((-1) ^ i * esymmOn (fun k => (β k) ^ 2) P i) := by
  classical
  set A : R[X] := gen (ptOf β) (fullCells P) with hA
  set e₁ : R := ptOf β (k₁, b₁) + ptOf β (k₂, b₂) with he₁
  set e₂ : R := ptOf β (k₁, b₁) * ptOf β (k₂, b₂) with he₂
  -- The two unpaired points are distinct and outside the paired part.
  have hne : (k₁, b₁) ≠ (k₂, b₂) := fun h => hk (congrArg Prod.fst h)
  have hdisj : Disjoint (fullCells P) ({(k₁, b₁), (k₂, b₂)} : Finset (K × Bool)) := by
    refine Finset.disjoint_right.2 fun x hx hxP => ?_
    rw [Finset.mem_insert, Finset.mem_singleton] at hx
    rw [fullCells, Finset.mem_product] at hxP
    rcases hx with rfl | rfl
    · exact h₁ hxP.1
    · exact h₂ hxP.1
  -- `E_T = A · (1 + e₁z + e₂z²)`.
  have hgen : gen (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)})
      = A * (1 + C e₁ * Polynomial.X + C e₂ * Polynomial.X ^ 2) := by
    rw [gen, Finset.prod_union hdisj, ← gen, ← hA, Finset.prod_insert (by simpa using hne),
      Finset.prod_singleton, he₁, he₂]
    simp only [map_add, map_mul]
    ring
  rw [← coeff_gen, hgen]
  -- Read off the coefficient at the odd index `2i+1`.
  have hsplit : (A * (1 + C e₁ * Polynomial.X + C e₂ * Polynomial.X ^ 2)).coeff (2 * i + 1)
      = A.coeff (2 * i + 1) + e₁ * (A * Polynomial.X).coeff (2 * i + 1)
        + e₂ * (A * Polynomial.X ^ 2).coeff (2 * i + 1) := by
    rw [mul_add, mul_add, Polynomial.coeff_add, Polynomial.coeff_add, mul_one]
    congr 1
    · congr 1
      rw [show A * (C e₁ * Polynomial.X) = C e₁ * (A * Polynomial.X) by ring,
        Polynomial.coeff_C_mul]
    · rw [show A * (C e₂ * Polynomial.X ^ 2) = C e₂ * (A * Polynomial.X ^ 2) by ring,
        Polynomial.coeff_C_mul]
  rw [hsplit, Polynomial.coeff_mul_X_pow' A 2 (2 * i + 1),
    show A * Polynomial.X = A * Polynomial.X ^ 1 by rw [pow_one],
    Polynomial.coeff_mul_X_pow' A 1 (2 * i + 1), hA]
  simp only [coeff_gen, esymmOn_fullCells]
  -- The odd coefficients of the paired part vanish; the even one descends.
  rw [if_neg (by omega : ¬ (2 ∣ 2 * i + 1)), if_pos (by omega : (1 : ℕ) ≤ 2 * i + 1)]
  by_cases hi : 2 ≤ 2 * i + 1
  · rw [if_pos hi, if_pos (by omega : 2 ∣ 2 * i + 1 - 1),
      if_neg (by omega : ¬ (2 ∣ 2 * i + 1 - 2)), show (2 * i + 1 - 1) / 2 = i by omega]
    ring
  · -- `i = 0`: the `z²` term cannot reach degree 1 at all.
    have hi0 : i = 0 := by omega
    subst hi0
    rw [if_neg hi, if_pos (by norm_num : (2 : ℕ) ∣ 2 * 0 + 1 - 1)]
    norm_num

/-- **B17 as the equivalence CHAIN states.**  With the non-degeneracy of the
unpaired pair (`α_{u₁} + α_{u₂} ≠ 0` — two points in different cells are not
antipodal), the descent is an *iff*: the `t = 1` stratum of the index-`2i+1`
family is a copy of the index-`i` family one level down. -/
theorem descent_iff (β : K → R) (P : Finset K) (k₁ k₂ : K) (b₁ b₂ : Bool) (i : ℕ)
    (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P)
    (hnd : ptOf β (k₁, b₁) + ptOf β (k₂, b₂) ≠ 0) [NoZeroDivisors R] [Nontrivial R] :
    esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 1) = 0
      ↔ esymmOn (fun k => (β k) ^ 2) P i = 0 := by
  rw [descent β P k₁ k₂ b₁ b₂ i hk h₁ h₂, mul_eq_zero, mul_eq_zero]
  constructor
  · rintro (h | h | h)
    · exact absurd h hnd
    · exact absurd h (pow_ne_zero _ (neg_ne_zero.2 one_ne_zero))
    · exact h
  · intro h; exact Or.inr (Or.inr h)

/-! ### The `Ξ₁` recursion — the statement that should replace B20

CHAIN B20 asserts `log₂(Ξ₁/Ξ₀) = −(n/4)H(ρ) + 2log₂(ρn) − ½`, i.e. that the
descent stratum is *exponentially thinner* than the antipodal one.  A peer
session measured that this is **false as stated** — `n = 16` gives `2^{+2.10}`
against the formula's `2^{+1.50}`, `n = 32` gives `2^{+2.63}` against `2^{−0.50}`:
wrong sign, error growing — because B20 substitutes the crystal for the
sub-family, which is family-level K2, dead since R436.

What survives, and what the descent above actually gives, is a **recursion**:
a `t = 1` configuration is a sub-configuration one level down, plus a choice of
two unoccupied cells to break, plus a sign in each.  `XiOneRecursion` states it.
`descent_iff` is its *algebraic* half — proved above.  The remaining half is the
counting bijection

> `T ↦ (P, {k₁, k₂}, b₁, b₂)`,

which is `[O]` here.  Verified numerically at `n = 16`, `κ = 8`, `a = 2`,
`m = 6`, `j = 3`: `Ξ₁ = 240 = 4 · C(6,2) · 4` with sub-family `|ℱ^{(8)}_1| = 4`. -/

variable [Fintype K]

/-- The cells at which `T` holds exactly one of the cell's two points — CHAIN's
unpaired set `U`, whose size is `2t`. -/
def unpairedCells (T : Finset (K × Bool)) : Finset K :=
  Finset.univ.filter fun k => (T.filter fun p => p.1 = k).card = 1

/-- `Ξ_t` at carry grade `t = 1`: the size-`m` solutions of `e_j = 0` with
exactly two unpaired cells. -/
noncomputable def XiOne [DecidableEq R] (β : K → R) (m j : ℕ) : ℕ :=
  ((Finset.univ.powersetCard m : Finset (Finset (K × Bool))).filter
    fun T => esymmOn (ptOf β) T j = 0 ∧ (unpairedCells T).card = 2).card

/-- The family one level down, on the half-size domain `P̄ = {β_k²}`. -/
noncomputable def subFamily [DecidableEq R] (β : K → R) (r i : ℕ) : ℕ :=
  (((Finset.univ : Finset K).powersetCard r).filter
    fun P => esymmOn (fun k => (β k) ^ 2) P i = 0).card

/-- **The `Ξ₁` recursion** (open here; `descent_iff` is its algebraic half).
Writing `m = 2r + 2` and `j = 2i + 1`:

`Ξ₁ = |ℱ^{(n/2)}_i| · C(h − r, 2) · 4`,

the three factors being: the sub-configuration one level down, the choice of the
two cells broken by the carry, and the sign in each. -/
def XiOneRecursion [DecidableEq R] (β : K → R) (r i : ℕ) : Prop :=
  XiOne β (2 * r + 2) (2 * i + 1)
    = subFamily β r i * Nat.choose (Fintype.card K - r) 2 * 4

end TerminalLean.Chain
