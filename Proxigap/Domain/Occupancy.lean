/-
# Proxigap.Domain.Occupancy — a bound that reaches the minimum distance, and what it costs

Every bound at the lower end of this directory is metric, and
`JOHNSON.THREE.CONSTRAINTS` says metric bounds are capped at
`1 − √((k−1)/n)`.  `Coupling.lean`, `Cocycle.lean`, `Extremal.lean` and
`Embedding.lean` are four independent confirmations.  This module leaves the
metric world.

## The mechanism

The list's differences span a subspace.  Write `u_c = c − c₀` for a fixed
`c₀ ∈ Λ` and `W = span{u_c}`.  At a point `x`, the condition `c(x) = f(x)` reads

```text
        u_c(x)  =  f(x) − c₀(x) ,
```

which says `u_c` lies in a **coset of the hyperplane `ker(ev_x)`** of `W` — a
*linear* condition, not a metric one.  So the covering multiplicity `N(x)` is
bounded by how much the configuration `{u_c}` concentrates on hyperplane cosets,
and that is an anticoncentration quantity.  Nothing here is a distance.

`SeparatedOff Λ f Z h` abstracts exactly this: `N(x) ≤ h` for every `x` outside a
small exceptional set `Z` (the points where `ev_x` degenerates).  Then counting
`Σ_x N(x)` two ways gives the whole bound:

```text
        L·(n − e)   ≤   Σ_x N(x)   ≤   z·L + (n − z)·h ,
```

hence `card_le_of_separated`:

```text
        L·(n − e − z)   ≤   (n − z)·h .
```

**This is finite as soon as `e + z < n`.**  With `z ≤ k − 1` that is
`e < n − k + 1 = d_min` — the minimum distance.  There is no Johnson radius in it
and no square root anywhere: the bound runs all the way to `δ_min`, which at
`ρ = 1/2` is `≈ 0.5`, against Johnson's `0.2929`.

## The case where it is unconditional

`line_separated`: if the list lies on a **line**, `c = c₀ + λ_c·P` for a fixed
word `P`, then off `Z(P)` the values `c₀(x) + λ_c·P(x)` are pairwise distinct, so
`h = 1` outright.  `card_le_of_line` is then

```text
        L·(n − e − z)  ≤  n − z ,          z = |Z(P)| .
```

At `ρ = 1/2`, `δ = 0.4`, this gives `L ≤ 5` — a radius where Johnson says nothing
at all.  `card_le_of_line_rs` specialises `P` to a difference of codewords, where
`z < k` comes free from `Cocycle.hammingDist_gt_of_ne`.

## The received word drops out

`ClassBounded Λ x h` says every agreement class at `x` has size `≤ h`, over all
values — **it does not mention `f`**.  `covMult_le_of_classBounded` then gives
`N_f(x) ≤ h` for *every* received word, because the codewords agreeing with `f`
at `x` all take the single value `f(x)` there and so form one class.  So
`card_le_of_classBounded` holds for every `f` simultaneously, and the open
question is about the code alone: the `∀ f` quantifier is already discharged, by
a second route independent of `Coset.lean`'s.

## What it costs, stated plainly

`h ≤ L − 1` always (the configuration contains `0` and spans `W`, so it cannot sit
inside one hyperplane coset), and at `h = L − 1` the bound degenerates to
`L·e ≥ n − z`, which is a *lower* bound and says nothing.  So the theorem is only
as strong as one's control of `h`, and an adversary is free to choose a
high-dimensional configuration where `h` grows with `L`.

That is the honest scope: **this is not a bound on the grand challenge.**  It is a
bound on lists whose difference configuration is anticoncentrated, it is the first
thing in this directory that passes the Johnson radius at all, and it relocates
the entire difficulty into a single combinatorial quantity that is *linear*
rather than metric — which is what `JOHNSON.THREE.CONSTRAINTS` says any real
improvement must be.  Bounding `h` for `RS[F, μ_n, k]` is a Littlewood–Offord
question about the differences, and it is open.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Embedding

namespace Proxigap.Domain

open Finset

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α] [Fintype α]

/-! ## 1. Separation off an exceptional set -/

/-- **`Λ` is `h`-separated off `Z`**: outside the exceptional set `Z`, at most `h`
list elements agree with the received word.  The point of the definition is that
in the intended application this is a *linear* condition — occupancy of a
hyperplane coset — and never a metric one. -/
def SeparatedOff (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α)
    (Z : Finset ↥D.pts) (h : ℕ) : Prop :=
  ∀ x ∉ Z, D.covMult Λ f x ≤ h

omit [Fintype F] [Fintype α] in
/-- Counting `Σ_x N(x)` against the separation: `L` on `Z`, `h` off it. -/
theorem sum_covMult_le_of_separated {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α}
    {Z : Finset ↥D.pts} {h : ℕ} (hsep : D.SeparatedOff Λ f Z h) :
    ∑ x, D.covMult Λ f x ≤ Z.card * Λ.card + (D.n - Z.card) * h := by
  classical
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
  have hsplit : ∑ x, D.covMult Λ f x
      = ∑ x ∈ univ.filter (fun x => x ∈ Z), D.covMult Λ f x
        + ∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x :=
    (Finset.sum_filter_add_sum_filter_not _ _ _).symm
  have hZ : ∑ x ∈ univ.filter (fun x => x ∈ Z), D.covMult Λ f x
      ≤ Z.card * Λ.card := by
    calc ∑ x ∈ univ.filter (fun x => x ∈ Z), D.covMult Λ f x
        ≤ ∑ _x ∈ univ.filter (fun x => x ∈ Z), Λ.card :=
          Finset.sum_le_sum fun x _ => Finset.card_filter_le _ _
      _ = (univ.filter fun x => x ∈ Z).card * Λ.card := by
          rw [Finset.sum_const, smul_eq_mul]
      _ ≤ Z.card * Λ.card := by
          refine Nat.mul_le_mul_right _ (Finset.card_le_card ?_)
          intro x hx; exact (Finset.mem_filter.mp hx).2
  have hnotZ : ∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x
      ≤ (D.n - Z.card) * h := by
    calc ∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x
        ≤ ∑ _x ∈ univ.filter (fun x => x ∉ Z), h :=
          Finset.sum_le_sum fun x hx => hsep x (Finset.mem_filter.mp hx).2
      _ = (univ.filter fun x => x ∉ Z).card * h := by
          rw [Finset.sum_const, smul_eq_mul]
      _ ≤ (D.n - Z.card) * h := by
          refine Nat.mul_le_mul_right _ ?_
          have hsub : (univ.filter fun x : ↥D.pts => x ∉ Z) ⊆ univ \ Z := by
            intro x hx
            exact Finset.mem_sdiff.mpr ⟨mem_univ x, (Finset.mem_filter.mp hx).2⟩
          refine le_trans (Finset.card_le_card hsub) ?_
          rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, hcardι]
  rw [hsplit]
  exact Nat.add_le_add hZ hnotZ

/-! ## 2. The bound, and it has no Johnson radius in it -/

omit [Fintype α] in
/-- **The occupancy bound.**

```text
        L·(n − e − z)   ≤   (n − z)·h ,        z = |Z| ,
```

for a list `h`-separated off `Z`, all of whose elements lie within distance `e` of
the received word.  Finite as soon as `e + z < n`; with `z ≤ k−1` that is
`e < d_min`.  **No square root, no Johnson radius** — the hypothesis is linear,
not metric. -/
theorem card_le_of_separated {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α}
    {Z : Finset ↥D.pts} {h e : ℕ} (hsep : D.SeparatedOff Λ f Z h)
    (he : ∀ c ∈ Λ, hammingDist f c ≤ e) (hlt : e + Z.card ≤ D.n) :
    Λ.card * (D.n - e - Z.card) ≤ (D.n - Z.card) * h := by
  classical
  have hlow : Λ.card * (D.n - e) ≤ ∑ x, D.covMult Λ f x := by
    rw [D.sum_covMult Λ f]
    calc Λ.card * (D.n - e) = ∑ _c ∈ Λ, (D.n - e) := by
          rw [Finset.sum_const, smul_eq_mul]
      _ ≤ ∑ c ∈ Λ, (D.agreementSet f c).card := by
          refine Finset.sum_le_sum fun c hc => ?_
          have h1 := D.card_agreementSet_add_hammingDist f c
          have h2 := he c hc
          omega
  have hhigh := D.sum_covMult_le_of_separated hsep
  obtain ⟨w, hw⟩ : ∃ w, D.n - e - Z.card = w := ⟨_, rfl⟩
  have hsplit : D.n - e = Z.card + w := by omega
  have hexp : Λ.card * (D.n - e) = Λ.card * Z.card + Λ.card * w := by
    rw [hsplit, Nat.mul_add]
  have hcomm : Z.card * Λ.card = Λ.card * Z.card := Nat.mul_comm _ _
  rw [hw]
  refine Nat.le_of_add_le_add_left (a := Λ.card * Z.card) ?_
  calc Λ.card * Z.card + Λ.card * w = Λ.card * (D.n - e) := hexp.symm
    _ ≤ ∑ x, D.covMult Λ f x := hlow
    _ ≤ Z.card * Λ.card + (D.n - Z.card) * h := hhigh
    _ = Λ.card * Z.card + (D.n - Z.card) * h := by rw [hcomm]

/-! ## 3. A line is separated with `h = 1`, unconditionally -/

omit [Fintype F] [Fintype α] in
/-- **A linear family is `1`-separated off the zero set of its direction.**

If every list element is `c₀ + λ·P` for a fixed word `P`, then wherever
`P(x) ≠ 0` the values `c₀(x) + λ·P(x)` are pairwise distinct, so at most one of
them can equal `f(x)`.  No metric input at all — this is `P(x) ≠ 0` and nothing
else. -/
theorem line_separated {Λ : Finset (↥D.pts → F)} {f c₀ P : ↥D.pts → F}
    (hline : ∀ c ∈ Λ, ∃ lam : F, ∀ x, c x = c₀ x + lam * P x) :
    D.SeparatedOff Λ f (univ.filter fun x => P x = 0) 1 := by
  classical
  intro x hx
  have hPx : P x ≠ 0 := fun h => hx (Finset.mem_filter.mpr ⟨mem_univ x, h⟩)
  refine Finset.card_le_one.mpr fun c hc c' hc' => ?_
  rw [Finset.mem_filter] at hc hc'
  obtain ⟨lam, hlam⟩ := hline c hc.1
  obtain ⟨lam', hlam'⟩ := hline c' hc'.1
  have hval : c₀ x + lam * P x = c₀ x + lam' * P x := by
    rw [← hlam x, ← hlam' x, ← hc.2, ← hc'.2]
  have hll : lam = lam' := mul_right_cancel₀ hPx (add_left_cancel hval)
  funext y
  rw [hlam y, hlam' y, hll]

omit [Fintype α] in
/-- **The line bound.**  `L·(n − e − z) ≤ n − z`, with `z` the number of zeros of
the direction word.  At `ρ = 1/2` and `δ = 0.4` this reads `L ≤ 5`, at a radius
where the Johnson bound is vacuous. -/
theorem card_le_of_line {Λ : Finset (↥D.pts → F)} {f c₀ P : ↥D.pts → F} {e : ℕ}
    (hline : ∀ c ∈ Λ, ∃ lam : F, ∀ x, c x = c₀ x + lam * P x)
    (he : ∀ c ∈ Λ, hammingDist f c ≤ e)
    (hlt : e + (univ.filter fun x => P x = 0).card ≤ D.n) :
    Λ.card * (D.n - e - (univ.filter fun x => P x = 0).card)
      ≤ D.n - (univ.filter fun x => P x = 0).card := by
  have h := D.card_le_of_separated (D.line_separated hline) he hlt
  simpa using h

/-! ## 4. On Reed–Solomon: the exceptional set is free -/

/-- **A linear list of Reed–Solomon codewords, bounded to the minimum distance.**

Taking the direction `P = c₁ − c₀` to be a difference of two distinct codewords,
`Cocycle.hammingDist_gt_of_ne` gives `|Z(P)| < k` at no cost, so

```text
        L·(n − e − (k−1))   ≤   n ,
```

finite for every `e < n − k + 1 = d_min`.  At `ρ = 1/2`, `δ = 0.4` it reads
`L ≤ 10`.  **This passes the Johnson radius** — the only hypothesis beyond the
code is that the list is collinear. -/
theorem card_le_of_line_rs {Λ : Finset (↥D.pts → F)} {f c₀ c₁ : ↥D.pts → F} {k e : ℕ}
    (hk : k ≤ D.n) (hc₀ : c₀ ∈ Proxigap.RSCode F D.pts k)
    (hc₁ : c₁ ∈ Proxigap.RSCode F D.pts k) (hne : c₀ ≠ c₁)
    (hline : ∀ c ∈ Λ, ∃ lam : F, ∀ x, c x = c₀ x + lam * (c₁ x - c₀ x))
    (he : ∀ c ∈ Λ, hammingDist f c ≤ e) (hlt : e + (k - 1) ≤ D.n) :
    Λ.card * (D.n - e - (k - 1)) ≤ D.n := by
  classical
  have hZeq : (univ.filter fun x => c₁ x - c₀ x = 0) = D.agreementSet c₀ c₁ := by
    ext x
    simp only [Finset.mem_filter, mem_agreementSet, mem_univ, true_and, sub_eq_zero]
    exact ⟨fun h => h.symm, fun h => h.symm⟩
  have hlt' := D.hammingDist_gt_of_ne hk hc₀ hc₁ hne
  have hadd := D.card_agreementSet_add_hammingDist c₀ c₁
  have hzk : (univ.filter fun x => c₁ x - c₀ x = 0).card ≤ k - 1 := by
    rw [hZeq]; omega
  have hlt2 : e + (univ.filter fun x => c₁ x - c₀ x = 0).card ≤ D.n := by omega
  have hmain := D.card_le_of_line hline he hlt2
  have hmono : D.n - e - (k - 1)
      ≤ D.n - e - (univ.filter fun x => c₁ x - c₀ x = 0).card := by omega
  calc Λ.card * (D.n - e - (k - 1))
      ≤ Λ.card * (D.n - e - (univ.filter fun x => c₁ x - c₀ x = 0).card) :=
        Nat.mul_le_mul_left _ hmono
    _ ≤ D.n - (univ.filter fun x => c₁ x - c₀ x = 0).card := hmain
    _ ≤ D.n := Nat.sub_le _ _

/-! ## 5. The occupancy is a property of the code, not of the received word -/

/-- **The agreement classes at `x` are all of size `≤ h`.**  Over *every* value
`β`, at most `h` list elements take value `β` at `x`.  Note this **does not
mention the received word**: it is a statement about the codeword configuration
alone. -/
def ClassBounded (Λ : Finset (↥D.pts → α)) (x : ↥D.pts) (h : ℕ) : Prop :=
  ∀ β : α, (Λ.filter fun c => c x = β).card ≤ h

omit [Fintype F] [Fintype α] in
/-- **`N_f(x) ≤ h` for every received word.**  The codewords agreeing with `f` at
`x` all take the single value `f x` there, so they form *one* class — and the
class bound was stated for every value. -/
theorem covMult_le_of_classBounded {Λ : Finset (↥D.pts → α)} {x : ↥D.pts} {h : ℕ}
    (hcb : D.ClassBounded Λ x h) (f : ↥D.pts → α) :
    D.covMult Λ f x ≤ h := by
  classical
  have hfilt : (Λ.filter fun c => f x = c x) = (Λ.filter fun c => c x = f x) := by
    ext c; simp [eq_comm]
  rw [covMult, hfilt]
  exact hcb (f x)

omit [Fintype F] [Fintype α] in
/-- **An `f`-free hypothesis separates every received word at once.** -/
theorem separatedOff_of_classBounded {Λ : Finset (↥D.pts → α)} {Z : Finset ↥D.pts}
    {h : ℕ} (hcb : ∀ x ∉ Z, D.ClassBounded Λ x h) (f : ↥D.pts → α) :
    D.SeparatedOff Λ f Z h :=
  fun x hx => D.covMult_le_of_classBounded (hcb x hx) f

omit [Fintype α] in
/-- **The bound with the received word eliminated.**

The hypothesis is now purely about the codeword configuration: bound the
agreement classes off a small set, and the list bound holds for **every `f`
simultaneously**.  So the open question `Occupancy.lean` isolates — control `h`
for `RS[F, μ_n, k]` — is a question about the code alone, with the `∀ f`
quantifier already discharged.  That composes with `Coset.lean`, which discharged
the same quantifier by a different route. -/
theorem card_le_of_classBounded {Λ : Finset (↥D.pts → α)} {Z : Finset ↥D.pts}
    {h e : ℕ} (hcb : ∀ x ∉ Z, D.ClassBounded Λ x h) (f : ↥D.pts → α)
    (he : ∀ c ∈ Λ, hammingDist f c ≤ e) (hlt : e + Z.card ≤ D.n) :
    Λ.card * (D.n - e - Z.card) ≤ (D.n - Z.card) * h :=
  D.card_le_of_separated (D.separatedOff_of_classBounded hcb f) he hlt

omit [Fintype F] [Fintype α] in
/-- **A line has all classes of size `1` off its direction's zeros** — with no `f`
in the statement.  Distinct `λ` give distinct values wherever `P(x) ≠ 0`. -/
theorem classBounded_line {Λ : Finset (↥D.pts → F)} {c₀ P : ↥D.pts → F}
    (hline : ∀ c ∈ Λ, ∃ lam : F, ∀ x, c x = c₀ x + lam * P x)
    (x : ↥D.pts) (hPx : P x ≠ 0) :
    D.ClassBounded Λ x 1 := by
  classical
  intro β
  refine Finset.card_le_one.mpr fun c hc c' hc' => ?_
  rw [Finset.mem_filter] at hc hc'
  obtain ⟨lam, hlam⟩ := hline c hc.1
  obtain ⟨lam', hlam'⟩ := hline c' hc'.1
  have hval : c₀ x + lam * P x = c₀ x + lam' * P x := by
    rw [← hlam x, ← hlam' x, hc.2, hc'.2]
  have hll : lam = lam' := mul_right_cancel₀ hPx (add_left_cancel hval)
  funext y
  rw [hlam y, hlam' y, hll]

end Smooth

end Proxigap.Domain
