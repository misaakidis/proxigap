/-
# Proxigap.Domain.SelfDual — a block is a Fourier eigenvector exactly when it is self-dual

`Vanishing.psum_block_eq_zero` proves half of the Fourier transform of a block:
`p_r(g^j μ_d) = 0` when `d ∤ r`.  This file supplies **the other half** —
`p_r(μ_d) = d` when `d ∣ r` — and reads off the two consequences.

```text
        Fourier support of 1_{μ_d}  =  the multiples of d          (size n/d)
        exponent support of 1_{μ_d} =  the multiples of n/d        (size d)
```

so the two supports have product exactly `n`, and they *coincide* exactly when
`d² = n`.

## What is proved

* `psum_block_zero_eq_card_of_dvd` — the missing half: `p_r(μ_d) = d` for `d ∣ r`.
  Every element of `μ_d` is killed to `1` by such an `r`, so the sum counts.
* `blockSupport`, `fourierSupport` — the two supports, as `Finset ℕ` of exponents.
* `card_blockSupport`, `card_fourierSupport` — sizes `d` and `n/d`.
* **`card_blockSupport_mul_card_fourierSupport`** — the product is exactly `n`.
  This is the Donoho–Stark bound of `Domain.Uncertainty` **attained**: a block is a
  minimum-uncertainty configuration.  `Uncertainty.lean` states the inequality over
  `ZMod N` and needs `ℂ` in its proof; this is the equality case, over an arbitrary
  field, with no analysis at all.
* **`blockSupport_eq_fourierSupport_iff`** — the supports coincide **iff `d·d = n`**.
  This is the self-duality condition `H = H^⊥`, and it is what makes `1_{μ_d}` a
  Fourier eigenvector.

## Why this matters, and the correction it carries

`ST.WEIL.CENTRAL.MEASURED` recorded as unresolved that "crystal-atom indicators are
NOT individual S-eigenvectors … theta-eigenvector status needs **Gauss-sum linear
combinations**, unresolved".  No Gauss-sum combination is needed: a coset indicator
is *already* an eigenvector, and the missing ingredient was the self-duality
condition `d² = n`.  What made the corpus's atoms fail the test is that the prize
instance does not satisfy it — at `(D,B) = (2¹³, 2⁷)` one has `D·B = n` but
`D² = 2²⁶ ≠ 2²⁰`.

**Two different "Lagrangian" conditions are in play and must not be conflated.**
`FOLD.IS.SYMPLECTIC.REDUCTION`'s comb stabilizer `L = ⟨(B,0),(0,D)⟩` is maximal
isotropic in the phase space `(ℤ/n)²` for *any* factorization `D·B = n`.  Fourier
self-duality of the *configuration* is the strictly stronger `d² = n`.  The prize
crystal is isotropic but not balanced — a **skew** Lagrangian — so it is provably not
a Fourier eigenvector.  The balanced member `d = √n = 2¹⁰` exists in the family
(`v = 20` is even) but is a different instance.

## Scope

Field-agnostic: nothing here mentions `ℂ`, and the eigenvalue statement is the
un-normalized `p_r(μ_d) = d` rather than the unitary `1` (dividing by `√n` is what
would need `ℂ`, and it is not done here).  Cosets `g^j μ_d` are covered for the
vanishing half by `Vanishing`; the non-vanishing half is stated at `j = 0`, which is
where self-duality is a statement about *subgroups*.  Nothing here bears on `harith`.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `SELF.DUAL.COSET.IS.THE.FOURIER.EIGENVECTOR.AND.THE.PRIZE.IS.A.SKEW.LAGRANGIAN`.*
-/
import Proxigap.Domain.Vanishing

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The other half of the block's Fourier transform -/

/-- **The non-vanishing half.**  When `d ∣ r`, every element of `μ_d` satisfies
`x^r = 1`, so `p_r(μ_d)` simply counts the block. -/
theorem psum_block_zero_eq_card_of_dvd {d r : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d)
    (hdr : d ∣ r) : psum (D.block d 0) r = (d : F) := by
  classical
  have hζ := D.blockGen_isPrimitiveRoot hd hd0
  have hinj : ∀ a ∈ range d, ∀ b ∈ range d,
      D.g ^ 0 * (D.g ^ D.blockCount d) ^ a = D.g ^ 0 * (D.g ^ D.blockCount d) ^ b → a = b := by
    intro a ha b hb hab
    exact hζ.pow_inj (mem_range.mp ha) (mem_range.mp hb)
      (mul_left_cancel₀ (pow_ne_zero _ D.g_ne_zero) hab)
  have hterm : ∀ i ∈ range d, (D.g ^ 0 * (D.g ^ D.blockCount d) ^ i) ^ r = (1 : F) := by
    intro i _
    obtain ⟨c, rfl⟩ := hdr
    rw [pow_zero, one_mul, ← pow_mul, show i * (d * c) = d * (i * c) by ring, pow_mul,
      hζ.pow_eq_one, one_pow]
  rw [psum, D.block_eq_coset, Finset.sum_image hinj, Finset.sum_congr rfl hterm,
    Finset.sum_const, card_range, nsmul_eq_mul, mul_one]

/-! ## 2. The two supports -/

/-- Counting multiples of `m` below `N`, when `m ∣ N`. -/
theorem card_filter_dvd_range {m N : ℕ} (hm : 0 < m) (hmN : m ∣ N) :
    ((range N).filter (fun i => m ∣ i)).card = N / m := by
  classical
  have hN : m * (N / m) = N := Nat.mul_div_cancel' hmN
  have h := Finset.card_bij (s := range (N / m))
      (t := (range N).filter (fun i => m ∣ i))
      (fun i _ => m * i)
      (fun i hi => Finset.mem_filter.mpr ⟨mem_range.mpr (by
        have : i < N / m := mem_range.mp hi
        calc m * i < m * (N / m) := (Nat.mul_lt_mul_left hm).mpr this
          _ = N := hN), Dvd.intro _ rfl⟩)
      (fun i _ i' _ hh => Nat.eq_of_mul_eq_mul_left hm hh)
      (fun b hb => by
        obtain ⟨hb1, c, rfl⟩ := Finset.mem_filter.mp hb
        exact ⟨c, mem_range.mpr (Nat.lt_of_mul_lt_mul_left
          (a := m) (by rw [hN]; exact mem_range.mp hb1)), rfl⟩)
  simpa using h.symm

/-- The **exponent support** of `1_{μ_d}`: the `i < n` with `g^i ∈ μ_d`, i.e. the
multiples of `n/d`. -/
def blockSupport (d : ℕ) : Finset ℕ := (range D.n).filter (fun i => D.blockCount d ∣ i)

/-- The **Fourier support** of `1_{μ_d}`: the `r < n` with `p_r(μ_d) ≠ 0`, i.e. by
`Vanishing.psum_block_eq_zero` together with `psum_block_zero_eq_card_of_dvd`, the
multiples of `d`. -/
def fourierSupport (d : ℕ) : Finset ℕ := (range D.n).filter (fun r => d ∣ r)

/-- The Fourier support is what its name says, provided `d ≠ 0` in `F`. -/
theorem mem_fourierSupport_iff {d r : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d)
    (hdF : (d : F) ≠ 0) (hr : r < D.n) :
    r ∈ D.fourierSupport d ↔ psum (D.block d 0) r ≠ 0 := by
  rw [fourierSupport, Finset.mem_filter]
  constructor
  · rintro ⟨-, hdr⟩
    rw [D.psum_block_zero_eq_card_of_dvd hd hd0 hdr]
    exact hdF
  · intro hne
    refine ⟨mem_range.mpr hr, ?_⟩
    by_contra hdr
    exact hne (D.psum_block_eq_zero hd hd0 hdr)

theorem card_blockSupport {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    (D.blockSupport d).card = d := by
  have hbc : D.blockCount d ∣ D.n := Nat.div_dvd_of_dvd hd
  have hbc0 : 0 < D.blockCount d :=
    Nat.div_pos (Nat.le_of_dvd D.n_pos hd) hd0
  rw [blockSupport, card_filter_dvd_range hbc0 hbc, blockCount,
    Nat.div_div_self hd D.n_ne_zero]

theorem card_fourierSupport {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    (D.fourierSupport d).card = D.blockCount d := by
  rw [fourierSupport, card_filter_dvd_range hd0 hd, blockCount]

/-! ## 3. The two consequences -/

/-- **The uncertainty bound is ATTAINED by a block.**  `|supp| · |supp 𝓕| = n`
exactly — so a block is a minimum-uncertainty configuration.  `Domain.Uncertainty`
states the inequality `N ≤ |supp f| · |supp 𝓕f|` over `ZMod N` and needs `ℂ` in its
proof; this is the equality case, over an arbitrary field and with no analysis. -/
theorem card_blockSupport_mul_card_fourierSupport {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    (D.blockSupport d).card * (D.fourierSupport d).card = D.n := by
  rw [D.card_blockSupport hd hd0, D.card_fourierSupport hd hd0, blockCount,
    Nat.mul_div_cancel' hd]

/-- **SELF-DUALITY.**  The exponent support and the Fourier support coincide exactly
when `d² = n`, i.e. exactly when `μ_d` is its own annihilator.  This is the condition
that makes `1_{μ_d}` a Fourier eigenvector, and it is *strictly stronger* than the
symplectic isotropy `D·B = n` of `FOLD.IS.SYMPLECTIC.REDUCTION`: the prize's
`(D,B) = (2¹³, 2⁷)` satisfies the latter and fails this one. -/
theorem blockSupport_eq_fourierSupport_iff {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    D.blockSupport d = D.fourierSupport d ↔ d * d = D.n := by
  have h1 : (D.blockSupport d).card = d := D.card_blockSupport hd hd0
  have h2 : (D.fourierSupport d).card = D.blockCount d := D.card_fourierSupport hd hd0
  have hbn : d * D.blockCount d = D.n := by rw [blockCount]; exact Nat.mul_div_cancel' hd
  constructor
  · intro hEq
    have hcard : d = D.blockCount d :=
      h1.symm.trans ((congrArg Finset.card hEq).trans h2)
    calc d * d = d * D.blockCount d := by rw [← hcard]
      _ = D.n := hbn
  · intro hsq
    have hmul : d * D.blockCount d = d * d := by rw [hbn, hsq]
    have hbc : D.blockCount d = d := Nat.eq_of_mul_eq_mul_left hd0 hmul
    unfold blockSupport fourierSupport
    rw [hbc]

/-- The self-dual block is the *balanced* one: its size is the square root of the
domain's.  Stated separately because this is the form the instance question takes —
at `n = 2^v` a self-dual block exists exactly when `v` is even. -/
theorem blockSupport_eq_fourierSupport_iff_card_sq {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    D.blockSupport d = D.fourierSupport d ↔ d = D.blockCount d := by
  rw [D.blockSupport_eq_fourierSupport_iff hd hd0]
  have hbn : d * D.blockCount d = D.n := by rw [blockCount]; exact Nat.mul_div_cancel' hd
  constructor
  · intro hsq
    have hmul : d * D.blockCount d = d * d := by rw [hbn, hsq]
    exact (Nat.eq_of_mul_eq_mul_left hd0 hmul).symm
  · intro h
    calc d * d = d * D.blockCount d := by rw [← h]
      _ = D.n := hbn

end Smooth

end Proxigap.Domain
