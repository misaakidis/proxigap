/-
# Proxigap.Domain.DoubleCommutant — Weyl words span End(V)

The missing half of the Born chain flagged by `UniqueTrace.lean`:

```text
  irred Weyl pair  ──Schur──►  commutant = scalars     (`commutant_scalar`)
               ──THIS──►  ⟨A, B⟩_K = End_K(V)         (algebra generated is full)
               ──UniqueTrace──►  unique tracial state = trace/n
```

`UniqueTrace` already assumes the observable algebra is all of `M_n`.  Schur gives
the commutant of an irreducible pair is scalars.  This file closes the gap: the
family `Wᵢⱼ = Aⁱ Bʲ` (`i, j : Fin n`) is a `K`-basis of `Module.End K V`, so the
unital algebra they generate is the whole endomorphism algebra.

## What is proved

* `clock_pow_shift` — `Aⁱ (Bᵐ v) = ζ^(i·m) • Bᵐ v` when `A v = v`.
* `shift_pow_add` — orbit addition with `Fin` wrap-around.
* `weyl` / `weyl_apply` — the Heisenberg words and their action on the orbit.
* `linearIndependent_weyl` — the `n²` words are linearly independent
  (orbit coordinates + Vandermonde on the powers of `ζ`).
* `span_weyl_eq_top` — they span `End`, hence are a basis.
* `adjoin_eq_top` — `Algebra.adjoin K {A, B} = ⊤`.

Field-agnostic (any `K` with a primitive `n`-th root); no `ℂ`, so outside the
analysis quarantine.  Standard axioms; zero `sorry`; no `native_decide`.

*corpus: completes the conditional in `UniqueTrace`; handoff queue #1.*
-/
import Mathlib.Algebra.Algebra.Subalgebra.Lattice
import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.RingTheory.Adjoin.Basic
import Proxigap.Domain.StoneVonNeumann

namespace Proxigap.Domain

open Finset Matrix

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- The Heisenberg / Weyl word `Aⁱ Bʲ`. -/
def weyl {n : ℕ} (A B : Module.End K V) (i j : Fin n) : Module.End K V :=
  A ^ (i : ℕ) * B ^ (j : ℕ)

/-- Clock powers act by the matching root on a shift-orbit of a fixed vector. -/
theorem IsWeylPair.clock_pow_shift {ζ : K} {n : ℕ} {A B : Module.End K V}
    (h : IsWeylPair ζ n A B) {v : V} (hv : A v = v) (i m : ℕ) :
    (A ^ i) ((B ^ m) v) = (ζ ^ (i * m)) • ((B ^ m) v) := by
  induction i with
  | zero =>
      simp [pow_zero, Module.End.one_apply]
  | succ i ih =>
      rw [pow_succ', Module.End.mul_apply, ih, map_smul]
      have hstep : A ((B ^ m) v) = (ζ ^ m) • ((B ^ m) v) := by
        simpa using h.apply_pow (μ := 1) (by simpa using hv) m
      rw [hstep, smul_smul, ← pow_add, show i * m + m = (i + 1) * m by ring]

/-- `B^a = B^(a % n)` when `B^n = 1`. -/
theorem IsWeylPair.pow_eq_pow_mod {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (h : IsWeylPair ζ n A B) (a : ℕ) : B ^ a = B ^ (a % n) := by
  conv_lhs => rw [← Nat.div_add_mod a n]
  -- LHS is now B^(n*(a/n) + a%n); do not touch the RHS `a % n`.
  rw [pow_add, pow_mul, h.pow_B, one_pow, one_mul]

/-- Shift powers compose with `Fin`-wrap using `B^n = 1`. -/
theorem IsWeylPair.shift_pow_add {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (h : IsWeylPair ζ n A B) (j s : Fin n) (v : V) :
    (B ^ (j : ℕ)) ((B ^ (s : ℕ)) v) = (B ^ ((j + s : Fin n) : ℕ)) v := by
  have happly : (B ^ (j : ℕ)) ((B ^ (s : ℕ)) v) = (B ^ (j.val + s.val)) v := by
    rw [← Module.End.mul_apply, ← pow_add]
  have hval : ((j + s : Fin n) : ℕ) = (j.val + s.val) % n := by simp [Fin.add_def]
  rw [happly, h.pow_eq_pow_mod (j.val + s.val), hval]

theorem IsWeylPair.weyl_apply {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (h : IsWeylPair ζ n A B) {v : V} (hv : A v = v) (i j s : Fin n) :
    weyl A B i j ((B ^ (s : ℕ)) v) =
      (ζ ^ ((i : ℕ) * ((j + s : Fin n) : ℕ))) • ((B ^ ((j + s : Fin n) : ℕ)) v) := by
  simp only [weyl, Module.End.mul_apply]
  rw [h.shift_pow_add j s v, h.clock_pow_shift hv]

variable [FiniteDimensional K V]

/-- The `n²` Weyl words are linearly independent in `End`. -/
theorem IsWeylPair.linearIndependent_weyl [Nontrivial V] {ζ : K} {n : ℕ}
    {A B : Module.End K V} [NeZero n]
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) :
    LinearIndependent K (fun ij : Fin n × Fin n => weyl A B ij.1 ij.2) := by
  classical
  obtain ⟨v, hv0, hv⟩ := h.exists_fixed_eigenvector hn hζ
  set b := h.basisOrbit hn hζ hirr hv0 hv with hb
  have hbj : ∀ j : Fin n, b j = (B ^ (j : ℕ)) v := fun j => by
    rw [hb, IsWeylPair.basisOrbit_apply]
  refine Fintype.linearIndependent_iff.mpr fun c hc => ?_
  -- Apply ∑ c • W = 0 to each orbit vector; expand as ∑ c • (W ·).
  have happly : ∀ s : Fin n,
      ∑ ij : Fin n × Fin n, c ij • weyl A B ij.1 ij.2 ((B ^ (s : ℕ)) v) = 0 := by
    intro s
    have h0 : (∑ ij : Fin n × Fin n, c ij • weyl A B ij.1 ij.2) ((B ^ (s : ℕ)) v) = 0 := by
      simp [hc]
    rw [LinearMap.sum_apply] at h0
    convert h0 using 1
    refine Finset.sum_congr rfl fun ij _ => ?_
    rw [LinearMap.smul_apply]
  -- Expand via weyl_apply into the orbit basis.
  have hexp : ∀ s : Fin n,
      ∑ ij : Fin n × Fin n,
          (c ij * ζ ^ ((ij.1 : ℕ) * ((ij.2 + s : Fin n) : ℕ))) • b (ij.2 + s) = 0 := by
    intro s
    convert happly s using 1
    refine Finset.sum_congr rfl fun ij _ => ?_
    rw [h.weyl_apply hv, smul_smul, hbj]
  -- Coordinate extraction via the orbit basis.
  have hcoord : ∀ s r : Fin n,
      (∑ i : Fin n, c (i, r - s) * ζ ^ ((i : ℕ) * (r : ℕ))) = 0 := by
    intro s r
    have hli := b.linearIndependent
    rw [Fintype.linearIndependent_iff] at hli
    -- Coefficient of b r' in hexp s.
    let g : Fin n → K := fun r' =>
      ∑ ij : Fin n × Fin n,
        if ij.2 + s = r' then c ij * ζ ^ ((ij.1 : ℕ) * (r' : ℕ)) else 0
    have hgrouped : ∑ r' : Fin n, g r' • b r' = 0 := by
      -- Rewrite g-sum into the flat sum of hexp.
      have hflat :
          ∑ r' : Fin n, g r' • b r' =
            ∑ ij : Fin n × Fin n,
              (c ij * ζ ^ ((ij.1 : ℕ) * ((ij.2 + s : Fin n) : ℕ))) • b (ij.2 + s) := by
        simp only [g]
        -- ∑_r' (∑_ij if) • b = ∑_r' ∑_ij (if then (cζ)•b else 0)
        have h1 : ∀ r' : Fin n,
            (∑ ij : Fin n × Fin n,
                if ij.2 + s = r' then c ij * ζ ^ ((ij.1 : ℕ) * (r' : ℕ)) else 0) • b r' =
              ∑ ij : Fin n × Fin n,
                if ij.2 + s = r' then
                  (c ij * ζ ^ ((ij.1 : ℕ) * (r' : ℕ))) • b r'
                else 0 := by
          intro r'
          rw [Finset.sum_smul]
          refine Finset.sum_congr rfl fun ij _ => ?_
          split_ifs <;> simp
        simp_rw [h1]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun ij _ => ?_
        rw [Finset.sum_eq_single (ij.2 + s)]
        · simp
        · intro r' _ hr'
          rw [if_neg (Ne.symm hr')]
        · intro hnotin
          exact absurd (Finset.mem_univ _) hnotin
      rw [hflat, hexp s]
    have hcoef := hli g hgrouped r
    -- Unpack g r = ∑_i c(i, r−s) ζ^(i·r)
    change g r = 0 at hcoef
    have hunpack : g r = ∑ i : Fin n, c (i, r - s) * ζ ^ ((i : ℕ) * (r : ℕ)) := by
      simp only [g]
      rw [Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_eq_single (r - s)]
      · have : (r - s + s : Fin n) = r := by simp
        simp [this]
      · intro j _ hj
        have hne : j + s ≠ r := fun heq => hj ((eq_sub_iff_add_eq).mpr heq)
        rw [if_neg hne]
      · intro hnotin
        exact absurd (Finset.mem_univ _) hnotin
    rw [← hunpack]
    exact hcoef
  intro ⟨p₀, q₀⟩
  have hrow : ∀ r : Fin n, (∑ i : Fin n, c (i, q₀) * ζ ^ ((i : ℕ) * (r : ℕ))) = 0 := by
    intro r
    simpa [sub_sub_cancel] using hcoord (r - q₀) r
  have hrow' : ∀ r : Fin n, (∑ i : Fin n, c (i, q₀) * (ζ ^ (r : ℕ)) ^ (i : ℕ)) = 0 := by
    intro r
    convert hrow r using 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [pow_mul']
  have hinj : Function.Injective fun r : Fin n => ζ ^ (r : ℕ) := fun i j hij =>
    Fin.ext (hζ.pow_inj i.2 j.2 hij)
  have hvanish :=
    eq_zero_of_forall_index_sum_mul_pow_eq_zero (f := fun r : Fin n => ζ ^ (r : ℕ))
      (v := fun i : Fin n => c (i, q₀)) hinj hrow'
  exact congrArg (fun f : Fin n → K => f p₀) hvanish ▸ rfl

/-- They span `End`, so they form a basis. -/
theorem IsWeylPair.span_weyl_eq_top [Nontrivial V] {ζ : K} {n : ℕ}
    {A B : Module.End K V} [NeZero n]
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) :
    Submodule.span K (Set.range fun ij : Fin n × Fin n => weyl A B ij.1 ij.2) = ⊤ := by
  have hli := h.linearIndependent_weyl hn hζ hirr
  have hrV : Module.finrank K V = n := h.finrank_eq_of_irred hn hζ hirr
  have hrE : Module.finrank K (Module.End K V) = n * n := by
    rw [Module.finrank_linearMap, hrV]
  have hcard : Fintype.card (Fin n × Fin n) = Module.finrank K (Module.End K V) := by
    simp [hrE]
  exact hli.span_eq_top_of_card_eq_finrank' hcard

/-- **DOUBLE COMMUTANT STEP.**  The unital algebra generated by an irreducible
clock–shift pair is all of `End`.  Together with `commutant_scalar` and
`tracial_state_unique`, the Born ("counting") state is forced. -/
theorem IsWeylPair.adjoin_eq_top [Nontrivial V] {ζ : K} {n : ℕ}
    {A B : Module.End K V} [NeZero n]
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) :
    Algebra.adjoin K ({A, B} : Set (Module.End K V)) = ⊤ := by
  have hspan := h.span_weyl_eq_top hn hζ hirr
  have htop :
      Subalgebra.toSubmodule (Algebra.adjoin K ({A, B} : Set (Module.End K V))) = ⊤ := by
    rw [eq_top_iff, ← hspan]
    apply Submodule.span_le.mpr
    rintro _ ⟨⟨i, j⟩, rfl⟩
    have hA : A ∈ Algebra.adjoin K ({A, B} : Set (Module.End K V)) :=
      Algebra.subset_adjoin (by simp)
    have hB : B ∈ Algebra.adjoin K ({A, B} : Set (Module.End K V)) :=
      Algebra.subset_adjoin (by simp)
    exact Subalgebra.mul_mem _ (Subalgebra.pow_mem _ hA _) (Subalgebra.pow_mem _ hB _)
  -- `toSubmodule` reflects equality with `⊤`.
  have hiff := @Algebra.toSubmodule_eq_top K (Module.End K V) _ _ _
    (Algebra.adjoin K ({A, B} : Set (Module.End K V)))
  exact hiff.mp htop

end Proxigap.Domain
