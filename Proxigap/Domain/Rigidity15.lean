/-
# Proxigap.Domain.Rigidity15 — R15: Galois equivariance as a rigidity mechanism

R15 is the program's only *ungated* theorem-grade rigidity machinery: the whole
argument lives outside the 108-bit character-sum gate, its steps were adjudicated
one at a time (R15.5) and its firing cells were confirmed exactly.  This module
machine-checks the mechanism.

## The three moving parts

Objects: a pair `(A,B)` of exponent sets in `ℤ/n`, `n = 2^{v+1}`, its difference
polynomial `f = ∑_{a∈A} X^a − ∑_{b∈B} X^b`, and the **rows**
`x_r := f(ζ^r)`, realized here as `twistPoly f r = f ∘ X^r` taken mod `Φ_n`.
The band is `{1,…,q}`.

```text
   R15.1  equivariance   σ_u(x_r) = x_{ur}        — twistPoly_twistPoly
   R15.2  orbit identity  orbit({1..q}) = {m : d0(q) ∤ m},  d0(q) = 2^{⌊log₂q⌋+1}
   R15.3  multiplicity   band collision at p  ⟹  p^{q/2} ∣ N(x_1)
```

**§1–§3 prove R15.1 and R15.2 outright, and they are cleaner than expected.**
The Galois action needs no number-field machinery: on `ℤ[X]/(Φ_n)` it *is*
substitution `X ↦ X^u` followed by reduction, so `σ_u(x_r) = x_{ur}` is
`Polynomial.comp_assoc`.  The orbit identity needs no modular arithmetic either —
every `m` with `d0(q) ∤ m` factors **on the nose** as `m = 2^{v₂(m)} · odd` with
`2^{v₂(m)} ≤ 2^{⌊log₂q⌋} ≤ q`, so the band row is the 2-part and the unit is the
odd part.  The converse is `Nat.lt_pow_succ_log_self`.  Together
(`band_orbit_iff`) the band's Galois orbit and the block support are **exact**
complements, which is R15.2 as stated.

`cyclotomic_dvd_twistPoly_of_band` is then the char-`0` rigidity in spectral
form, in three lines, with `Φ_n ∣ Φ_n ∘ X^u` for odd `u` (`n` a 2-power, so
`Φ_n = X^{n/2}+1` and `y+1 ∣ y^u+1`) as its only input.

## What §4–§5 do, and the honest sizing correction

`sepRes n f = Res(Φ_n, f)` — already in `HistogramStability` — **is** the integer
`N(x_1) = ∏_{u ∈ (ℤ/n)^×} f(ζ^u)`, the norm R15.3 and R15.4 are about: `Φ_n` is
monic, so its resultant with `f` is exactly the product of `f` over the primitive
roots.  No new object is needed, and `pairSep` is the same thing for a pair.

Two criteria are assembled on top of it:

* `orbit_rigid_of_norm_lt` — **unconditional**, exponent `1`.  A char-`p` band
  collision gives `p ∣ N(x_r)` for every band row (the resultant lies in the
  ideal `(Φ_n, f)`), so `|N| < p` already forces `x_1 = 0` and hence, by §3,
  vanishing on the whole orbit.  This is R11.5(ii)'s naive height transfer,
  complete and checked;
* `orbit_rigid_of_mult_of_norm_lt` — exponent `q/2`, which is R15 proper.  It
  takes the multiplicity `p^{q/2} ∣ N(x_r)` as a **named hypothesis** `hmult`.

**R36.5 tightening (2026-07-29).**  Both hypotheses were quantified over all
`q` band rows, and the chain never used more than the `⌊log₂q⌋ + 1` **dyadic**
ones: `exists_band_odd_factor` already returns `r = 2^{v₂(m)}` and proves
`v₂(m) ≤ ⌊log₂q⌋` before discarding it, and `dvd_twistPoly_of_dvd` transports
divisibility only along **odd** twists.  `exists_dyadic_odd_factor` keeps that
bound, `cyclotomic_dvd_twistPoly_of_dyadic_band` and
`orbit_rigid_of_mult_of_norm_lt'` consume it, and the original
`orbit_rigid_of_mult_of_norm_lt` is re-derived from the primed version so no
consumer moves.  At `q = 4096` this is 13 rows instead of 4096 — 8.3 bits of
quantifier, and **zero bits of estimate**: the wall is unchanged at 9.4943 bits
(orbit 0) and 15.4943 (orbit 12).  What it buys is that BREAK 1b is now visibly a
statement about 13 numbers rather than 4096.

> **Sizing correction to R16.5.**  R16.5 prices R15.3 at "`≈ 60` lines given
> complete splitting".  That is an underestimate, and not by a constant: **the
> multiplicity count is not a mod-`p` statement at all.**  Reduction mod `p` sees
> the `q/2` band conditions as one condition — `Res(Φ_n, f) ≡ ∏_u f(g^u) ≡ 0`
> — and no identity among resultants can recover the exponent, because mod-`p`
> data is exactly what forgets it.  Concretely, `p^{q/2} ∣ Res` is equivalent to
> "the Sylvester matrix has corank `≥ q/2` mod `p` ⟹ `p^{q/2}` divides its
> determinant", which is a statement over `ℤ_(p)` (Smith normal form / Nakayama),
> or equivalently to the distinctness of the `q/2` primes `σ_{r^{-1}}(P)` above
> `p`, which is Dedekind-domain theory in `ℤ[ζ_n]`.  Either way the input is
> `p`-adic lifting, and the honest estimate is a few hundred lines with real
> mathlib-API risk, not sixty.  It is named here rather than faked.
>
> An elementary route does exist and is worth recording: over `ℤ/p^{q/2}` the
> polynomial `Φ_n` splits into distinct linear factors `∏_{u odd}(X − γ^u)` with
> `γ` a lift of `g` of order `n` (Hensel, or `γ = g₀^{p^{q/2−1}}`), each band
> factor `f(γ^r)` lies in `(p)`, and a product of `q/2` elements of `(p)` is `0`
> in `ℤ/p^{q/2}`.  That is a real proof with no ideal theory — it just is not
> sixty lines.

## Where the mechanism stops, and it is not here

`hsize` — `|N(x_1)| < p^{q/2}`, R16.5's `HARITH-GM` — is **not** attempted, on
instruction and on the evidence.  R16 established that the residual factor of
`10` is a *tight wall*: `q/2` is tight mechanism-internally (R16.1), relative
norms strictly lose (R16.2), the flatness reformulation is self-defeating
(R16.3), and the data say killers are archimedean-*typical* (R16.4,
`GM/QM ∈ [0.994, 1.036]`).  At the prize `hsize` reads `GM < 2` against a
measured `GM ≈ 2^{9.58}`: it is not merely unproven, it is false for generic
pairs.  So `hsize` appears here as a named hypothesis and nothing in this module
tries to discharge it.

## Note on what R15.2 is actually needed for

Formalizing the chain surfaces a scope point.  `Crystal`'s char-`0` rigidity
consumes only the **dyadic** rows `ζ^{2^l}`, `l < L` — and those rows are already
*inside* the band, since `2^l ≤ 2^{⌊log₂q⌋} ≤ q`.  So the orbit identity is not
needed to *replace* Crystal's telescoping: band vanishing hands Crystal its
hypothesis directly.  What R15.2 buys is (i) the *exactness* — vanishing on the
entire complement of the block support, not just on `⌊log₂q⌋+1` rows — and
(ii) the `q/2` distinct odd rows that R15.3's multiplicity count needs.  Both are
real; "replaces the telescoping" is the part to drop.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R15.1–R15.4, R16.5, `ST.RIGIDITY15`.*
-/
import Proxigap.Domain.Crystal
import Proxigap.Domain.RigidityBridge

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The Galois twist, realized polynomially -/

/-- **The Galois twist** `σ_u : X ↦ X^u`, as substitution in `ℤ[X]`.

Modulo `Φ_n` this is the action of `σ_u ∈ Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/n)^×`, and no
number-field machinery is involved: the action on `ℤ[X]/(Φ_n)` *is* substitution
followed by reduction. -/
noncomputable def twistPoly (f : Polynomial ℤ) (u : ℕ) : Polynomial ℤ := f.comp (X ^ u)

@[simp] theorem twistPoly_one (f : Polynomial ℤ) : twistPoly f 1 = f := by
  simp [twistPoly]

theorem twistPoly_sub (f h : Polynomial ℤ) (u : ℕ) :
    twistPoly (f - h) u = twistPoly f u - twistPoly h u := by
  simp [twistPoly, sub_comp]

/-- **R15.1 — the equivariance is an identity, and it permutes ROWS.**

`σ_u(x_r) = x_{ur}`: the pair is held fixed and only the row index moves.  There
is nothing to compute — it is `Polynomial.comp_assoc`. -/
theorem twistPoly_twistPoly (f : Polynomial ℤ) (r u : ℕ) :
    twistPoly (twistPoly f r) u = twistPoly f (r * u) := by
  simp only [twistPoly, comp_assoc]
  congr 1
  rw [X_pow_comp, ← pow_mul, mul_comm u r]

/-- The band vocabulary: row `r` of `A` is the `r`-twist of row `1`. -/
theorem twistPoly_expPoly (r : ℕ) (A : Finset ℕ) :
    twistPoly (expPoly 1 A) r = expPoly r A := by
  simp only [twistPoly, expPoly, one_mul, Polynomial.sum_comp, X_pow_comp, ← pow_mul]

/-- `expPoly 1` is `Crystal`'s `indPoly`. -/
theorem expPoly_one_eq_indPoly (A : Finset ℕ) : expPoly 1 A = indPoly A := by
  simp [expPoly, indPoly]

/-- The pair's difference polynomial is the `1`-row of the pair. -/
theorem twistPoly_pteDiff (r : ℕ) (A B : Finset ℕ) :
    twistPoly (pteDiff A B) r = expPoly r A - expPoly r B := by
  rw [pteDiff, ← expPoly_one_eq_indPoly, ← expPoly_one_eq_indPoly, twistPoly_sub,
    twistPoly_expPoly, twistPoly_expPoly]

/-! ## 2. The orbit identity (R15.2) -/

/-- **R15.2, the inclusion that matters.**  Every `m` off `d0(q)·ℤ` is a band row
times an odd unit — and *literally*, with no reduction mod `n`: take the row to be
the 2-part `2^{v₂(m)}` (which is `≤ 2^{⌊log₂q⌋} ≤ q`) and the unit to be the odd
part. -/
theorem exists_band_odd_factor {q m : ℕ} (hq : 0 < q) (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    ∃ r u : ℕ, 1 ≤ r ∧ r ≤ q ∧ Odd u ∧ m = r * u := by
  obtain ⟨k, w, hw, hm'⟩ := Nat.exists_eq_two_pow_mul_odd hm
  have hkL : k ≤ Nat.log 2 q := by
    by_contra hk
    refine hnd ?_
    rw [hm', d0]
    exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) w
  refine ⟨2 ^ k, w, Nat.one_le_two_pow, ?_, hw, hm'⟩
  calc (2 : ℕ) ^ k ≤ 2 ^ Nat.log 2 q := Nat.pow_le_pow_right (by norm_num) hkL
    _ ≤ q := Nat.pow_log_le_self 2 hq.ne'

/-- **R36.5 — THE SAME ARGUMENT, KEEPING WHAT IT ALREADY KNEW.**

`exists_band_odd_factor` proves `k ≤ ⌊log₂q⌋` and then throws it away, weakening
the conclusion to `2^k ≤ q`.  Keeping it is free and is the whole content of the
tightening: the band row produced is not merely *some* `r ≤ q`, it is the
**dyadic** row `2^{v₂(m)}` with `v₂(m) ≤ ⌊log₂q⌋`.  Thirteen rows at `q = 4096`,
not four thousand.

`exists_band_odd_factor` is retained: it is `band_orbit_iff`'s forward half. -/
theorem exists_dyadic_odd_factor {q m : ℕ} (hq : 0 < q) (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    ∃ k u : ℕ, k ≤ Nat.log 2 q ∧ Odd u ∧ m = 2 ^ k * u := by
  obtain ⟨k, w, hw, hm'⟩ := Nat.exists_eq_two_pow_mul_odd hm
  have hkL : k ≤ Nat.log 2 q := by
    by_contra hk
    refine hnd ?_
    rw [hm', d0]
    exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) w
  exact ⟨k, w, hkL, hw, hm'⟩

/-- The dyadic rows are band rows — the specialization that lets the old
`∀ r ∈ [1,q]` hypotheses discharge the new `∀ l ≤ ⌊log₂q⌋` ones. -/
theorem dyadic_row_mem_band {q l : ℕ} (hq : 0 < q) (hl : l ≤ Nat.log 2 q) :
    1 ≤ 2 ^ l ∧ 2 ^ l ≤ q :=
  ⟨Nat.one_le_two_pow,
    le_trans (Nat.pow_le_pow_right (by norm_num) hl) (Nat.pow_log_le_self 2 hq.ne')⟩

/-- **R15.2, the reverse inclusion.**  The orbit never leaves the complement:
an odd unit preserves the 2-adic valuation, and the band's rows all have
`v₂ ≤ ⌊log₂q⌋`. -/
theorem not_dvd_d0_of_band_odd {q r u : ℕ} (hr1 : 1 ≤ r) (hrq : r ≤ q) (hu : Odd u) :
    ¬ d0 q ∣ r * u := by
  intro h
  have hcop : Nat.Coprime (2 ^ (Nat.log 2 q + 1)) u :=
    Nat.Coprime.pow_left _ (Nat.coprime_two_left.mpr hu)
  have hdr : (2 : ℕ) ^ (Nat.log 2 q + 1) ∣ r := hcop.dvd_of_dvd_mul_right h
  have hle : (2 : ℕ) ^ (Nat.log 2 q + 1) ≤ r := Nat.le_of_dvd (by omega) hdr
  have hlt : q < 2 ^ (Nat.log 2 q + 1) := Nat.lt_pow_succ_log_self (by norm_num) q
  omega

/-- **THE ORBIT IDENTITY (R15.2).**  The Galois orbit of the band and the block
support at scale `d0(q)` are **exact** complements. -/
theorem band_orbit_iff {q m : ℕ} (hq : 0 < q) (hm : m ≠ 0) :
    (∃ r u : ℕ, 1 ≤ r ∧ r ≤ q ∧ Odd u ∧ m = r * u) ↔ ¬ d0 q ∣ m := by
  constructor
  · rintro ⟨r, u, hr1, hrq, hu, rfl⟩
    exact not_dvd_d0_of_band_odd hr1 hrq hu
  · exact exists_band_odd_factor hq hm

/-! ## 3. Char-`0` rigidity is pure equivariance -/

/-- `Φ_{2^{v+1}}` divides its own `u`-twist for odd `u`: with `Φ = y + 1`,
`y = X^{2^v}`, the twist is `y^u + 1` and `y + 1 ∣ y^u + 1^u`. -/
theorem cyclotomic_dvd_twistPoly_self {v u : ℕ} (hu : Odd u) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (cyclotomic (2 ^ (v + 1)) ℤ) u := by
  rw [cyclotomic_two_pow_succ]
  have hrw : twistPoly ((X : Polynomial ℤ) ^ 2 ^ v + 1) u
      = ((X : Polynomial ℤ) ^ 2 ^ v) ^ u + 1 ^ u := by
    simp only [twistPoly, add_comp, X_pow_comp, one_comp, one_pow, ← pow_mul]
    rw [mul_comm u (2 ^ v)]
  rw [hrw]
  exact Odd.add_dvd_pow_add_pow _ _ hu

/-- Divisibility by `Φ_n` is preserved by odd twists. -/
theorem dvd_twistPoly_of_dvd {v u : ℕ} (hu : Odd u) {f : Polynomial ℤ}
    (h : cyclotomic (2 ^ (v + 1)) ℤ ∣ f) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f u := by
  obtain ⟨c, rfl⟩ := h
  rw [twistPoly, mul_comp]
  exact Dvd.dvd.mul_right (cyclotomic_dvd_twistPoly_self hu) _

/-- **CHAR-`0` RIGIDITY BY EQUIVARIANCE (R15.2).**  If the char-`0` rows vanish on
the band, they vanish on the whole complement of the block support — apply `σ_u`
and use the orbit identity.  Three lines, and no telescoping. -/
theorem cyclotomic_dvd_twistPoly_of_band {v q : ℕ} (hq : 0 < q) {f : Polynomial ℤ}
    (hband : ∀ r, 1 ≤ r → r ≤ q → cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f r)
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m := by
  obtain ⟨r, u, hr1, hrq, hu, rfl⟩ := exists_band_odd_factor hq hm hnd
  rw [← twistPoly_twistPoly]
  exact dvd_twistPoly_of_dvd hu (hband r hr1 hrq)

/-- **CHAR-`0` RIGIDITY FROM THE DYADIC ROWS ALONE (R36.5).**  Strictly stronger
than `cyclotomic_dvd_twistPoly_of_band`: the hypothesis is needed only at the
`⌊log₂q⌋ + 1` **dyadic** rows `2^l`, because `exists_dyadic_odd_factor` returns a
dyadic row and `dvd_twistPoly_of_dvd` transports only along **odd** twists.  The
`q − ⌊log₂q⌋ − 1` other band rows were hypothesised and never used. -/
theorem cyclotomic_dvd_twistPoly_of_dyadic_band {v q : ℕ} (hq : 0 < q) {f : Polynomial ℤ}
    (hband : ∀ l ≤ Nat.log 2 q, cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f (2 ^ l))
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m := by
  obtain ⟨k, u, hkL, hu, rfl⟩ := exists_dyadic_odd_factor hq hm hnd
  rw [← twistPoly_twistPoly]
  exact dvd_twistPoly_of_dvd hu (hband k hkL)

/-! ## 4. The integer norm, and the two divisibility inputs

`sepRes n f = Res(Φ_n, f)`.  Since `Φ_n` is monic, that resultant **is**
`∏_{u ∈ (ℤ/n)^×} f(ζ^u) = N_{ℚ(ζ_n)/ℚ}(f(ζ_n)) = N(x_1)`, the integer R15.3 and
R15.4 are about; `pairSep` is the same object for a pair.  No new definition is
needed. -/

/-- **`p` divides the norm** — the elementary, exponent-`1` half of R15.3, and
exactly what mod-`p` data can give.  The resultant lies in the ideal `(Φ_n, f)`,
so a char-`p` root of both is a char-`p` root of it. -/
theorem dvd_sepRes_of_eval_eq_zero {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n)
    {f : Polynomial ℤ} (h : Polynomial.eval₂ (Int.castRingHom F) g f = 0) :
    (p : ℤ) ∣ sepRes n f := by
  by_contra hnd
  exact eval_ne_zero_of_not_dvd_sepRes hg hn hnd h

/-- A vanishing norm is a vanishing row: `Res(Φ_n, f) = 0` forces `Φ_n ∣ f`, since
`Φ_n` is irreducible over `ℚ`. -/
theorem cyclotomic_dvd_of_sepRes_eq_zero {n : ℕ} (hn : 0 < n) {f : Polynomial ℤ}
    (h : sepRes n f = 0) : cyclotomic n ℤ ∣ f := by
  by_contra hnd
  exact sepRes_ne_zero hn hnd h

/-- **THE CRITERION AT ONE ROW.**  Forced divisibility beats the archimedean size
⟹ the norm is zero ⟹ the char-`0` row vanishes.  This is R15.4's shape, with the
exponent left free. -/
theorem cyclotomic_dvd_of_dvd_pow_of_abs_lt {n : ℕ} (hn : 0 < n) {f : Polynomial ℤ}
    {N : ℤ} (hmult : N ∣ sepRes n f) (hsize : |sepRes n f| < N) :
    cyclotomic n ℤ ∣ f :=
  cyclotomic_dvd_of_sepRes_eq_zero hn (Int.eq_zero_of_abs_lt_dvd hmult hsize)

/-! ## 5. The two criteria -/

/-- **R15 AT EXPONENT `1`, UNCONDITIONAL.**  A char-`p` band collision plus
`|N(x_r)| < p` on the band forces vanishing on the entire orbit — i.e. char-`0`
rigidity at scale `d0(q)`.  Nothing is assumed beyond the band collision: the
divisibility `p ∣ N` is proved.

This is R11.5(ii)'s naive height transfer, complete and checked.  R15's whole
content is that the exponent can be raised from `1` to `q/2`. -/
theorem orbit_rigid_of_norm_lt {F : Type*} [Field F] {p : ℕ} [CharP F p] {v q : ℕ}
    [NeZero ((2 ^ (v + 1) : ℕ) : F)] {g : F} (hg : IsPrimitiveRoot g (2 ^ (v + 1)))
    (hq : 0 < q) {f : Polynomial ℤ}
    (hband : ∀ r, 1 ≤ r → r ≤ q →
      Polynomial.eval₂ (Int.castRingHom F) g (twistPoly f r) = 0)
    (hsize : ∀ r, 1 ≤ r → r ≤ q → |sepRes (2 ^ (v + 1)) (twistPoly f r)| < (p : ℤ))
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m := by
  have hn : 0 < 2 ^ (v + 1) := pow_pos (by norm_num) _
  refine cyclotomic_dvd_twistPoly_of_band hq (fun r hr1 hrq => ?_) hm hnd
  exact cyclotomic_dvd_of_dvd_pow_of_abs_lt hn
    (dvd_sepRes_of_eval_eq_zero hg hn (hband r hr1 hrq)) (hsize r hr1 hrq)

/-- **R15 PROPER, exponent `q/2`.**  Same conclusion with the archimedean budget
raised by the Galois multiplicity.

`hmult` is R15.3 — *named, not proved*; see the module docstring for why it is a
`p`-adic statement and not a `≈60`-line one.  `hsize` is R16.5's `HARITH-GM`, the
wall: R16 measured it false for generic pairs (`GM ≈ 2^{9.58}` against the
required `GM < 2` at the prize), so it is named and left alone. -/
theorem orbit_rigid_of_mult_of_norm_lt' {p v q : ℕ} {f : Polynomial ℤ} (hq : 0 < q)
    (hmult' : ∀ l ≤ Nat.log 2 q,
      (p : ℤ) ^ (q / 2) ∣ sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ l)))
    (hsize' : ∀ l ≤ Nat.log 2 q,
      |sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ l))| < (p : ℤ) ^ (q / 2))
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m := by
  have hn : 0 < 2 ^ (v + 1) := pow_pos (by norm_num) _
  refine cyclotomic_dvd_twistPoly_of_dyadic_band hq (fun l hl => ?_) hm hnd
  exact cyclotomic_dvd_of_dvd_pow_of_abs_lt hn (hmult' l hl) (hsize' l hl)

/-- **THE ORIGINAL STATEMENT, now a corollary.**  The `∀ r ∈ [1,q]` hypotheses
specialize to the dyadic rows via `dyadic_row_mem_band`, so every existing
consumer keeps working verbatim while the real content lives in the primed
theorem.  Nothing downstream changes; the name is deliberately preserved. -/
theorem orbit_rigid_of_mult_of_norm_lt {p v q : ℕ} {f : Polynomial ℤ} (hq : 0 < q)
    (hmult : ∀ r, 1 ≤ r → r ≤ q →
      (p : ℤ) ^ (q / 2) ∣ sepRes (2 ^ (v + 1)) (twistPoly f r))
    (hsize : ∀ r, 1 ≤ r → r ≤ q →
      |sepRes (2 ^ (v + 1)) (twistPoly f r)| < (p : ℤ) ^ (q / 2))
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m :=
  orbit_rigid_of_mult_of_norm_lt' hq
    (fun l hl => hmult _ (dyadic_row_mem_band hq hl).1 (dyadic_row_mem_band hq hl).2)
    (fun l hl => hsize _ (dyadic_row_mem_band hq hl).1 (dyadic_row_mem_band hq hl).2) hm hnd

/-! ## 6. From the spectrum to the set: hooking `Crystal` -/

section CharZero

variable {K : Type*} [Field K] [CharZero K]

/-- A row that vanishes mod `Φ_n` vanishes at `ζ^r`. -/
theorem aeval_pow_eq_zero_of_dvd_twistPoly {v r : ℕ} {ζ : K}
    (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1))) {G : Polynomial ℤ}
    (h : cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly G r) : aeval (ζ ^ r) G = 0 := by
  obtain ⟨c, hc⟩ := h
  have hcyc : aeval ζ (cyclotomic (2 ^ (v + 1)) ℤ) = (0 : K) := by
    rw [Polynomial.aeval_def, Polynomial.eval₂_eq_eval_map, map_cyclotomic]
    exact isRoot_cyclotomic_iff.mpr hζ
  have hcomp : aeval (ζ ^ r) G = aeval ζ (twistPoly G r) := by
    rw [twistPoly, Polynomial.aeval_comp]
    simp
  rw [hcomp, hc, map_mul, hcyc, zero_mul]

/-- **THE DYADIC ROWS ARE IN THE BAND.**  Orbit rigidity gives `Crystal` exactly
the hypothesis it consumes: vanishing at `ζ^{2^l}` for `l < L ≤ ⌊log₂q⌋+1`.

This is the scope point in the module docstring — those rows `2^l` are *already
inside the band*, so R15.2's value is the exactness of the orbit and the `q/2`
odd rows the multiplicity count needs, not replacing the telescoping. -/
theorem dyadic_rows_of_orbit_rigid {v q L : ℕ} (hLq : L ≤ Nat.log 2 q + 1)
    {A B : Finset ℕ} {ζ : K}
    (horb : ∀ m : ℕ, m ≠ 0 → ¬ d0 q ∣ m →
      cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (pteDiff A B) m)
    (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1))) :
    ∀ l < L, ∑ a ∈ A, (ζ ^ a) ^ (2 ^ l) = ∑ b ∈ B, (ζ ^ b) ^ (2 ^ l) := by
  intro l hl
  have hne : (2 : ℕ) ^ l ≠ 0 := (pow_pos (by norm_num) l).ne'
  have hnd : ¬ d0 q ∣ 2 ^ l := by
    rw [d0]
    intro hdvd
    have := (Nat.pow_dvd_pow_iff_le_right (by norm_num : 1 < 2)).mp hdvd
    omega
  have h0 := aeval_pow_eq_zero_of_dvd_twistPoly hζ (horb _ hne hnd)
  rw [aeval_pteDiff, sub_eq_zero] at h0
  have hrw : ∀ S : Finset ℕ,
      ∑ x ∈ S, (ζ ^ (2 ^ l)) ^ x = ∑ x ∈ S, (ζ ^ x) ^ (2 ^ l) :=
    fun S => Finset.sum_congr rfl fun x _ => by rw [← pow_mul, ← pow_mul, Nat.mul_comm]
  rw [← hrw A, ← hrw B]
  exact h0

/-- **THE SET-LEVEL CONCLUSION.**  The pair's exponent set is a union of
`μ_{2^L}`-cosets at the block scale `2^{v+1-L}`. -/
theorem block_of_orbit_rigid {v q L : ℕ} (hL : L ≤ v + 1)
    (hLq : L ≤ Nat.log 2 q + 1) {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ (v + 1))) (hB : B ⊆ range (2 ^ (v + 1)))
    (hdisj : Disjoint A B) {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1)))
    (horb : ∀ m : ℕ, m ≠ 0 → ¬ d0 q ∣ m →
      cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (pteDiff A B) m) :
    A = (A.image (· % 2 ^ (v + 1 - L))).biUnion (prog (2 ^ (v + 1 - L)) (2 ^ L)) :=
  pte_index_biUnion hL hA hB hdisj hζ (dyadic_rows_of_orbit_rigid hLq horb hζ)

/-- **BLOCK-UNION FORM.**  The same conclusion in `Anchored`'s vocabulary:
membership in `A` depends only on the residue mod the block scale. -/
theorem isBlockUnion_of_orbit_rigid {v q L : ℕ} (hL : L ≤ v + 1)
    (hLq : L ≤ Nat.log 2 q + 1) {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ (v + 1))) (hB : B ⊆ range (2 ^ (v + 1)))
    (hdisj : Disjoint A B) {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1)))
    (horb : ∀ m : ℕ, m ≠ 0 → ¬ d0 q ∣ m →
      cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (pteDiff A B) m) :
    IsBlockUnion (fun a => a % 2 ^ (v + 1 - L)) (range (2 ^ (v + 1))) A := by
  intro a _ b hb hab haA
  have hab' : a % 2 ^ (v + 1 - L) = b % 2 ^ (v + 1 - L) := hab
  have hmpos : 0 < (2 : ℕ) ^ (v + 1 - L) := pow_pos (by norm_num) _
  have hsplit : (2 : ℕ) ^ (v + 1) = 2 ^ L * 2 ^ (v + 1 - L) := by
    rw [← pow_add]; congr 1; omega
  have hblt : b < 2 ^ (v + 1) := Finset.mem_range.mp hb
  have hdiv : b / 2 ^ (v + 1 - L) < 2 ^ L := by
    rw [Nat.div_lt_iff_lt_mul hmpos]
    rw [hsplit] at hblt
    exact hblt
  have hkey := pte_index_closed hL hA hB hdisj hζ
    (dyadic_rows_of_orbit_rigid hLq horb hζ) haA hdiv
  rwa [hab', Nat.mod_add_div'] at hkey

theorem twistPoly_neg (f : Polynomial ℤ) (u : ℕ) : twistPoly (-f) u = -twistPoly f u := by
  simp [twistPoly]

/-- **THE CRITERION'S OUTPUT, in the form `RigidityBridge` consumes.**  Orbit
rigidity for the move `(M ∖ M', M' ∖ M)` *is* `Anchored.RigidPair` at the block
scale — so `prize_of_pairSep`'s `harith` is discharged for every pair whose
criterion fires, and `fibre_lt_budget_of_rigid` then bounds the fibre. -/
theorem rigidPair_of_orbit_rigid {v q L : ℕ} (hL : L ≤ v + 1)
    (hLq : L ≤ Nat.log 2 q + 1) {M M' : Finset ℕ}
    (hM : M ⊆ range (2 ^ (v + 1))) (hM' : M' ⊆ range (2 ^ (v + 1)))
    {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1)))
    (horb : ∀ m : ℕ, m ≠ 0 → ¬ d0 q ∣ m →
      cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (pteDiff (M \ M') (M' \ M)) m) :
    RigidPair (fun a => a % 2 ^ (v + 1 - L)) (range (2 ^ (v + 1))) M M' := by
  have hAsub : M \ M' ⊆ range (2 ^ (v + 1)) := (Finset.sdiff_subset).trans hM
  have hBsub : M' \ M ⊆ range (2 ^ (v + 1)) := (Finset.sdiff_subset).trans hM'
  have hdisj : Disjoint (M \ M') (M' \ M) := disjoint_sdiff_sdiff
  refine ⟨isBlockUnion_of_orbit_rigid hL hLq hAsub hBsub hdisj hζ horb,
    isBlockUnion_of_orbit_rigid hL hLq hBsub hAsub hdisj.symm hζ (fun m hm hnd => ?_)⟩
  have hneg : pteDiff (M' \ M) (M \ M') = -pteDiff (M \ M') (M' \ M) := by
    rw [pteDiff, pteDiff]; ring
  rw [hneg, twistPoly_neg]
  exact dvd_neg.mpr (horb m hm hnd)

end CharZero

end Proxigap.Domain
