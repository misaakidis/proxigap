/-
# TerminalLean.Chain.Stratum — the carry convolution, and item 68's economical form

**What this file says, in plain mathematics.**  `CHAIN_PAPER` grades a
configuration by its **carry index** `t`: `T = P ⊎ U`, `P` the fully-paired
cells, `U` the unpaired points, `|U| = 2t`.  Item 49's `t ≥ 2` bullet and CHAIN
B62 then say that *one convolution* carries every stratum at once:

```text
    E_T(z) = (Σ_r (−1)^r e_r(πP) z^{2r}) · D_U(z),
    so   e_j(T) = Σ_r w_r(P) · e_{j−2r}(U),      w_r(P) := (−1)^r e_r(πP).
```

`esymmOn_carry` is that identity, in **any commutative ring**, for **any**
carry word — no pair-freeness, no bound on `t`, no prime.  Everything else in
this file is a reading of it:

| paper | statement | Lean |
|---|---|---|
| 49 (`t ≥ 2`), B62 | the convolution: `e_j(T) = Σ_r w_r(P)·e_{j−2r}(U)` | `esymmOn_carry` |
| 49, B62 | **parity separation**: an odd `j` sees only the **odd** `e_i(U)` | `esymmOn_carry_odd` |
| **68** | `cert = w_{(j+1)/2}(P) + ⟨η(U)_{≥2}, w(P)⟩` — the certificate is the level-down certificate **plus** a correction that the carry word's *even* half controls | `esymmOn_carry_succ` |
| 49, 30 | the **band**: only `t+1` window entries enter (`e_i(U) = 0` past `\|U\|`) | `esymmOn_carry_term_eq_zero` |
| 67a (`t = 0`) | the crystal: odd `e_j` vanish, `cert = w_{(j+1)/2}(P)` — *the unconditioned level-down certificate* | `crystal_certificate` |

**Why this is the shape the frontier wants.**  Item 68's "most economical form"
reads

> **family** `⟨ν(U), w(P)⟩ = 0`;  **certificate**
> `cert = e_{(j+1)/2}(πP) + ⟨η(U)_{≥2}, w(P)⟩`,

with `ν`, `η` the carry word's odd and even polyphase halves (`Chain/Polyphase`)
and `w(P)` the level-down window.  `esymmOn_carry_odd` and `esymmOn_carry_succ`
below are exactly those two lines, as theorems: the first is a linear form in
`w(P)` whose coefficients are the odd `e_i(U)`, the second is `w_{(j+1)/2}`
plus a linear form whose coefficients are the even `e_i(U)`, `i ≥ 2`.  What is
*open* is not the algebra but the range of the second form as `w(P)` runs over
the kernel of the first — and this file pins the two objects that question is
about, so nothing in it can be mis-stated later.

**What it recovers.**  At `t = 0` (`U = ∅`) the correction is empty and the
certificate *is* the level-down certificate (`crystal_certificate`, item 67a's
`t = 0` bullet).  At `t = 1` (`|U| = 2`) the correction is one term, the one
the condition annihilates — that is `Chain/WidthOne`, proved there directly;
the two derivations agree, which is a cross-check rather than a duplication.

**The domain model** is `Chain/Carry`'s: `K × Bool`, one cell per `k`, holding
`β k` and `−β k`; `πP = {β_k²}` is the fold, on the half-size domain.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Carry
import TerminalLean.Chain.Symmetry
import TerminalLean.Chain.Polyphase

namespace TerminalLean.Chain

open Finset Polynomial

variable {ι : Type*} [DecidableEq ι] {K : Type*} [DecidableEq K] {R : Type*} [CommRing R]

/-! ### The convolution's engine

(`esymmOn_eq_zero_of_card_lt` and `esymmOn_one_eq_sum` — the band and the leaf
end of the stream — live in `Chain/Esymm` with the other basics.) -/

/-- The coefficient of an *expanded* polynomial times another: only the even
degrees of the first factor survive, so the product is a convolution against
every second coefficient. -/
private theorem coeff_expand_two_mul (G D : R[X]) (j : ℕ) :
    (expand R 2 G * D).coeff j
      = ∑ r ∈ Finset.range (j / 2 + 1), G.coeff r * D.coeff (j - 2 * r) := by
  classical
  have h2 : (0 : ℕ) < 2 := by norm_num
  set s : Finset (ℕ × ℕ) := (Finset.range (j / 2 + 1)).image (fun r => (2 * r, j - 2 * r)) with hs
  have hinj : ∀ x ∈ Finset.range (j / 2 + 1), ∀ y ∈ Finset.range (j / 2 + 1),
      (2 * x, j - 2 * x) = (2 * y, j - 2 * y) → x = y := by
    intro x _ y _ h
    have := congrArg Prod.fst h
    simpa using this
  have hsub : s ⊆ Finset.antidiagonal j := by
    intro x hx
    rw [hs, Finset.mem_image] at hx
    obtain ⟨r, hr, rfl⟩ := hx
    rw [Finset.mem_range] at hr
    rw [Finset.mem_antidiagonal]
    omega
  have hzero : ∀ x ∈ Finset.antidiagonal j, x ∉ s →
      (expand R 2 G).coeff x.1 * D.coeff x.2 = 0 := by
    rintro ⟨a, b⟩ hx hxs
    rw [Finset.mem_antidiagonal] at hx
    have hodd : ¬ (2 ∣ a) := by
      rintro ⟨r, hr⟩
      refine hxs ?_
      rw [hs, Finset.mem_image]
      exact ⟨r, Finset.mem_range.2 (by omega), by simp only [Prod.mk.injEq]; omega⟩
    rw [Polynomial.coeff_expand h2, if_neg hodd, zero_mul]
  rw [Polynomial.coeff_mul, ← Finset.sum_subset hsub hzero, hs, Finset.sum_image hinj]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [Polynomial.coeff_expand_mul' h2]

/-! ### The window and the convolution -/

/-- `w_r(P) = (−1)^r·e_r(πP)` — the **level-down window**, the vector both of
item 68's linear forms are paired against.  (The signs are the ones the fold
puts there: a full cell contributes `1 − β_k²y`.) -/
def levelDownWindow (β : K → R) (P : Finset K) (r : ℕ) : R :=
  (-1) ^ r * esymmOn (fun k => (β k) ^ 2) P r

/-- `E_T(z) = G(z²)·D_U(z)` for `T = P ⊎ U` — B13's factorization with the
unpaired part kept general (`Chain/Carry.gen_fullCells` is the `U = ∅` case). -/
theorem gen_carry (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) :
    gen (ptOf β) (fullCells P ∪ U)
      = expand R 2 (gen (fun k => -(β k) ^ 2) P) * gen (ptOf β) U := by
  rw [gen, Finset.prod_union hdisj, ← gen, ← gen, gen_fullCells]

/-- **The carry convolution** (paper 49, CHAIN B62).  For `T = P ⊎ U`:

`e_j(T) = Σ_{r ≤ j/2} w_r(P)·e_{j−2r}(U)`.

Any commutative ring, any carry word — no pair-freeness, no bound on `t`.
*Mechanism: B13's factorization (a full cell is even) read at one coefficient.* -/
theorem esymmOn_carry (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (j : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) j
      = ∑ r ∈ Finset.range (j / 2 + 1),
          levelDownWindow β P r * esymmOn (ptOf β) U (j - 2 * r) := by
  rw [← coeff_gen, gen_carry β P U hdisj, coeff_expand_two_mul]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [coeff_gen, coeff_gen, levelDownWindow]
  congr 1
  have hfun : (fun k => -(β k) ^ 2) = (fun k => (-1 : R) * (β k) ^ 2) := by
    funext k; ring
  rw [hfun, esymmOn_smul]

omit [DecidableEq K] in
/-- **The band** (paper 30, 49).  A term of the convolution vanishes as soon as
its `U`-index exceeds `|U|`, so at grading `t` the condition is a linear
relation on **at most `t+1` consecutive** window entries — CHAIN's "*exactly `t`
terms, since the paired part carries only even `z`-degrees*". -/
theorem esymmOn_carry_term_eq_zero (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    {j r : ℕ} (h : U.card < j - 2 * r) :
    levelDownWindow β P r * esymmOn (ptOf β) U (j - 2 * r) = 0 := by
  rw [esymmOn_eq_zero_of_card_lt _ h, mul_zero]

/-! ### Item 68's two forms

At an **odd** pencil `j = 2i+1` the convolution's `U`-indices are all odd and
those of the next coefficient all even: *parity separation*, CHAIN B62.  The
two statements below are item 68's `⟨ν(U), w(P)⟩ = 0` and
`cert = e_{(j+1)/2}(πP) + ⟨η(U)_{≥2}, w(P)⟩`, literally. -/

/-- **The family condition at an odd pencil** — item 68's `⟨ν(U), w(P)⟩`.
Every `U`-index appearing is **odd**: the condition reads only the carry word's
odd half. -/
theorem esymmOn_carry_odd (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 1)
      = ∑ r ∈ Finset.range (i + 1),
          levelDownWindow β P r * esymmOn (ptOf β) U (2 * (i - r) + 1) := by
  rw [esymmOn_carry β P U hdisj (2 * i + 1), show (2 * i + 1) / 2 + 1 = i + 1 by omega]
  refine Finset.sum_congr rfl fun r hr => ?_
  rw [Finset.mem_range] at hr
  congr 2
  omega

/-- **The certificate at the next index** — item 68's
`cert = e_{(j+1)/2}(πP) + ⟨η(U)_{≥2}, w(P)⟩`.

The leading term is the **level-down certificate** (it is the `e_0(U) = 1`
term, present for every carry word); the correction's `U`-indices are all
**even and `≥ 2`**, i.e. it is a linear form in the carry word's *even* half
with the constant term removed.  At `t = 0` the correction is empty
(`crystal_certificate`); at `t = 1` it is the single term the family condition
annihilates (`Chain/WidthOne`); for `t ≥ 2` its range is the chain's one open
question. -/
theorem esymmOn_carry_succ (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 2)
      = levelDownWindow β P (i + 1)
        + ∑ r ∈ Finset.range (i + 1),
            levelDownWindow β P r * esymmOn (ptOf β) U (2 * (i - r) + 2) := by
  rw [esymmOn_carry β P U hdisj (2 * i + 2), show (2 * i + 2) / 2 + 1 = (i + 1) + 1 by omega,
    Finset.sum_range_succ]
  rw [show 2 * i + 2 - 2 * (i + 1) = 0 by omega, esymmOn_zero, mul_one, add_comm]
  congr 1
  refine Finset.sum_congr rfl fun r hr => ?_
  rw [Finset.mem_range] at hr
  congr 2
  omega

/-! ### The coefficients *are* `ν(U)` and `η(U)`

Item 68 writes its two forms against the carry word's polyphase halves.  This
section proves that the coefficient vectors above are exactly those halves — so
the identification is a theorem, not a reading. -/

omit [DecidableEq K] in
/-- The odd `e_i(U)` are the coefficients of `ν(U) = oddHalf D_U`. -/
theorem esymmOn_odd_eq_oddHalf_coeff (α : ι → R) (U : Finset ι) (k : ℕ) :
    esymmOn α U (2 * k + 1) = (oddHalf (gen α U)).coeff k :=
  (coeff_oddHalf_gen α U k).symm

omit [DecidableEq K] in
/-- The even `e_i(U)` are the coefficients of `η(U) = evenHalf D_U`. -/
theorem esymmOn_even_eq_evenHalf_coeff (α : ι → R) (U : Finset ι) (k : ℕ) :
    esymmOn α U (2 * k) = (evenHalf (gen α U)).coeff k :=
  (coeff_evenHalf_gen α U k).symm

/-- **Item 68's family form, against `ν(U)`.**  `⟨ν(U), w(P)⟩ = 0` is the
family condition, with `ν` the carry word's *odd* polyphase half. -/
theorem esymmOn_carry_odd_nu (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 1)
      = ∑ r ∈ Finset.range (i + 1),
          levelDownWindow β P r * (oddHalf (gen (ptOf β) U)).coeff (i - r) := by
  rw [esymmOn_carry_odd β P U hdisj i]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [esymmOn_odd_eq_oddHalf_coeff]

/-- **Item 68's certificate form, against `η(U)`.**
`cert = w_{(j+1)/2}(P) + ⟨η(U)_{≥2}, w(P)⟩`, with `η` the carry word's *even*
polyphase half — and the correction indeed reads `η` only from its **second**
coefficient on (`i − r + 1 ≥ 1`), which is the paper's `η(U)_{≥2}`. -/
theorem esymmOn_carry_succ_eta (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 2)
      = levelDownWindow β P (i + 1)
        + ∑ r ∈ Finset.range (i + 1),
            levelDownWindow β P r * (evenHalf (gen (ptOf β) U)).coeff (i - r + 1) := by
  rw [esymmOn_carry_succ β P U hdisj i]
  congr 1
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [show 2 * (i - r) + 2 = 2 * (i - r + 1) by omega, esymmOn_even_eq_evenHalf_coeff]

/-! ### The two ends -/

/-- **The crystal's certificate** (paper 67a, `t = 0`).  A cell-closed
configuration has `U = ∅`, so the correction is empty and

`cert = e_{2i+2}(P) = w_{i+1}(P) = (−1)^{i+1}e_{i+1}(πP)`

— *the unconditioned level-down certificate*, which is why the `t = 0` image is
the whole level-down image (CHAIN's `4, 20, 2004` at `n = 8, 16, 32`). -/
theorem crystal_certificate (β : K → R) (P : Finset K) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P) (2 * i + 2) = levelDownWindow β P (i + 1) := by
  rw [esymmOn_fullCells, if_pos (by omega : 2 ∣ 2 * i + 2), show (2 * i + 2) / 2 = i + 1 by omega,
    levelDownWindow]

/-- **The crystal is in every odd family** (B15, in this file's language): with
`U = ∅` every odd coefficient of `E_T` vanishes, so the condition is satisfied
with nothing to check. -/
theorem crystal_family (β : K → R) (P : Finset K) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P) (2 * i + 1) = 0 := by
  rw [esymmOn_fullCells, if_neg (by omega : ¬ (2 ∣ 2 * i + 1))]


/-! ### Cross-check: the convolution reproduces `Chain/WidthOne`

The example below is `Chain/WidthOne.certificate_widthOne`'s statement, derived
here from `esymmOn_carry_succ` instead — the band kills every term but one, and
the survivor is `e_2(U) = α_{u₁}α_{u₂}`.  Two independent derivations of the
same identity: the file's claim that they agree is checked, not asserted. -/

example (β : K → R) (P : Finset K) (k₁ k₂ : K) (b₁ b₂ : Bool) (i : ℕ)
    (hk : k₁ ≠ k₂) (h₁ : k₁ ∉ P) (h₂ : k₂ ∉ P) :
    esymmOn (ptOf β) (fullCells P ∪ {(k₁, b₁), (k₂, b₂)}) (2 * i + 2)
      = (-1) ^ (i + 1) * esymmOn (fun k => (β k) ^ 2) P (i + 1)
        + (ptOf β (k₁, b₁) * ptOf β (k₂, b₂)) * ((-1) ^ i * esymmOn (fun k => (β k) ^ 2) P i) := by
  classical
  have hne : (k₁, b₁) ≠ (k₂, b₂) := fun h => hk (congrArg Prod.fst h)
  have hdisj : Disjoint (fullCells P) ({(k₁, b₁), (k₂, b₂)} : Finset (K × Bool)) := by
    refine Finset.disjoint_right.2 fun x hx hxP => ?_
    rw [Finset.mem_insert, Finset.mem_singleton] at hx
    rw [fullCells, Finset.mem_product] at hxP
    rcases hx with rfl | rfl
    · exact h₁ hxP.1
    · exact h₂ hxP.1
  -- the carry word has two points, so `e_1 = α₁ + α₂`, `e_2 = α₁α₂`, and `e_i = 0` past that
  have hcard : ({(k₁, b₁), (k₂, b₂)} : Finset (K × Bool)).card = 2 := by
    rw [Finset.card_insert_of_notMem (by simpa using hne), Finset.card_singleton]
  have htwo : esymmOn (ptOf β) ({(k₁, b₁), (k₂, b₂)} : Finset (K × Bool)) 2
      = ptOf β (k₁, b₁) * ptOf β (k₂, b₂) := by
    rw [show (2 : ℕ) = 1 + 1 from rfl,
      esymmOn_insert (by simpa using hne) 1,
      esymmOn_eq_zero_of_card_lt _ (by simp),
      esymmOn_one_eq_sum, Finset.sum_singleton, zero_add]
  rw [esymmOn_carry_succ β P _ hdisj i, Finset.sum_range_succ, levelDownWindow, levelDownWindow]
  -- every term below `r = i` has `U`-index `≥ 4 > 2 = |U|`
  have hvanish : ∀ r ∈ Finset.range i,
      levelDownWindow β P r
        * esymmOn (ptOf β) ({(k₁, b₁), (k₂, b₂)} : Finset (K × Bool)) (2 * (i - r) + 2) = 0 := by
    intro r hr
    rw [Finset.mem_range] at hr
    rw [esymmOn_eq_zero_of_card_lt _ (by rw [hcard]; omega), mul_zero]
  rw [Finset.sum_eq_zero hvanish, zero_add, show 2 * (i - i) + 2 = 2 by omega, htwo]
  ring

end TerminalLean.Chain
