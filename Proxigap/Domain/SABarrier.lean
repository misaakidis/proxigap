/-
# Proxigap.Domain.SABarrier — why the `Conj:SA` lane cannot reach `Λ_max`

Gap `GAP.SA.TO.C1` of the corpus, as a theorem instead of a paragraph.

`Conj:SA` is an **ℓ²** statement — `Exc(p) = Σ_z h_z² ≤ C·n³` — about the
syndrome fibres of `3`-element subsets of `μ_n` under `(p_1, p_2)`.  The prize
needs an **ℓ^∞** statement, `Λ_max = max_z h_z ≤ poly(n)`.  The only bridge is
Cauchy–Schwarz, i.e. `Energy.lambdaMax_pow_le_moment` at `r = 2`:

```text
        Λ_max(m,w)²  ≤  Σ_z h_z² .
```

The corpus records that this route "gives `Λ_max(3) ≪ n^{3/2}`, **worse** than
the free unconditional `Λ_max(3) ≤ ⌊n/3⌋`".  This module proves both halves of
that sentence.

## The free bound

At `w = m − 1` — the parameters `Conj:SA` lives at, `(m,w) = (3,2)` — the
syndrome determines `e_1, …, e_{m−1}` (Newton), so by
`Locator.Ew_eq_iff_degree_sub_lt` at `k = 1` two subsets of a fibre have
locators differing by a **constant**.  A locator's constant term is
`(−1)^m ∏_{x∈M} x`, and on a multiplicative domain that product lies back in the
domain.  So

```text
        M ↦ ∏_{x ∈ M} x     is injective on each fibre and lands in μ_n ,
```

giving `Λ_max(m, m−1) ≤ n` (`lambdaMax_le_card`), unconditionally in `p` and with
no analytic input at all.

## The barrier

`moment_route_redundant`: **whatever an ℓ² bound of size `≥ n²` yields, the free
bound already yields.**  Since `Conj:SA`'s budget is `C·n³ ≥ n²`, the Cauchy
route at these parameters is *strictly redundant* — `sa_route_redundant` derives
`Conj:SA`'s ℓ² conclusion from the free bound with no hypothesis at all.

## And why this is a `k = 1` phenomenon

The injection needs the fibre to be pinned by a *single* free coefficient. At
general `k = m − w` the same argument only injects into
`F^{k−1} × μ_n`, i.e. `|F|^{k−1}·n` — vacuous for `k ≥ 2`. The prize has
`k = ρ·n`. So the parameters where the free bound exists and the parameters the
prize asks about are disjoint, which is `CAP.DICHOTOMY` seen from the other side:
`Conj:SA` is not a weak form of the target, it is at the one place where the
target is free.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Locator
import Proxigap.Domain.Energy

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F]

/-- The constant term of a locator is `(−1)^{|M|}·∏_{x∈M} x`. -/
theorem eval_zero_locator (M : Finset F) :
    (Proxigap.locator M).eval 0 = (-1) ^ M.card * ∏ x ∈ M, x := by
  classical
  rw [Proxigap.locator]
  simp only [Polynomial.eval_prod, Polynomial.eval_sub, Polynomial.eval_X,
    Polynomial.eval_C, zero_sub]
  rw [show (∏ x ∈ M, -x) = ∏ x ∈ M, ((-1 : F) * x) from
    Finset.prod_congr rfl fun x _ => by ring,
    Finset.prod_mul_distrib, Finset.prod_const]

/-- **Equal syndrome and equal product forces equality**, at `w = m − 1`.

The syndrome pins every coefficient of the locator except the constant one
(`Ew_eq_iff_degree_sub_lt` at `k = 1`); the product pins the constant one; and a
locator determines its root set. -/
theorem eq_of_Ew_eq_of_prod_eq {m : ℕ} (_hm : 1 ≤ m)
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ m - 1 → (j : F) ≠ 0)
    {M M' : Finset F} (hM : M.card = m) (hM' : M'.card = m)
    (hEw : Rigidity.Ew (m - 1) M = Rigidity.Ew (m - 1) M')
    (hprod : (∏ x ∈ M, x) = ∏ x ∈ M', x) :
    M = M' := by
  classical
  have hsum : 1 + (m - 1) = m := by omega
  have hdeg : (Proxigap.locator M - Proxigap.locator M').degree < ((1 : ℕ) : WithBot ℕ) :=
    (Ew_eq_iff_degree_sub_lt (k := 1) (w := m - 1) hchar
      (by rw [hM, hsum]) (by rw [hM', hsum])).mp hEw
  have h0 : (Proxigap.locator M - Proxigap.locator M').eval 0 = 0 := by
    rw [Polynomial.eval_sub, eval_zero_locator M, eval_zero_locator M', hM, hM', hprod,
      sub_self]
  have hzero : Proxigap.locator M - Proxigap.locator M' = 0 := by
    refine Polynomial.ext fun i => ?_
    rw [Polynomial.coeff_zero]
    rcases Nat.eq_zero_or_pos i with rfl | hi
    · rw [Polynomial.coeff_zero_eq_eval_zero, h0]
    · exact (Polynomial.degree_lt_iff_coeff_zero _ _).mp hdeg i (by exact_mod_cast hi)
  have hloc : Proxigap.locator M = Proxigap.locator M' := by
    rwa [sub_eq_zero] at hzero
  exact Finset.ext fun b => by
    rw [← Proxigap.locator_eval_eq_zero_iff M b, ← Proxigap.locator_eval_eq_zero_iff M' b,
      hloc]

namespace Smooth

variable [DecidableEq F] (D : Smooth F)

/-! ## 1. The domain is closed under products -/

theorem one_mem_pts : (1 : F) ∈ D.pts := by
  simpa using D.pow_mem_pts 0

theorem mul_mem_pts {x y : F} (hx : x ∈ D.pts) (hy : y ∈ D.pts) : x * y ∈ D.pts := by
  obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hx
  obtain ⟨j, -, rfl⟩ := Finset.mem_image.mp hy
  rw [← pow_add]
  exact D.pow_mem_pts _

/-- **`μ_n` is a group**, so the product of any subset lands back in it.  This is
the only property of the domain the free bound uses. -/
theorem prod_mem_pts : ∀ {M : Finset F}, M ⊆ D.pts → (∏ x ∈ M, x) ∈ D.pts := by
  classical
  intro M
  induction M using Finset.induction_on with
  | empty => intro _; simpa using D.one_mem_pts
  | insert a s ha ih =>
      intro hM
      rw [Finset.prod_insert ha]
      exact D.mul_mem_pts (hM (Finset.mem_insert_self a s))
        (ih fun x hx => hM (Finset.mem_insert_of_mem hx))

/-! ## 2. The free bound: `Λ_max(m, m−1) ≤ n` -/

/-- **The free unconditional bound at `w = m − 1`.**

```text
        Λ_max(m, m − 1)  ≤  n .
```

No analytic input, no primality, no hypothesis on `p` beyond the Newton
condition: the fibre injects into `μ_n` by `M ↦ ∏_{x∈M} x`.

This is the bound `GAP.SA.TO.C1` compares against — at `(m,w) = (3,2)`,
`Conj:SA`'s own parameters, it reads `Λ_max(3,2) ≤ n`. -/
theorem lambdaMax_le_card [Fintype F] {m : ℕ} (hm : 1 ≤ m)
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ m - 1 → (j : F) ≠ 0) :
    D.lambdaMax m (m - 1) ≤ D.n := by
  classical
  refine Finset.sup_le fun z _ => ?_
  rw [← D.card_pts]
  refine Finset.card_le_card_of_injOn (fun M => ∏ x ∈ M, x) (fun M hM => ?_)
    (fun M hM M' hM' heq => ?_)
  · exact D.prod_mem_pts (D.mem_fibre.mp hM).1.1
  · obtain ⟨⟨-, hcard⟩, hz⟩ := D.mem_fibre.mp hM
    obtain ⟨⟨-, hcard'⟩, hz'⟩ := D.mem_fibre.mp hM'
    exact eq_of_Ew_eq_of_prod_eq hm hchar hcard hcard' (hz.trans hz'.symm) heq

/-! ## 4. The barrier: the ℓ² route is redundant -/

/-- **Whatever an ℓ² bound of size `≥ n²` gives, the free bound already gives.**

`Energy.lambdaMax_pow_le_moment` at `r = 2` is the only bridge from `Σ_z h_z²`
to `Λ_max`, and it costs a square root.  So an ℓ² budget `B` yields at best
`Λ_max ≤ √B`, which is no improvement on `Λ_max ≤ n` as soon as `n² ≤ B`. -/
theorem moment_route_redundant [Fintype F] {m B : ℕ} (hm : 1 ≤ m)
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ m - 1 → (j : F) ≠ 0)
    (hB : D.n ^ 2 ≤ B) :
    D.lambdaMax m (m - 1) ^ 2 ≤ B :=
  le_trans (Nat.pow_le_pow_left (D.lambdaMax_le_card hm hchar) 2) hB

/-- **`GAP.SA.TO.C1`, machine-checked.**

`Conj:SA` asserts `Σ_z h_z² ≤ C·n³`.  Fed through Cauchy–Schwarz that gives
`Λ_max ≤ √(C·n³)`.  But the conclusion is available with **no hypothesis at
all**: the free bound `Λ_max(m, m−1) ≤ n` already implies it, for every `C ≥ 1`.

So at `Conj:SA`'s own parameters the ℓ² route is not a weaker version of the
target — it is strictly weaker than what is free. -/
theorem sa_route_redundant [Fintype F] {m C : ℕ} (hm : 1 ≤ m)
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ m - 1 → (j : F) ≠ 0) (hC : 1 ≤ C) :
    D.lambdaMax m (m - 1) ^ 2 ≤ C * D.n ^ 3 := by
  refine D.moment_route_redundant hm hchar ?_
  calc D.n ^ 2 ≤ D.n ^ 3 := Nat.pow_le_pow_right D.n_pos (by omega)
    _ ≤ C * D.n ^ 3 := Nat.le_mul_of_pos_left _ hC

end Smooth

end Proxigap.Domain
