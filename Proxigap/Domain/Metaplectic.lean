/-
# Proxigap.Domain.Metaplectic — pinning the S/T convention

The `(S·T)³` relation was reported as `= c·I` and the SL₂ normalization predicts
`scalar × PARITY`.  The two forms are incompatible — that is
`incompatible_of_scalar_and_parity`, proved below and unaffected by anything that
follows.  **Which** of them holds was got wrong here, and is corrected in the next
section.

## The harness's own conventions (`experiments/st_modular_relations.py`)

```text
   S_{jk} = ζ_n^{jk}          un-normalized DFT           (line 229)
   T_{jj} = ζ_n^{j}           LINEAR phase (modulation)   (line 207)
   T_quad,{jj} = ζ_n^{j²}     quadratic phase             (line 221)
   J_{j,l} = [l = −j]         parity/reversal             (line 237)
   S² = n·J ,  S⁴ = n²·I                                  (module header)
   tested:  (S·T)³ =? c·S²    and  (S·T_quad)³ =? c·S²     (lines 511, 543)
```

`incompatible_of_scalar_and_parity` makes the reconciliation a theorem rather than
a remark: for `n ≥ 3` no nonzero operator is simultaneously a scalar and a scalar
times the parity, so the two forms are not two normalizations of one fact — one
of them is simply false.

## CORRECTION — `c·I` is the true form, and the harness tested the wrong operator

An earlier version of this header concluded from the above that "the report of
`= c·I` is a misreading of the harness's own comparand" and that the parity form
"is the form that holds".  **Both conclusions are wrong.**  Direct computation
(`experiments/metaplectic_anomaly_weil_index.py`, 50-digit `mpmath`, exact to
`10⁻⁴⁷`, plus float sweep to `n = 512`):

```text
   with the harness's T_quad = ζ_n^{j²} = τ^{2j²}   (the LEVEL-2 character):
        (S·T_quad)³  is proportional to NOTHING — not I, not J, not S².
        So the parity form does not hold either; the harness's operator
        satisfies no scalar relation at all.

   with the WEIL phase T = diag(τ^{j²}),  τ of order 2n,  τ² = ζ_n:
        (S·T)³   =  n^{3/2} · ζ₈ · I           ζ₈ = e^{2πi/8}
        (Ŝ·T)³   =  ζ₈ · I                     Ŝ = S/√n unitary
        (Ŝ·T)⁶   =  i · I
        (Ŝ·T)²⁴  =  I
        Σ_j τ^{j²} = √n · ζ₈                   the Weil Gauss sum
```

So `c·I` is correct, and this module's own next section already contained the
explanation: `T_quad` is the *square* of the Weil quadratic phase.  The
observation was right; only the inference drawn from it was wrong.  The harness
was cubing the wrong operator, which is why neither comparand fitted.

Three consequences worth recording, none of them Lean-verified here:

* **The anomaly is `n`-independent.**  `ST.WEIL.CENTRAL.MEASURED` reports
  `c = n·√(n/2)·(1+i)`, fitted at `n = 16, 32`.  That is the same number as
  `n^{3/2}·ζ₈`, written so as to hide the structure: the `n^{3/2}` is three
  un-normalized Fourier transforms and carries no content, and what remains is a
  pure 8th root of unity — **the Weil index**.  Status should move from measured
  to derived.
* **The `ℤ/8` is the expected one.**  The Witt group of finite quadratic forms is
  `ℤ/8`, which is where a Weil index lives; this agrees with R55/R58's `ℤ/8` and
  with the corpus's own "ζ₈ anomaly's mod 8" remark, previously unexplained.
* **`(Ŝ·T)²⁴ = I` is the eta/theta 24.**  The projective `SL₂` representation
  becomes linear on a `ℤ/24` cover — the Dedekind eta multiplier system.  Also
  `√2 = ζ₈ + ζ₈⁻¹`, so the anomaly, the fold's operator norm `‖T‖ = √2`
  (`univ/Completeness.lean`), and B5's dichotomy-breaking algebraic irrational are
  **one 8th root of unity**, not three coincidences.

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

No operator identity for `(S·T)³` is proved here.  The target is now known — it is
`n^{3/2}·ζ₈·I` with the Weil phase, not `c·(parity)` with the harness's — and the
`τ` versus `ζ_n` mismatch that blocked the matrix-bookkeeping layer is diagnosed
rather than merely suspected.  What is still missing for a Lean proof is the Gauss
sum in the form `Σ_j τ^{j²} = √n·ζ₈`; `Weil.lean`'s `gauss_two_pow_closed` is the
entrywise machinery, and bridging it to that closed form (which needs `√n` and so
needs `ℂ`, hence `NormBound`'s analysis perimeter) is the remaining work.

Until then the numerical status is honest: `experiments/metaplectic_anomaly_weil_index.py`
is a computation, not a proof.  `incompatible_of_scalar_and_parity` is the only
theorem in this module and it is independent of all of the above.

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
fact; exactly one can hold.  Per the CORRECTION in the header, the one that holds
is `c·I`, with `c = n^{3/2}·ζ₈`, once the quadratic phase is the Weil one `τ^{j²}`
rather than the harness's `τ^{2j²}`. -/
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
