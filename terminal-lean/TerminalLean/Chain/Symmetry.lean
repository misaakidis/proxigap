/-
# TerminalLean.Chain.Symmetry — grain, reciprocity, and the rigidity of solutions

**What this file says, in plain mathematics.**  Three items of `CHAIN_PAPER`
that are *one mechanism each*, in the sense of method rule R6, and that the
library did not yet have:

| paper | CHAIN | statement | mechanism |
|---|---|---|---|
| **27** | B7 | **grain**: `e_j(ζT) = ζ^j e_j(T)`, so `cert(ζT) = ζ^{j+a−1}cert(T)` | **equivariance** (rotation) |
| **28** | B8 | **reciprocity**: `e_{m−j}(T) = e_m(T)·e_j(T^{−1})`, so `\|ℱ_j\| = \|ℱ_{m−j}\|` | **complementation** |
| **53** | B25′ | **rigidity**: a point is movable iff its deletion kills *two* consecutive `e`'s | **the move** |

**Why they matter to the chain.**  Grain is the source of the `g = gcd(j+1,n)`
factor in item 67's exact safety identity `\|Bad\| = \|ℱ_j\|/(g·μ)`: the
certificate is *equivariant*, so the bad set is a union of `μ_{n/g}`-cosets and
the fibre of `cert` is at least the rotation orbit.  Reciprocity is the
symmetry of the pencil ladder about `m/2` — it is what makes the *middle*
pencil the root certificate (item 55) and what closes the horizon end's two
extreme indices in item 49b.  Rigidity is item 53's "**solutions are
isolated**": a solution cannot be deformed one point at a time unless it is
already a solution of the next problem down the index.

**How each is proved here.**

*Grain* is one line: rotating every point by `ζ` multiplies each `j`-fold
product by `ζ^j`.  Its operative corollary is stated as it is used: if
`ζ^d = 1` then `e_d` is **invariant**, so the certificate at index `d` is
constant along the subgroup `μ_d ∩ μ_n` — the coset structure of the bad set.

*Reciprocity* is the complementation bijection `W ↦ T ∖ W` on `j`-subsets,
combined with `∏_{c∈W}α_c^{-1}·∏_{c∈T}α_c = ∏_{c∈T∖W}α_c`.  No field structure
is needed beyond invertibility of the points, which on `μ_n` is free.

*Rigidity* is Pascal (`esymmOn_insert`) read as a function of one point's
value: `e_{i+1}(T) = e_{i+1}(T∖c) + α_c·e_i(T∖c)` is **affine in `α_c`**, so it
vanishes for *every* value of that point exactly when both coefficients vanish.
"Movable anywhere" is therefore two consecutive vanishings one point smaller —
which is why `r` movable points force `r` consecutive lower defects, and why
there are at most `j−1` of them.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Esymm

namespace TerminalLean.Chain

open Finset Polynomial

variable {ι : Type*} [DecidableEq ι] {R : Type*} [CommRing R]

/-! ### Item 27 · grain — the rotation is equivariance -/

omit [DecidableEq ι] in
/-- **Grain (paper 27, CHAIN B7).**  Rotating the configuration by `ζ`
multiplies the `j`-th symmetric function by `ζ^j`:

`e_j(ζT) = ζ^j · e_j(T)`.

*Mechanism: equivariance* — every `j`-fold product picks up exactly `j` copies
of `ζ`.  Field-free, domain-free. -/
theorem esymmOn_smul (ζ : R) (α : ι → R) (T : Finset ι) (j : ℕ) :
    esymmOn (fun c => ζ * α c) T j = ζ ^ j * esymmOn α T j := by
  rw [esymmOn, esymmOn, Finset.mul_sum]
  refine Finset.sum_congr rfl fun W hW => ?_
  obtain ⟨-, hcard⟩ := Finset.mem_powersetCard.1 hW
  rw [Finset.prod_mul_distrib, Finset.prod_const, hcard]

omit [DecidableEq ι] in
/-- **The family is rotation-invariant.**  For a unit `ζ`, `T` solves the
family condition at `j` iff `ζT` does — the group `μ_n` acts on every family
(item 51's class equation is this action's orbit count). -/
theorem esymmOn_smul_eq_zero_iff {ζ : R} (hζ : IsUnit ζ) (α : ι → R) (T : Finset ι) (j : ℕ) :
    esymmOn (fun c => ζ * α c) T j = 0 ↔ esymmOn α T j = 0 := by
  rw [esymmOn_smul]
  exact (hζ.pow j).mul_right_eq_zero

omit [DecidableEq ι] in
/-- **The grain of the certificate (paper 27's operative half).**  If
`ζ^d = 1` then `e_d` — the certificate at a rung whose certificate index is `d`
— is **unchanged** by the rotation.  So the bad set is a union of cosets of
`{ζ : ζ^d = 1}`; on `μ_n` with `d = j+a−1` that subgroup is `μ_g`,
`g = gcd(d, n)`, which is item 67's fibre factor `g`. -/
theorem esymmOn_smul_of_pow_eq_one {ζ : R} {d : ℕ} (hζ : ζ ^ d = 1) (α : ι → R) (T : Finset ι) :
    esymmOn (fun c => ζ * α c) T d = esymmOn α T d := by
  rw [esymmOn_smul, hζ, one_mul]

/-! ### Item 28 · reciprocity — complementation

`e_{m−j}(T) = e_m(T)·e_j(T^{−1})`: the top and bottom of the pencil ladder are
the same problem, read through the inverse configuration.  Since `e_m(T)` is a
unit (a product of domain points), inversion is a **bijection**
`ℱ_j → ℱ_{m−j}`, whence `|ℱ_j| = |ℱ_{m−j}|` — field-free. -/

/-- **Reciprocity (paper 28, CHAIN B8).**  With `α` invertible on `T` and
`|T| = m`:  `e_m(T)·e_j(T^{−1}) = e_{m−j}(T)`, where `e_m(T) = ∏_{c∈T}α_c`.

*Mechanism: complementation* — the bijection `W ↦ T ∖ W` on `j`-subsets. -/
theorem esymmOn_inv (α : ι → R) (T : Finset ι) (hα : ∀ c ∈ T, IsUnit (α c)) {j : ℕ}
    (hj : j ≤ T.card) :
    (∏ c ∈ T, α c) * esymmOn (fun c => Ring.inverse (α c)) T j = esymmOn α T (T.card - j) := by
  classical
  rw [esymmOn, esymmOn, Finset.mul_sum]
  refine Finset.sum_nbij' (fun W => T \ W) (fun V => T \ V) ?_ ?_ ?_ ?_ ?_
  · -- complements of `j`-subsets are `(m−j)`-subsets
    intro W hW
    obtain ⟨hWT, hcard⟩ := Finset.mem_powersetCard.1 hW
    exact Finset.mem_powersetCard.2
      ⟨Finset.sdiff_subset, by rw [Finset.card_sdiff_of_subset hWT, hcard]⟩
  · -- and back
    intro V hV
    obtain ⟨hVT, hcard⟩ := Finset.mem_powersetCard.1 hV
    refine Finset.mem_powersetCard.2 ⟨Finset.sdiff_subset, ?_⟩
    rw [Finset.card_sdiff_of_subset hVT, hcard]
    omega
  · intro W hW
    exact Finset.sdiff_sdiff_eq_self (Finset.mem_powersetCard.1 hW).1
  · intro V hV
    exact Finset.sdiff_sdiff_eq_self (Finset.mem_powersetCard.1 hV).1
  · -- the term-by-term identity: `(∏_T α)·∏_W α⁻¹ = ∏_{T∖W} α`
    intro W hW
    obtain ⟨hWT, -⟩ := Finset.mem_powersetCard.1 hW
    rw [← Finset.prod_sdiff hWT, mul_assoc, ← Finset.prod_mul_distrib]
    have h1 : ∀ c ∈ W, α c * Ring.inverse (α c) = 1 := fun c hc =>
      Ring.mul_inverse_cancel _ (hα c (hWT hc))
    rw [Finset.prod_congr rfl h1, Finset.prod_const_one, mul_one]

omit [DecidableEq ι] in
/-- **Inversion is a bijection of families** (paper 28's counting form).  With
the points invertible, `T` solves the condition at `m−j` iff `T^{−1}` solves it
at `j`: `|ℱ_j| = |ℱ_{m−j}|`, the ladder's reflection about `m/2`. -/
theorem esymmOn_inv_eq_zero_iff (α : ι → R) (T : Finset ι) (hα : ∀ c ∈ T, IsUnit (α c)) {j : ℕ}
    (hj : j ≤ T.card) :
    esymmOn (fun c => Ring.inverse (α c)) T j = 0 ↔ esymmOn α T (T.card - j) = 0 := by
  classical
  have hunit : IsUnit (∏ c ∈ T, α c) := IsUnit.prod_iff.2 hα
  rw [← esymmOn_inv α T hα hj]
  exact hunit.mul_right_eq_zero.symm

/-! ### Item 53 · rigidity — a solution cannot be deformed

`e_{i+1}` is an **affine function of any one point's value**: moving the point
`c` to a new value `β` gives `e_{i+1}(T∖c) + β·e_i(T∖c)`.  So `c` may be moved
*anywhere* without leaving the family exactly when both deleted invariants
vanish, and a family member with `r` movable points has `r` consecutive lower
defects — item 53's "at most `j−1` movable points", and its conclusion that
**solutions are isolated**. -/

/-- Moving one point: `e_{i+1}` as an affine function of the moved point's
value.  (`Function.update α c β` is the configuration with `c` sent to `β`.) -/
theorem esymmOn_update (α : ι → R) (T : Finset ι) {c : ι} (hc : c ∈ T) (β : R) (i : ℕ) :
    esymmOn (Function.update α c β) T (i + 1)
      = esymmOn α (T.erase c) (i + 1) + β * esymmOn α (T.erase c) i := by
  classical
  have hnot : c ∉ T.erase c := Finset.notMem_erase c T
  -- off `c` the updated configuration is the old one
  have hoff : ∀ d ∈ T.erase c, Function.update α c β d = α d := fun d hd =>
    Function.update_of_ne (Finset.ne_of_mem_erase hd) _ _
  have key : esymmOn (Function.update α c β) (insert c (T.erase c)) (i + 1)
      = esymmOn α (T.erase c) (i + 1) + β * esymmOn α (T.erase c) i := by
    rw [esymmOn_insert hnot, Function.update_self, esymmOn_congr hoff (i + 1),
      esymmOn_congr hoff i]
  rwa [Finset.insert_erase hc] at key

/-- **Rigidity (paper 53, CHAIN B25′).**  A point `c` of a configuration is
**movable** — the family condition at `i+1` survives *every* value of that
point — exactly when deleting it kills two consecutive invariants:

`(∀ β, e_{i+1}(T with c ↦ β) = 0) ⟺ e_{i+1}(T∖c) = 0 ∧ e_i(T∖c) = 0`.

*Mechanism: the move.*  Any commutative ring; no domain, no field. -/
theorem movable_iff (α : ι → R) (T : Finset ι) {c : ι} (hc : c ∈ T) (i : ℕ) :
    (∀ β : R, esymmOn (Function.update α c β) T (i + 1) = 0) ↔
      (esymmOn α (T.erase c) (i + 1) = 0 ∧ esymmOn α (T.erase c) i = 0) := by
  constructor
  · intro h
    -- `β = 0` reads the constant term, `β = 1` then reads the linear one
    have h0 := h 0
    rw [esymmOn_update α T hc 0 i, zero_mul, add_zero] at h0
    have h1 := h 1
    rw [esymmOn_update α T hc 1 i, one_mul, h0, zero_add] at h1
    exact ⟨h0, h1⟩
  · rintro ⟨h0, h1⟩ β
    rw [esymmOn_update α T hc β i, h0, h1, mul_zero, add_zero]

/-- **A movable point costs one index.**  If `c` is movable in a solution at
`i+1`, then the *deleted* configuration solves the problem at both `i+1` and
`i` — one index down, one point smaller.  Iterating is item 53's bound on the
number of movable points, and the reason a solution is isolated. -/
theorem movable_descends (α : ι → R) (T : Finset ι) {c : ι} (hc : c ∈ T) (i : ℕ)
    (h : ∀ β : R, esymmOn (Function.update α c β) T (i + 1) = 0) :
    esymmOn α (T.erase c) i = 0 ∧ esymmOn α (T.erase c) (i + 1) = 0 :=
  ((movable_iff α T hc i).1 h).symm

end TerminalLean.Chain
