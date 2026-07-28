/-
# Proxigap.Domain.Cocycle — the transitivity structure, and why it does not reach the coefficient

`Proxigap/Domain/Coupling.lean` ended by naming the only surviving target at the
lower end: improve the **coefficient** `κ` in

```text
        Σ_{c ≠ c'}  |A_c ∩ A_{c'}|   ≤   L(L−1)·κ ,        κ = k − 1 ,
```

since `no_additive_gain_moves_johnson` proved that nothing entering additively
can move the Johnson radius.  The structure I proposed to reach it was the
**cocycle**: the sets `Z_{cc'} = {x : c(x) = c'(x)}` are not independent, because
`(c − c') + (c' − c'') = (c − c'')` forces

```text
        Z_{cc'} ∩ Z_{c'c''}  ⊆  Z_{cc''} .
```

That is real structure — `agreementSet_trans`, and sharper,
`agreementSet_inter_eq` shows all three pairwise intersections of a triple are
the *same* set.  It is transitivity of equality, and it is not formal.

## And it is vacuous for the bound

The coefficient sits in front of `|A_c ∩ A_{c'}|`, where `A_c = agree(f, c)` are
agreements with a **common base point**.  For those the cocycle says nothing,
and `cocycle_of_basePoint` is the proof: the identity

```text
        (B₁ ∩ B₂) ∩ (B₂ ∩ B₃)  =  B₁ ∩ B₂ ∩ B₃
```

holds for an **arbitrary** family of finite sets, with no code, no field and no
transitivity anywhere in its proof.  So every consequence the cocycle has for the
`A`'s is a consequence it has for any three sets whatever, and carries no
information about `RS[F, μ_n, k]`.

The reason is structural rather than accidental: at each point `x`, "takes the
same value at `x`" is an equivalence relation on the code, and `A_c` for `c ∈ Λ`
are all subsets of the **single class** containing `f(x)`.
Transitivity within one class is free.  The cocycle bites only between *different*
classes — that is, only for codewords not all near a common word — which is
exactly the situation the base-pointed bound never looks at.

## What is left, stated exactly

`sum_covMult_sq_eq` shows there is no slack to find: the off-diagonal sum is an
**identity** in the covering multiplicity,

```text
        Σ_{c ≠ c'} |A_c ∩ A_{c'}|  +  Σ_c |A_c|   =   Σ_x N(x)² ,
```

so any constraint expressible in the `A`'s is a constraint on the distribution of
`N`, and the cocycle imposes none.  `offdiag_le_of_pairwise_le` therefore
restates the bound with `κ` as an explicit parameter, and
`pairwise_le_of_lt_succ` records that `κ = k − 1` is what the metric alone gives.

`offdiag_le_of_slack` is the price of one unit: a **single** pair falling short
of `k − 1` improves the sum by `2`, and a uniform improvement to `κ = k − 2`
improves it by `L(L−1)`.  So the question is now completely explicit —

> can `L` codewords of `RS[F, μ_n, k]` have *every* pair agreeing on exactly
> `k − 1` points of `μ_n`?

`card_common_lt` is the one thing the cocycle does give for free: at most `k − 1`
points can see the *whole* list agree.  Beyond that, simultaneous tightness is a
higher-order MDS question about `μ_n` — the same one `Ladder.lean` reached from
the [ST20] side — and it is not a counting question.  The counting is finished.

One more piece of evidence for the vacuity, from the axiom check:
`cocycle_of_basePoint` needs only `[propext, Quot.sound]` — **no
`Classical.choice`** — while every code-theoretic statement in this module needs
all three.  The identity is strictly cheaper than anything that could depend on
the code.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Coupling

namespace Proxigap.Domain

open Finset

/-! ## 1. The cocycle is vacuous for an arbitrary family -/

section Vacuous

variable {X : Type*} [DecidableEq X]

/-- **The base-pointed cocycle, for arbitrary sets.**

This is the identity a cocycle argument would want for the sets
`A_c = agree(f,c)`.  It holds for *any* three finite sets: no code, no field, no
transitivity.  That is the precise sense in which the cocycle carries no
information once every set is an agreement with a common base point. -/
theorem cocycle_of_basePoint (B₁ B₂ B₃ : Finset X) :
    (B₁ ∩ B₂) ∩ (B₂ ∩ B₃) = B₁ ∩ B₂ ∩ B₃ := by
  ext x
  simp only [Finset.mem_inter]
  tauto

end Vacuous

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α]

/-! ## 2. The cocycle, where it is not vacuous -/

omit [Fintype F] in
@[simp] theorem mem_agreementSet {c c' : ↥D.pts → α} {x : ↥D.pts} :
    x ∈ D.agreementSet c c' ↔ c x = c' x := by
  simp [agreementSet]

omit [Fintype F] in
/-- **The cocycle.**  `Z_{cc'} ∩ Z_{c'c''} ⊆ Z_{cc''}` — transitivity of equality,
which is *not* formal: it is the statement that `(c − c') + (c' − c'') = c − c''`
vanishes wherever both summands do. -/
theorem agreementSet_trans (c c' c'' : ↥D.pts → α) :
    D.agreementSet c c' ∩ D.agreementSet c' c'' ⊆ D.agreementSet c c'' := by
  intro x hx
  simp only [Finset.mem_inter, mem_agreementSet] at hx ⊢
  exact hx.1.trans hx.2

omit [Fintype F] in
/-- **All three pairwise intersections of a triple coincide.**  The sharp form of
the cocycle: `Z_{cc'} ∩ Z_{c'c''}`, `Z_{cc'} ∩ Z_{cc''}` and `Z_{cc''} ∩ Z_{c'c''}`
are one set — the locus where all three words agree. -/
theorem agreementSet_inter_eq (c c' c'' : ↥D.pts → α) :
    D.agreementSet c c' ∩ D.agreementSet c' c''
      = D.agreementSet c c' ∩ D.agreementSet c c'' := by
  ext x
  simp only [Finset.mem_inter, mem_agreementSet]
  constructor
  · rintro ⟨h1, h2⟩; exact ⟨h1, h1.trans h2⟩
  · rintro ⟨h1, h2⟩; exact ⟨h1, h1.symm.trans h2⟩

omit [Fintype F] in
/-- **At most `k − 1` points see the whole list agree.**  The one consequence the
cocycle gives for free — and it is already implied by the pairwise bound, which
is the pattern of this module. -/
theorem card_common_lt {Λ : Finset (↥D.pts → α)} {k : ℕ} {c c' : ↥D.pts → α}
    (_hc : c ∈ Λ) (hc' : c' ∈ Λ) (_hne : c ≠ c')
    (hZ : (D.agreementSet c c').card < k) :
    (univ.filter fun x => ∀ d ∈ Λ, d x = c x).card < k := by
  refine lt_of_le_of_lt (Finset.card_le_card ?_) hZ
  intro x hx
  rw [Finset.mem_filter] at hx
  rw [mem_agreementSet]
  exact (hx.2 c' hc').symm

/-! ## 3. There is no slack to find: the off-diagonal sum is an identity -/

omit [Fintype F] in
/-- **The second moment splits exactly.**

```text
        Σ_x N(x)²   =   Σ_c |A_c|  +  Σ_{c ≠ c'} |A_c ∩ A_{c'}| .
```

An *identity*, not a bound.  So every constraint expressible in the sets `A_c` is
a constraint on the distribution of `N`, and `cocycle_of_basePoint` says the
cocycle is not one of them. -/
theorem sum_covMult_sq_eq [Fintype α] (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) :
    ∑ x, D.covMult Λ f x ^ 2
      = (∑ c ∈ Λ, (D.agreementSet f c).card)
        + ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card := by
  classical
  rw [D.sum_covMult_sq Λ f, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun c hc => ?_
  rw [← Finset.add_sum_erase _ _ hc, Finset.inter_self]

/-! ## 4. The coefficient, as an explicit parameter -/

omit [Fintype F] in
/-- The metric input, in the form the coefficient wants: `< k` means `≤ k − 1`. -/
theorem pairwise_le_of_lt_succ {Λ : Finset (↥D.pts → α)} {k : ℕ} {f : ↥D.pts → α}
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card < k) :
    ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card ≤ k - 1 := by
  intro c hc c' hc' hne
  have := hag c hc c' hc' hne
  omega

omit [Fintype F] in
/-- The contribution of one codeword's row: `Σ_{c' ≠ c} |A_c ∩ A_{c'}| ≤ (L−1)·κ`. -/
theorem row_le {Λ : Finset (↥D.pts → α)} {κ : ℕ} {f c : ↥D.pts → α} (hc : c ∈ Λ)
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card ≤ κ) :
    ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ (Λ.card - 1) * κ := by
  classical
  calc ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ ∑ _c' ∈ Λ.erase c, κ := by
        refine Finset.sum_le_sum fun c' hc' => ?_
        exact hag c hc c' (Finset.mem_of_mem_erase hc')
          (fun h => (Finset.mem_erase.mp hc').1 h.symm)
    _ = (Λ.erase c).card * κ := by rw [Finset.sum_const, smul_eq_mul]
    _ = (Λ.card - 1) * κ := by rw [Finset.card_erase_of_mem hc]

omit [Fintype F] in
/-- **A row containing one slack pair is one better.** -/
theorem row_le_slack {Λ : Finset (↥D.pts → α)} {κ : ℕ} {f c d : ↥D.pts → α}
    (hc : c ∈ Λ) (hd : d ∈ Λ.erase c)
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card ≤ κ)
    (hslack : (D.agreementSet f c ∩ D.agreementSet f d).card + 1 ≤ κ) :
    ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card + 1
      ≤ (Λ.card - 1) * κ := by
  classical
  have hL2 : 2 ≤ Λ.card := by
    have h1 : 0 < (Λ.erase c).card := Finset.card_pos.mpr ⟨d, hd⟩
    rw [Finset.card_erase_of_mem hc] at h1
    omega
  have hsplit : ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      = (D.agreementSet f c ∩ D.agreementSet f d).card
        + ∑ c' ∈ (Λ.erase c).erase d,
            (D.agreementSet f c ∩ D.agreementSet f c').card :=
    (Finset.add_sum_erase _ _ hd).symm
  have hrest : ∑ c' ∈ (Λ.erase c).erase d,
      (D.agreementSet f c ∩ D.agreementSet f c').card ≤ (Λ.card - 2) * κ := by
    calc ∑ c' ∈ (Λ.erase c).erase d, (D.agreementSet f c ∩ D.agreementSet f c').card
        ≤ ∑ _c' ∈ (Λ.erase c).erase d, κ := by
          refine Finset.sum_le_sum fun c' hc' => ?_
          have hc'Λ : c' ∈ Λ := Finset.mem_of_mem_erase (Finset.mem_of_mem_erase hc')
          exact hag c hc c' hc'Λ
            (fun h => (Finset.mem_erase.mp (Finset.mem_of_mem_erase hc')).1 h.symm)
      _ = ((Λ.erase c).erase d).card * κ := by rw [Finset.sum_const, smul_eq_mul]
      _ = (Λ.card - 2) * κ := by
          rw [Finset.card_erase_of_mem hd, Finset.card_erase_of_mem hc]
          congr 1
  have hmul : κ + (Λ.card - 2) * κ = (Λ.card - 1) * κ := by
    have hs : 1 + (Λ.card - 2) = Λ.card - 1 := by omega
    rw [← hs, add_mul, one_mul]
  calc ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card + 1
      = ((D.agreementSet f c ∩ D.agreementSet f d).card + 1)
        + ∑ c' ∈ (Λ.erase c).erase d,
            (D.agreementSet f c ∩ D.agreementSet f c').card := by rw [hsplit]; ring
    _ ≤ κ + (Λ.card - 2) * κ := Nat.add_le_add hslack hrest
    _ = (Λ.card - 1) * κ := hmul

omit [Fintype F] in
/-- **The off-diagonal sum, in terms of the coefficient `κ`.**  Making `κ` a
parameter is the point: `Coupling.lean` fixed it at `k − 1` and proved that
everything *additive* is dead, so `κ` is the whole remaining question. -/
theorem offdiag_le_of_pairwise_le {Λ : Finset (↥D.pts → α)} {κ : ℕ}
    {f : ↥D.pts → α}
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card ≤ κ) :
    ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ Λ.card * (Λ.card - 1) * κ := by
  classical
  calc ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card
      ≤ ∑ _c ∈ Λ, (Λ.card - 1) * κ :=
        Finset.sum_le_sum fun c hc => D.row_le hc hag
    _ = Λ.card * ((Λ.card - 1) * κ) := by rw [Finset.sum_const, smul_eq_mul]
    _ = Λ.card * (Λ.card - 1) * κ := by rw [mul_assoc]

omit [Fintype F] in
/-- **The price of one unit of the coefficient.**

A *single* pair falling short of `κ` improves the off-diagonal sum by `2` — the
pair is counted in both orders — and a uniform improvement to `κ − 1` improves it
by `L(L−1)`.  This is what "improve the coefficient" costs and buys, and it makes
the residual question exact: can `L` codewords of `RS[F, μ_n, k]` have **every**
pair agreeing on exactly `k − 1` points of `μ_n`? -/
theorem offdiag_le_of_slack {Λ : Finset (↥D.pts → α)} {κ : ℕ}
    {f a b : ↥D.pts → α} (ha : a ∈ Λ) (hb : b ∈ Λ) (hab : a ≠ b)
    (hag : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card ≤ κ)
    (hslack : (D.agreementSet f a ∩ D.agreementSet f b).card + 1 ≤ κ) :
    ∑ c ∈ Λ, ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card + 2
      ≤ Λ.card * (Λ.card - 1) * κ := by
  classical
  set T : (↥D.pts → α) → ℕ :=
    fun c => ∑ c' ∈ Λ.erase c, (D.agreementSet f c ∩ D.agreementSet f c').card with hT
  have hb' : b ∈ Λ.erase a := Finset.mem_erase.mpr ⟨fun h => hab h.symm, hb⟩
  have ha' : a ∈ Λ.erase b := Finset.mem_erase.mpr ⟨hab, ha⟩
  have hA : T a + 1 ≤ (Λ.card - 1) * κ := D.row_le_slack ha hb' hag hslack
  have hB : T b + 1 ≤ (Λ.card - 1) * κ := by
    refine D.row_le_slack hb ha' hag ?_
    rwa [Finset.inter_comm]
  have hsub : ({a, b} : Finset (↥D.pts → α)) ⊆ Λ := by
    intro y hy
    rcases Finset.mem_insert.mp hy with rfl | hy'
    · exact ha
    · rw [Finset.mem_singleton] at hy'; exact hy' ▸ hb
  have hcard2 : ({a, b} : Finset (↥D.pts → α)).card = 2 := by
    rw [Finset.card_insert_of_notMem (by simp [hab]), Finset.card_singleton]
  have hL2 : 2 ≤ Λ.card := hcard2 ▸ Finset.card_le_card hsub
  have hsplit : ∑ c ∈ Λ \ {a, b}, T c + ∑ c ∈ ({a, b} : Finset (↥D.pts → α)), T c
      = ∑ c ∈ Λ, T c := Finset.sum_sdiff hsub
  have hpair : ∑ c ∈ ({a, b} : Finset (↥D.pts → α)), T c = T a + T b := by
    rw [Finset.sum_insert (by simp [hab]), Finset.sum_singleton]
  have hrest : ∑ c ∈ Λ \ {a, b}, T c ≤ (Λ.card - 2) * ((Λ.card - 1) * κ) := by
    calc ∑ c ∈ Λ \ {a, b}, T c
        ≤ ∑ _c ∈ Λ \ {a, b}, (Λ.card - 1) * κ :=
          Finset.sum_le_sum fun c hc => D.row_le (Finset.mem_sdiff.mp hc).1 hag
      _ = (Λ \ {a, b}).card * ((Λ.card - 1) * κ) := by
          rw [Finset.sum_const, smul_eq_mul]
      _ = (Λ.card - 2) * ((Λ.card - 1) * κ) := by
          rw [Finset.card_sdiff, Finset.inter_eq_left.mpr hsub, hcard2]
  have hmul : ∀ Q : ℕ, (Λ.card - 2) * Q + 2 * Q = Λ.card * Q := by
    intro Q
    have hs : Λ.card - 2 + 2 = Λ.card := by omega
    calc (Λ.card - 2) * Q + 2 * Q = (Λ.card - 2 + 2) * Q := by ring
      _ = Λ.card * Q := by rw [hs]
  have hpairle : T a + T b + 2 ≤ 2 * ((Λ.card - 1) * κ) := by omega
  calc ∑ c ∈ Λ, T c + 2
      = (∑ c ∈ Λ \ {a, b}, T c) + (T a + T b + 2) := by
        rw [← hsplit, hpair]; ring
    _ ≤ (Λ.card - 2) * ((Λ.card - 1) * κ) + 2 * ((Λ.card - 1) * κ) :=
        Nat.add_le_add hrest hpairle
    _ = Λ.card * ((Λ.card - 1) * κ) := hmul _
    _ = Λ.card * (Λ.card - 1) * κ := by rw [mul_assoc]

end Smooth

end Proxigap.Domain
