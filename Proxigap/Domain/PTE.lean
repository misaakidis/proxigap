/-
# Proxigap.Domain.PTE — collisions are Prouhet–Tarry–Escott pairs

Corpus claims `MILE.PTE` and `MILE.PTE.FOURIER`
(`notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md`).

Two `m`-subsets of the domain collide — land on the same syndrome — **iff**
their symmetric difference is a PTE pair of degree `w`:

```text
    E_w(M) = E_w(M')   ⟺   p_r(M ∖ M') = p_r(M' ∖ M)  for r = 1..w .
```

so `Λ_max` is the maximum, over syndromes, of the number of `m`-subsets
pairwise related by such pairs.  This module proves that reduction and the two
lower bounds on the size `a = |A| = |B|` of a nontrivial PTE pair:

| bound | route | strength |
|---|---|---|
| `a ≥ w + 1` (`pte_floor`) | Newton: `p_1..p_a` determine `e_1..e_a` hence the set | `2a ≥ 2w + 2` |
| `2a ≥ w + 2` (`bch_bound`) | the RS/BCH minimum distance of the cyclic code with `w+1` consecutive roots | `2a ≥ w + 2` |

and the corpus's `[FINDING]`: **the balanced `{−1,0,1}` constraint doubles the
BCH bound.**  `pte_floor_beats_bch` states that comparison as a theorem — the
arithmetic (set/Newton) route is worth a factor two over the coding route, and
it is the only place the group structure of `μ_n` enters.

Finally `block_isPTE`: **the blocks are the trivial solutions**, PTE pairs of
size exactly `d₀ ≤ 2w`, sitting just above the floor.  The milestone
(`Proxigap.Domain.Targets`) is that nothing else *accumulates*.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Vanishing
import Proxigap.PowerSumRigidity

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. Collision ⟺ PTE pair -/

/-- Splitting a power sum along an intersection: `p_r(M) = p_r(M ∖ M') + p_r(M ∩ M')`. -/
theorem psum_sdiff_inter (M M' : Finset F) (r : ℕ) :
    psum (M \ M') r + psum (M ∩ M') r = psum M r := by
  have h : M ∩ M' ⊆ M := Finset.inter_subset_left
  have := psum_sdiff h r
  rwa [Finset.sdiff_inter_self_left] at this

/-- **Collisions are PTE pairs** (`MILE.PTE`).  Two sets have equal `r`-th
power sums iff the two sides of their symmetric difference do. -/
theorem psum_eq_iff_sdiff (M M' : Finset F) (r : ℕ) :
    psum M r = psum M' r ↔ psum (M \ M') r = psum (M' \ M) r := by
  have h1 := psum_sdiff_inter M M' r
  have h2 := psum_sdiff_inter M' M r
  rw [Finset.inter_comm M' M] at h2
  constructor
  · intro h; rw [← h1, ← h2] at h; exact add_right_cancel h
  · intro h; rw [← h1, ← h2, h]

/-- The syndrome-level statement: `E_w(M) = E_w(M')` iff `(M ∖ M', M' ∖ M)` is a
PTE pair of degree `w`. -/
theorem Ew_eq_iff_isPTE {w : ℕ} {M M' : Finset F} (hcard : M.card = M'.card) :
    Rigidity.Ew w M = Rigidity.Ew w M' ↔ IsPTE w (M \ M') (M' \ M) := by
  rw [Ew_eq_iff]
  constructor
  · intro h
    refine ⟨disjoint_sdiff_sdiff, ?_, fun r h1 h2 => ?_⟩
    · exact Finset.card_sdiff_comm hcard
    · exact (psum_eq_iff_sdiff M M' r).mp (h r h1 h2)
  · intro h r h1 h2
    exact (psum_eq_iff_sdiff M M' r).mpr (h.psum_eq r h1 h2)

/-- **The collision decomposition** (`MILE.PTE.RIGID`;
`notes/THE_PTE_NULL_WAS_WRONG.md` §1.2, identity `(*)`).  Two equinumerous sets
collide **iff** they are a PTE pair with a common part glued on:

```text
    E_w(M) = E_w(M')   ⟺   M = A ⊔ S,  M' = B ⊔ S,  (A,B) a PTE pair of degree w
```

and the decomposition is the canonical one, `A = M ∖ M'`, `B = M' ∖ M`,
`S = M ∩ M'`.  This is the structural content of the corpus's census identity

```text
        #colliding(a)  =  Σ_{a' ≤ a}  #disjointPTE(a') · C(n − 2a', a − a') ,
```

the multiplier being the free choice of `S` among the untouched points.  It is
why one *small* disjoint solution dominates a census: at `n = 32, w = 4` a
single disjoint `5`-pair carries `C(22,5) = 26334` collisions by itself. -/
theorem Ew_eq_iff_exists_decomposition {w : ℕ} {M M' : Finset F}
    (hcard : M.card = M'.card) :
    Rigidity.Ew w M = Rigidity.Ew w M' ↔
      ∃ A B S : Finset F, IsPTE w A B ∧ Disjoint A S ∧ Disjoint B S ∧
        M = A ∪ S ∧ M' = B ∪ S := by
  constructor
  · intro h
    refine ⟨M \ M', M' \ M, M ∩ M', (Ew_eq_iff_isPTE hcard).mp h,
      Finset.disjoint_sdiff_inter M M', ?_, (Finset.sdiff_union_inter M M').symm, ?_⟩
    · rw [Finset.inter_comm]; exact Finset.disjoint_sdiff_inter M' M
    · rw [Finset.inter_comm]; exact (Finset.sdiff_union_inter M' M).symm
  · rintro ⟨A, B, S, hpte, hAS, hBS, rfl, rfl⟩
    refine (Ew_eq_iff _ _).mpr fun r h1 h2 => ?_
    rw [psum_union hAS, psum_union hBS, hpte.psum_eq r h1 h2]

/-! ## 2. The floor `a ≥ w + 1` — the Newton route -/

omit [DecidableEq F] in
/-- **The PTE floor.**  A nontrivial PTE pair of degree `w` has size at least
`w + 1`.  If `a ≤ w`, the power sums `p_1,…,p_a` determine `e_1,…,e_a`, hence
the locator polynomial, hence the set — so `A = B`, impossible for disjoint
nonempty sets.

The characteristic hypothesis is exactly the Newton-inversion one: `1,…,w`
invertible (char `0` or `> w`).  For the prize domains `p ≈ 2^{200}` and
`w = Θ(n) ≪ p`, so it is free. -/
theorem IsPTE.card_ge {w : ℕ} {A B : Finset F} (h : IsPTE w A B)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0) (hne : A.Nonempty) :
    w + 1 ≤ A.card := by
  classical
  by_contra hlt
  have hle : A.card ≤ w := by omega
  have hcardA : Fintype.card {x // x ∈ A} = A.card := Fintype.card_coe A
  have hcardB : Fintype.card {x // x ∈ B} = A.card := by
    rw [Fintype.card_coe]; exact h.card_eq.symm
  have key := Proxigap.psum_determines_multiset (w := A.card) hcardA hcardB
      (fun x : {x // x ∈ A} => (x : F)) (fun x : {x // x ∈ B} => (x : F))
      (fun k hk1 hk2 => hchar k hk1 (by omega))
      (fun k hk1 hk2 => by
        have hh := h.psum_eq k hk1 (by omega)
        simp only [Finset.univ_eq_attach]
        rw [Finset.sum_attach A (fun x => x ^ k), Finset.sum_attach B (fun x => x ^ k)]
        simpa [psum] using hh)
  have hA : Multiset.map (fun x : {x // x ∈ A} => (x : F)) univ.val = A.val := by
    simp only [Finset.univ_eq_attach, Finset.attach_val]
    exact Multiset.attach_map_val A.val
  have hB : Multiset.map (fun x : {x // x ∈ B} => (x : F)) univ.val = B.val := by
    simp only [Finset.univ_eq_attach, Finset.attach_val]
    exact Multiset.attach_map_val B.val
  rw [hA, hB] at key
  have hAB : A = B := Finset.val_inj.mp key
  obtain ⟨x, hx⟩ := hne
  exact Finset.disjoint_left.mp h.disj hx (hAB ▸ hx)

/-! ## 3. The BCH / MDS route -/

/-- **The Reed–Solomon minimum-distance bound, in syndrome form.**  If a
weighting `c` supported on a set `S` of distinct field elements kills the first
`w + 1` moments, `Σ_{x∈S} c x · x^r = 0` for `r = 0,…,w`, and `|S| ≤ w + 1`,
then `c` vanishes on `S`.

*Proof.* For `x₀ ∈ S` let `Q = ∏_{y ∈ S, y ≠ x₀} (X − y)`, of degree
`|S| − 1 ≤ w`.  Then `Σ_x c x · Q(x)` is a combination of the vanishing moments,
so it is `0`; but `Q` kills every `x ≠ x₀`, leaving `c x₀ · Q(x₀) = 0` with
`Q(x₀) ≠ 0`. ∎

This is the `w + 2` minimum distance of the cyclic code with the `w + 1`
consecutive roots `h^0,…,h^w` (`MILE.PTE.FOURIER`), proved directly rather than
through the cyclic-code API. -/
theorem eq_zero_of_moments_vanish {w : ℕ} {S : Finset F} {c : F → F}
    (hS : S.card ≤ w + 1)
    (h : ∀ r, r ≤ w → ∑ x ∈ S, c x * x ^ r = 0) :
    ∀ x ∈ S, c x = 0 := by
  classical
  intro x₀ hx₀
  set Q : Polynomial F := ∏ y ∈ S.erase x₀, (Polynomial.X - Polynomial.C y) with hQ
  have hdeg : Q.natDegree ≤ w := by
    have : Q.natDegree = (S.erase x₀).card := by
      rw [hQ, Polynomial.natDegree_prod]
      · simp
      · intro y _; exact Polynomial.X_sub_C_ne_zero y
    rw [this, Finset.card_erase_of_mem hx₀]
    omega
  -- `Σ_x c x · Q(x) = 0`, since `Q` is a combination of `X^r` with `r ≤ w`
  have hcomb : ∑ x ∈ S, c x * Q.eval x = 0 := by
    have hexp : ∀ x, Q.eval x = ∑ r ∈ range (w + 1), Q.coeff r * x ^ r := fun x =>
      Polynomial.eval_eq_sum_range' (by omega) x
    calc ∑ x ∈ S, c x * Q.eval x
        = ∑ x ∈ S, ∑ r ∈ range (w + 1), Q.coeff r * (c x * x ^ r) := by
          refine Finset.sum_congr rfl fun x _ => ?_
          rw [hexp x, Finset.mul_sum]
          exact Finset.sum_congr rfl fun r _ => by ring
      _ = ∑ r ∈ range (w + 1), Q.coeff r * ∑ x ∈ S, c x * x ^ r := by
          rw [Finset.sum_comm]
          exact Finset.sum_congr rfl fun r _ => (Finset.mul_sum _ _ _).symm
      _ = 0 := Finset.sum_eq_zero fun r hr => by
          rw [h r (by have := Finset.mem_range.mp hr; omega)]
          ring
  -- every term but `x₀` dies
  have hzero : ∀ x ∈ S, x ≠ x₀ → c x * Q.eval x = 0 := by
    intro x hx hne
    have : Q.eval x = 0 := by
      rw [hQ, Polynomial.eval_prod]
      exact Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hne, hx⟩) (by simp)
    rw [this, mul_zero]
  have hx₀eq : c x₀ * Q.eval x₀ = 0 := by
    have := Finset.sum_eq_single_of_mem x₀ hx₀ (fun x hx hne => hzero x hx hne)
    rw [← this]; exact hcomb
  have hQne : Q.eval x₀ ≠ 0 := by
    rw [hQ, Polynomial.eval_prod]
    refine Finset.prod_ne_zero_iff.mpr fun y hy => ?_
    have : y ≠ x₀ := (Finset.mem_erase.mp hy).1
    simpa [sub_eq_zero] using fun hcon => this hcon.symm
  exact (mul_eq_zero.mp hx₀eq).resolve_right hQne

/-- **The BCH bound for a PTE pair**: `2a ≥ w + 2`.  A nontrivial PTE pair of
degree `w` has `|A| + |B| ≥ w + 2`, because `1_A − 1_B` is a nonzero codeword
of a code with `w + 1` consecutive roots. -/
theorem IsPTE.bch_bound {w : ℕ} {A B : Finset F} (h : IsPTE w A B)
    (hne : A.Nonempty) : w + 2 ≤ A.card + B.card := by
  classical
  by_contra hlt
  set c : F → F := fun x => if x ∈ A then 1 else if x ∈ B then -1 else 0 with hc
  have hAB : (A ∪ B).card ≤ w + 1 := by
    have := Finset.card_union_le A B
    omega
  have hmom : ∀ r, r ≤ w → ∑ x ∈ A ∪ B, c x * x ^ r = 0 := by
    intro r _
    have hdisj := h.disj
    rw [Finset.sum_union hdisj]
    have hA : ∑ x ∈ A, c x * x ^ r = psum A r := by
      refine Finset.sum_congr rfl fun x hx => ?_
      simp [hc, hx]
    have hB : ∑ x ∈ B, c x * x ^ r = - psum B r := by
      have hterm : ∀ x ∈ B, c x * x ^ r = -(x ^ r) := by
        intro x hx
        have hxA : x ∉ A := Finset.disjoint_right.mp hdisj hx
        simp [hc, hxA, hx]
      rw [Finset.sum_congr rfl hterm, psum, Finset.sum_neg_distrib]
    rw [hA, hB]
    rcases Nat.eq_zero_or_pos r with hr0 | hr1
    · subst hr0
      simp only [psum, pow_zero, Finset.sum_const, nsmul_eq_mul, mul_one]
      rw [h.card_eq]
      ring
    · rw [h.psum_eq r hr1 (by omega)]
      ring
  obtain ⟨x₀, hx₀⟩ := hne
  have := eq_zero_of_moments_vanish hAB hmom x₀ (Finset.mem_union_left _ hx₀)
  simp [hc, hx₀] at this

/-- **The balanced `{−1,0,1}` constraint doubles the BCH bound**
(`MILE.PTE.FOURIER` `[FINDING]`).  The Newton floor gives `2a ≥ 2w + 2`, the
coding bound only `2a ≥ w + 2`: for `w ≥ 1` the arithmetic route is strictly
stronger, and it is the only place the group/set structure enters. -/
theorem pte_floor_beats_bch {w : ℕ} {A B : Finset F} (h : IsPTE w A B)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0) (hne : A.Nonempty) :
    w + 2 ≤ A.card + B.card ∧ 2 * w + 2 ≤ A.card + B.card := by
  have hfloor := h.card_ge hchar hne
  refine ⟨h.bch_bound hne, ?_⟩
  rw [← h.card_eq]
  omega

/-! ## 4. The blocks are the trivial solutions -/

namespace Smooth

variable (D : Smooth F)

/-- **Two distinct blocks form a PTE pair of degree `w`**, of size exactly `d`.
Since `d₀(w) ≤ 2w`, the blocks sit just above the floor `a ≥ w + 1` — they are
the extremal structured family, and the milestone is that nothing else
accumulates. -/
theorem block_isPTE {d w j j' : ℕ} (hd : d ∣ D.n) (hw : w < d)
    (hj : j < D.blockCount d) (hj' : j' < D.blockCount d) (hne : j ≠ j') :
    IsPTE w (D.block d j) (D.block d j') := by
  have hd0 : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  refine ⟨D.block_disjoint hd hj hj' hne, ?_, fun r h1 h2 => ?_⟩
  · rw [D.card_block hd hj, D.card_block hd hj']
  · have hdr : ¬ d ∣ r := fun hdvd => absurd (Nat.le_of_dvd (by omega) hdvd) (by omega)
    rw [D.psum_block_eq_zero hd hd0 hdr, D.psum_block_eq_zero hd hd0 hdr]

/-- Blocks are nonempty, so `block_isPTE` really is a nontrivial PTE pair and
the floor applies to it: `w + 1 ≤ d`. -/
theorem block_nonempty' {d j : ℕ} (hd0 : 0 < d) : (D.block d j).Nonempty :=
  D.block_nonempty hd0

end Smooth

end Proxigap.Domain
