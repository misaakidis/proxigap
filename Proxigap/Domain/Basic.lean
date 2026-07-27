/-
# Proxigap.Domain.Basic — the domain definition

**This is the file the rest of the smooth-domain formalization builds on.**

Every theorem in the list-decoding programme is about one object (`corpus`
object `C`, claim `OBJ.CODE`):

```text
    C = { (f(x))_{x ∈ μ_n} : deg f < ρ·n }   over  F_p,   n | p−1,  n = 2^v .
```

and one quantity (`corpus` object `Lambda_max`): the worst-case list size past
the Johnson radius.  Under the standard locator/syndrome dictionary
(`Proxigap.Locator`, `notes/MILESTONE_B4_FIRST_MEASUREMENT.md` §1) both are
combinatorial statements about the **truncated power-sum syndrome map** on
subsets of the smooth domain

```text
    E_w(M) = (p_1(M), …, p_w(M)),   p_r(M) = Σ_{a ∈ M} a^r ,
    Λ_max(m, w) = max_z |E_w^{-1}(z) ∩ {m-subsets of μ_n}| .
```

This module fixes that vocabulary once, in Lean, so that the downstream
modules — `Vanishing`, `Duality`, `PTE`, `Condensate`, `Elimination`,
`Targets` — are statements about the *same* objects rather than about six
private re-encodings of them.

## What is here

| name | corpus | content |
|---|---|---|
| `Smooth` | `OBJ.CODE` | the domain: a primitive `2^v`-th root of unity `g`, `μ_n = ⟨g⟩` |
| `psum`, `Ew` | — | the power sums and the syndrome (`Ew` is re-exported from `Proxigap.Rigidity`) |
| `fibre`, `lambdaMax` | `Lambda_max` | the syndrome fibre and its worst-case size |
| `block`, `blockCount` | `[THM C]` | the `B = n/d` cosets of `μ_d`; `μ_n = ⨆_j g^j μ_d` |
| `BlockFree`, `IsPTE` | `MILE.PTE` | the seed/gas vocabulary and the PTE pair predicate |
| `d0` | — | `d₀(w)` = least power of two exceeding `w` |

## Deliberate choices

* **The domain is a `structure`, not a hypothesis bundle.** `Smooth F` carries
  the 2-adic depth `v` and a primitive `2^v`-th root `g`; `n = 2^v` is derived.
  This is what makes `μ_n`, its block subgroups and their cosets available as
  *data* (`Finset F`) rather than as existential statements, which is what the
  block/seed arguments need.
* **`μ_n` is `Finset F`, indexed by exponents.** Sets of the domain are
  `Finset F`; the exponent picture `μ_n ≅ Z/n` used in the Fourier form of the
  PTE problem is recovered by `block`/`pts` being images of `range`.
* **Everything is stated for an arbitrary field.** The characteristic enters
  only through the Newton-inversion hypothesis `∀ k ≤ w, (k : F) ≠ 0`, which
  is carried explicitly where it is used rather than assumed globally, so the
  char-0 and `char > w` cases are one theorem.

Standard axioms; zero `sorry`.
-/
import Proxigap.Rigidity
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. The domain -/

/-- **The smooth (2-power) multiplicative evaluation domain.**

`Smooth F` is the data of a 2-adic depth `v` together with a primitive
`2^v`-th root of unity `g ∈ F`.  Its point set is `μ_n = {1, g, …, g^{n−1}}`
with `n = 2^v` (`Smooth.pts`).

This is Definition 2.12 of [ABF26] (`Proxigap.IsSmoothDomain`) in the form the
arithmetic needs: not "some multiplicative coset of some 2-power subgroup", but
a *named generator*, because the block decomposition `μ_n = ⨆_{j<B} g^j μ_d` —
the only place where the group structure of the domain is used — is a statement
about `g`. -/
structure Smooth (F : Type*) [Field F] where
  /-- 2-adic depth: the domain has `n = 2 ^ v` points. -/
  v : ℕ
  /-- The generator of the domain. -/
  g : F
  /-- `g` generates a cyclic group of order exactly `2 ^ v`. -/
  isRoot : IsPrimitiveRoot g (2 ^ v)

namespace Smooth

variable (D : Smooth F)

/-- The block length `n = 2^v = |μ_n|`. -/
def n : ℕ := 2 ^ D.v

omit [DecidableEq F] in
theorem n_pos : 0 < D.n := pow_pos (by norm_num) _

omit [DecidableEq F] in
theorem n_ne_zero : D.n ≠ 0 := (D.n_pos).ne'

omit [DecidableEq F] in
theorem isRoot' : IsPrimitiveRoot D.g D.n := D.isRoot

omit [DecidableEq F] in
theorem pow_n : D.g ^ D.n = 1 := D.isRoot'.pow_eq_one

omit [DecidableEq F] in
theorem g_ne_zero : D.g ≠ 0 := by
  intro h
  have h1 : D.g ^ D.n = 1 := D.pow_n
  rw [h, zero_pow D.n_ne_zero] at h1
  exact zero_ne_one h1

/-- The point set `μ_n = {g^i : i < n}`. -/
def pts : Finset F := (range D.n).image (fun i => D.g ^ i)

omit [DecidableEq F] in
theorem injOn_pow : Set.InjOn (fun i => D.g ^ i) (range D.n : Finset ℕ) := by
  intro i hi j hj h
  exact D.isRoot'.pow_inj (mem_range.mp hi) (mem_range.mp hj) h

@[simp] theorem card_pts : D.pts.card = D.n := by
  rw [pts, Finset.card_image_of_injOn D.injOn_pow, card_range]

theorem mem_pts_of_lt {i : ℕ} (hi : i < D.n) : D.g ^ i ∈ D.pts :=
  mem_image_of_mem _ (mem_range.mpr hi)

omit [DecidableEq F] in
/-- Exponents may be reduced mod `n`. -/
theorem pow_mod (i : ℕ) : D.g ^ (i % D.n) = D.g ^ i := by
  conv_rhs => rw [← Nat.div_add_mod i D.n]
  rw [pow_add, pow_mul, D.pow_n, one_pow, one_mul]

/-- Every power of the generator lies in the domain. -/
theorem pow_mem_pts (i : ℕ) : D.g ^ i ∈ D.pts := by
  rw [← D.pow_mod i]
  exact D.mem_pts_of_lt (Nat.mod_lt _ D.n_pos)

theorem pow_eq_one_of_mem {x : F} (hx : x ∈ D.pts) : x ^ D.n = 1 := by
  obtain ⟨i, _, rfl⟩ := mem_image.mp hx
  rw [← pow_mul, Nat.mul_comm, pow_mul, D.pow_n, one_pow]

theorem ne_zero_of_mem {x : F} (hx : x ∈ D.pts) : x ≠ 0 := by
  obtain ⟨i, _, rfl⟩ := mem_image.mp hx
  exact pow_ne_zero _ D.g_ne_zero

end Smooth

/-! ## 2. Power sums and the syndrome map -/

/-- The `r`-th power sum `p_r(M) = Σ_{a ∈ M} a^r`. -/
def psum (M : Finset F) (r : ℕ) : F := ∑ a ∈ M, a ^ r

omit [DecidableEq F] in
@[simp] theorem psum_empty (r : ℕ) : psum (∅ : Finset F) r = 0 := by simp [psum]

/-- Power sums are additive over disjoint unions.  This is the *only* property
of `p_r` used by the block and seed arguments. -/
theorem psum_union {A B : Finset F} (h : Disjoint A B) (r : ℕ) :
    psum (A ∪ B) r = psum A r + psum B r := Finset.sum_union h

theorem psum_sdiff {A B : Finset F} (h : B ⊆ A) (r : ℕ) :
    psum (A \ B) r + psum B r = psum A r := Finset.sum_sdiff h

theorem psum_biUnion {ι : Type*} [DecidableEq ι] {T : Finset ι} {b : ι → Finset F}
    (h : (T : Set ι).PairwiseDisjoint b) (r : ℕ) :
    psum (T.biUnion b) r = ∑ j ∈ T, psum (b j) r := Finset.sum_biUnion h

/-- **`E_w` is additive over disjoint unions.**  This is the structural fact
that makes the analytic half possible: because the syndrome is *additive*, any
character of the syndrome group pulls back to a *multiplicative* weight on the
domain (`Proxigap.Domain.Weyl`). -/
theorem Ew_union {w : ℕ} {A B : Finset F} (h : Disjoint A B) :
    Rigidity.Ew w (A ∪ B) = Rigidity.Ew w A + Rigidity.Ew w B := by
  funext i
  simpa [Rigidity.Ew, psum] using psum_union h ((i : ℕ) + 1)

omit [DecidableEq F] in
/-- `E_w` of the empty set is the zero syndrome. -/
@[simp] theorem Ew_empty (w : ℕ) : Rigidity.Ew w (∅ : Finset F) = 0 := by
  funext i; simp [Rigidity.Ew]

omit [DecidableEq F] in
/-- `E_w` of a singleton is the vector of its powers. -/
theorem Ew_singleton (w : ℕ) (x : F) :
    Rigidity.Ew w ({x} : Finset F) = fun j : Fin w => x ^ ((j : ℕ) + 1) := by
  funext i; simp [Rigidity.Ew]

omit [DecidableEq F] in
/-- The syndrome map `E_w(M) = (p_1(M), …, p_w(M))` of `Proxigap.Rigidity`,
expressed in `psum`. -/
theorem Ew_apply (w : ℕ) (M : Finset F) (j : Fin w) :
    Rigidity.Ew w M j = psum M ((j : ℕ) + 1) := rfl

omit [DecidableEq F] in
/-- Two sets have the same syndrome iff their first `w` power sums agree.  The
`Fin w`-indexed and the `1 ≤ r ≤ w`-indexed pictures are interchangeable. -/
theorem Ew_eq_iff {w : ℕ} (M M' : Finset F) :
    Rigidity.Ew w M = Rigidity.Ew w M' ↔
      ∀ r, 1 ≤ r → r ≤ w → psum M r = psum M' r := by
  constructor
  · intro h r hr1 hrw
    have hlt : r - 1 < w := by omega
    have := congrFun h ⟨r - 1, hlt⟩
    simpa [Ew_apply, Nat.sub_add_cancel hr1] using this
  · intro h
    funext j
    exact h ((j : ℕ) + 1) (by omega) (by have := j.isLt; omega)

/-! ## 3. Fibres and `Λ_max` -/

namespace Smooth

variable (D : Smooth F)

/-- The syndrome fibre: the `m`-subsets of the domain with syndrome `z`. -/
def fibre (m w : ℕ) (z : Fin w → F) : Finset (Finset F) :=
  Rigidity.fiber D.pts m w z

theorem mem_fibre {m w : ℕ} {z : Fin w → F} {M : Finset F} :
    M ∈ D.fibre m w z ↔ (M ⊆ D.pts ∧ M.card = m) ∧ Rigidity.Ew w M = z := by
  simp [fibre, Rigidity.fiber, Finset.mem_filter, Finset.mem_powersetCard]

/-- **`Λ_max(m, w)`** — the worst-case list size: the largest number of
`m`-subsets of the domain sharing one syndrome.  This is the corpus object
`Lambda_max`, and the grand-challenge question is whether it is `poly(n)` in
the open window. -/
def lambdaMax [Fintype F] (m w : ℕ) : ℕ :=
  univ.sup fun z : Fin w → F => (D.fibre m w z).card

theorem le_lambdaMax [Fintype F] {m w : ℕ} (z : Fin w → F) :
    (D.fibre m w z).card ≤ D.lambdaMax m w :=
  Finset.le_sup (f := fun z : Fin w → F => (D.fibre m w z).card) (mem_univ z)

/-- The one-line consequence used throughout: any family of distinct `m`-subsets
of the domain sharing a syndrome is a lower bound for `Λ_max`. -/
theorem card_le_lambdaMax [Fintype F] {m w : ℕ} {z : Fin w → F}
    {S : Finset (Finset F)} (h : S ⊆ D.fibre m w z) :
    S.card ≤ D.lambdaMax m w :=
  le_trans (Finset.card_le_card h) (D.le_lambdaMax z)

end Smooth

/-! ## 4. Blocks — the coset structure of the domain

`d₀(w)` is the least power of two exceeding `w`, `B = n/d₀` the number of
blocks.  `notes/MILESTONE_B4_FIRST_MEASUREMENT.md` calls the strip
`γ ∈ (1/8, √ρ − ρ)` "the `B = 4` strip"; `B` is the only structural parameter
that distinguishes it. -/

/-- `d₀ w` — the least power of two exceeding `w`.  The block size: `w < d₀`
is exactly the condition making a full block invisible to the syndrome. -/
def d0 (w : ℕ) : ℕ := 2 ^ (Nat.log 2 w + 1)

theorem lt_d0 (w : ℕ) : w < d0 w := Nat.lt_pow_succ_log_self (by norm_num) w

theorem d0_pos (w : ℕ) : 0 < d0 w := pow_pos (by norm_num) _

/-- `d₀ ≤ 2w`: the blocks sit *just* above the PTE floor `a ≥ w+1`, which is
why they are the extremal structured family and not a wasteful one. -/
theorem d0_le_two_mul {w : ℕ} (hw : 1 ≤ w) : d0 w ≤ 2 * w := by
  have h : 2 ^ Nat.log 2 w ≤ w := Nat.pow_log_le_self 2 (by omega)
  calc d0 w = 2 * 2 ^ Nat.log 2 w := by rw [d0, pow_succ]; ring
    _ ≤ 2 * w := by omega

theorem d0_pow_two (w : ℕ) : ∃ t, d0 w = 2 ^ t := ⟨Nat.log 2 w + 1, rfl⟩

namespace Smooth

variable (D : Smooth F)

/-- The number of blocks of size `d`: `B = n / d`. -/
def blockCount (d : ℕ) : ℕ := D.n / d

/-- **The `j`-th block of size `d`** — the coset `g^j · μ_d ⊆ μ_n`, where
`μ_d = ⟨g^B⟩` with `B = n/d`.  As a set of exponents it is the residue class
`j mod B` inside `range n`. -/
def block (d j : ℕ) : Finset F :=
  (range d).image (fun i => D.g ^ (j + D.blockCount d * i))

omit [DecidableEq F] in
theorem blockCount_mul {d : ℕ} (hd : d ∣ D.n) : D.blockCount d * d = D.n :=
  Nat.div_mul_cancel hd

omit [DecidableEq F] in
theorem blockCount_pos {d : ℕ} (hd : d ∣ D.n) (_hd0 : 0 < d) : 0 < D.blockCount d := by
  rcases Nat.eq_zero_or_pos (D.blockCount d) with h | h
  · exfalso; have := D.blockCount_mul hd; rw [h, zero_mul] at this
    exact D.n_ne_zero this.symm
  · exact h

omit [DecidableEq F] in
/-- Block exponents stay inside `range n`, so `pow_inj` applies to them. -/
theorem block_exp_lt {d j i : ℕ} (hd : d ∣ D.n) (hj : j < D.blockCount d)
    (hi : i < d) : j + D.blockCount d * i < D.n := by
  have hmul := D.blockCount_mul hd
  calc j + D.blockCount d * i
      < D.blockCount d + D.blockCount d * i := by omega
    _ = D.blockCount d * (i + 1) := by ring
    _ ≤ D.blockCount d * d := Nat.mul_le_mul_left _ hi
    _ = D.n := hmul

theorem block_subset_pts (d j : ℕ) : D.block d j ⊆ D.pts := by
  intro x hx
  obtain ⟨i, _, rfl⟩ := mem_image.mp hx
  exact D.pow_mem_pts _

theorem card_block {d j : ℕ} (hd : d ∣ D.n) (hj : j < D.blockCount d) :
    (D.block d j).card = d := by
  rw [block, Finset.card_image_of_injOn, card_range]
  intro a ha b hb hab
  have ha' := mem_range.mp ha
  have hb' := mem_range.mp hb
  have := D.isRoot'.pow_inj (D.block_exp_lt hd hj ha') (D.block_exp_lt hd hj hb') hab
  have hB : 0 < D.blockCount d := D.blockCount_pos hd (by omega)
  exact Nat.eq_of_mul_eq_mul_left hB (by omega)

theorem block_nonempty {d j : ℕ} (hd0 : 0 < d) : (D.block d j).Nonempty := by
  refine ⟨D.g ^ (j + D.blockCount d * 0), mem_image_of_mem _ (mem_range.mpr hd0)⟩

/-- **The blocks are pairwise disjoint** (`[THM C]`): `g^j μ_d` and `g^{j'} μ_d`
are distinct cosets for `j ≠ j'` below `B`, because the exponents lie in
distinct residue classes mod `B` inside `range n`. -/
theorem block_disjoint {d j j' : ℕ} (hd : d ∣ D.n) (hj : j < D.blockCount d)
    (hj' : j' < D.blockCount d) (hne : j ≠ j') :
    Disjoint (D.block d j) (D.block d j') := by
  rw [Finset.disjoint_left]
  rintro x hx hx'
  obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
  obtain ⟨i', hi', heq⟩ := mem_image.mp hx'
  have hi2 := mem_range.mp hi
  have hi'2 := mem_range.mp hi'
  have := D.isRoot'.pow_inj (D.block_exp_lt hd hj' hi'2) (D.block_exp_lt hd hj hi2) heq
  -- `j' + B i' = j + B i` with `j, j' < B` forces `j = j'`
  have hmod : j' % D.blockCount d = j % D.blockCount d := by
    rw [← Nat.add_mul_mod_self_left j' (D.blockCount d) i',
        ← Nat.add_mul_mod_self_left j (D.blockCount d) i, this]
  rw [Nat.mod_eq_of_lt hj', Nat.mod_eq_of_lt hj] at hmod
  exact hne hmod.symm

omit [DecidableEq F] in
/-- **Any power-of-two block size that fits, divides.**  On a 2-power domain
every divisor of `n` is a power of two, so `d₀(w) ∣ n` as soon as `d₀(w) ≤ n` —
the block hypotheses need only a size check.

This is also why `d₀` is adequate *here* and not in general: for arbitrary `n`
the relevant block size is the least **divisor of `n`** exceeding `w`, which
need not be a power of two (`notes/THE_PTE_NULL_WAS_WRONG.md` §1.3 caveat).
Every theorem in this directory takes the block size `d` as a *parameter* with
hypothesis `d ∣ n`, so they already cover that general statement; `d₀` is only
the 2-power convenience. -/
theorem d0_dvd {w : ℕ} (h : d0 w ≤ D.n) : d0 w ∣ D.n := by
  have hle : Nat.log 2 w + 1 ≤ D.v := by
    by_contra hcon
    have : D.n < d0 w := by
      have : (2 : ℕ) ^ D.v < 2 ^ (Nat.log 2 w + 1) :=
        Nat.pow_lt_pow_right (by norm_num) (by omega)
      simpa [Smooth.n, d0] using this
    omega
  simpa [Smooth.n, d0] using pow_dvd_pow 2 hle

/-- **A set is block-free** if it contains no full block of size `d`.  The
*seed* of a set is its block-free part; `Λ_max` is a sum over seeds
(`notes/MILESTONE_B4_FIRST_MEASUREMENT.md` `[THM S]`). -/
def BlockFree (d : ℕ) (S : Finset F) : Prop :=
  ∀ j < D.blockCount d, ¬ D.block d j ⊆ S

end Smooth

/-! ## 5. PTE pairs — the collision vocabulary

`notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md`: two distinct `m`-subsets share a
syndrome **iff** their symmetric difference is a Prouhet–Tarry–Escott pair of
degree `w` on `μ_n`. -/

/-- **A PTE pair of degree `w`**: two *disjoint*, equinumerous sets whose first
`w` power sums agree.  Constrained to `μ_n` this is the corpus's collision
object (`MILE.PTE`); the blocks are its trivial solutions and everything above
them is "the gas". -/
structure IsPTE (w : ℕ) (A B : Finset F) : Prop where
  /-- The two sides are disjoint — this is what distinguishes a PTE *pair*
  from a mere multiset coincidence, and it is what powers the floor
  `a ≥ w + 1`. -/
  disj : Disjoint A B
  /-- Equal sizes (the `r = 0` condition). -/
  card_eq : A.card = B.card
  /-- Matching power sums up to degree `w`. -/
  psum_eq : ∀ r, 1 ≤ r → r ≤ w → psum A r = psum B r

/-- A PTE pair is *nontrivial* if it is not the empty pair. -/
def IsPTE.Nontrivial {w : ℕ} {A B : Finset F} (_ : IsPTE w A B) : Prop := A.Nonempty

omit [DecidableEq F] in
theorem IsPTE.symm {w : ℕ} {A B : Finset F} (h : IsPTE w A B) : IsPTE w B A :=
  ⟨h.disj.symm, h.card_eq.symm, fun r h1 h2 => (h.psum_eq r h1 h2).symm⟩

end Proxigap.Domain
