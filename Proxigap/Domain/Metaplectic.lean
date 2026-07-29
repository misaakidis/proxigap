/-
# Proxigap.Domain.Metaplectic — pinning the S/T convention

The `(S·T)³` relation was reported as `= c·I` and the SL₂ normalization predicts
`scalar × PARITY`.  This module settles it: **the harness never tested `c·I`, and
the two forms are incompatible.**

## The harness's own conventions (`experiments/st_modular_relations.py`)

```text
   S_{jk} = ζ_n^{jk}          un-normalized DFT           (line 229)
   T_{jj} = ζ_n^{j}           LINEAR phase (modulation)   (line 207)
   T_quad,{jj} = ζ_n^{j²}     quadratic phase             (line 221)
   J_{j,l} = [l = −j]         parity/reversal             (line 237)
   S² = n·J ,  S⁴ = n²·I                                  (module header)
   tested:  (S·T)³ =? c·S²    and  (S·T_quad)³ =? c·S²     (lines 511, 543)
```

So the measured relation is `(S·T)³ = c·S² = (c·n)·J` — a scalar times the
**parity**, exactly the SL₂ normalization.  `c·I` was never a hypothesis of the
test; the report of `= c·I` is a misreading of the harness's own comparand.

`incompatible_of_scalar_and_parity` makes the reconciliation a theorem rather than
a remark: for `n ≥ 3` no nonzero operator is simultaneously a scalar and a scalar
times the parity, so the two forms are not two normalizations of one fact — one
of them is simply false.

## Two further convention facts, recorded

* **`T` is the linear phase, not the quadratic one.**  With `T = diag(ζ^j)`, the
  pair `(T, shift)` is a *clock–shift* pair, so `⟨S, T⟩`-type relations are
  Stone–von Neumann statements (`Proxigap.Domain.StoneVonNeumann`), not
  metaplectic ones.  The metaplectic `T` is the quadratic phase.
* **`T_quad` uses `ζ_n^{j²}` with `ζ_n` of order `n`**, i.e. `τ^{2j²}` in the
  `Weil.lean` normalization where `τ` has order `2n`.  That is the *square* of
  the Weil quadratic phase — a different (level-2) character.  `Weil.lean`'s
  `complete_square_measured` is about `τ^{j²}` with `τ² = ζ_n`, so it does not
  apply to the harness's `T_quad` without adjusting `τ`.

## Scope

The full operator identity `(S·T_quad)³ = c·(parity)` is **not** proved here.  Its
entrywise content is `Weil.complete_square_measured` (complete and measured); what
is missing is the matrix-bookkeeping layer, and that layer cannot be written
against the harness's `T_quad` until the `τ` versus `ζ_n` mismatch above is fixed
at the source.  Stating the convention correctly is the prerequisite, and that is
this module.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `ST.WEIL.CENTRAL.MEASURED`, `ST.SVN.FINITE`.*
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Proxigap.Domain

open Finset

section Convention

variable {R : Type*} [CommRing R] {n : ℕ}

/-- The un-normalized DFT, the harness's `S`. -/
def dftOp (ζ : R) (n : ℕ) [Fintype (ZMod n)] (f : ZMod n → R) : ZMod n → R :=
  fun j => ∑ k : ZMod n, ζ ^ (j.val * k.val) * f k

/-- The parity (reversal) operator, the harness's `J`. -/
def parityOp (n : ℕ) (f : ZMod n → R) : ZMod n → R := fun j => f (-j)

/-- The linear phase, the harness's `T`. -/
def phaseOp (ζ : R) (n : ℕ) (f : ZMod n → R) : ZMod n → R := fun j => ζ ^ j.val * f j

/-- The quadratic phase at a root `τ`; `Weil.lean`'s `T_quad` takes `τ² = ζ_n`. -/
def quadPhaseOp (τ : R) (n : ℕ) (f : ZMod n → R) : ZMod n → R :=
  fun j => τ ^ (j.val * j.val) * f j

/-- The indicator of a point. -/
def deltaAt [DecidableEq (ZMod n)] (a : ZMod n) : ZMod n → R := fun j => if j = a then 1 else 0

/-- **THE RECONCILIATION.**  `scalar × identity` and `scalar × parity` are
different statements: as soon as some point of `ℤ/n` is not its own negative —
i.e. for every `n ≥ 3` — an operator cannot be both unless both scalars vanish.

So `(S·T)³ = c·I` and `(S·T)³ = c'·S² = (c'n)·J` are not two normalizations of one
fact.  The harness compares against `S²`, and that is the form that holds. -/
theorem incompatible_of_scalar_and_parity [DecidableEq (ZMod n)] {c c' : R} {a : ZMod n}
    (ha : a ≠ -a)
    (hEq : ∀ f : ZMod n → R, ∀ j : ZMod n,
      c * f j = c' * (parityOp n f) j) :
    c = 0 ∧ c' = 0 := by
  constructor
  · have h := hEq (deltaAt (n := n) (R := R) a) a
    simp only [deltaAt, parityOp, mul_one, if_neg (fun hc : -a = a => ha hc.symm),
      mul_zero, if_true, if_pos] at h
    simpa using h
  · have h := hEq (deltaAt (n := n) (R := R) a) (-a)
    simp only [deltaAt, parityOp, neg_neg, mul_one,
      if_neg (fun hc : -a = a => ha hc.symm), mul_zero, if_true, if_pos] at h
    simpa using h.symm

/-- The parity is an involution — the only structural fact about it the
reconciliation uses. -/
theorem parityOp_parityOp (f : ZMod n → R) : parityOp n (parityOp n f) = f := by
  funext j; simp [parityOp]

/-- The parity is the identity exactly on the degenerate moduli: if `a ≠ -a` for
some `a` then `J ≠ I`, which is what makes the two forms differ. -/
theorem parityOp_ne_id [DecidableEq (ZMod n)] {a : ZMod n} (ha : a ≠ -a) [Nontrivial R] :
    parityOp n (deltaAt (n := n) (R := R) a) ≠ deltaAt (n := n) (R := R) a := by
  intro hc
  have := congrFun hc (-a)
  simp only [parityOp, deltaAt, neg_neg, if_neg (fun hb : -a = a => ha hb.symm), if_true] at this
  exact (zero_ne_one (α := R)) (by simpa using this)

end Convention

end Proxigap.Domain
