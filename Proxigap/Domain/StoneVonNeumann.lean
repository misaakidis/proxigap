/-
# Proxigap.Domain.StoneVonNeumann — the finite Stone–von Neumann theorem

The structural theorem under the metaplectic frame, and the engine for the
hidden-symmetry attack on `harith`: **a clock–shift pair with a faithful central
character has exactly one irreducible module, of dimension `n`.**

The relations are taken abstractly, over a field `K` carrying a primitive `n`-th
root of unity `ζ`:

```text
   IsWeylPair ζ n A B  :=  A^n = 1 ,  B^n = 1 ,  A * B = ζ • (B * A) .
```

`A` is the clock, `B` the shift; the commutation constant `ζ` *is* the central
character, and it is faithful exactly when `ζ` is primitive.  No Heisenberg group
is constructed — the group is exactly the data above, and everything is proved
from it.

## What is proved

* **`IsWeylPair.apply_pow`** — the shift moves the clock's eigenvalue:
  `A v = μ • v ⟹ A (B^j v) = (ζ^j μ) • (B^j v)`.  One induction; this is the whole
  mechanism.
* **`IsWeylPair.exists_eigenvector`** — the clock always has an eigenvector, with
  eigenvalue a power of `ζ`.  No algebraic closure is needed: `A^n = 1` makes
  `minpoly K A ∣ X^n − 1`, and `X^n − 1 = ∏_j (X − ζ^j)` splits over `K` exactly
  because `ζ` is primitive, so the minimal polynomial splits and has a root.
* **`IsWeylPair.exists_fixed_eigenvector`** — the eigenvalue can always be
  *normalized to `1`*, by replacing `v` with `B^k v`.  This is what makes
  uniqueness need no matching hypothesis.
* **`IsWeylPair.linearIndependent_orbit`** — `(B^j v)_{j<n}` are linearly
  independent, being eigenvectors of `A` with the `n` distinct eigenvalues
  `ζ^j μ`.  Hence `n ≤ finrank K V` for any nonzero module: **dimension `≥ n`**.
* **`IsWeylPair.basisOrbit`** — under irreducibility the span of the orbit is
  the whole module, so `(B^j v)_{j<n}` is a **basis** and `finrank K V = n`
  (`IsWeylPair.finrank_eq_of_irred`): **dimension exactly `n`**.
* **`IsWeylPair.exists_intertwiner`** — the explicit intertwiner.  Two irreducible pairs
  both have a basis `(B^j v)` with `A v = v`, on which `A` and `B` act by the
  *same* matrices; the map matching the bases is a linear equivalence commuting
  with both operators.  **Uniqueness up to isomorphism**, constructively.

* **`IsWeylPair.commutant_scalar`** — **Schur**: any endomorphism commuting with both
  the clock and the shift of an irreducible pair is a scalar.  `C` commutes with `A`,
  so it preserves `A`'s eigenspaces, which the orbit exhibits as *lines* (the `ζ^j`
  are distinct); `C` commutes with `B`, which permutes those lines cyclically, so the
  eigenvalue is constant.  With `exists_intertwiner` this completes Stone–von Neumann:
  unique up to a **unique** isomorphism, up to scalar.

## Scope

Irreducibility is taken in the only form the statement needs: no proper nonzero
submodule invariant under both operators (`IsWeylIrred`).

An earlier version of this header deferred the Schur step, saying it "is not proved
here; it is a separate statement about the commutant and is exactly what
`Proxigap.Domain.Commutant`'s `CommutantBound` isolates".  That was a **misfiling**,
now corrected: `Commutant.lean` is about a *different* commutant — syndrome-invariant
self-maps of configurations, which R21.2 corrected to a groupoid and which
`ANTISYMMETRY.NO.SPLIT` then measured to carry no representation off the crystal —
whereas Schur for a clock–shift pair is a statement about `Module.End K V` and needs
nothing but the orbit basis already built above.  `commutant_scalar` proves it.  The
`harith` attack's Schur-type step remains `Commutant.lean`'s `htrans`, which is a
different statement and still open.

Mathlib has no finite Heisenberg/Weyl-pair material (checked: the `Heisenberg`
name does not occur), so this is written from the relations up.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `ST.SVN.FINITE`.*
-/
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Eigenspace.Basic
import Mathlib.LinearAlgebra.Eigenspace.Minpoly
import Mathlib.RingTheory.Polynomial.Cyclotomic.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Defs
import Mathlib.LinearAlgebra.Dimension.Finrank

namespace Proxigap.Domain

open Finset Polynomial

section Weyl

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **The clock–shift relations.**  `A` is the clock, `B` the shift, `ζ` the
central character. -/
structure IsWeylPair (ζ : K) (n : ℕ) (A B : Module.End K V) : Prop where
  pow_A : A ^ n = 1
  pow_B : B ^ n = 1
  comm : A * B = ζ • (B * A)

/-- Both operators are invertible. -/
theorem IsWeylPair.isUnit_B {ζ : K} {n : ℕ} {A B : Module.End K V} (hn : 0 < n)
    (h : IsWeylPair ζ n A B) : IsUnit B := by
  have h1 : B * B ^ (n - 1) = 1 := by
    rw [← pow_succ', show n - 1 + 1 = n by omega]; exact h.pow_B
  have h2 : B ^ (n - 1) * B = 1 := by
    rw [← pow_succ, show n - 1 + 1 = n by omega]; exact h.pow_B
  exact ⟨⟨B, B ^ (n - 1), h1, h2⟩, rfl⟩

/-- **THE MECHANISM.**  The shift moves the clock's eigenvalue by `ζ`. -/
theorem IsWeylPair.apply_pow {ζ : K} {n : ℕ} {A B : Module.End K V}
    (h : IsWeylPair ζ n A B) {v : V} {μ : K} (hv : A v = μ • v) :
    ∀ j : ℕ, A ((B ^ j) v) = (ζ ^ j * μ) • ((B ^ j) v) := by
  have hstep : ∀ w : V, A (B w) = ζ • B (A w) := by
    intro w
    have := congrArg (fun f : Module.End K V => f w) h.comm
    simpa using this
  intro j
  induction j with
  | zero => simpa using hv
  | succ j ih =>
      rw [pow_succ', Module.End.mul_apply, hstep, ih, map_smul, smul_smul,
        ← Module.End.mul_apply, ← pow_succ', pow_succ]
      ring_nf

section FiniteDim

variable [FiniteDimensional K V]

/-- **The clock has an eigenvector, and its eigenvalue is a power of `ζ`.**
`A^n = 1` makes `minpoly K A ∣ X^n − 1`, which splits over `K` into distinct
linear factors precisely because `ζ` is primitive; so `minpoly K A` splits and
has a root.  No algebraic closure. -/
theorem IsWeylPair.exists_eigenvector [Nontrivial V] {ζ : K} {n : ℕ} {A B : Module.End K V}
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B) :
    ∃ j < n, ∃ v : V, v ≠ 0 ∧ A v = (ζ ^ j) • v := by
  classical
  haveI : NeZero n := ⟨by omega⟩
  have hann : (Polynomial.aeval A) (X ^ n - 1 : Polynomial K) = 0 := by
    simp [h.pow_A]
  have hne : (X ^ n - 1 : Polynomial K) ≠ 0 := by
    have hm : (X ^ n - C (1 : K)).Monic := Polynomial.monic_X_pow_sub_C 1 (by omega)
    simpa using hm.ne_zero
  have hdvd : minpoly K A ∣ (X ^ n - 1 : Polynomial K) := minpoly.dvd _ _ hann
  have hsplit1 : Polynomial.Splits (X ^ n - 1 : Polynomial K) := by
    rw [Polynomial.X_pow_sub_one_eq_prod hn hζ]
    exact Polynomial.Splits.prod fun _ _ => Polynomial.Splits.X_sub_C _
  have hsplit : Polynomial.Splits (minpoly K A) :=
    Polynomial.Splits.of_dvd hsplit1 hne hdvd
  have hdeg : (minpoly K A).degree ≠ 0 := by
    intro hc
    exact (minpoly.degree_pos (Algebra.IsIntegral.isIntegral A)).ne' (by rw [hc])
  obtain ⟨μ, hμ⟩ := hsplit.exists_eval_eq_zero hdeg
  have hroot : (minpoly K A).IsRoot μ := by simpa using hμ
  have hev : A.HasEigenvalue μ := Module.End.hasEigenvalue_of_isRoot hroot
  have hμn : μ ^ n = 1 := by
    obtain ⟨q, hq⟩ := hdvd
    have := congrArg (fun P => Polynomial.eval μ P) hq
    simp only [Polynomial.eval_mul, Polynomial.eval_sub, Polynomial.eval_pow,
      Polynomial.eval_X, Polynomial.eval_one] at this
    rw [hroot, zero_mul] at this
    exact sub_eq_zero.mp this
  obtain ⟨j, hj, hjμ⟩ := hζ.eq_pow_of_pow_eq_one hμn
  obtain ⟨v, hv, hv0⟩ := hev.exists_hasEigenvector
  exact ⟨j, hj, v, hv0, by rw [hjμ]; simpa [Module.End.mem_eigenspace_iff] using hv⟩

/-- **The eigenvalue can be normalized to `1`**, by sliding along the shift.  This
is what lets uniqueness be stated with no matching hypothesis. -/
theorem IsWeylPair.exists_fixed_eigenvector [Nontrivial V] {ζ : K} {n : ℕ}
    {A B : Module.End K V} (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B) :
    ∃ v : V, v ≠ 0 ∧ A v = v := by
  obtain ⟨j, hj, w, hw0, hw⟩ := h.exists_eigenvector hn hζ
  refine ⟨(B ^ (n - j)) w, ?_, ?_⟩
  · intro hc
    obtain ⟨u, hu⟩ := h.isUnit_B hn
    have hinj : Function.Injective (B ^ (n - j)) := by
      have : IsUnit (B ^ (n - j)) := (h.isUnit_B hn).pow _
      obtain ⟨u', hu'⟩ := this
      intro x y hxy
      have := congrArg (fun z => (↑u'⁻¹ : Module.End K V) z) hxy
      simpa [← hu', ← Module.End.mul_apply, ← mul_assoc] using this
    exact hw0 (hinj (by simpa using hc))
  · rw [h.apply_pow (μ := ζ ^ j) hw (n - j), ← pow_add, show n - j + j = n by omega,
      hζ.pow_eq_one, one_smul]

/-- The orbit `(B^j v)_{j<n}` of a fixed vector consists of eigenvectors of `A`
with the `n` distinct eigenvalues `ζ^j`, hence is linearly independent:
**dimension `≥ n`**. -/
theorem IsWeylPair.linearIndependent_orbit {ζ : K} {n : ℕ} {A B : Module.End K V}
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    {v : V} (hv0 : v ≠ 0) (hv : A v = v) :
    LinearIndependent K (fun j : Fin n => (B ^ (j : ℕ)) v) := by
  have hinj : Function.Injective (fun j : Fin n => ζ ^ (j : ℕ)) := by
    intro i j hij
    exact Fin.ext (hζ.pow_inj i.2 j.2 hij)
  refine Module.End.eigenvectors_linearIndependent' A (fun j : Fin n => ζ ^ (j : ℕ)) hinj _
    (fun j => ⟨?_, ?_⟩)
  · rw [Module.End.mem_eigenspace_iff]
    simpa using h.apply_pow (μ := 1) (by simpa using hv) (j : ℕ)
  · have hu : IsUnit (B ^ (j : ℕ)) := (h.isUnit_B hn).pow _
    obtain ⟨u', hu'⟩ := hu
    intro hc
    refine hv0 ?_
    have := congrArg (fun z => (↑u'⁻¹ : Module.End K V) z) hc
    simpa [← hu', ← Module.End.mul_apply, ← mul_assoc] using this

/-- The shift permutes the orbit cyclically. -/
theorem IsWeylPair.shift_orbit {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (h : IsWeylPair ζ n A B) (v : V) (j : Fin n) :
    B ((B ^ (j : ℕ)) v) = (B ^ ((j + 1 : Fin n) : ℕ)) v := by
  have hBs : B ((B ^ (j : ℕ)) v) = (B ^ (j.val + 1)) v := by
    rw [pow_succ', Module.End.mul_apply]
  have hval : ((j + 1 : Fin n) : ℕ) = (j.val + 1) % n := by simp [Fin.add_def]
  rw [hBs, hval]
  rcases lt_or_ge (j.val + 1) n with hlt | hge
  · rw [Nat.mod_eq_of_lt hlt]
  · have hj : j.val + 1 = n := by have := j.2; omega
    rw [hj, Nat.mod_self, pow_zero, h.pow_B]

/-- **Irreducibility** for a pair: no proper nonzero submodule invariant under
both operators. -/
def IsWeylIrred (A B : Module.End K V) : Prop :=
  ∀ W : Submodule K V, (∀ x ∈ W, A x ∈ W) → (∀ x ∈ W, B x ∈ W) → W ≠ ⊥ → W = ⊤

/-- Under irreducibility the orbit spans. -/
theorem IsWeylPair.span_orbit_eq_top {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (h : IsWeylPair ζ n A B) (hirr : IsWeylIrred A B) {v : V} (hv0 : v ≠ 0) (hv : A v = v) :
    Submodule.span K (Set.range (fun j : Fin n => (B ^ (j : ℕ)) v)) = ⊤ := by
  set W := Submodule.span K (Set.range (fun j : Fin n => (B ^ (j : ℕ)) v)) with hW
  have hgen : ∀ j : Fin n, (B ^ (j : ℕ)) v ∈ W :=
    fun j => Submodule.subset_span ⟨j, rfl⟩
  refine hirr W ?_ ?_ ?_
  · intro x hx
    refine Submodule.span_induction ?_ ?_ ?_ ?_ hx
    · rintro _ ⟨j, rfl⟩
      rw [h.apply_pow (μ := 1) (by simpa using hv) (j : ℕ)]
      exact Submodule.smul_mem _ _ (hgen j)
    · simpa using Submodule.zero_mem W
    · intro a b _ _ ha hb; rw [map_add]; exact Submodule.add_mem _ ha hb
    · intro c a _ ha; rw [map_smul]; exact Submodule.smul_mem _ _ ha
  · intro x hx
    refine Submodule.span_induction ?_ ?_ ?_ ?_ hx
    · rintro _ ⟨j, rfl⟩
      rw [h.shift_orbit v j]
      exact hgen _
    · simpa using Submodule.zero_mem W
    · intro a b _ _ ha hb; rw [map_add]; exact Submodule.add_mem _ ha hb
    · intro c a _ ha; rw [map_smul]; exact Submodule.smul_mem _ _ ha
  · intro hbot
    exact hv0 (by simpa [hbot] using hgen ⟨0, Nat.pos_of_ne_zero (NeZero.ne n)⟩)

/-- **THE BASIS.**  Under irreducibility the orbit of a fixed vector is a basis:
the module is the standard clock–shift model. -/
noncomputable def IsWeylPair.basisOrbit {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) {v : V} (hv0 : v ≠ 0) (hv : A v = v) : Module.Basis (Fin n) K V :=
  Module.Basis.mk (h.linearIndependent_orbit hn hζ hv0 hv)
    (le_of_eq (h.span_orbit_eq_top hirr hv0 hv).symm)

@[simp] theorem IsWeylPair.basisOrbit_apply {ζ : K} {n : ℕ} {A B : Module.End K V} [NeZero n]
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) {v : V} (hv0 : v ≠ 0) (hv : A v = v) (j : Fin n) :
    h.basisOrbit hn hζ hirr hv0 hv j = (B ^ (j : ℕ)) v := by
  simp [IsWeylPair.basisOrbit]

/-- **DIMENSION EXACTLY `n`.** -/
theorem IsWeylPair.finrank_eq_of_irred [Nontrivial V] {ζ : K} {n : ℕ} {A B : Module.End K V}
    [NeZero n] (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) : Module.finrank K V = n := by
  obtain ⟨v, hv0, hv⟩ := h.exists_fixed_eigenvector hn hζ
  simpa using Module.finrank_eq_card_basis (h.basisOrbit hn hζ hirr hv0 hv)

/-- **THE INTERTWINER — uniqueness up to isomorphism.**  Two irreducible
clock–shift modules with the same central character `ζ` are isomorphic, by the map
matching the two orbit bases.  The construction is explicit and finite: both
bases are normalized so that `A v = v`, and on them `A` and `B` act by the *same*
matrices (diagonal `ζ^j`, cyclic shift). -/
theorem IsWeylPair.exists_intertwiner {V' : Type*} [AddCommGroup V'] [Module K V']
    [FiniteDimensional K V'] [Nontrivial V] [Nontrivial V'] {ζ : K} {n : ℕ} [NeZero n]
    {A B : Module.End K V} {A' B' : Module.End K V'}
    (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (h : IsWeylPair ζ n A B) (h' : IsWeylPair ζ n A' B')
    (hirr : IsWeylIrred A B) (hirr' : IsWeylIrred A' B') :
    ∃ e : V ≃ₗ[K] V', (∀ x, e (A x) = A' (e x)) ∧ (∀ x, e (B x) = B' (e x)) := by
  obtain ⟨v, hv0, hv⟩ := h.exists_fixed_eigenvector hn hζ
  obtain ⟨v', hv0', hv'⟩ := h'.exists_fixed_eigenvector hn hζ
  set b := h.basisOrbit hn hζ hirr hv0 hv with hb
  set b' := h'.basisOrbit hn hζ hirr' hv0' hv' with hb'
  set e := b.equiv b' (Equiv.refl (Fin n)) with he
  have hbe : ∀ j : Fin n, e (b j) = b' j := by
    intro j; rw [he, Module.Basis.equiv_apply]; rfl
  have hbj : ∀ j : Fin n, b j = (B ^ (j : ℕ)) v := fun j => by
    rw [hb, IsWeylPair.basisOrbit_apply]
  have hbj' : ∀ j : Fin n, b' j = (B' ^ (j : ℕ)) v' := fun j => by
    rw [hb', IsWeylPair.basisOrbit_apply]
  refine ⟨e, ?_, ?_⟩
  · have hmap : (e : V →ₗ[K] V').comp (A : V →ₗ[K] V) = (A' : V' →ₗ[K] V').comp (e : V →ₗ[K] V') := by
      refine b.ext fun j => ?_
      simp only [LinearMap.comp_apply, LinearEquiv.coe_coe]
      rw [hbj j, h.apply_pow (μ := 1) (by simpa using hv) (j : ℕ), map_smul, ← hbj j, hbe j,
        hbj' j, h'.apply_pow (μ := 1) (by simpa using hv') (j : ℕ)]
    exact fun x => LinearMap.congr_fun hmap x
  · have hmap : (e : V →ₗ[K] V').comp (B : V →ₗ[K] V) = (B' : V' →ₗ[K] V').comp (e : V →ₗ[K] V') := by
      refine b.ext fun j => ?_
      simp only [LinearMap.comp_apply, LinearEquiv.coe_coe]
      rw [hbj j, h.shift_orbit v j, ← hbj (j + 1), hbe (j + 1), ← hbj j, hbe j, hbj' j,
        hbj' (j + 1), h'.shift_orbit v' j]
    exact fun x => LinearMap.congr_fun hmap x

/-! ## 5. Schur: the commutant is scalar

`exists_intertwiner` gives uniqueness *up to isomorphism*.  Uniqueness up to a
**unique** isomorphism is the Schur step, and it is exactly the statement that the
commutant of the pair is `K · 1`.  The orbit basis makes it short, and the argument
is the same mechanism as everything else here: `C` commutes with the clock, so it
preserves the clock's eigenspaces, which the orbit exhibits as *lines* (the `n`
eigenvalues `ζ^j` are distinct); and `C` commutes with the shift, which permutes
those lines cyclically, so the eigenvalue is the same on every one.

This is the step the header's Scope section used to defer to `Commutant.lean`.  That
was a misfiling: `Commutant.lean`'s `CommutantBound` is about a *different*
commutant — syndrome-invariant self-maps of configurations, which R21.2 corrected to
a groupoid — whereas the Schur step for a clock–shift pair is a statement about
`Module.End K V` and belongs here. -/

/-- **SCHUR FOR A WEYL PAIR.**  Any endomorphism commuting with both the clock and
the shift of an irreducible pair is a scalar multiple of the identity.  Together
with `exists_intertwiner` this completes Stone–von Neumann: the irreducible module
with central character `ζ` is unique up to a *unique* isomorphism, up to scalar. -/
theorem IsWeylPair.commutant_scalar [Nontrivial V] {ζ : K} {n : ℕ} {A B : Module.End K V}
    [NeZero n] (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n) (h : IsWeylPair ζ n A B)
    (hirr : IsWeylIrred A B) {C : Module.End K V}
    (hA : C * A = A * C) (hB : C * B = B * C) :
    ∃ c : K, C = c • (1 : Module.End K V) := by
  obtain ⟨v, hv0, hv⟩ := h.exists_fixed_eigenvector hn hζ
  set b := h.basisOrbit hn hζ hirr hv0 hv with hb
  have hbj : ∀ j : Fin n, b j = (B ^ (j : ℕ)) v := fun j => by
    rw [hb, IsWeylPair.basisOrbit_apply]
  -- `C v` is fixed by the clock, because `v` is and `C` commutes with it.
  have hCv : A (C v) = C v := by
    have h1 : (C * A) v = (A * C) v := by rw [hA]
    have h2 : C v = A (C v) := by simpa [Module.End.mul_apply, hv] using h1
    exact h2.symm
  set c := fun j : Fin n => b.repr (C v) j with hc
  have hexp : ∑ j : Fin n, c j • (B ^ (j : ℕ)) v = C v := by
    have h1 := b.sum_repr (C v)
    simpa [hbj, hc] using h1
  -- The clock multiplies the `j`-th coordinate by `ζ^j`.
  have hA_exp : A (∑ j : Fin n, c j • (B ^ (j : ℕ)) v)
      = ∑ j : Fin n, (c j * ζ ^ (j : ℕ)) • (B ^ (j : ℕ)) v := by
    rw [map_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [map_smul, h.apply_pow (μ := 1) (by simpa using hv) (j : ℕ), mul_one, smul_smul]
  -- Being fixed forces every coordinate off `j = 0` to vanish.
  have hzero : ∑ j : Fin n, (c j * ζ ^ (j : ℕ) - c j) • (B ^ (j : ℕ)) v = 0 := by
    have h1 : ∑ j : Fin n, (c j * ζ ^ (j : ℕ)) • (B ^ (j : ℕ)) v
        = ∑ j : Fin n, c j • (B ^ (j : ℕ)) v := by
      rw [← hA_exp, hexp]; exact hCv
    simp only [sub_smul]
    rw [Finset.sum_sub_distrib, h1, sub_self]
  have hli := h.linearIndependent_orbit hn hζ hv0 hv
  rw [Fintype.linearIndependent_iff] at hli
  have hcoef := hli _ hzero
  have hkill : ∀ j : Fin n, j ≠ 0 → c j = 0 := by
    intro j hj
    have hjpos : 0 < (j : ℕ) := Nat.pos_of_ne_zero (fun hz => hj (Fin.ext (by simpa using hz)))
    have hne : ζ ^ (j : ℕ) ≠ 1 := by
      intro hone
      have hdvd : n ∣ (j : ℕ) := (hζ.pow_eq_one_iff_dvd _).mp hone
      exact absurd (Nat.le_of_dvd hjpos hdvd) (by have := j.2; omega)
    have h1 : c j * (ζ ^ (j : ℕ) - 1) = 0 := by
      have := hcoef j; ring_nf at this ⊢; linear_combination this
    rcases mul_eq_zero.mp h1 with h' | h'
    · exact h'
    · exact absurd (by linear_combination h' : ζ ^ (j : ℕ) = 1) hne
  -- So `C v = c₀ • v`, and the shift spreads that scalar over the whole basis.
  have hCv0 : C v = c 0 • v := by
    rw [← hexp,
      Finset.sum_eq_single_of_mem (0 : Fin n) (Finset.mem_univ _)
        (fun j _ hj => by rw [hkill j hj, zero_smul])]
    simp
  have hBpow : ∀ j : ℕ, C * B ^ j = B ^ j * C := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => rw [pow_succ, ← mul_assoc, ih, mul_assoc, hB, ← mul_assoc]
  refine ⟨c 0, b.ext fun j => ?_⟩
  have hcomm : C ((B ^ (j : ℕ)) v) = (B ^ (j : ℕ)) (C v) := by
    have h1 := congrArg (fun f : Module.End K V => f v) (hBpow (j : ℕ))
    simpa [Module.End.mul_apply] using h1
  rw [hbj j, hcomm, hCv0, map_smul]
  simp

end FiniteDim

end Weyl

end Proxigap.Domain
