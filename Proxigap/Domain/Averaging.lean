/-
# Proxigap.Domain.Averaging — `t`-block elimination, unconditionally

Gap `G-AVERAGING` of `Proxigap/Domain/GAPS.md`.

`Elimination.card_fibre_le_of_selector` proves

```text
        Λ_max(m, w)  ≤  C(B, t) · 2^{(B−t)·d}
```

**given** a rule that picks, for each `M` in the fibre, a set of `t` blocks
meeting `M` in at most `w` points.  `Elimination.exists_light_block` discharges
that rule for `t = 1` — one block of below-average occupancy exists by
pigeonhole — so only `IT.INJECTIVITY` was unconditional.  General `t` needed

> among `B` numbers summing to `m`, some `t` of them sum to at most `t·m/B`,

which the register recorded as "provable by double counting over
`powersetCard` … not written".  It is written here.

## The two steps

`sum_sum_powersetCard` is the double count, in the form that avoids all
division:

```text
        Σ_{T ∈ powersetCard (t+1) s}  Σ_{j ∈ T} f j
              =  C(|s| − 1, t) · Σ_{j ∈ s} f j
```

— each `j` lies in `C(|s|−1, t)` of the `(t+1)`-subsets
(`Finset.card_filter_powersetCard_subset`).  `exists_powersetCard_sum_le` is
the extremal consequence: the minimising `T` satisfies

```text
        |s| · Σ_{j ∈ T} f j  ≤  t · Σ_{j ∈ s} f j ,
```

by cancelling `C(|s|, t) > 0` against the Vandermonde-style identity
`|s| · C(|s|−1, t−1) = C(|s|, t) · t` (`Nat.add_one_mul_choose_eq`).

Both are statements about an arbitrary `Finset` and an arbitrary `ℕ`-valued
weight; nothing in them knows about the domain.

## The consequence

`lambdaMax_le_tblock` is `MILE.TBLOCK` as a theorem rather than an
implication: for every `t ≤ B`,

```text
        t · m < (w + 1) · B      ⟹      Λ_max(m, w) ≤ C(B, t) · 2^{(B−t)·d} .
```

At `t = 1` this is exactly `Elimination.lambdaMax_le_injectivity`.

## The trade-off, also as a theorem

With the whole `t`-family unconditional, the optimisation over `t` becomes a
statement about proved theorems rather than a heuristic, and `tblock_step_le`
makes it exact:

```text
        B − t ≤ (t+1)·2^d   ⟹   C(B,t+1)·2^{(B−t−1)d} ≤ C(B,t)·2^{(B−t)d}
```

— raising `t` by one costs `log₂((B−t)/(t+1))` bits of index and saves `d` bits
of residue, so it pays exactly while `B − t ≤ (t+1)·2^d`.  Since `d = d₀(w)` is
a power of two exceeding `w` and `B = n/d`, that holds for every `t ≥ 0` as
soon as `n ≤ d·2^d`, which is the whole range of interest; it can fail for
`d = 1`.  In the other direction the occupancy hypothesis `t·m < (w+1)·B` caps
`t` from above.  Both bounds on `t` are now checkable arithmetic.

## And what it can never buy

Closing the averaging step makes the whole `t`-family unconditional.  It also
makes the family's ceiling statable, and two theorems state it.

**`tblock_le_one_of_balanced`.**  If `2m ≥ n` then `t·m < (w+1)·B ≤ d·B = n`
forces `t ≤ 1`.  At half agreement or above — and by `Duality.lambdaMax_compl`
that is the extremal point, the one the milestone lives at — the `t`-family
*is* `IT.INJECTIVITY`.  General `t` adds nothing exactly where strength was
wanted.

**`two_pow_le_tblock`.**  For any `m > w` and any admissible `t`,

```text
        C(B,t)·2^{(B−t)d}  ≥  2^{d₀(w)} .
```

At least one block always survives elimination (`tblock_lt_blockCount`) and
contributes its full `2^d` of residue.  Since `d₀(w) > w`, **no `t` proves
better than `2^w`**, at any parameters above the injectivity threshold.  A
`poly(n)` bound would need `w = O(log n)`; the open window has `w = 2γn`.

## Where the route *is* real

None of that contradicts `MILE.TBLOCK`'s measured gains, and it should not be
read as doing so.  When `w` is comparable to `n/B` — the corpus's `B = 4`
framing — the bound sits essentially *on* the `2^{d₀}` floor and beats both
standing baselines: at `n = 4096, B = 4, w = 1023, m = 1024, t = 3` it gives
`2^{1026}` against the trivial `C(n,m) = 2^{3317}` (`lambdaMax_le_choose`) and
`IT.INJECTIVITY`'s `2^{3074}`.  The gain is real, `t = 3 > 1` is genuinely
used, and the floor theorem explains *why* it is `2^{1024}`-shaped.

What the floor also says is that this is as good as it gets: the optimum is the
floor, the floor is `2^{d₀(w)}`, and at the milestone `d₀(w) ≈ 2γn`.

`G-AVERAGING` was recorded as a missing proof.  It was, the proof is here, and
what it establishes is the boundary of the route rather than an extension of
it: the implication is now a theorem, so nobody re-derives it, and the ceiling
is a theorem, so nobody optimises `t` hoping for more.  Full comparison against
both baselines, in both regimes: `experiments/tblock_optimal_t.py`.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Elimination
import Proxigap.Domain.Duality

namespace Proxigap.Domain

open Finset

/-! ## 1. The double count -/

section Averaging

variable {ι : Type*} [DecidableEq ι]

/-- **The double count.**  Summing `Σ_{j ∈ T} f j` over all `(t+1)`-subsets `T`
of `s` counts each `j ∈ s` once for every `(t+1)`-subset containing it, and
there are `C(|s| − 1, t)` of those. -/
theorem sum_sum_powersetCard (s : Finset ι) (f : ι → ℕ) (t : ℕ) :
    ∑ T ∈ s.powersetCard (t + 1), ∑ j ∈ T, f j
      = (s.card - 1).choose t * ∑ j ∈ s, f j := by
  classical
  calc ∑ T ∈ s.powersetCard (t + 1), ∑ j ∈ T, f j
      = ∑ T ∈ s.powersetCard (t + 1), ∑ j ∈ s, if j ∈ T then f j else 0 := by
        refine Finset.sum_congr rfl fun T hT => ?_
        rw [Finset.sum_ite_mem,
          Finset.inter_eq_right.mpr (Finset.mem_powersetCard.mp hT).1]
    _ = ∑ j ∈ s, ∑ T ∈ s.powersetCard (t + 1), if j ∈ T then f j else 0 :=
        Finset.sum_comm
    _ = ∑ j ∈ s, (s.card - 1).choose t * f j := by
        refine Finset.sum_congr rfl fun j hj => ?_
        rw [← Finset.sum_filter, Finset.sum_const, smul_eq_mul]
        congr 1
        have hfil : (s.powersetCard (t + 1)).filter (fun T => j ∈ T)
            = (s.powersetCard (t + 1)).filter (fun T => {j} ⊆ T) := by
          exact Finset.filter_congr fun T _ => by
            rw [Finset.singleton_subset_iff]
        rw [hfil, Finset.card_filter_powersetCard_subset {j} s (t + 1)
          (Finset.singleton_subset_iff.mpr hj) (by simp)]
        simp
    _ = (s.card - 1).choose t * ∑ j ∈ s, f j := (Finset.mul_sum _ _ _).symm

/-- **The averaging step** (`G-AVERAGING`).  Among `|s|` nonnegative weights,
some `t` of them carry at most a `t/|s|` share of the total:

```text
        |s| · Σ_{j ∈ T} f j  ≤  t · Σ_{j ∈ s} f j        for some `T` of size `t`.
```

Division-free, so it is usable directly as an occupancy hypothesis. -/
theorem exists_powersetCard_sum_le (s : Finset ι) (f : ι → ℕ) {t : ℕ}
    (ht : t ≤ s.card) :
    ∃ T ∈ s.powersetCard t, s.card * (∑ j ∈ T, f j) ≤ t * ∑ j ∈ s, f j := by
  classical
  match t, ht with
  | 0, _ => exact ⟨∅, Finset.mem_powersetCard.mpr ⟨Finset.empty_subset _, rfl⟩, by simp⟩
  | (t + 1), ht =>
    set P := s.powersetCard (t + 1) with hP
    have hPne : P.Nonempty := Finset.powersetCard_nonempty.mpr ht
    obtain ⟨T₀, hT₀, hmin⟩ := Finset.exists_min_image P (fun T => ∑ j ∈ T, f j) hPne
    refine ⟨T₀, hT₀, ?_⟩
    have hspos : 0 < s.card := lt_of_lt_of_le (Nat.succ_pos t) ht
    have hchoose : 0 < s.card.choose (t + 1) := Nat.choose_pos ht
    -- `C(|s|, t+1)` copies of the minimum are at most the double count
    have hmul : s.card.choose (t + 1) * (∑ j ∈ T₀, f j)
        ≤ (s.card - 1).choose t * ∑ j ∈ s, f j := by
      rw [← sum_sum_powersetCard s f t]
      calc s.card.choose (t + 1) * (∑ j ∈ T₀, f j)
          = ∑ _T ∈ P, ∑ j ∈ T₀, f j := by
            rw [Finset.sum_const, smul_eq_mul, hP, Finset.card_powersetCard]
        _ ≤ ∑ T ∈ P, ∑ j ∈ T, f j := Finset.sum_le_sum fun T hT => hmin T hT
    -- and `|s| · C(|s|−1, t) = C(|s|, t+1) · (t+1)`
    have hvander : s.card * (s.card - 1).choose t = s.card.choose (t + 1) * (t + 1) := by
      have h := Nat.add_one_mul_choose_eq (s.card - 1) t
      rwa [Nat.sub_add_cancel hspos] at h
    refine Nat.le_of_mul_le_mul_left ?_ hchoose
    calc s.card.choose (t + 1) * (s.card * ∑ j ∈ T₀, f j)
        = s.card * (s.card.choose (t + 1) * ∑ j ∈ T₀, f j) := by ring
      _ ≤ s.card * ((s.card - 1).choose t * ∑ j ∈ s, f j) :=
          Nat.mul_le_mul_left _ hmul
      _ = (s.card * (s.card - 1).choose t) * ∑ j ∈ s, f j := by ring
      _ = s.card.choose (t + 1) * ((t + 1) * ∑ j ∈ s, f j) := by rw [hvander]; ring

/-- **Raising `t` improves the bound** exactly while `B − t ≤ (t+1)·2^d`: the
index factor grows by `(B−t)/(t+1)` and the residue factor shrinks by `2^d`.
No field or domain input — pure arithmetic on the bound. -/
theorem tblock_step_le {B t d : ℕ} (h : B - t ≤ (t + 1) * 2 ^ d) :
    B.choose (t + 1) * 2 ^ ((B - (t + 1)) * d) ≤ B.choose t * 2 ^ ((B - t) * d) := by
  rcases Nat.lt_or_ge t B with hlt | hge
  · -- `C(B,t+1) ≤ C(B,t)·2^d`, and the residue exponent drops by exactly `d`
    have hstep : B.choose (t + 1) ≤ B.choose t * 2 ^ d := by
      refine Nat.le_of_mul_le_mul_right ?_ (Nat.succ_pos t)
      calc B.choose (t + 1) * (t + 1) = B.choose t * (B - t) := Nat.choose_succ_right_eq B t
        _ ≤ B.choose t * ((t + 1) * 2 ^ d) := Nat.mul_le_mul_left _ h
        _ = B.choose t * 2 ^ d * (t + 1) := by ring
    have hexp : (B - t) * d = (B - (t + 1)) * d + d := by
      have : B - t = (B - (t + 1)) + 1 := by omega
      rw [this]; ring
    calc B.choose (t + 1) * 2 ^ ((B - (t + 1)) * d)
        ≤ B.choose t * 2 ^ d * 2 ^ ((B - (t + 1)) * d) :=
          Nat.mul_le_mul_right _ hstep
      _ = B.choose t * 2 ^ ((B - t) * d) := by rw [hexp, pow_add]; ring
  · simp [Nat.choose_eq_zero_of_lt (by omega : B < t + 1)]

end Averaging

/-! ## 2. Light block families -/

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-- The occupancy of a *family* of blocks is the sum of the occupancies. -/
theorem card_inter_blockUnion {d : ℕ} {T : Finset ℕ} {M : Finset F} (hd : d ∣ D.n)
    (hT : ∀ j ∈ T, j < D.blockCount d) :
    (M ∩ D.blockUnion d T).card = ∑ j ∈ T, (M ∩ D.block d j).card := by
  classical
  rw [blockUnion, Finset.inter_biUnion]
  refine Finset.card_biUnion fun a ha b hb hab => ?_
  exact Finset.disjoint_of_subset_left Finset.inter_subset_right
    (Finset.disjoint_of_subset_right Finset.inter_subset_right
      (D.block_disjoint hd (hT a ha) (hT b hb) hab))

/-- **`t` light blocks exist** — the general-`t` replacement for
`Elimination.exists_light_block`.  Among the `B` blocks holding `m` points of
`M` between them, some `t` of them hold at most `t·m/B` between them. -/
theorem exists_light_blocks {d m t : ℕ} {M : Finset F} (hd : d ∣ D.n) (hd0 : 0 < d)
    (hM : M ⊆ D.pts) (hcard : M.card = m) (ht : t ≤ D.blockCount d) :
    ∃ T ⊆ range (D.blockCount d), T.card = t ∧
      D.blockCount d * (M ∩ D.blockUnion d T).card ≤ t * m := by
  classical
  set B := D.blockCount d with hB
  obtain ⟨T, hTmem, hTle⟩ := exists_powersetCard_sum_le (t := t) (range B)
    (fun j => (M ∩ D.block d j).card) (by rw [Finset.card_range]; exact ht)
  rw [Finset.mem_powersetCard] at hTmem
  refine ⟨T, hTmem.1, hTmem.2, ?_⟩
  rw [D.card_inter_blockUnion hd fun j hj => mem_range.mp (hTmem.1 hj)]
  rw [Finset.card_range] at hTle
  rw [← D.sum_occupancy hd hd0 hM hcard]
  exact hTle

/-! ## 3. `MILE.TBLOCK`, unconditionally -/

/-- **`t`-block elimination** (`MILE.TBLOCK`), with the averaging step
discharged:

```text
        t·m < (w+1)·B      ⟹      Λ_max(m, w) ≤ C(B, t) · 2^{(B−t)·d} .
```

`Elimination.card_fibre_le_of_selector` supplied the counting; the missing
ingredient was a rule producing `t` blocks of below-average occupancy for
*every* member of the fibre, and `exists_light_blocks` is that rule.  The
selector here is the concrete one: the lexicographically least such family,
picked by `Nat.find` on an encoding-free `Finset` choice.

At `t = 1` this is `Elimination.lambdaMax_le_injectivity`. -/
theorem lambdaMax_le_tblock [Fintype F] {d w m t : ℕ}
    (hd : d ∣ D.n) (hd0 : 0 < d) (ht : t ≤ D.blockCount d)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hocc : t * m < (w + 1) * D.blockCount d) :
    D.lambdaMax m w
      ≤ (D.blockCount d).choose t * 2 ^ ((D.blockCount d - t) * d) := by
  classical
  set B := D.blockCount d with hB
  refine Finset.sup_le fun z _ => ?_
  -- the selector: any `t`-family of blocks that is light for `M`
  set Good : Finset F → Finset ℕ → Prop := fun M T =>
    T ⊆ range B ∧ T.card = t ∧ B * (M ∩ D.blockUnion d T).card ≤ t * m with hGood
  set sel : Finset F → Finset ℕ := fun M =>
    if h : ∃ T, Good M T then h.choose else ∅ with hsel
  refine D.card_fibre_le_of_selector hd hchar sel ?_
  intro M hM
  rw [mem_fibre] at hM
  have hex : ∃ T, Good M T := by
    obtain ⟨T, hTsub, hTcard, hTle⟩ :=
      D.exists_light_blocks hd hd0 hM.1.1 hM.1.2 ht
    exact ⟨T, hTsub, hTcard, hTle⟩
  have hval : sel M = hex.choose := by rw [hsel]; simp [hex]
  obtain ⟨hsub, hcard, hle⟩ := hex.choose_spec
  refine ⟨by rw [hval]; exact hsub, by rw [hval]; exact hcard, ?_⟩
  rw [hval]
  -- `B · |M ∩ ⋃T| ≤ t·m < (w+1)·B`, so `|M ∩ ⋃T| ≤ w`
  have hlt : (M ∩ D.blockUnion d hex.choose).card * B < (w + 1) * B := by
    rw [Nat.mul_comm]
    exact lt_of_le_of_lt hle hocc
  exact Nat.lt_succ_iff.mp (Nat.lt_of_mul_lt_mul_right hlt)

/-- **The trivial counting bound**, stated so the comparison below is between
theorems: a fibre is a set of `m`-subsets, so `Λ_max(m,w) ≤ C(n,m)`. -/
theorem lambdaMax_le_choose [Fintype F] (m w : ℕ) : D.lambdaMax m w ≤ D.n.choose m := by
  refine Finset.sup_le fun z _ => ?_
  have hsub : D.fibre m w z ⊆ D.pts.powersetCard m := by
    intro M hM
    rw [mem_fibre] at hM
    exact Finset.mem_powersetCard.mpr hM.1
  calc (D.fibre m w z).card ≤ (D.pts.powersetCard m).card := Finset.card_le_card hsub
    _ = D.n.choose m := by rw [Finset.card_powersetCard, card_pts]

omit [DecidableEq F] in
/-- **Above the injectivity threshold, not every block can be eliminated.**
`w < m` and the occupancy hypothesis force `t < B`. -/
theorem tblock_lt_blockCount {d w m t : ℕ} (hw : w < m)
    (hocc : t * m < (w + 1) * D.blockCount d) : t < D.blockCount d := by
  have h : t * (w + 1) < (w + 1) * D.blockCount d :=
    lt_of_le_of_lt (Nat.mul_le_mul_left t hw) hocc
  rw [Nat.mul_comm t] at h
  exact Nat.lt_of_mul_lt_mul_left h

omit [DecidableEq F] in
/-- **At balanced agreement the whole `t`-family collapses to `t ≤ 1`.**

If `2m ≥ n` then the occupancy hypothesis `t·m < (w+1)·B` forces `t ≤ 1`,
because `(w+1)·B ≤ d·B = n ≤ 2m`.  So at half agreement or above, `t`-block
elimination *is* `IT.INJECTIVITY` and nothing more — and by
`Duality.lambdaMax_compl` the balanced point `m = n/2` is the extremal one, the
place the milestone lives.

Closing `G-AVERAGING` therefore adds no strength exactly where strength was
wanted.  `experiments/tblock_optimal_t.py` shows this directly: at `m = n/2`
the best admissible `t` is `1` (or `0`) at every `n` and every `w` tested, and
the `t`-block column equals the `IT.INJECTIVITY` column to the digit. -/
theorem tblock_le_one_of_balanced {d w m t : ℕ} (hd : d ∣ D.n) (hw : w < d)
    (hm : D.n ≤ 2 * m) (hn : 0 < D.n) (hocc : t * m < (w + 1) * D.blockCount d) :
    t ≤ 1 := by
  have hBd : D.blockCount d * d = D.n := D.blockCount_mul hd
  have h1 : (w + 1) * D.blockCount d ≤ D.n := by
    have : (w + 1) * D.blockCount d ≤ d * D.blockCount d :=
      Nat.mul_le_mul_right _ hw
    rw [Nat.mul_comm d, hBd] at this
    exact this
  have hmpos : 0 < m := by omega
  have : t * m < 2 * m := by omega
  have ht2 : t < 2 := Nat.lt_of_mul_lt_mul_right (by rwa [Nat.mul_comm t, Nat.mul_comm 2] at this)
  omega

omit [DecidableEq F] in
/-- **The floor of the whole `t`-family** (`G-AVERAGING`).  For every `m` above
the injectivity threshold and every admissible `t`,

```text
        2^{d₀(w)}   ≤   C(B, t) · 2^{(B−t)·d} .
```

At least one block always survives elimination (`tblock_lt_blockCount`), and it
contributes its full `2^d` of residue.  Since `d = d₀(w) > w`, **`t`-block
elimination can never prove better than `2^w`, for any `t`, at any parameters
with `m > w`.**

This is the sharp ceiling of the route, and it says exactly where the route can
and cannot live:

* It **can** be strong when `w` is comparable to `n/B` — the corpus's `B = 4`
  framing.  There the bound really is about `2^{d₀}` and really does beat both
  standing baselines: at `n = 4096, B = 4, w = 1023, m = 1024, t = 3` it gives
  `2^{1026}` against `C(n,m) = 2^{3317}` and `IT.INJECTIVITY`'s `2^{3074}`.
  `MILE.TBLOCK`'s measured gains are real.
* It **cannot** reach the milestone.  A `poly(n)` bound needs
  `2^{d₀(w)} ≤ poly(n)`, i.e. `w = O(log n)`; the open window has `w = 2γn`
  linear in `n`.  So the entire `t`-family is exponential there, for every `t`,
  unconditionally — and no sharpening of the averaging step can change it,
  because the obstruction is one surviving block, not the selection rule.

`experiments/tblock_optimal_t.py` finds the optimum sitting essentially *on*
this floor (`m` just above `d₀`, bound `≈ 2^{d₀}`) at every point tested, so the
inequality is not slack. -/
theorem two_pow_le_tblock {d w m t : ℕ} (hw : w < m) (ht : t ≤ D.blockCount d)
    (hocc : t * m < (w + 1) * D.blockCount d) :
    2 ^ d ≤ (D.blockCount d).choose t * 2 ^ ((D.blockCount d - t) * d) := by
  have hlt : t < D.blockCount d := D.tblock_lt_blockCount hw hocc
  have hd : d ≤ (D.blockCount d - t) * d := by
    calc d = 1 * d := (Nat.one_mul d).symm
      _ ≤ (D.blockCount d - t) * d := Nat.mul_le_mul_right _ (by omega)
  calc (2:ℕ) ^ d ≤ 2 ^ ((D.blockCount d - t) * d) := Nat.pow_le_pow_right (by norm_num) hd
    _ = 1 * 2 ^ ((D.blockCount d - t) * d) := (Nat.one_mul _).symm
    _ ≤ (D.blockCount d).choose t * 2 ^ ((D.blockCount d - t) * d) :=
        Nat.mul_le_mul_right _ (Nat.one_le_iff_ne_zero.mpr (Nat.choose_pos ht).ne')

omit [DecidableEq F] in
/-- **The residue exponent, in `d/m` form.**  Whenever the selector hypothesis
`t*m < (w+1)*B` holds and `w < d`,

```text
        (B - t)*d  >=  n * (1 - d/m)          (written division-free)
```

so the bound `C(B,t)*2^{(B-t)d}` is at least `2^{n(1-d/m)}` for every
admissible `t`.  This is the `n`-relative reading of `two_pow_le_tblock`: the
route is informative only when `d = d0(w)` is comparable to `m`, which is the
`B = 4` regime and not the milestone regime.

Measured at `n = 4096, w = 31` (`d = 32, B = 128`, so `d/m` is tiny): at
`m = n/2` only `t = 1` is admissible and the bound is `2^4071` against the
trivial `2^4096`; at `m = n/4`, `t = 3` gives `2^4018`, which
`lambdaMax_le_choose`'s `C(n,m) = 2^3317` beats outright.  Contrast
`n = 4096, B = 4, w = 1023, m = 1024`, where `d/m` is `1` and the bound is
`2^1026` against `C(n,m) = 2^3317`. -/
theorem tblock_residue_ge {d w m t : ℕ} (hd : d ∣ D.n) (ht : t ≤ D.blockCount d)
    (hw : w < d) (hocc : t * m < (w + 1) * D.blockCount d) :
    m * D.n ≤ m * ((D.blockCount d - t) * d) + d * D.n := by
  set B := D.blockCount d with hB
  have hBd : B * d = D.n := D.blockCount_mul hd
  have hsplit : (B - t) * d + t * d = D.n := by
    rw [← Nat.add_mul, Nat.sub_add_cancel ht, hBd]
  have htm : t * m ≤ D.n := by
    have h1 : (w + 1) * B ≤ d * B := Nat.mul_le_mul_right _ hw
    rw [Nat.mul_comm d B, hBd] at h1
    omega
  calc m * D.n = m * ((B - t) * d + t * d) := by rw [hsplit]
    _ = m * ((B - t) * d) + d * (t * m) := by ring
    _ ≤ m * ((B - t) * d) + d * D.n := Nat.add_le_add_left (Nat.mul_le_mul_left _ htm) _

/-- **Duality doubles the reachable `t`.**  `Λ_max(m,w) = Λ_max(n−m,w)`
(`Duality.lambdaMax_compl`), so `t`-block elimination may be run at whichever of
`m`, `n−m` is smaller — and the occupancy hypothesis `t·m < (w+1)·B` is the
binding constraint, capping `t` at roughly `n/m`.  Above half agreement that is
a factor-two gain in the reachable `t`, for free.

This is the point of having both theorems in the same vocabulary: the
composition is four lines and needed no new mathematics. -/
theorem lambdaMax_le_tblock_compl [Fintype F] {d w m t : ℕ}
    (hd : d ∣ D.n) (hd0 : 0 < d) (ht : t ≤ D.blockCount d) (hwn : w < D.n)
    (hm : m ≤ D.n) (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hocc : t * (D.n - m) < (w + 1) * D.blockCount d) :
    D.lambdaMax m w
      ≤ (D.blockCount d).choose t * 2 ^ ((D.blockCount d - t) * d) := by
  rw [← D.lambdaMax_compl hwn hm]
  exact D.lambdaMax_le_tblock hd hd0 ht hchar hocc

end Smooth

end Proxigap.Domain
