/-
# Proxigap.Domain.Triple — breaking the frustration: the third moment and where it splits

`THERMO.FRUSTRATION.NOT.CRYSTAL` identified the adversary as the commensurate,
defect-free, maximally ordered configuration, and `EXTREMAL.BALANCED` proved that
at saturation the covering multiplicity is pinned to `{q, q+1}`.  Everything in
that description is a function of the **sphere profile**, and every bound in this
directory that stalls at Johnson is a function of the profile too.

The order-by-disorder move is to find a constraint the profile cannot see.  The
first one is the **third moment**: pair intersections are already spent
(`Coupling.sum_covMult_sq_le`), but *triple* intersections are a genuinely new
parameter.

## The identity

`sum_covMult_cube` is the exact third moment, by the same Fubini as the second:

```text
        Σ_x N(x)³  =  Σ_{c,c',c'' ∈ Λ} |A_c ∩ A_{c'} ∩ A_{c''}| .
```

and `nested_triple_le` bounds the pairwise-distinct part by `L(L−1)(L−2)·t`, where
`t` bounds triple intersections.

## Where it splits — and it beats Johnson on one side

Run the `j`-th moment with `τ_j` the normalised `j`-wise intersection bound.  The
constraint bites when `μ^j > τ_j`, i.e. `δ < 1 − τ_j^{1/j}`.  At `ρ = 1/2`, so
`K = (k−1)/n ≈ 1/2`:

```text
    j = 2,  τ = K            δ < 0.2929      the Johnson bound
    j = 3,  τ = K            δ < 0.2063      worse — the line-like regime
    j = 3,  τ = K^{3/2}      δ < 0.2929      the crossover, exactly Johnson
    j = 3,  τ = K²           δ < 0.3700      generic triples — PAST JOHNSON
```

So the degenerate manifold **splits at `t = K^{3/2}·n`**:

* **`t` small** (triples behave like independent pairs, `τ ≈ K²`): the third
  moment reaches `δ < 0.370`, well past Johnson's `0.2929`.
* **`t` large** (`τ ≈ K`, all triple intersections as big as pairs): by
  `Cocycle.agreementSet_inter_eq` the three pairwise zero sets of a triple
  coincide, which is the **line** configuration — and lines are exactly what
  `Occupancy.card_le_of_line` and `Thin.card_le_of_thin` handle, to `δ_min`.

The two regimes are complementary, and each is beaten by a different bound.  That
is what breaking the frustration looks like: the degenerate manifold is not
uniform, and the parameter that separates it is invisible to the profile.

## What is and is not proved here

Proved: the identity, and the bound on the pairwise-distinct triple sum.

**Not proved**: that `Σ_x N(N−1)(N−2)` equals the pairwise-distinct triple sum —
the falling-factorial expansion `x³ = x^{(3)} + 3x^{(2)} + x^{(1)}` applied under
the sum.  That step is routine inclusion–exclusion and is what would turn the
table above into a theorem.  **Also not proved**: that `t ≤ K^{3/2}·n` for any
particular configuration, which is the whole content of the dichotomy.  The
numbers above are arithmetic on the moment inequality, not bounds on `RS[F, μ_n, k]`.

## The crossover, checked — and REFUTED

§3 settles it, negatively.  `spread_triple_ge`: take the received word to be a
member of `Concentration.spread` itself; then every other member's agreement set
contains the whole collapse locus `{x : Q(x) = 1}`, so every triple intersection
does.  With `Q = X^j` that is `μ_j`, of size `j`, and `j` may be taken up to
`k − 1`.  **So `t/n` reaches `K`, well above the crossover `K^{3/2} = 0.354`.**

The third moment therefore does **not** improve on Johnson in general, and the
`δ < 0.370` row of the table above is unreachable without an extra hypothesis.
The prediction was wrong, and it was wrong for the reason everything else here is:
the witness is a **line**, all differences proportional to `1 − Q`.

What survives is the dichotomy in its only defensible form — `t` large means
line-like, and lines are handled to `δ_min` by `Occupancy.card_le_of_line` and
`Thin.card_le_of_thin`.  What is refuted is the hope that `t` is *generically*
small enough to be assumed.  `inter3_le_codeword_agree` says why in one line: `t`
is bounded by a pairwise agreement of two **codewords**, and that is exactly the
quantity `κ` the whole directory has been unable to move.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Depth

namespace Proxigap.Domain

open Finset

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α]

/-! ## 1. The third moment, exactly -/

omit [Fintype F] in
/-- **The third moment.**  `Σ_x N(x)³ = Σ_{c,c',c''} |A_c ∩ A_{c'} ∩ A_{c''}|` —
the same double counting as `Coupling.sum_covMult_sq`, one level up.  Triple
intersections are the first quantity in this directory that the sphere profile
does not determine. -/
theorem sum_covMult_cube (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) :
    ∑ x, D.covMult Λ f x ^ 3
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, ∑ c'' ∈ Λ,
          (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card := by
  classical
  have hpt : ∀ x : ↥D.pts, D.covMult Λ f x ^ 3
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, ∑ c'' ∈ Λ,
          (if f x = c x then 1 else 0) * (if f x = c' x then 1 else 0)
            * (if f x = c'' x then (1 : ℕ) else 0) := by
    intro x
    rw [pow_succ, sq, covMult, Finset.card_filter, Finset.sum_mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun c' _ => ?_
    rw [Finset.mul_sum]
  have hinner : ∀ c c' c'' : ↥D.pts → α,
      ∑ x, (if f x = c x then 1 else 0) * (if f x = c' x then 1 else 0)
          * (if f x = c'' x then (1 : ℕ) else 0)
        = (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card := by
    intro c c' c''
    rw [agreementSet, agreementSet, agreementSet, ← Finset.filter_and, ← Finset.filter_and,
      Finset.card_filter]
    refine Finset.sum_congr rfl fun x _ => ?_
    by_cases h1 : f x = c x <;> by_cases h2 : f x = c' x <;> by_cases h3 : f x = c'' x <;>
      simp_all
  calc ∑ x, D.covMult Λ f x ^ 3
      = ∑ x, ∑ c ∈ Λ, ∑ c' ∈ Λ, ∑ c'' ∈ Λ,
          (if f x = c x then 1 else 0) * (if f x = c' x then 1 else 0)
            * (if f x = c'' x then (1 : ℕ) else 0) :=
        Finset.sum_congr rfl fun x _ => hpt x
    _ = ∑ c ∈ Λ, ∑ c' ∈ Λ, ∑ c'' ∈ Λ, ∑ x,
          (if f x = c x then 1 else 0) * (if f x = c' x then 1 else 0)
            * (if f x = c'' x then (1 : ℕ) else 0) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun c _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun c' _ => ?_
        rw [Finset.sum_comm]
    _ = _ := Finset.sum_congr rfl fun c _ => Finset.sum_congr rfl fun c' _ =>
        Finset.sum_congr rfl fun c'' _ => hinner c c' c''

/-! ## 2. The triple parameter -/

omit [Fintype F] in
/-- **The pairwise-distinct triple sum, in terms of the triple parameter `t`.**

`t` is the analogue of `Cocycle`'s `κ` one level up, and the table in the module
docstring is arithmetic on it: at `ρ = 1/2` the third moment beats Johnson exactly
when `t < K^{3/2}·n`. -/
theorem nested_triple_le {Λ : Finset (↥D.pts → α)} {t : ℕ} {f : ↥D.pts → α}
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, ∀ c'' ∈ Λ, c ≠ c' → c ≠ c'' → c' ≠ c'' →
      (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card ≤ t) :
    ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, ∑ c'' ∈ (Λ.erase c).erase c',
        (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
      ≤ Λ.card * (Λ.card - 1) * (Λ.card - 2) * t := by
  classical
  have hrow : ∀ c ∈ Λ, ∑ c' ∈ Λ.erase c, ∑ c'' ∈ (Λ.erase c).erase c',
      (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
      ≤ (Λ.card - 1) * ((Λ.card - 2) * t) := by
    intro c hc
    have hin : ∀ c' ∈ Λ.erase c, ∑ c'' ∈ (Λ.erase c).erase c',
        (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
        ≤ (Λ.card - 2) * t := by
      intro c' hc'
      have hcc' : c ≠ c' := fun h => (Finset.mem_erase.mp hc').1 h.symm
      calc ∑ c'' ∈ (Λ.erase c).erase c',
            (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
          ≤ ∑ _c'' ∈ (Λ.erase c).erase c', t := by
            refine Finset.sum_le_sum fun c'' hc'' => ?_
            have h2 := Finset.mem_of_mem_erase hc''
            exact hag c hc c' (Finset.mem_of_mem_erase hc') c''
              (Finset.mem_of_mem_erase h2) hcc'
              (fun h => (Finset.mem_erase.mp h2).1 h.symm)
              (fun h => (Finset.mem_erase.mp hc'').1 h.symm)
        _ = ((Λ.erase c).erase c').card * t := by rw [Finset.sum_const, smul_eq_mul]
        _ = (Λ.card - 2) * t := by
            rw [Finset.card_erase_of_mem hc', Finset.card_erase_of_mem hc,
              Nat.sub_sub]
    calc ∑ c' ∈ Λ.erase c, ∑ c'' ∈ (Λ.erase c).erase c',
          (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
        ≤ ∑ _c' ∈ Λ.erase c, (Λ.card - 2) * t := Finset.sum_le_sum hin
      _ = (Λ.erase c).card * ((Λ.card - 2) * t) := by rw [Finset.sum_const, smul_eq_mul]
      _ = (Λ.card - 1) * ((Λ.card - 2) * t) := by rw [Finset.card_erase_of_mem hc]
  calc ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, ∑ c'' ∈ (Λ.erase c).erase c',
        (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
      ≤ ∑ _c ∈ Λ, (Λ.card - 1) * ((Λ.card - 2) * t) := Finset.sum_le_sum hrow
    _ = Λ.card * ((Λ.card - 1) * ((Λ.card - 2) * t)) := by
        rw [Finset.sum_const, smul_eq_mul]
    _ = Λ.card * (Λ.card - 1) * (Λ.card - 2) * t := by ring

/-! ## 3. The crossover is refuted — and the witness is the line again -/

omit [Fintype F] in
/-- **The triple parameter is bounded by pairwise *codeword* agreement.**

`A_c ∩ A_{c'} ⊆ {x : c(x) = c'(x)}`, since both equal `f(x)` there.  So `t` is
never larger than a pairwise agreement of two codewords — and never smaller than
it either, on the family below. -/
theorem inter3_le_codeword_agree (f c c' c'' : ↥D.pts → α) :
    (D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'').card
      ≤ (D.agreementSet c c').card := by
  classical
  refine Finset.card_le_card fun x hx => ?_
  rw [Finset.mem_inter, Finset.mem_inter] at hx
  rw [D.mem_agreementSet]
  have h1 := (D.mem_agreementSet).mp hx.1.1
  have h2 := (D.mem_agreementSet).mp hx.1.2
  exact h1.symm.trans h2

/-- **The crossover `t < K^{3/2}·n` is false as a universal bound.**

Take the received word to be a member of `Concentration.spread` itself.  Then for
every other member, the agreement set contains the whole collapse locus
`{x : Q(x) = 1}` — so **every** triple intersection does too.  With `Q = X^j` that
locus is `μ_j`, of size `j`, and `j` may be taken up to `k − 1`.

Hence `t/n` reaches `K`, well above the crossover `K^{3/2} = 0.354` at `ρ = 1/2`.
The third moment therefore does **not** improve on Johnson in general.

The witness is, once again, a **line**: all differences are proportional to
`1 − Q`.  So the dichotomy of §2 survives in the only form it can — `t` large
means line-like, and lines are handled to `δ_min` by `Occupancy.card_le_of_line`
and `Thin.card_le_of_thin`. What is refuted is the hope that `t` is *generically*
small enough to be assumed. -/
theorem spread_triple_ge (Q : Polynomial F) (β l₀ l₁ l₂ l₃ : F) :
    (univ.filter fun x : ↥D.pts => Q.eval (x : F) = 1).card
      ≤ (D.agreementSet (D.spreadWord Q β l₀) (D.spreadWord Q β l₁)
          ∩ D.agreementSet (D.spreadWord Q β l₀) (D.spreadWord Q β l₂)
          ∩ D.agreementSet (D.spreadWord Q β l₀) (D.spreadWord Q β l₃)).card := by
  classical
  refine Finset.card_le_card fun x hx => ?_
  have hQ : Q.eval (x : F) = 1 := (Finset.mem_filter.mp hx).2
  have hval : ∀ l : F, D.spreadWord Q β l x = β :=
    fun l => D.spreadWord_eq_of_eval_one hQ β l
  refine Finset.mem_inter.mpr ⟨Finset.mem_inter.mpr ⟨?_, ?_⟩, ?_⟩ <;>
    exact D.mem_agreementSet.mpr (by rw [hval, hval])

/-! ## 4. Attacking `κ` where it is attackable: triple-freeness -/

/-- **No three list elements agree with `f` at a common point.** -/
def TripleFree (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) : Prop :=
  ∀ c ∈ Λ, ∀ c' ∈ Λ, ∀ c'' ∈ Λ, c ≠ c' → c ≠ c'' → c' ≠ c'' →
    D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'' = ∅

omit [Fintype F] in
/-- **One row costs `n`, not `(L−1)·κ`.**

Under triple-freeness the sets `A_c ∩ A_{c'}`, for `c'` ranging over the rest of
the list, are **pairwise disjoint** — their pairwise intersections are exactly the
triple sets — and they all sit inside the domain.  So the row sums to at most `n`
however large `κ` is. -/
theorem row_le_n_of_tripleFree {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α}
    (htf : D.TripleFree Λ f) {c : ↥D.pts → α} (hc : c ∈ Λ) :
    ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card ≤ D.n := by
  classical
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
  have hdisj : ∀ a ∈ Λ.erase c, ∀ b ∈ Λ.erase c, a ≠ b →
      Disjoint (D.agreementSet f c ∩ D.agreementSet f a)
        (D.agreementSet f c ∩ D.agreementSet f b) := by
    intro a ha b hb hab
    rw [Finset.disjoint_left]
    intro x hxa hxb
    have hxc : x ∈ D.agreementSet f c ∩ D.agreementSet f a ∩ D.agreementSet f b :=
      Finset.mem_inter.mpr ⟨hxa, (Finset.mem_inter.mp hxb).2⟩
    have hca : c ≠ a := fun h => (Finset.mem_erase.mp ha).1 h.symm
    have hcb : c ≠ b := fun h => (Finset.mem_erase.mp hb).1 h.symm
    rw [htf c hc a (Finset.mem_of_mem_erase ha) b (Finset.mem_of_mem_erase hb)
      hca hcb hab] at hxc
    exact absurd hxc (Finset.notMem_empty x)
  calc ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      = ((Λ.erase c).biUnion fun c' =>
          D.agreementSet f c ∩ D.agreementSet f c').card := (Finset.card_biUnion hdisj).symm
    _ ≤ (univ : Finset ↥D.pts).card := Finset.card_le_card (Finset.subset_univ _)
    _ = D.n := by rw [Finset.card_univ, hcardι]

omit [Fintype F] in
/-- **The coefficient collapses from `L·κ` to `n`.**

```text
        Σ_{c ≠ c'} |A_c ∩ A_{c'}|   ≤   L · n        (triple-free)
```

against `L(L−1)·κ` in general.  For `L` past `n/κ ≈ 1/ρ` this is a genuine
saving, and it is a saving that grows with `L`.

Fed into `Coupling`'s second moment it gives a **constant** bound at every radius:
`Σ_x N² ≤ S + Ln`, Cauchy–Schwarz `S² ≤ n·Σ_x N²`, and `S ≥ L·μ·n` combine to
`L·μ² ≤ 2`, i.e.

```text
        L ≤ 2/μ² = 2/(1−δ)² ,
```

which reads `L ≤ 5` at `δ = 0.40` and `L ≤ 8` at `δ = 0.50` — **at and beyond
capacity, where Johnson has been vacuous since `0.2929`.**  (That last chain is
arithmetic on the two-sided count; only the combinatorial collapse is formalized
here.)

So `κ` is not attackable as a maximum — it is exactly `k−1`, attained by any
`k−1` points of `μ_n` — but it *is* attackable as a **coefficient applied to every
pair at once**, and triple-freeness is precisely the hypothesis that removes it.
Together with `spread_triple_ge`, whose triple-saturated witness is a line handled
by `Occupancy`/`Thin`, the two extremes of the triple structure are now both
controlled. -/
theorem offdiag_le_of_tripleFree {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α}
    (htf : D.TripleFree Λ f) :
    ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ Λ.card * D.n := by
  classical
  calc ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ ∑ _c ∈ Λ, D.n :=
        Finset.sum_le_sum fun c hc => D.row_le_n_of_tripleFree htf hc
    _ = Λ.card * D.n := by rw [Finset.sum_const, smul_eq_mul]

omit [Fintype F] in
/-- **Triple-freeness is exactly `N(x) ≤ 2`.**

Three distinct list elements meeting at `x` is precisely `covMult ≥ 3`.  So the
hypothesis of `offdiag_le_of_tripleFree` is a bound on the covering multiplicity,
and the bound it yields is `Occupancy.card_le_of_separated` at `h = 2`, `Z = ∅` —
the same inequality by a different route, not a new one.

Stated because the previous framing ("the coefficient `κ` collapses") suggested a
new mechanism.  The mechanism is the old one: `SeparatedOff Λ f ∅ 2`.  What is
genuinely true is the *reading* — the pairwise coefficient is inert once the
multiplicity is bounded — and the honest bound is `L ≤ h/μ`, which at `h = 2`
gives `L ≤ 2/(1−δ)`, better than the `2/(1−δ)²` recorded before. -/
theorem tripleFree_iff_covMult_le_two {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α} :
    D.TripleFree Λ f ↔ ∀ x, D.covMult Λ f x ≤ 2 := by
  classical
  constructor
  · intro htf x
    by_contra hgt
    rw [not_le] at hgt
    obtain ⟨c, c', c'', hc, hc', hc'', h1, h2, h3⟩ :=
      Finset.two_lt_card_iff.mp (by rw [covMult] at hgt; exact hgt)
    rw [Finset.mem_filter] at hc hc' hc''
    have hx : x ∈ D.agreementSet f c ∩ D.agreementSet f c' ∩ D.agreementSet f c'' :=
      Finset.mem_inter.mpr ⟨Finset.mem_inter.mpr
        ⟨D.mem_agreementSet.mpr hc.2, D.mem_agreementSet.mpr hc'.2⟩,
        D.mem_agreementSet.mpr hc''.2⟩
    rw [htf c hc.1 c' hc'.1 c'' hc''.1 h1 h2 h3] at hx
    exact absurd hx (Finset.notMem_empty x)
  · intro hN c hc c' hc' c'' hc'' h1 h2 h3
    refine Finset.eq_empty_of_forall_notMem fun x hx => ?_
    rw [Finset.mem_inter, Finset.mem_inter] at hx
    have hmem : ∀ e ∈ ({c, c', c''} : Finset (↥D.pts → α)),
        e ∈ Λ.filter fun e => f x = e x := by
      intro e he
      rcases Finset.mem_insert.mp he with rfl | he'
      · exact Finset.mem_filter.mpr ⟨hc, D.mem_agreementSet.mp hx.1.1⟩
      · rcases Finset.mem_insert.mp he' with rfl | he''
        · exact Finset.mem_filter.mpr ⟨hc', D.mem_agreementSet.mp hx.1.2⟩
        · rw [Finset.mem_singleton] at he''
          exact he'' ▸ Finset.mem_filter.mpr ⟨hc'', D.mem_agreementSet.mp hx.2⟩
    have hcard : ({c, c', c''} : Finset (↥D.pts → α)).card = 3 := by
      rw [Finset.card_insert_of_notMem (by simp [h1, h2]),
        Finset.card_insert_of_notMem (by simp [h3]), Finset.card_singleton]
    have := Finset.card_le_card hmem
    rw [hcard] at this
    have hNx := hN x
    rw [covMult] at hNx
    omega

end Smooth

end Proxigap.Domain
