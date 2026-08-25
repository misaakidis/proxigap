/-
# TerminalLean.Chain.Polyphase — the carry word's two halves, and the Pell identity

**What this file says, in plain mathematics.**  `CHAIN_PAPER` items 49a/49c, 56
and 48b″ (`CHAIN.md` B61, B62, B81) all speak about **one** object: a carry word
`U` (a pair-free set of domain points), its generating polynomial

```text
    D_U(z) = ∏_{u ∈ U} (1 + α_u z),
```

and the **polyphase split** of that polynomial into its even- and odd-degree
halves,

```text
    D_U(z) = A(z²) + z·B(z²),     A = the even half,   B = the odd half.
```

Four statements are proved here, in **any commutative ring** unless a field is
named — no prime, no domain structure, no characteristic hypothesis:

| paper | statement | mechanism |
|---|---|---|
| 49b, 67a | `A`'s coefficients are the **even** `e_i(U)`, `B`'s the **odd** ones | the split |
| **49a/49c** | **the Pell identity** `A(y)² − y·B(y)² = ∏_{u∈U}(1 − α_u² y)` | the **symmetry** `z ↦ −z` |
| **56** | `det [[A, yB], [B, A]] = ∏_u(1 − α_u² y)` — the folded carry locator | the same identity |
| **48b″** | pair-free ⟹ `A`, `B` **relatively prime** ⟹ never proportional at `|U| ≥ 2` | squarefreeness |

**The mechanism (method rule R6: name the move).**  Everything here is the
antipodal symmetry `z ↦ −z` read on one product.  Reflecting the variable
negates every point,

```text
    D_U(−z) = ∏_u (1 − α_u z),   so   D_U(z)·D_U(−z) = ∏_u (1 − α_u² z²),
```

and the left side is `(A + zB)(A − zB) = A(z²)² − z²B(z²)²`.  Comparing the two
readings of one product **is** the Pell identity: the norm of the pair `(A,B)`
is the generating polynomial of the **folded** configuration `{α_u²}` — the
same level-down object a *full cell* produces in `Chain/Carry.gen_fullCells`
(`(1+αz)(1−αz) = 1 − α²z²`).  A full cell is the degenerate case: it is its own
reflection.

**Why the paper needs it.**  Item 56 reads verification as the transfer matrix
`M_U = [[A, yB], [B, A]]` and calls **rigidity `det M_U ≠ 0`**; item 68's
"most economical form" is the pair `(ν, η) = (B, A)` — the carry word's two
polyphase halves — and asks *how much the even half can move with the odd half
pinned*.  `det_transferMatrix_gen` computes that determinant once and for all:
it is the folded carry locator, so it is nonzero exactly off the fold's support.
Item 48b″'s "**pair-freeness forces non-degeneracy at every `|U| ≥ 2`**" is
`polyphase_not_proportional` below, and its proof is the chain's own: a common
factor of `A` and `B` squares into the norm, so a *squarefree* norm — which is
what pair-freeness gives, since then the `α_u²` are distinct — leaves no room
for one.  In the chain's slogan: **a common root of `A` and `B` would force an
antipodal pair.**

**Scope.**  `Squarefree`, and with it the whole rigidity half, is a statement
about factorization, so the three rigidity theorems (`squarefree_gen_fold`,
`isRelPrime_polyphase_gen`, `polyphase_not_proportional`) name a field.
Everything else — the split, the Pell identity, the determinant, parity
separation, and the cell-closed horn — is characteristic-free and ring-free, as
Part II's scope box demands.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Carry
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

namespace TerminalLean.Chain

open Finset Polynomial

variable {ι : Type*} [DecidableEq ι] {R : Type*} [CommRing R]

/-! ### The polyphase split

`Polynomial.contract 2` keeps every second coefficient; `Polynomial.expand R 2`
is the substitution `y ↦ z²` that puts them back.  So `evenHalf p` is CHAIN's
`A` (equivalently `η`, the trivial isotypic component of the fold's deck group)
and `oddHalf p` is `B` (equivalently `ν`, the sign component). -/

/-- `A(y)` — the even half of `p`: `A.coeff i = p.coeff (2i)`. -/
noncomputable def evenHalf (p : R[X]) : R[X] := Polynomial.contract 2 p

/-- `B(y)` — the odd half of `p`: `B.coeff i = p.coeff (2i+1)`. -/
noncomputable def oddHalf (p : R[X]) : R[X] := Polynomial.contract 2 p.divX

theorem coeff_evenHalf (p : R[X]) (i : ℕ) : (evenHalf p).coeff i = p.coeff (2 * i) := by
  rw [evenHalf, Polynomial.coeff_contract two_ne_zero, Nat.mul_comm]

theorem coeff_oddHalf (p : R[X]) (i : ℕ) : (oddHalf p).coeff i = p.coeff (2 * i + 1) := by
  rw [oddHalf, Polynomial.coeff_contract two_ne_zero, Polynomial.coeff_divX, Nat.mul_comm]

/-- **The split.**  `p(z) = A(z²) + z·B(z²)` — every polynomial is its two
halves, interleaved.  (CHAIN B61's `D_U(x) = A(x²) + xB(x²)`.) -/
theorem polyphase_split (p : R[X]) :
    p = expand R 2 (evenHalf p) + X * expand R 2 (oddHalf p) := by
  have h2 : (0 : ℕ) < 2 := by norm_num
  ext k
  cases k with
  | zero => simp [Polynomial.coeff_expand h2, coeff_evenHalf]
  | succ n =>
      rw [Polynomial.coeff_add, Polynomial.coeff_X_mul, Polynomial.coeff_expand h2,
        Polynomial.coeff_expand h2]
      rcases Nat.even_or_odd n with he | ho
      · -- `n` even: the odd half supplies the coefficient at `n+1`
        obtain ⟨i, hi⟩ := he
        rw [if_neg (by omega : ¬ (2 : ℕ) ∣ (n + 1)), if_pos (by omega : (2 : ℕ) ∣ n), zero_add,
          coeff_oddHalf]
        congr 1
        omega
      · -- `n` odd: the even half supplies it
        obtain ⟨i, hi⟩ := ho
        rw [if_pos (by omega : (2 : ℕ) ∣ (n + 1)), if_neg (by omega : ¬ (2 : ℕ) ∣ n), add_zero,
          coeff_evenHalf]
        congr 1
        omega

/-! ### The symmetry `z ↦ −z`

Reflecting the variable is invisible to an expanded polynomial (`(−z)² = z²`)
and flips the sign of the odd half.  That single line is the whole mechanism. -/

/-- An expanded polynomial is even: `A(z²)` is unchanged by `z ↦ −z`. -/
theorem expand_two_comp_neg_X (f : R[X]) : (expand R 2 f).comp (-X) = expand R 2 f := by
  simp only [Polynomial.expand_eq_comp_X_pow]
  rw [Polynomial.comp_assoc]
  congr 1
  rw [Polynomial.pow_comp, Polynomial.X_comp]
  ring

/-- **The reflection.**  `p(−z) = A(z²) − z·B(z²)`: the split with the odd half
negated. -/
theorem comp_neg_X_of_split {p A B : R[X]} (h : p = expand R 2 A + X * expand R 2 B) :
    p.comp (-X) = expand R 2 A - X * expand R 2 B := by
  rw [h, Polynomial.add_comp, Polynomial.mul_comp, Polynomial.X_comp, expand_two_comp_neg_X,
    expand_two_comp_neg_X]
  ring

theorem polyphase_split_neg (p : R[X]) :
    p.comp (-X) = expand R 2 (evenHalf p) - X * expand R 2 (oddHalf p) :=
  comp_neg_X_of_split (polyphase_split p)

/-! ### The Pell identity — the norm of the two halves

`(A + zB)(A − zB) = A² − z²B²`: the product of a polynomial with its reflection
is *even*, and its contraction is the norm form `A(y)² − y·B(y)²`.  This is the
`ℤ[√y]`-norm of `A + √y B`, whence the chain's name for it. -/

/-- **The Pell identity, general form.**  `A(y)² − y·B(y)² = p(z)·p(−z)` read
one level down (`y = z²`). — *Mechanism: the symmetry `z ↦ −z`.* -/
theorem pell_of_split {p A B : R[X]} (h : p = expand R 2 A + X * expand R 2 B) :
    expand R 2 (A ^ 2 - X * B ^ 2) = p * p.comp (-X) := by
  rw [comp_neg_X_of_split h, h, map_sub, map_mul, map_pow, map_pow, Polynomial.expand_X]
  ring

theorem pell_identity (p : R[X]) :
    expand R 2 (evenHalf p ^ 2 - X * oddHalf p ^ 2) = p * p.comp (-X) :=
  pell_of_split (polyphase_split p)

/-! ### The carry word: reflection is the antipodal move, and the norm is the fold -/

/-- Reflecting the variable of `D_U` is the **global antipodal move** on `U`:
`D_U(−z) = D_{−U}(z)`.  (`flip U α` is `Chain/Esymm`'s `T ↦ −T`.) -/
theorem gen_comp_neg_X (α : ι → R) (U : Finset ι) :
    (gen α U).comp (-X) = gen (flip U α) U := by
  rw [gen, gen, Polynomial.prod_comp]
  refine Finset.prod_congr rfl fun c hc => ?_
  rw [Polynomial.add_comp, Polynomial.one_comp, Polynomial.mul_comp, Polynomial.C_comp,
    Polynomial.X_comp, flip_mem hc, map_neg]
  ring

/-- **A configuration times its antipode is its fold.**
`D_U(z)·D_{−U}(z) = ∏_u (1 − α_u² z²)` — the generating polynomial of the
**folded** set `{α_u²}`, expanded.  The one-cell case is `Carry.gen_fullCells`:
a full cell is a configuration equal to its own antipode. -/
theorem gen_mul_gen_flip (α : ι → R) (U : Finset ι) :
    gen α U * gen (flip U α) U = expand R 2 (gen (fun u => -(α u) ^ 2) U) := by
  rw [gen, gen, ← Finset.prod_mul_distrib, gen, map_prod]
  refine Finset.prod_congr rfl fun c hc => ?_
  rw [flip_mem hc, map_add, map_one, map_mul, Polynomial.expand_C, Polynomial.expand_X]
  simp only [map_neg, map_pow]
  ring

/-- **The Pell equation of a carry word** (paper 49c, `[M] 1792/1792` — now
`[P]`, characteristic-free, in any commutative ring):

`D_e(y)² − y·D_o(y)² = ∏_{u ∈ U} (1 − α_u² y)`,

the right side being the locator of the folded configuration.  *The norm of the
two polyphase halves is the fold.* -/
theorem pell_gen (α : ι → R) (U : Finset ι) :
    evenHalf (gen α U) ^ 2 - X * oddHalf (gen α U) ^ 2 = gen (fun u => -(α u) ^ 2) U := by
  refine Polynomial.expand_injective (R := R) (n := 2) (by norm_num) ?_
  rw [pell_identity, gen_comp_neg_X, gen_mul_gen_flip]

/-! ### Parity separation (paper 49b, 67a; CHAIN B62)

The halves of `D_U` are literally the even and odd elementary symmetric
functions of the carry word: *the family condition reads one half, the
certificate the other.* -/

theorem coeff_evenHalf_gen (α : ι → R) (U : Finset ι) (i : ℕ) :
    (evenHalf (gen α U)).coeff i = esymmOn α U (2 * i) := by
  rw [coeff_evenHalf, coeff_gen]

theorem coeff_oddHalf_gen (α : ι → R) (U : Finset ι) (i : ℕ) :
    (oddHalf (gen α U)).coeff i = esymmOn α U (2 * i + 1) := by
  rw [coeff_oddHalf, coeff_gen]

omit [DecidableEq ι] in
/-- The top elementary symmetric function is the product of the points. -/
theorem esymmOn_card (α : ι → R) (U : Finset ι) : esymmOn α U U.card = ∏ u ∈ U, α u := by
  rw [esymmOn, Finset.powersetCard_self, Finset.sum_singleton]

/-! ### Item 56 — the transfer matrix and its determinant -/

/-- `M_U = [[A, yB], [B, A]]` — CHAIN B61's verification matrix: one level of
the fold tower, acting on the parity split `(f_e, f_o)` of a word. -/
noncomputable def transferMatrix (A B : R[X]) : Matrix (Fin 2) (Fin 2) R[X] :=
  !![A, X * B; B, A]

/-- `det M_U = A² − yB²` — the matrix's determinant *is* the Pell form. -/
theorem det_transferMatrix (A B : R[X]) : (transferMatrix A B).det = A ^ 2 - X * B ^ 2 := by
  rw [transferMatrix, Matrix.det_fin_two_of]
  ring

/-- **Item 56 / CHAIN B61.**  `det M_U = V_{Ū}(y)`: the determinant of the
verification matrix of a carry word is **the folded carry word's own locator**.
Rigidity of one Merkle step is `det ≠ 0`, and this says exactly where it fails:
on the support of the fold. -/
theorem det_transferMatrix_gen (α : ι → R) (U : Finset ι) :
    (transferMatrix (evenHalf (gen α U)) (oddHalf (gen α U))).det
      = gen (fun u => -(α u) ^ 2) U := by
  rw [det_transferMatrix, pell_gen]

/-! ### Item 48b″ — pair-freeness forces non-degeneracy

The chain's argument, verbatim: a common factor of the two halves squares into
the norm; the norm is the folded locator; pair-freeness makes the folded points
**distinct**, hence that locator **squarefree**; so there is no common factor.
And with the halves relatively prime, they cannot be proportional unless one of
them is a unit — which the top coefficient (`∏_{u∈U} α_u ≠ 0`) forbids as soon
as `|U| ≥ 2`. -/

/-- A common divisor of the two halves squares into the Pell form — so a
squarefree norm makes the halves relatively prime.  Any commutative ring. -/
theorem isRelPrime_polyphase {p : R[X]}
    (hW : Squarefree (evenHalf p ^ 2 - X * oddHalf p ^ 2)) :
    IsRelPrime (evenHalf p) (oddHalf p) := by
  intro d hdA hdB
  refine hW d (dvd_sub ?_ ?_)
  · rw [pow_two]; exact mul_dvd_mul hdA hdA
  · exact Dvd.dvd.mul_left (by rw [pow_two]; exact mul_dvd_mul hdB hdB) X

omit [DecidableEq ι] in
/-- **Pair-freeness ⟹ the folded locator is squarefree.**  The hypothesis
`(α u)² ≠ (α v)²` for `u ≠ v` is exactly "no two points of `U` are equal or
antipodal" — the chain's *pair-free*. -/
theorem squarefree_gen_fold {F : Type*} [Field F] (α : ι → F) (U : Finset ι)
    (h0 : ∀ u ∈ U, α u ≠ 0)
    (hpf : ∀ u ∈ U, ∀ v ∈ U, u ≠ v → (α u) ^ 2 ≠ (α v) ^ 2) :
    Squarefree (gen (fun u => -(α u) ^ 2) U) := by
  rw [gen]
  refine Finset.squarefree_prod_of_pairwise_isCoprime ?_ ?_
  · -- distinct folded points: a common divisor divides a nonzero constant
    intro u hu v hv huv
    simp only [Function.onFun]
    intro d hdu hdv
    have hab : (-(α v) ^ 2 : F) - (-(α u) ^ 2) ≠ 0 := by
      refine sub_ne_zero.mpr ?_
      simpa using fun h => hpf u hu v hv huv h.symm
    have hcomb : C (-(α v) ^ 2 : F) * (1 + C (-(α u) ^ 2) * X)
        - C (-(α u) ^ 2 : F) * (1 + C (-(α v) ^ 2) * X)
          = C ((-(α v) ^ 2 : F) - (-(α u) ^ 2)) := by
      rw [map_sub]; ring
    have hd : d ∣ C ((-(α v) ^ 2 : F) - (-(α u) ^ 2)) := by
      rw [← hcomb]
      exact dvd_sub (hdu.mul_left _) (hdv.mul_left _)
    exact isUnit_of_dvd_unit hd (Polynomial.isUnit_C.mpr (isUnit_iff_ne_zero.mpr hab))
  · -- each factor is linear, hence irreducible, hence squarefree
    intro u hu
    have ha : (-(α u) ^ 2 : F) ≠ 0 := by
      simpa using pow_ne_zero 2 (h0 u hu)
    have hlin : (1 + C (-(α u) ^ 2 : F) * X) = C (-(α u) ^ 2 : F) * X + C 1 := by
      rw [map_one]; ring
    exact (Polynomial.irreducible_of_degree_eq_one
      (by rw [hlin, Polynomial.degree_linear ha])).squarefree

/-- **48b″, first half.**  For a pair-free carry word the two polyphase halves
are relatively prime: *a common root would force an antipodal pair.* -/
theorem isRelPrime_polyphase_gen {F : Type*} [Field F] (α : ι → F) (U : Finset ι)
    (h0 : ∀ u ∈ U, α u ≠ 0)
    (hpf : ∀ u ∈ U, ∀ v ∈ U, u ≠ v → (α u) ^ 2 ≠ (α v) ^ 2) :
    IsRelPrime (evenHalf (gen α U)) (oddHalf (gen α U)) :=
  isRelPrime_polyphase (by rw [pell_gen]; exact squarefree_gen_fold α U h0 hpf)

private theorem coeff_eq_zero_of_isUnit {F : Type*} [Field F] {q : F[X]} (hq : IsUnit q) {i : ℕ}
    (hi : 0 < i) : q.coeff i = 0 :=
  Polynomial.coeff_eq_zero_of_natDegree_lt
    (by rw [Polynomial.natDegree_eq_zero_of_isUnit hq]; exact hi)

private theorem coeff_C_mul_eq_zero {F : Type*} [Field F] {q : F[X]} (hq : IsUnit q) (c : F)
    {i : ℕ} (hi : 0 < i) : (C c * q).coeff i = 0 :=
  Polynomial.coeff_eq_zero_of_natDegree_lt
    (lt_of_le_of_lt (Polynomial.natDegree_C_mul_le c q)
      (by rw [Polynomial.natDegree_eq_zero_of_isUnit hq]; exact hi))

/-- **48b″ · pair-freeness forces non-degeneracy.**  For a pair-free carry word
with at least two points, the polyphase halves are **never proportional** —
neither `B = cA` nor `A = cB`.

CHAIN B61 reads this as *rigidity of one Merkle step*: the two rows of the
verification matrix are independent, so the rung-`a` conditions it imposes on
the level-down window are independent.  CHAIN's own degeneracy list —
`E_o ∝ E_e ⟺ U =` (antipodal pairs) `+` (at most one point) — is this statement
plus the observation that a pair-free `U` has no antipodal pairs to spend.

**Only the direction the census needs is proved here** — pair-free ⟹ not
proportional.  The converse (reading `U` off a proportionality) would factor
`D_U` over a splitting field, and is not formalized. -/
theorem polyphase_not_proportional {F : Type*} [Field F] (α : ι → F) (U : Finset ι)
    (h0 : ∀ u ∈ U, α u ≠ 0)
    (hpf : ∀ u ∈ U, ∀ v ∈ U, u ≠ v → (α u) ^ 2 ≠ (α v) ^ 2)
    (hcard : 2 ≤ U.card) (c : F) :
    oddHalf (gen α U) ≠ C c * evenHalf (gen α U) ∧
      evenHalf (gen α U) ≠ C c * oddHalf (gen α U) := by
  have hrel := isRelPrime_polyphase_gen α U h0 hpf
  have hprod : (∏ u ∈ U, α u) ≠ 0 := Finset.prod_ne_zero_iff.mpr h0
  constructor
  · -- `B = cA`: then `A` divides both halves, so it is a unit — and the top
    -- coefficient says it is not (even `|U|`), or that `B` is not (odd `|U|`)
    intro heq
    have hA : IsUnit (evenHalf (gen α U)) :=
      hrel dvd_rfl (by rw [heq]; exact dvd_mul_left _ _)
    rcases Nat.even_or_odd U.card with he | ho
    · obtain ⟨t, ht⟩ := he
      have h1 : 0 < t := by omega
      have hz := coeff_eq_zero_of_isUnit hA h1
      rw [coeff_evenHalf_gen, show 2 * t = U.card by omega, esymmOn_card] at hz
      exact hprod hz
    · obtain ⟨t, ht⟩ := ho
      have h1 : 0 < t := by omega
      have hz := coeff_C_mul_eq_zero hA c h1
      rw [← heq, coeff_oddHalf_gen, show 2 * t + 1 = U.card by omega, esymmOn_card] at hz
      exact hprod hz
  · -- `A = cB`: the same argument with the halves exchanged
    intro heq
    have hB : IsUnit (oddHalf (gen α U)) :=
      hrel (by rw [heq]; exact dvd_mul_left _ _) dvd_rfl
    rcases Nat.even_or_odd U.card with he | ho
    · obtain ⟨t, ht⟩ := he
      have h1 : 0 < t := by omega
      have hz := coeff_C_mul_eq_zero hB c h1
      rw [← heq, coeff_evenHalf_gen, show 2 * t = U.card by omega, esymmOn_card] at hz
      exact hprod hz
    · obtain ⟨t, ht⟩ := ho
      have h1 : 0 < t := by omega
      have hz := coeff_eq_zero_of_isUnit hB h1
      rw [coeff_oddHalf_gen, show 2 * t + 1 = U.card by omega, esymmOn_card] at hz
      exact hprod hz


/-! ### The other horn: a cell-closed configuration has **no** odd half

Item 31's **parity dichotomy** — "*either that half vanishes … or the stratum is
cut by a condition one level down*" — is, in this language, the statement that
the two horns of the census are the two ends of the polyphase pair.  A full cell
is its own antipode, so a cell-closed configuration equals its own reflection:
its generating polynomial is *expanded*, its odd half is **identically zero**,
and the halves are proportional for the trivial reason.  That is the exact
sharpness of `polyphase_not_proportional`: drop pair-freeness and the conclusion
is false, at every size. -/

theorem evenHalf_expand (f : R[X]) : evenHalf (expand R 2 f) = f :=
  Polynomial.contract_expand (p := 2) two_ne_zero

theorem oddHalf_expand (f : R[X]) : oddHalf (expand R 2 f) = 0 := by
  ext i
  rw [coeff_oddHalf, Polynomial.coeff_expand (by norm_num : (0:ℕ) < 2),
    if_neg (by omega : ¬ (2 : ℕ) ∣ (2 * i + 1)), Polynomial.coeff_zero]

section Cells

variable {K : Type*}

/-- **B13 + the split.**  On the fully-paired part the even half is the
level-down locator and the odd half is zero: `E_P(z) = G(z²)`. -/
theorem evenHalf_gen_fullCells (β : K → R) (P : Finset K) :
    evenHalf (gen (ptOf β) (fullCells P)) = gen (fun k => -(β k) ^ 2) P := by
  rw [gen_fullCells, evenHalf_expand]

theorem oddHalf_gen_fullCells (β : K → R) (P : Finset K) :
    oddHalf (gen (ptOf β) (fullCells P)) = 0 := by
  rw [gen_fullCells, oddHalf_expand]

/-- **The dichotomy, both horns in one statement.**  For a cell-closed
configuration the two halves *are* proportional (`B = 0 = C 0 · A`); for a
pair-free one of size `≥ 2` they never are (`polyphase_not_proportional`).
The Pell identity is the same in both cases — what changes is whether its
right-hand side is a square. -/
theorem oddHalf_eq_C_mul_evenHalf_fullCells (β : K → R) (P : Finset K) :
    oddHalf (gen (ptOf β) (fullCells P)) = C 0 * evenHalf (gen (ptOf β) (fullCells P)) := by
  rw [oddHalf_gen_fullCells, map_zero, zero_mul]

end Cells

/-! ### B81's pairwise sums, without resultants

CHAIN B81 states the obstruction as a resultant, `Res(A,B) = ±∏_{u<u'}(u+u')`.
The mechanism behind that formula is **pointwise**, and needs no resultant
machinery at all: evaluate the split at a point and at its antipode and
subtract.  On the *monic* locator `V_U(X) = ∏_{u∈U}(X − α_u)` this gives, at
each `u ∈ U`,

```text
    2·α_u·B(α_u²) = −V_U(−α_u) = (−1)^{|U|+1}·∏_{u'∈U}(α_u + α_{u'}),
```

so **the odd half's value at a folded point is the product of that point's
pairwise sums** — the root-by-root form of B81, and exactly what the resultant's
product formula would multiply together.  Pair-freeness then says every factor
is nonzero, whence *neither half vanishes at any folded point*: CHAIN's "a
common root of `A, B` would force an antipodal pair", now with its value. -/

/-- The monic locator `V_U(X) = ∏_{u ∈ U}(X − α_u)`. -/
noncomputable def locator (α : ι → R) (U : Finset ι) : R[X] :=
  ∏ u ∈ U, (X - C (α u))

omit [DecidableEq ι] in
theorem eval_locator (α : ι → R) (U : Finset ι) (x : R) :
    (locator α U).eval x = ∏ u ∈ U, (x - α u) := by
  rw [locator, Polynomial.eval_prod]
  exact Finset.prod_congr rfl fun u _ => by simp

omit [DecidableEq ι] in
theorem eval_locator_eq_zero {α : ι → R} {U : Finset ι} {u : ι} (hu : u ∈ U) :
    (locator α U).eval (α u) = 0 := by
  rw [eval_locator]
  exact Finset.prod_eq_zero hu (by ring)

omit [DecidableEq ι] in
/-- **The pairwise-sum evaluation** (paper 48b″, CHAIN B81, root-by-root).  For
`u ∈ U`:

`2·α_u·B(α_u²) = (−1)^{|U|+1}·∏_{u'∈U}(α_u + α_{u'})`,

with `B = oddHalf (V_U)`.  *Mechanism: the antipodal symmetry again* — the
value at `α_u` minus the value at `−α_u` is `2α_u·B(α_u²)`, and the first term
vanishes because `u` is a root. -/
theorem two_mul_oddHalf_eval (α : ι → R) (U : Finset ι) {u : ι} (hu : u ∈ U) :
    2 * α u * (oddHalf (locator α U)).eval ((α u) ^ 2)
      = (-1) ^ (U.card + 1) * ∏ u' ∈ U, (α u + α u') := by
  have hsplit := polyphase_split (locator α U)
  have hpos := congrArg (fun q : R[X] => q.eval (α u)) hsplit
  have hneg := congrArg (fun q : R[X] => q.eval (-α u)) hsplit
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X,
    Polynomial.expand_eval] at hpos hneg
  rw [show (-α u) ^ 2 = (α u) ^ 2 by ring] at hneg
  rw [eval_locator_eq_zero hu] at hpos
  have hval : (locator α U).eval (-α u) = (-1) ^ U.card * ∏ u' ∈ U, (α u + α u') := by
    rw [eval_locator, ← Finset.prod_const, ← Finset.prod_mul_distrib]
    exact Finset.prod_congr rfl fun u' _ => by ring
  rw [hval] at hneg
  have hkey : (2 : R) * α u * (oddHalf (locator α U)).eval ((α u) ^ 2)
      = -((-1) ^ U.card * ∏ u' ∈ U, (α u + α u')) := by
    linear_combination hneg - hpos
  rw [hkey, pow_succ]
  ring

omit [DecidableEq ι] in
/-- **Pair-freeness ⟹ the odd half does not vanish at a folded point.**  In a
domain, if no two points of `U` are antipodal *and* no point is its own
antipode (`α_u + α_{u'} ≠ 0` for every `u' ∈ U`, the case `u' = u` being
`2α_u ≠ 0`), then `B(α_u²) ≠ 0`. -/
theorem oddHalf_eval_ne_zero [NoZeroDivisors R] [Nontrivial R] {α : ι → R} {U : Finset ι} {u : ι}
    (hu : u ∈ U)
    (hpf : ∀ u' ∈ U, α u + α u' ≠ 0) :
    (oddHalf (locator α U)).eval ((α u) ^ 2) ≠ 0 := by
  intro h
  have h0 := two_mul_oddHalf_eval α U hu
  rw [h, mul_zero] at h0
  have hprod : ∏ u' ∈ U, (α u + α u') ≠ 0 := Finset.prod_ne_zero_iff.2 hpf
  rcases mul_eq_zero.1 h0.symm with h1 | h2
  · exact (pow_ne_zero (U.card + 1) (neg_ne_zero.2 one_ne_zero)) h1
  · exact hprod h2

omit [DecidableEq ι] in
/-- **Neither half vanishes at a folded point** — CHAIN B81's "*a common root of
`A, B` would force an antipodal pair*", with the value named.  From the split at
`α_u`: `0 = A(α_u²) + α_u·B(α_u²)`. -/
theorem evenHalf_eval_ne_zero [NoZeroDivisors R] [Nontrivial R] {α : ι → R} {U : Finset ι} {u : ι}
    (hu : u ∈ U)
    (hpf : ∀ u' ∈ U, α u + α u' ≠ 0) (hu0 : α u ≠ 0) :
    (evenHalf (locator α U)).eval ((α u) ^ 2) ≠ 0 := by
  have hsplit := congrArg (fun q : R[X] => q.eval (α u)) (polyphase_split (locator α U))
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X,
    Polynomial.expand_eval] at hsplit
  rw [eval_locator_eq_zero hu] at hsplit
  intro h
  rw [h, zero_add] at hsplit
  rcases mul_eq_zero.1 hsplit.symm with h1 | h2
  · exact hu0 h1
  · exact oddHalf_eval_ne_zero hu hpf h2

/-! ### Non-vacuity

The hypotheses of `polyphase_not_proportional` are satisfiable: `{1, 2} ⊆ ℚ` is
a pair-free carry word of size two.  (Independently, the identities of this file
were checked against brute-force expansion over `ℚ`: the Pell identity on 2000
random configurations of sizes 1–7, parity separation on 300, and the
non-degeneracy on 2002 pair-free configurations — 0 proportional — against
126 of 1401 configurations that *do* contain an antipodal or repeated pair.) -/

example : oddHalf (gen ![(1 : ℚ), 2] Finset.univ)
    ≠ C 0 * evenHalf (gen ![(1 : ℚ), 2] Finset.univ) := by
  refine (polyphase_not_proportional ![(1 : ℚ), 2] Finset.univ ?_ ?_ ?_ 0).1
  · intro u _
    fin_cases u <;> norm_num
  · intro u _ v _ huv
    fin_cases u <;> fin_cases v <;> simp_all <;> norm_num
  · simp

end TerminalLean.Chain
