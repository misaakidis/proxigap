/-
# Proxigap.Domain.Thin — beating the ghost: the occupancy recursion

`Concentration.lean` built the block-ghost family `c_λ = λ + (β−λ)X^j` and showed
its agreement class at a point of `μ_j` is *everything*.  But that family is a
**line**, and `Occupancy.card_le_of_line` already handles lines to `δ_min`.  So
one ghost is beaten.  What is not beaten is a configuration built from **several**
ghosts, where the difference space has dimension `> 1`.

This module beats those, at the cost of one factor per dimension.

## The recursion

At a point `x` outside the common zero set, an agreement class of `Λ` consists of
codewords that all take the same value at `x` — so **all their differences vanish
at `x`**, and the class's difference space sits inside a hyperplane of the
original.  A class is therefore a configuration of *one lower dimension*, and the
occupancy at `x` is bounded by the maximum list size one dimension down.

`Thin Λ Z d` makes this combinatorial, with no linear algebra:

```text
        Thin Λ Z 0        =  |Λ| ≤ 1
        Thin Λ Z (d+1)    =  every class off Z is Thin … d
```

A line is `Thin … 1` (`thin_one_of_line`, via `Occupancy.classBounded_line`), and
a configuration whose differences span a `d`-dimensional space is `Thin … d`.

## The bound

`card_le_of_thin`, by induction on `d`:

```text
        |Λ| · (n − e − z)^d   ≤   (n − z)^d ,          z = |Z| .
```

Unrolling the recursion `L_d·(n−e−z) ≤ (n−z)·L_{d−1}` from `L_0 = 1`.  **No
Johnson radius**: finite whenever `e + z < n`, i.e. — with `z ≤ k−1` — for every
`e < d_min`, exactly as in `Occupancy.lean`.  At `d = 1` it *is* the line bound.

## What it buys and what it costs

At `ρ = 1/2`, `δ = 0.4`, `z = k−1` the ratio is `(n−z)/(n−e−z) = 5`, so

```text
        L ≤ 5^d ,
```

and the grand challenge's budget `L ≤ 2^128` is met for every configuration of
dimension `d ≤ 55` — **at a radius where Johnson is vacuous**.  That is the ghost
beaten: block-ghost configurations of bounded dimension are controlled well past
the Johnson radius.

The cost is that `d` is unbounded in general (`d ≤ min(|Λ|−1, k)`), so this is a
bound *conditional on dimension*, not a bound on the challenge.  Since `d ≤ |Λ|−1`
the recursion is self-referential at large `L` and does not close on its own.

**But the conditional is exactly the higher-order MDS question.**  `Ladder.lean`
and `Cocycle.lean` both arrive at "can `L` codewords be in general position for
Schubert-type intersections"; here the same parameter reappears as the dimension
of the difference space.  Bounding `d` for lists of `RS[F, μ_n, k]` closes the
lower end, and it is the same open problem, now with an explicit conversion rate:
**one factor of `(n−z)/(n−e−z)` per dimension.**

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Concentration

namespace Proxigap.Domain

open Finset

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α] [Fintype α]

/-! ## 1. Thinness -/

/-- **`Λ` is `d`-thin off `Z`**: peeling agreement classes `d` times, off the
exceptional set `Z`, leaves at most one codeword.  A `d`-dimensional difference
space gives `d`-thinness, because each class kills one dimension — but the
definition itself is purely combinatorial. -/
def Thin (Λ : Finset (↥D.pts → α)) (Z : Finset ↥D.pts) : ℕ → Prop
  | 0 => Λ.card ≤ 1
  | (d + 1) => ∀ x ∉ Z, ∀ β : α, Thin (Λ.filter fun c => c x = β) Z d

omit [Fintype F] [Fintype α] in
/-- A line is `1`-thin off the zero set of its direction — `Occupancy`'s
`classBounded_line`, restated. -/
theorem thin_one_of_line {Λ : Finset (↥D.pts → F)} {c₀ P : ↥D.pts → F}
    (hline : ∀ c ∈ Λ, ∃ lam : F, ∀ x, c x = c₀ x + lam * P x) :
    D.Thin Λ (univ.filter fun x => P x = 0) 1 := by
  intro x hx β
  have hPx : P x ≠ 0 := fun h => hx (Finset.mem_filter.mpr ⟨mem_univ x, h⟩)
  exact D.classBounded_line hline x hPx β

/-! ## 2. The bound -/

omit [Fintype α] in
/-- **The occupancy recursion, unrolled.**

```text
        |Λ| · (n − e − z)^d   ≤   (n − z)^d ,        z = |Z| .
```

By induction on `d`: at `d = 0` thinness *is* `|Λ| ≤ 1`, and the step is the
counting of `Occupancy.lean` with the induction hypothesis supplying the
occupancy bound.  **No Johnson radius** — finite whenever `e + z < n`. -/
theorem card_le_of_thin {Z : Finset ↥D.pts} {e : ℕ} :
    ∀ (d : ℕ) (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α), D.Thin Λ Z d →
      (∀ c ∈ Λ, hammingDist f c ≤ e) → e + Z.card ≤ D.n →
      Λ.card * (D.n - e - Z.card) ^ d ≤ (D.n - Z.card) ^ d := by
  classical
  intro d
  induction d with
  | zero => intro Λ f hthin _ _; simp only [pow_zero, mul_one]; exact hthin
  | succ d ih =>
    intro Λ f hthin he hlt
    set A := D.n - e - Z.card with hA
    set B := D.n - Z.card with hB
    have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
    -- the occupancy at each point off `Z`, from the induction hypothesis
    have hcov : ∀ x ∉ Z, D.covMult Λ f x * A ^ d ≤ B ^ d := by
      intro x hx
      have hfilt : (Λ.filter fun c => f x = c x) = (Λ.filter fun c => c x = f x) := by
        ext c; simp [eq_comm]
      have hsub : ∀ c ∈ Λ.filter (fun c => c x = f x), hammingDist f c ≤ e :=
        fun c hc => he c (Finset.mem_filter.mp hc).1
      have := ih (Λ.filter fun c => c x = f x) f (hthin x hx (f x)) hsub hlt
      rw [covMult, hfilt]
      exact this
    -- the two-sided count of `Σ_x N(x)`
    have hlow : Λ.card * (D.n - e) ≤ ∑ x, D.covMult Λ f x := by
      rw [D.sum_covMult Λ f]
      calc Λ.card * (D.n - e) = ∑ _c ∈ Λ, (D.n - e) := by
            rw [Finset.sum_const, smul_eq_mul]
        _ ≤ ∑ c ∈ Λ, (D.agreementSet f c).card := by
            refine Finset.sum_le_sum fun c hc => ?_
            have h1 := D.card_agreementSet_add_hammingDist f c
            have h2 := he c hc
            omega
    have hsplit : ∑ x, D.covMult Λ f x
        = ∑ x ∈ univ.filter (fun x => x ∈ Z), D.covMult Λ f x
          + ∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x :=
      (Finset.sum_filter_add_sum_filter_not _ _ _).symm
    have hZle : ∑ x ∈ univ.filter (fun x => x ∈ Z), D.covMult Λ f x
        ≤ Z.card * Λ.card := by
      calc ∑ x ∈ univ.filter (fun x => x ∈ Z), D.covMult Λ f x
          ≤ ∑ _x ∈ univ.filter (fun x => x ∈ Z), Λ.card :=
            Finset.sum_le_sum fun x _ => Finset.card_filter_le _ _
        _ = (univ.filter fun x => x ∈ Z).card * Λ.card := by
            rw [Finset.sum_const, smul_eq_mul]
        _ ≤ Z.card * Λ.card := by
            refine Nat.mul_le_mul_right _ (Finset.card_le_card ?_)
            intro x hx; exact (Finset.mem_filter.mp hx).2
    -- `|Λ|·A ≤ Σ_{x ∉ Z} N(x)`
    have hstep : Λ.card * A ≤ ∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x := by
      have hexp : Λ.card * (D.n - e) = Λ.card * Z.card + Λ.card * A := by
        have hs : D.n - e = Z.card + A := by omega
        rw [hs, Nat.mul_add]
      have hcomm : Z.card * Λ.card = Λ.card * Z.card := Nat.mul_comm _ _
      omega
    -- the off-`Z` sum, weighted, is at most `B^{d+1}`
    have hoff : (∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x) * A ^ d
        ≤ B * B ^ d := by
      rw [Finset.sum_mul]
      calc ∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x * A ^ d
          ≤ ∑ _x ∈ univ.filter (fun x => x ∉ Z), B ^ d :=
            Finset.sum_le_sum fun x hx => hcov x (Finset.mem_filter.mp hx).2
        _ = (univ.filter fun x => x ∉ Z).card * B ^ d := by
            rw [Finset.sum_const, smul_eq_mul]
        _ ≤ B * B ^ d := by
            refine Nat.mul_le_mul_right _ ?_
            have hsub : (univ.filter fun x : ↥D.pts => x ∉ Z) ⊆ univ \ Z := by
              intro x hx
              exact Finset.mem_sdiff.mpr ⟨mem_univ x, (Finset.mem_filter.mp hx).2⟩
            refine le_trans (Finset.card_le_card hsub) ?_
            rw [Finset.card_sdiff, Finset.inter_univ, Finset.card_univ, hcardι]
    calc Λ.card * A ^ (d + 1) = (Λ.card * A) * A ^ d := by ring
      _ ≤ (∑ x ∈ univ.filter (fun x => x ∉ Z), D.covMult Λ f x) * A ^ d :=
          Nat.mul_le_mul_right _ hstep
      _ ≤ B * B ^ d := hoff
      _ = B ^ (d + 1) := by ring

/-- **The line case is `d = 1`**, recovering `Occupancy.card_le_of_line`. -/
theorem card_le_of_thin_line {Λ : Finset (↥D.pts → F)} {c₀ P f : ↥D.pts → F} {e : ℕ}
    (hline : ∀ c ∈ Λ, ∃ lam : F, ∀ x, c x = c₀ x + lam * P x)
    (he : ∀ c ∈ Λ, hammingDist f c ≤ e)
    (hlt : e + (univ.filter fun x => P x = 0).card ≤ D.n) :
    Λ.card * (D.n - e - (univ.filter fun x => P x = 0).card)
      ≤ D.n - (univ.filter fun x => P x = 0).card := by
  have h := D.card_le_of_thin 1 Λ f (D.thin_one_of_line hline) he hlt
  simpa using h

end Smooth

end Proxigap.Domain
