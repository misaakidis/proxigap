/-
# Proxigap.Domain.Concentration — `h` cannot be bounded, and the witness is a block

`Occupancy.lean` reduced the lower end to one quantity: the agreement-class size
`h`, with the received word already eliminated (`ClassBounded`).  This module
asks whether `h` can be bounded for `RS[F, μ_n, k]` and answers **no**, by
construction — and the witness is the same block structure that has defeated
every other route in this directory.

## The construction

Fix any `Q` of degree `< k` and any target value `β`, and take the family

```text
        c_λ  =  λ + (β − λ)·Q ,          λ ∈ F .
```

Every member has degree `< k`, so every member is a codeword (`spread_mem_RSCode`),
and distinct `λ` give distinct codewords as long as `Q ≠ 1` (`spread_injOn`).
But **at any point where `Q(x) = 1`**,

```text
        c_λ(x)  =  λ + (β − λ)·1  =  β        for every λ ,
```

`spread_eval_of_eval_one` — the whole family collapses to a single value.  So the
agreement class at such a point is *everything*: `not_classBounded_spread` shows
`ClassBounded` fails for every `h` below the family size, and the family size is
free up to `|F|`.

## Why this is a statement about `μ_n` and not about codes in general

The construction needs points where `Q` takes the value `1`, and on a smooth
domain there is a canonical supply: take `Q = X^j` with `j` a power of two
dividing `n` and `j < k`.  Then

```text
        Q(x) = 1   ⟺   x^j = 1   ⟺   x ∈ μ_j ,
```

so the family collapses on **all `j` points of the subgroup `μ_j`** — an entire
block of the coset decomposition `μ_n = ⨆_{i<n/j} g^i·μ_j` that `Basic.lean`
starts from.  The largest available block is `j = 2^⌊log₂(k−1)⌋`, so at rate `ρ`
the collapse covers a `≈ρ` fraction of the evaluation domain.

Their pairwise differences are `(λ − λ')·(1 − X^j)`, vanishing exactly on `μ_j`,
so any two members agree on exactly `j` points and are at distance `n − j`.

## What this settles

**`h` is not boundable**, so `Occupancy.card_le_of_classBounded` cannot be applied
with a small `h` in general, and the occupancy route does not close the window.
Substituting `h = L` into it gives `L·(n − e − z) ≤ (n − z)·L`, i.e. `e ≥ 0` —
vacuous, exactly as it must be.

**And the obstruction is the block, again.**  `BlockPacking` showed the geometric
bound gives nothing on whole-coset agreement sets, with equality;
`EXTREMAL.BALANCED` showed a saturating list covers `μ_n` uniformly, which is what
whole-coset families do; the KKH ceiling is built from them.  Now the occupancy
route fails on them too, and for the same reason: **on a block the code degenerates
to a code on the quotient**, and every bound that measures how far codewords
spread apart measures nothing there.

**The line bound already accounts for it.**  The family's differences are all
proportional to `1 − X^j`, so it is a **line**, and `Occupancy.card_le_of_line`
applies to it with `Z = μ_j` — giving `L·(n − e − j) ≤ n − j`, which is not
vacuous.  So this construction refutes *uniform* control of `h`; it does not
defeat the occupancy route on lines, where the block is absorbed into the
exceptional set `Z`.  At `ρ = 1/2`, `j ≈ k−1` and `δ = 0.3` it forces `L ≤ 2`.

**And the block cuts the other way too** (§4).  `X^j` must have degree `< k`, so
`j < k`: a block ghost can only collapse a block of size `< ρ·n`.  And
`eq_of_agree_on_block` says a block of size `≥ k` is a *uniqueness set* — two
codewords cannot agree on one at all.  The degree budget of the code is a bound
on how large a block the adversary can hide in.

That is the fifth independent route to the same wall and the first that names the
witness explicitly rather than the wall.  What remains open is not "bound `h`" —
that is now refuted — but whether a bound can use the block structure *positively*,
which `GEOMETRY.NOT.PROVER.SIDE` records as unresolved.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Occupancy

namespace Proxigap.Domain

open Finset Polynomial

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]

/-! ## 1. The collapsing family -/

/-- `c_λ = λ + (β − λ)·Q`, a family of codewords indexed by `λ ∈ F`. -/
noncomputable def spread (Q : Polynomial F) (β lam : F) : Polynomial F :=
  C lam + C (β - lam) * Q

omit [Fintype F] in
set_option maxHeartbeats 1000000 in
theorem spread_degree_lt {Q : Polynomial F} {k : ℕ} (hk : 0 < k)
    (hQ : Q.degree < (k : WithBot ℕ)) (β lam : F) :
    (spread Q β lam).degree < (k : WithBot ℕ) := by
  refine lt_of_le_of_lt (degree_add_le _ _) (max_lt ?_ ?_)
  · exact lt_of_le_of_lt degree_C_le (by exact_mod_cast hk)
  · refine lt_of_le_of_lt ?_ hQ
    calc (C (β - lam) * Q).degree ≤ (C (β - lam)).degree + Q.degree := degree_mul_le _ _
      _ ≤ 0 + Q.degree := by gcongr; exact degree_C_le
      _ = Q.degree := zero_add _

omit [Fintype F] [DecidableEq F] in
/-- **The collapse.**  Wherever `Q(x) = 1`, every member of the family takes the
value `β` — the whole family lies in one agreement class. -/
@[simp] theorem spread_eval_of_eval_one {Q : Polynomial F} {x : F} (hx : Q.eval x = 1)
    (β lam : F) : (spread Q β lam).eval x = β := by
  simp [spread, hx]

/-! ## 2. As words on the domain -/

/-- The family, as words on the evaluation domain. -/
noncomputable def spreadWord (Q : Polynomial F) (β lam : F) : ↥D.pts → F :=
  fun x => (spread Q β lam).eval (x : F)

omit [Fintype F] in
theorem spreadWord_mem_RSCode {Q : Polynomial F} {k : ℕ} (hk : 0 < k)
    (hQ : Q.degree < (k : WithBot ℕ)) (β lam : F) :
    D.spreadWord Q β lam ∈ Proxigap.RSCode F D.pts k :=
  ⟨spread Q β lam, spread_degree_lt hk hQ β lam, fun _ => rfl⟩

omit [Fintype F] in
/-- **The whole family agrees at any point where `Q` evaluates to `1`.** -/
theorem spreadWord_eq_of_eval_one {Q : Polynomial F} {x : ↥D.pts}
    (hx : Q.eval (x : F) = 1) (β lam : F) :
    D.spreadWord Q β lam x = β :=
  spread_eval_of_eval_one hx β lam

/-! ## 3. `ClassBounded` fails, for every `h` below the family size -/

omit [Fintype F] in
/-- **`h` is not boundable.**

At a point where `Q(x) = 1`, every member of the family takes the value `β`, so
the agreement class there is the entire family and `ClassBounded Λ x h` fails for
every `h < |Λ|`.  Since the family is indexed by `λ ∈ F`, `|Λ|` is free up to
`|F|` — there is no bound on `h` in terms of the code parameters. -/
theorem not_classBounded_spread {Q : Polynomial F} {x : ↥D.pts} {β : F} {h : ℕ}
    (hx : Q.eval (x : F) = 1) (S : Finset F)
    (hinj : Set.InjOn (fun lam => D.spreadWord Q β lam) S)
    (hcard : h < S.card) :
    ¬ D.ClassBounded (S.image fun lam => D.spreadWord Q β lam) x h := by
  classical
  intro hcb
  have hall : (S.image fun lam => D.spreadWord Q β lam).filter (fun c => c x = β)
      = S.image fun lam => D.spreadWord Q β lam := by
    refine Finset.filter_true_of_mem fun c hc => ?_
    obtain ⟨lam, _, rfl⟩ := Finset.mem_image.mp hc
    exact D.spreadWord_eq_of_eval_one hx β lam
  have hcb' := hcb β
  rw [hall, Finset.card_image_of_injOn hinj] at hcb'
  omega

/-- **The family is genuinely `|S|` codewords.**  Injectivity holds as soon as
`1 − Q` does not vanish identically on the domain — which is automatic when
`deg Q < k ≤ n` and `Q ≠ 1`, since a nonzero polynomial of degree `< n` cannot
vanish on all `n` points. -/
theorem spreadWord_injOn {Q : Polynomial F} {β : F} {y : ↥D.pts}
    (hy : Q.eval (y : F) ≠ 1) (S : Finset F) :
    Set.InjOn (fun lam => D.spreadWord Q β lam) S := by
  intro a _ b _ hab
  have h := congrFun hab y
  simp only [spreadWord, spread, eval_add, eval_mul, eval_C] at h
  have h' : (a - b) * (1 - Q.eval (y : F)) = 0 := by linear_combination h
  rcases mul_eq_zero.mp h' with h1 | h1
  · exact sub_eq_zero.mp h1
  · exact absurd (sub_eq_zero.mp h1).symm hy

/-! ## 4. Using the block positively: it is expensive to agree on -/

omit [Fintype F] in
/-- **The tensor/decimation constraint on a block ghost.**

The collapse needs `Q = X^j` to have degree `< k`, i.e. `j < k`.  Since the
collapse locus is `μ_j`, of size `j`, this says:

```text
        a block ghost can only collapse a block of size  < k = ρ·n .
```

So the adversary's block is confined to a `< ρ` fraction of the domain — the
degree budget of the code *is* a bound on how big a block it can hide in.  This
is the block structure used **for** the bound rather than against it. -/
theorem blockGhost_block_lt {j k : ℕ} (hj : 0 < j)
    (hQ : (X ^ j : Polynomial F).degree < (k : WithBot ℕ)) : j < k := by
  rw [degree_X_pow] at hQ
  exact_mod_cast hQ

omit [Fintype F] in
/-- **Two codewords agreeing on a full block of size `≥ k` are equal.**

The positive statement behind it: a nonzero polynomial of degree `< k` cannot
vanish on `k` points, so a block of size `≥ k` is a *uniqueness set* for the code.
Blocks larger than the dimension cannot be agreed on at all. -/
theorem eq_of_agree_on_block {k : ℕ} {c c' : ↥D.pts → F}
    (hc : c ∈ Proxigap.RSCode F D.pts k) (hc' : c' ∈ Proxigap.RSCode F D.pts k)
    {S : Finset ↥D.pts} (hS : k ≤ S.card) (hagree : ∀ x ∈ S, c x = c' x) :
    c = c' := by
  by_contra hne
  have hlt := D.card_inter_agreementSet_lt c hc hc' hne
  rw [D.agreementSet_self, Finset.univ_inter] at hlt
  have hsub : S ⊆ D.agreementSet c c' := by
    intro x hx
    exact D.mem_agreementSet.mpr (hagree x hx)
  have := Finset.card_le_card hsub
  omega

end Smooth

end Proxigap.Domain
