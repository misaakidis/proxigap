/-
# Proxigap.Domain.Isodual — the code is isodual, and the coset size is forced

Two facts from `DEEP.md`'s "Law candidate 3, explored", made into theorems.

## 1. Isoduality

Under the standard bilinear pairing `⟨u,v⟩ = Σ_{x ∈ μ_n} u(x)v(x)`, monomial
words are orthogonal exactly by `Vanishing`'s own identity,

```text
        Σ_{x ∈ μ_n} x^r  =  n · [n ∣ r] ,
```

and the dual of a Reed–Solomon code on `μ_n` is the *coordinate twist* of its
complementary code:

```text
        RS[μ_n, k]^⊥  =  x · RS[μ_n, n − k] .
```

At the prize rate `k = n/2` this reads `RS[μ_n, n/2]^⊥ = x · RS[μ_n, n/2]` —
**the rate-1/2 code on a smooth domain is isodual up to the coordinate
character.**  Both inclusions are proved: `⊇` is the degree count
`1 + (k−1) + (n−k−1) = n−1 < n` together with `X ∣ X·p·q`, and `⊆` is Lagrange
interpolation (`Coset.interpWord`) plus the observation that the pairing of a
word with the monomial `x^i` reads off a single coefficient,
`⟨x^i, p⟩ = n · p_{n−i}` for `1 ≤ i < n`.

**Correction to `DEEP.md` Layer (a).**  The twist is by `x`, not by `x^k`, and
in particular *not* by the fold character `χ(x) = x^{n/2}`.  The counterexample
is already at `n = 4, k = 2`: `⟨x, x^3⟩ = Σ x^4 = 4 ≠ 0`, so
`x^2 · RS[μ_4, 2]` is not the dual of `RS[μ_4, 2]`.  The formula
`RS^⊥ = x^k · RS[n−k]` is correct for the *inverse-twisted* pairing
`⟨u,v⟩' = Σ_x u(x)v(x^{-1})`, under which orthogonality of `x^i, x^j` reads
`n ∣ i − j` instead of `n ∣ i + j`; it is that pairing, not the standard one,
whose rate-1/2 twist is the fold character.  The isoduality survives either
way; the identification of the twist *with the fold* does not, under the
pairing `DEEP.md` names.  `not_dual_twist_pow` is the machine-checked refutation
of the `x^k` form, for every `2 ≤ k ≤ n − 1`.

## 2. The squeeze

Why the rung-2 family's coset size is `m = n/4`, from two independent walls:

```text
        metric    two codewords within m+1 of a common f are within 2(m+1),
                  and distinct codewords differ in ≥ n − (2m−1) places
                                                   ⟹  n ≤ 4m + 1 ,
        algebraic deg(c_i − c_j) ≤ 2m − 1 ≤ k − 1 = n/2 − 1
                                                   ⟹  4m ≤ n .
```

For `4 ∣ n` the only integer in `[(n−1)/4, n/4]` compatible with both is
`m = n/4`: `squeeze_m_eq`, packaged for Reed–Solomon as `squeeze_rs`.  Note the
squeeze needs only **two** codewords, not three — the third member of the rung-2
family is what makes the configuration a *violation*, not what pins `m`.

## 3. The convolution pairing — which pairing carries the fold

The `x^k` twist is not wrong, it belongs to a different pairing.  Under the
**group-canonical** pairing `⟨u,v⟩' = Σ_x u(x)·v(x⁻¹)` (`convPairing`, with
inversion `x ↦ x^{n−1}` supplied by `Smooth.invPt`), monomial orthogonality reads
`n ∣ i − j` instead of `n ∣ i + j`, and

```text
        RS[μ_n, k]^{⊥'}  =  x^k · RS[μ_n, n − k]     (conv_dual_RSCode)
```

whose `k = n/2` case (`conv_isodual_half`) twists by exactly the **fold
character** `χ(x) = x^{n/2}`.  So Law 3's "the fold is the duality" is a theorem
**with its pairing named**: the fold character is the group-canonical isoduality
twist, and the coordinate character `x` is the standard-bilinear one.  The two
are machine-checked side by side, and `not_dual_twist_pow` certifies that they
are genuinely different.

## 4. The Fourier operator has order 4

`dft c j = Σ_{i<n} c_i g^{ij}` satisfies `F² = n·(reflection)` (`dft_dft`) and
`F⁴ = n²·id` (`dft_iterate_four`), so its eigenvalues lie in `√n · μ_4`.  The
proof is nothing but `psum_pts_of_dvd`/`psum_pts_of_not_dvd` — the same
geometric-sum identity as the duality.  This is the "why 4" resonance: the
self-dual point of the transform carries a `μ_4`, and the rung-2 family is
labelled by exactly that `μ_4`.

## 5. The sliver, pinned to its bit

`2^123 < C(127,64) < 2^124` (`two_pow_123_lt_choose`, `choose_lt_two_pow_124`),
hence

```text
        2^4 · C(127,64)  <  2^128  <  2^5 · C(127,64)     (sliver_between_four_and_five_bits)
```

— the prize budget shortfall is strictly between **4 and 5 bits**, kernel-checked,
with no 39-digit numeral ever evaluated.  The route is two Wallis-type induction
bounds on the central binomial:

```text
        (2n+1)·C(2n,n)²  ≤  16^n            (centralBinom_sq_le)
        5·16^n  ≤  4(4n+1)·C(2n,n)²         (five_mul_le_centralBinom_sq)
```

together with `C(128,64) = 2·C(127,64)`.  **The sharpening matters**: the
textbook `16^n ≤ (4n+1)·C(2n,n)²` — which is the *best* bound of the whole family
`(an+b)·C² ≥ 16^n`, since the induction forces `a ≥ 4b` and `b ≥ 1` — gives only
`C(127,64) > 2^122.997`, missing `2^123` by three thousandths of a bit.  The
factor `5/4` is the `n = 1` slack of the same induction, and it closes the gap.
That near-miss is itself the sliver: the gap between the inductive constant `4`
and the true Gaussian constant `π`.

## 6. The participation-ratio pin

`overlap_le_participation`: for a list of `RS[F,L,k]` codewords carrying a
probability weighting `μ`, the position-averaged two-replica overlap obeys
`E_x Q_x ≤ ρ + (1 − ρ)·Y` with `ρ = (k−1)/|L|` and `Y = Σ_c μ(c)²` the
participation ratio.  Diagonal contributes `Y` at agreement `1`, every
off-diagonal pair is capped at `ρ` by the pair bound.  The expression is
symmetric in `ρ ↔ Y`.

## 10. Comb self-duality — the crystal is the DFT-self-dual family

Finite Poisson summation, as one geometric sum.  Writing `1_{μ_m}` for the
indicator of the exponent set `{i : (n/m) ∣ i}` of the subgroup `μ_m ≤ μ_n`
(`combExp`, support `m`):

```text
        (F 1_{μ_m})(l)  =  m · [m ∣ l]  =  m · 1_{μ_{n/m}}(l)      (dft_combExp_eq)
```

— the condition `m ∣ l` is exactly membership in the **annihilator** of `μ_m`.
So the comb family is **closed under the DFT with `m ↔ n/m`**, the annihilator
involution of `DEEP.md` Layer (b).  This is the machine-checked form of "the
crystal is the DFT-self-dual family", and the discrete twin of the Fourier
self-duality of the Gaussian.  The coset comb picks up a phase and nothing else
(`dft_combCoset`): `(F 1_{g^s μ_m})(l) = g^{sl}·m·[m ∣ l]`.

**Support arithmetic** (`comb_support_product`):

```text
        |supp 1_{μ_m}| · |supp F 1_{μ_m}|  =  m · (n/m)  =  n ,
```

so the combs sit exactly on the Donoho–Stark product `|supp u|·|supp û| = n`.

**The Donoho–Stark *inequality* is not available here, and this is not a gap in
the formalization but in the statement.**  Its proof is analytic —
`‖û‖_∞ ≤ ‖u‖_1 ≤ √|supp u|·‖u‖_2` and Parseval — and needs an absolute value on
the coefficient field plus an inner-product norm.  `Smooth F` is a bare field
with a primitive `2^v`-th root of unity: no order, no absolute value, no
Cauchy–Schwarz.  Over such an `F` there is no route from this machinery to
`|supp u|·|supp û| ≥ n`; what generalizes to arbitrary fields is the
Chebotarev/Tao line (`|supp u| + |supp û| ≥ n + 1`), and only for **prime** `n`,
which `n = 2^v` never is.  The equality witnesses are formalized; the inequality
they saturate would have to be stated over `ℂ` (or an ordered/valued field) in a
different module.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `DEEP.BIRTHDAY.PREFACTOR` (the structure note), `RUNG2.FALSE.PRIZE.SCALE`.*
-/
import Proxigap.Domain.Vanishing
import Proxigap.Domain.Coset
import Proxigap.Domain.Fold
import Proxigap.Domain.RungTwo

namespace Proxigap

open Finset

/-! ## 0. The pairing, the dual code, and the coordinate twist -/

variable {F : Type*} [Field F] {L : Finset F}

/-- The standard bilinear pairing on words, `⟨u,v⟩ = Σ_{x ∈ L} u(x)·v(x)`. -/
def wordPairing (u v : ↥L → F) : F := ∑ x : ↥L, u x * v x

/-- The dual code `C^⊥ = {v : ⟨u,v⟩ = 0 for all u ∈ C}`. -/
def dualCode (C : Set (↥L → F)) : Set (↥L → F) := {v | ∀ u ∈ C, wordPairing u v = 0}

/-- The twist of a code by a coordinate function `χ`, `χ · C`. -/
def twistCode (χ : ↥L → F) (C : Set (↥L → F)) : Set (↥L → F) :=
  (fun c => fun x => χ x * c x) '' C

/-- The coordinate character `x ↦ x`, the twist that realizes isoduality. -/
def coordChar : ↥L → F := fun x => (x : F)

/-- The character `x ↦ x^k`.  At `k = n/2` on a smooth domain this is the **fold
character**, the unique nontrivial ℚ-rational character of `μ_{2^v}`. -/
def powChar (k : ℕ) : ↥L → F := fun x => (x : F) ^ k

/-- The **group-canonical (convolution) pairing** `⟨u,v⟩' = Σ_x u(x)·v(x⁻¹)`,
taking the inversion of the index group as a parameter.  This is the pairing
that makes `F^{μ_n}` the group algebra of `μ_n`: it is the one under which
convolution is adjoint to pointwise multiplication. -/
def convPairing (inv : ↥L → ↥L) (u v : ↥L → F) : F := ∑ x : ↥L, u x * v (inv x)

/-- The dual with respect to the convolution pairing. -/
def convDualCode (inv : ↥L → ↥L) (C : Set (↥L → F)) : Set (↥L → F) :=
  {v | ∀ u ∈ C, convPairing inv u v = 0}

/-! ## 0b. R28 — a nowhere-zero twist is a Hamming isometry

`twistCode χ` is a *monomial* map when `χ` never vanishes, so it moves no
coordinate off zero and none onto it.  This is the only metric input R28 needs,
and it is two lines. -/

section MonomialIsometry

variable [DecidableEq F]

/-- **A NOWHERE-ZERO TWIST PRESERVES HAMMING WEIGHT.**  Multiplying coordinate
`x` by the unit `χ x` neither creates nor destroys a zero. -/
theorem hammingNorm_twistCode {χ : ↥L → F} (hχ : ∀ x, χ x ≠ 0) (c : ↥L → F) :
    hammingNorm (fun x => χ x * c x) = hammingNorm c := by
  simp only [hammingNorm]
  congr 1
  refine Finset.filter_congr fun x _ => ?_
  simp [mul_ne_zero_iff, hχ x]

/-- **THE WEIGHT STRATA TRANSPORT.**  The weight-`w` words of `χ · C` are exactly
the twists of the weight-`w` words of `C`.  Since the twist is a bijection, `C`
and `χ · C` have the *same weight enumerator*, coefficient by coefficient. -/
theorem twistCode_weight_stratum {χ : ↥L → F} (hχ : ∀ x, χ x ≠ 0)
    (C : Set (↥L → F)) (w : ℕ) :
    {c ∈ twistCode χ C | hammingNorm c = w}
      = (fun c => fun x => χ x * c x) '' {c ∈ C | hammingNorm c = w} := by
  ext f
  constructor
  · rintro ⟨⟨c, hc, rfl⟩, hw⟩
    exact ⟨c, ⟨hc, by rwa [hammingNorm_twistCode hχ] at hw⟩, rfl⟩
  · rintro ⟨c, ⟨hc, hw⟩, rfl⟩
    exact ⟨⟨c, hc, rfl⟩, by rw [hammingNorm_twistCode hχ]; exact hw⟩

end MonomialIsometry

end Proxigap

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. Full power sums: `Σ_{x ∈ μ_n} x^r = n·[n ∣ r]` -/

/-- On a multiple of `n` every point contributes `1`. -/
theorem psum_pts_of_dvd {r : ℕ} (h : D.n ∣ r) : psum D.pts r = (D.n : F) := by
  obtain ⟨c, rfl⟩ := h
  have hone : ∀ x ∈ D.pts, x ^ (D.n * c) = 1 := fun x hx => by
    rw [pow_mul, D.pow_eq_one_of_mem hx, one_pow]
  rw [psum, Finset.sum_congr rfl hone, Finset.sum_const, D.card_pts, nsmul_eq_mul, mul_one]

/-- Off the multiples of `n` the power sum vanishes — `psum_pts_eq_zero` after
folding the exponent mod `n`. -/
theorem psum_pts_of_not_dvd {r : ℕ} (h : ¬ D.n ∣ r) : psum D.pts r = 0 := by
  have hmod : psum D.pts r = psum D.pts (r % D.n) := by
    refine Finset.sum_congr rfl fun x hx => ?_
    conv_lhs => rw [← Nat.div_add_mod r D.n]
    rw [pow_add, pow_mul, D.pow_eq_one_of_mem hx, one_pow, one_mul]
  rw [hmod]
  exact D.psum_pts_eq_zero
    (Nat.pos_of_ne_zero fun h0 => h (Nat.dvd_of_mod_eq_zero h0)) (Nat.mod_lt _ D.n_pos)

/-! ## 2. Pairing a monomial against a word: one coefficient -/

/-- Expanding a degree-`< n` polynomial coefficientwise turns the monomial
pairing into a power-sum sum. -/
theorem sum_pow_mul_eval {i : ℕ} {p : Polynomial F} (hp : p.degree < (D.n : WithBot ℕ)) :
    ∑ x ∈ D.pts, x ^ i * p.eval x
      = ∑ d ∈ Finset.range D.n, p.coeff d * psum D.pts (d + i) := by
  have hnat : p.natDegree < D.n := by
    rcases eq_or_ne p 0 with rfl | hp0
    · simpa using D.n_pos
    · exact (Polynomial.natDegree_lt_iff_degree_lt hp0).mpr hp
  have key : ∀ x ∈ D.pts,
      x ^ i * p.eval x = ∑ d ∈ Finset.range D.n, p.coeff d * x ^ (d + i) := by
    intro x _
    rw [Polynomial.eval_eq_sum_range' hnat, Finset.mul_sum]
    exact Finset.sum_congr rfl fun d _ => by rw [pow_add]; ring
  rw [Finset.sum_congr rfl key, Finset.sum_comm]
  exact Finset.sum_congr rfl fun d _ => by rw [psum, Finset.mul_sum]

/-- **The pairing with the constant word reads off the bottom coefficient.** -/
theorem sum_eval {p : Polynomial F} (hp : p.degree < (D.n : WithBot ℕ)) :
    ∑ x ∈ D.pts, p.eval x = (D.n : F) * p.coeff 0 := by
  have h := D.sum_pow_mul_eval (i := 0) hp
  simp only [pow_zero, one_mul, Nat.add_zero] at h
  rw [h, Finset.sum_eq_single 0]
  · rw [D.psum_pts_of_dvd (dvd_zero _)]; ring
  · intro d hd hne
    rw [D.psum_pts_of_not_dvd fun hdvd =>
      hne (Nat.eq_zero_of_dvd_of_lt hdvd (Finset.mem_range.mp hd)), mul_zero]
  · intro hnm; exact absurd (Finset.mem_range.mpr D.n_pos) hnm

/-- **The pairing with the monomial `x^i` reads off the coefficient `n − i`.**
This is the whole of the duality: `⟨x^i, p⟩ = n · p_{n−i}` for `1 ≤ i < n`. -/
theorem sum_pow_mul_eval_eq {i : ℕ} (hi : 0 < i) (hin : i < D.n)
    {p : Polynomial F} (hp : p.degree < (D.n : WithBot ℕ)) :
    ∑ x ∈ D.pts, x ^ i * p.eval x = (D.n : F) * p.coeff (D.n - i) := by
  rw [D.sum_pow_mul_eval hp, Finset.sum_eq_single (D.n - i)]
  · rw [D.psum_pts_of_dvd ⟨1, by omega⟩]; ring
  · intro d hd hne
    have hdn : d < D.n := Finset.mem_range.mp hd
    have hnd : ¬ D.n ∣ (d + i) := by
      rintro ⟨c, hc⟩
      rcases c with _ | _ | c
      · omega
      · omega
      · have h2 : D.n * 2 ≤ D.n * (c + 1 + 1) := Nat.mul_le_mul_left _ (by omega)
        omega
    rw [D.psum_pts_of_not_dvd hnd, mul_zero]
  · intro hnm; exact absurd (Finset.mem_range.mpr (by omega)) hnm

/-- The pairing, evaluated: when the pointwise product of two words is the
restriction of a function `G` to the domain, the pairing is `Σ_{x ∈ μ_n} G x`. -/
theorem pairing_eq_sum {u v : ↥D.pts → F} {G : F → F}
    (h : ∀ x : ↥D.pts, u x * v x = G (x : F)) :
    Proxigap.wordPairing u v = ∑ x ∈ D.pts, G x := by
  rw [Proxigap.wordPairing, ← Finset.sum_coe_sort D.pts G]
  exact Finset.sum_congr rfl fun x _ => h x

/-! ## 3. `n` is invertible, and every word interpolates -/

omit [DecidableEq F] in
/-- `n = 2^v` is nonzero in `F`: a primitive `2^v`-th root of unity forces
`char F ≠ 2` (`Fold.two_ne_zero'`). -/
theorem natCast_n_ne_zero : (D.n : F) ≠ 0 := by
  rcases Nat.eq_zero_or_pos D.v with hv | hv
  · rw [Smooth.n, hv, pow_zero]; simp
  · rw [Smooth.n, Nat.cast_pow]
    exact pow_ne_zero _ (by simpa using D.two_ne_zero' hv)

/-- **Every word is a polynomial of degree `< n`** — Lagrange interpolation on
the full domain. -/
theorem exists_poly (v : ↥D.pts → F) :
    ∃ p : Polynomial F, p.degree < (D.n : WithBot ℕ) ∧
      ∀ x : ↥D.pts, v x = p.eval (x : F) := by
  obtain ⟨p, hdeg, heval⟩ :=
    interpWord_mem (L := D.pts) (k := D.n) Finset.univ
      (by simp) v
  refine ⟨p, hdeg, fun x => ?_⟩
  rw [← heval x, interpWord_eq Finset.univ v (Finset.mem_univ x)]

/-! ## 4. The dual of a Reed–Solomon code on `μ_n` -/

/-- **ISODUALITY VIA THE COORDINATE TWIST.**

```text
        RS[F, μ_n, k]^⊥  =  x · RS[F, μ_n, n − k] .
```

`⊇`: for `deg p < k` and `deg q < n − k` the product `X·p·q` has degree
`≤ n − 1` and vanishing constant term, so its sum over `μ_n` is `n · 0 = 0`.

`⊆`: interpolate `v` as `p` of degree `< n`; pairing against the codewords
`x^i`, `i < k`, gives `n·p_0 = 0` and `n·p_{n−i} = 0`, i.e. `p_0 = 0` and
`p_j = 0` for `n − k < j`.  So `p = X·q` with `deg q < n − k`.

(`0 < k` only rules out the degenerate `k = 0`, where `RS[μ_n,0] = {0}` and both
sides are all of `F^{μ_n}` for a different reason.) -/
theorem dual_RSCode {k : ℕ} (hk0 : 0 < k) (hk : k ≤ D.n) :
    Proxigap.dualCode (Proxigap.RSCode F D.pts k)
      = Proxigap.twistCode Proxigap.coordChar (Proxigap.RSCode F D.pts (D.n - k)) := by
  ext v
  constructor
  · -- `⊆`
    intro hv
    obtain ⟨p, hdeg, hpv⟩ := D.exists_poly v
    -- the pairing of `v` with the codeword `x ↦ x^i`
    have hmono : ∀ i : ℕ, i < k → ∑ x ∈ D.pts, x ^ i * p.eval x = 0 := by
      intro i hik
      have hmem : (fun x : ↥D.pts => (x : F) ^ i) ∈ Proxigap.RSCode F D.pts k :=
        ⟨Polynomial.X ^ i, by
            rw [Polynomial.degree_X_pow]; exact_mod_cast hik,
          fun x => by simp⟩
      have hps := D.pairing_eq_sum (u := fun x : ↥D.pts => (x : F) ^ i) (v := v)
        (G := fun y => y ^ i * p.eval y) (fun x => by rw [hpv x])
      rw [← hps]
      exact hv _ hmem
    -- the constant term dies
    have h0 : p.coeff 0 = 0 := by
      have h := hmono 0 (by omega)
      simp only [pow_zero, one_mul] at h
      rw [D.sum_eval hdeg] at h
      exact (mul_eq_zero.mp h).resolve_left D.natCast_n_ne_zero
    -- and so do the top `k − 1` coefficients
    have htop : ∀ j : ℕ, D.n - k < j → p.coeff j = 0 := by
      intro j hj
      rcases lt_or_ge j D.n with hjn | hjn
      · have hik : 0 < D.n - j ∧ D.n - j < D.n ∧ D.n - j < k := by omega
        have h := hmono (D.n - j) hik.2.2
        rw [D.sum_pow_mul_eval_eq hik.1 hik.2.1 hdeg] at h
        have hjj : D.n - (D.n - j) = j := by omega
        rw [hjj] at h
        exact (mul_eq_zero.mp h).resolve_left D.natCast_n_ne_zero
      · exact Polynomial.coeff_eq_zero_of_degree_lt
          (lt_of_lt_of_le hdeg (by exact_mod_cast hjn))
    -- so `p = X · p.divX` with `deg (p.divX) < n − k`
    refine ⟨fun x => p.divX.eval (x : F), ⟨p.divX, ?_, fun x => rfl⟩, ?_⟩
    · rw [Polynomial.degree_lt_iff_coeff_zero]
      intro j hj
      rw [Polynomial.coeff_divX]
      exact htop (j + 1) (by exact_mod_cast lt_of_le_of_lt (by exact_mod_cast hj) (by omega))
    · funext x
      have hXp : Polynomial.X * p.divX = p := by
        have h := Polynomial.X_mul_divX_add p
        rw [h0, map_zero, add_zero] at h
        exact h
      have hev : p.eval (x : F) = (x : F) * p.divX.eval (x : F) := by
        conv_lhs => rw [← hXp]
        rw [Polynomial.eval_mul, Polynomial.eval_X]
      simp only [Proxigap.coordChar]
      rw [hpv x, hev]
  · -- `⊇`
    rintro ⟨w, ⟨q, hq, hwq⟩, rfl⟩ u ⟨p, hp, hpu⟩
    have hP : ∀ x : ↥D.pts, u x * (Proxigap.coordChar x * w x)
        = (Polynomial.X * p * q).eval (x : F) := by
      intro x
      rw [hpu x, hwq x, Proxigap.coordChar]
      simp only [Polynomial.eval_mul, Polynomial.eval_X]
      ring
    rw [D.pairing_eq_sum (G := fun y => (Polynomial.X * p * q).eval y) hP]
    set P : Polynomial F := Polynomial.X * p * q with hPdef
    have hdeg : P.degree < (D.n : WithBot ℕ) := by
      rcases eq_or_ne P 0 with h0 | h0
      · rw [h0, Polynomial.degree_zero]
        exact bot_lt_iff_ne_bot.mpr (by simp)
      · have hp0 : p ≠ 0 := fun h => h0 (by rw [hPdef, h, mul_zero, zero_mul])
        have hq0 : q ≠ 0 := fun h => h0 (by rw [hPdef, h, mul_zero])
        have h1 : p.natDegree < k := (Polynomial.natDegree_lt_iff_degree_lt hp0).mpr hp
        have h2 : q.natDegree < D.n - k := (Polynomial.natDegree_lt_iff_degree_lt hq0).mpr hq
        have h3 : P.natDegree ≤ (Polynomial.X : Polynomial F).natDegree + p.natDegree
            + q.natDegree :=
          le_trans Polynomial.natDegree_mul_le
            (Nat.add_le_add_right Polynomial.natDegree_mul_le _)
        rw [Polynomial.natDegree_X] at h3
        refine (Polynomial.natDegree_lt_iff_degree_lt h0).mp ?_
        omega
    rw [D.sum_eval hdeg, hPdef]
    simp [Polynomial.mul_coeff_zero]

/-- **The `x^k` twist is NOT the dual, for `2 ≤ k ≤ n − 1`** — the machine-checked
correction to `DEEP.md` Layer (a).  The witness is the pair `u = x`, `v = x^{n−1}`:
`v = x^k · x^{n−k−1}` lies in `x^k · RS[μ_n, n−k]`, `u` lies in `RS[μ_n, k]`, and
`⟨u,v⟩ = Σ_{x ∈ μ_n} x^n = n ≠ 0`.  In particular the twist is not the fold
character `x^{n/2}` at `k = n/2`, under the pairing `DEEP.md` names. -/
theorem not_dual_twist_pow {k : ℕ} (hk2 : 2 ≤ k) (hkn : k ≤ D.n - 1) :
    Proxigap.dualCode (Proxigap.RSCode F D.pts k)
      ≠ Proxigap.twistCode (fun x : ↥D.pts => (x : F) ^ k)
          (Proxigap.RSCode F D.pts (D.n - k)) := by
  intro heq
  have hnk : k + (D.n - k - 1) = D.n - 1 := by
    have := D.n_pos; omega
  have hmemw : (fun x : ↥D.pts => (x : F) ^ (D.n - 1))
      ∈ Proxigap.twistCode (fun x : ↥D.pts => (x : F) ^ k)
          (Proxigap.RSCode F D.pts (D.n - k)) := by
    refine ⟨fun x => (x : F) ^ (D.n - k - 1),
      ⟨Polynomial.X ^ (D.n - k - 1), ?_, fun x => by simp⟩, ?_⟩
    · rw [Polynomial.degree_X_pow]
      exact_mod_cast (by have := D.n_pos; omega : D.n - k - 1 < D.n - k)
    · funext x; show ((x : F)) ^ k * (x : F) ^ (D.n - k - 1) = (x : F) ^ (D.n - 1)
      rw [← pow_add, hnk]
  have hmemu : (fun x : ↥D.pts => (x : F)) ∈ Proxigap.RSCode F D.pts k :=
    ⟨Polynomial.X, by rw [Polynomial.degree_X]; exact_mod_cast (by omega : 1 < k),
      fun x => by simp⟩
  have hdual : (fun x : ↥D.pts => (x : F) ^ (D.n - 1))
      ∈ Proxigap.dualCode (Proxigap.RSCode F D.pts k) := by rw [heq]; exact hmemw
  have h0 := hdual _ hmemu
  rw [D.pairing_eq_sum (G := fun y => y ^ D.n)
    (fun x => by rw [← pow_succ']; congr 1; have := D.n_pos; omega)] at h0
  rw [show (∑ x ∈ D.pts, x ^ D.n) = psum D.pts D.n from rfl,
    D.psum_pts_of_dvd dvd_rfl] at h0
  exact D.natCast_n_ne_zero h0

/-- **The prize code is isodual.**  At `k = n/2` on a smooth domain of depth
`v ≥ 1`, `RS[F, μ_n, n/2]^⊥ = x · RS[F, μ_n, n/2]`: the rate-1/2 code is its
own dual, up to the coordinate character. -/
theorem isodual_half (hv : 1 ≤ D.v) :
    Proxigap.dualCode (Proxigap.RSCode F D.pts (D.n / 2))
      = Proxigap.twistCode Proxigap.coordChar (Proxigap.RSCode F D.pts (D.n / 2)) := by
  have heven : 2 ∣ D.n := by
    rw [Smooth.n]; exact dvd_pow_self 2 (by omega)
  have hn2 : 2 ≤ D.n := by
    rw [Smooth.n]
    calc (2 : ℕ) = 2 ^ 1 := (pow_one 2).symm
      _ ≤ 2 ^ D.v := Nat.pow_le_pow_right (by norm_num) hv
  have hhalf : D.n - D.n / 2 = D.n / 2 := by omega
  have h := D.dual_RSCode (k := D.n / 2) (by omega) (by omega)
  rwa [hhalf] at h

/-! ## 5. The convolution pairing: the fold character is the group-canonical twist -/

/-- The domain is closed under taking powers (it is a group). -/
theorem pow_mem_of_mem {x : F} (hx : x ∈ D.pts) (r : ℕ) : x ^ r ∈ D.pts := by
  obtain ⟨j, -, rfl⟩ := Finset.mem_image.mp hx
  rw [← pow_mul]
  exact D.pow_mem_pts _

/-- Inversion on the domain, `x⁻¹ = x^{n−1}`, as a map of `μ_n` to itself. -/
def invPt (x : ↥D.pts) : ↥D.pts := ⟨(x : F) ^ (D.n - 1), D.pow_mem_of_mem x.2 _⟩

@[simp] theorem coe_invPt (x : ↥D.pts) :
    ((D.invPt x : ↥D.pts) : F) = (x : F) ^ (D.n - 1) := rfl

/-- `x^{i(n−1)} = x^{n−i}`: the exponent `n − 1` really is `−1` on `μ_n`. -/
theorem pow_inv_pow {x : F} (hx : x ∈ D.pts) {i : ℕ} (hi : i ≤ D.n) :
    x ^ ((D.n - 1) * i) = x ^ (D.n - i) := by
  have hx0 : x ≠ 0 := D.ne_zero_of_mem hx
  have hn1 : D.n - 1 + 1 = D.n := Nat.succ_pred_eq_of_pos D.n_pos
  have h1 : x ^ ((D.n - 1) * i) * x ^ i = 1 := by
    rw [← pow_add]
    have he : (D.n - 1) * i + i = D.n * i := by
      calc (D.n - 1) * i + i = (D.n - 1 + 1) * i := by ring
        _ = D.n * i := by rw [hn1]
    rw [he, pow_mul, D.pow_eq_one_of_mem hx, one_pow]
  have h2 : x ^ (D.n - i) * x ^ i = 1 := by
    rw [← pow_add, Nat.sub_add_cancel hi, D.pow_eq_one_of_mem hx]
  exact mul_right_cancel₀ (pow_ne_zero i hx0) (h1.trans h2.symm)

/-- Inversion is an involution of the domain. -/
theorem invPt_invPt (x : ↥D.pts) : D.invPt (D.invPt x) = x := by
  refine Subtype.ext ?_
  rw [coe_invPt, coe_invPt, ← pow_mul, D.pow_inv_pow x.2 (Nat.sub_le _ _)]
  have : D.n - (D.n - 1) = 1 := by have := D.n_pos; omega
  rw [this, pow_one]

theorem invPt_bijective : Function.Bijective D.invPt :=
  Function.Involutive.bijective D.invPt_invPt

/-- The convolution pairing, with the inversion moved onto `u`. -/
theorem convPairing_swap (u v : ↥D.pts → F) :
    Proxigap.convPairing D.invPt u v = ∑ y : ↥D.pts, u (D.invPt y) * v y :=
  (Fintype.sum_bijective D.invPt D.invPt_bijective _ _
    (fun y => by rw [D.invPt_invPt y])).symm

/-- **The convolution pairing with the monomial `x^i` reads off the coefficient
`i` itself** — the mirror of `sum_pow_mul_eval_eq`, and the whole reason the
`x^k` twist is the group-canonical one. -/
theorem conv_monomial {i : ℕ} (hi : i < D.n) {P : Polynomial F}
    (hP : P.degree < (D.n : WithBot ℕ)) {v : ↥D.pts → F}
    (hv : ∀ x : ↥D.pts, v x = P.eval (x : F)) :
    ∑ y : ↥D.pts, ((D.invPt y : ↥D.pts) : F) ^ i * v y = (D.n : F) * P.coeff i := by
  have hstep : ∀ y : ↥D.pts,
      ((D.invPt y : ↥D.pts) : F) ^ i * v y = (y : F) ^ (D.n - i) * v y := by
    intro y
    rw [coe_invPt, ← pow_mul, D.pow_inv_pow y.2 (le_of_lt hi)]
  rw [Finset.sum_congr rfl fun y _ => hstep y,
    show (∑ y : ↥D.pts, (y : F) ^ (D.n - i) * v y)
        = ∑ z ∈ D.pts, z ^ (D.n - i) * P.eval z from
      D.pairing_eq_sum (u := fun y : ↥D.pts => (y : F) ^ (D.n - i)) (v := v)
        (G := fun z => z ^ (D.n - i) * P.eval z) (fun y => by rw [hv y])]
  rcases Nat.eq_zero_or_pos i with rfl | hipos
  · rw [Nat.sub_zero, Finset.sum_congr rfl fun y hy => by
      rw [D.pow_eq_one_of_mem hy, one_mul]]
    exact D.sum_eval hP
  · rw [D.sum_pow_mul_eval_eq (by omega) (by omega) hP]
    congr 2
    omega

/-- **ISODUALITY VIA THE FOLD CHARACTER.**  Under the group-canonical pairing
`⟨u,v⟩' = Σ_x u(x)·v(x⁻¹)`, monomials are orthogonal exactly when `n ∤ i − j`, so

```text
        RS[F, μ_n, k]^{⊥'}  =  x^k · RS[F, μ_n, n − k] .
```

This is the `x^k` twist that **fails** for the standard pairing
(`not_dual_twist_pow`): the two isodualities are genuinely different, and the
`x^k` form belongs to the convolution pairing — the one that makes `F^{μ_n}` the
group algebra of `μ_n`. -/
theorem conv_dual_RSCode {k : ℕ} (hk0 : 0 < k) (hk : k ≤ D.n) :
    Proxigap.convDualCode D.invPt (Proxigap.RSCode F D.pts k)
      = Proxigap.twistCode (Proxigap.powChar k) (Proxigap.RSCode F D.pts (D.n - k)) := by
  ext v
  constructor
  · -- `⊆`
    intro hv
    obtain ⟨p, hdeg, hpv⟩ := D.exists_poly v
    have hlow : ∀ i : ℕ, i < k → p.coeff i = 0 := by
      intro i hik
      have hmem : (fun x : ↥D.pts => (x : F) ^ i) ∈ Proxigap.RSCode F D.pts k :=
        ⟨Polynomial.X ^ i, by rw [Polynomial.degree_X_pow]; exact_mod_cast hik,
          fun x => by simp⟩
      have h := hv _ hmem
      rw [D.convPairing_swap, D.conv_monomial (by omega) hdeg hpv] at h
      exact (mul_eq_zero.mp h).resolve_left D.natCast_n_ne_zero
    obtain ⟨q, hq⟩ : Polynomial.X ^ k ∣ p := Polynomial.X_pow_dvd_iff.mpr hlow
    have hqdeg : q.degree < ((D.n - k : ℕ) : WithBot ℕ) := by
      rw [Polynomial.degree_lt_iff_coeff_zero]
      intro j hj
      have hjk : D.n ≤ j + k := by
        have : D.n - k ≤ j := by exact_mod_cast hj
        omega
      have hz := Polynomial.coeff_eq_zero_of_degree_lt
        (lt_of_lt_of_le hdeg (by exact_mod_cast hjk) : p.degree < ((j + k : ℕ) : WithBot ℕ))
      rwa [hq, Polynomial.coeff_X_pow_mul] at hz
    refine ⟨fun x => q.eval (x : F), ⟨q, hqdeg, fun x => rfl⟩, ?_⟩
    funext x
    show Proxigap.powChar k x * q.eval (x : F) = v x
    rw [Proxigap.powChar, hpv x, hq, Polynomial.eval_mul, Polynomial.eval_pow,
      Polynomial.eval_X]
  · -- `⊇`
    rintro ⟨w, ⟨q, hq, hwq⟩, rfl⟩ u ⟨p, hp, hpu⟩
    set P : Polynomial F := Polynomial.X ^ k * q with hPdef
    have hPlow : ∀ i : ℕ, i < k → P.coeff i = 0 :=
      fun i hik => Polynomial.X_pow_dvd_iff.mp ⟨q, hPdef⟩ i hik
    have hPdeg : P.degree < (D.n : WithBot ℕ) := by
      rw [Polynomial.degree_lt_iff_coeff_zero]
      intro j hj
      have hjn : D.n ≤ j := by exact_mod_cast hj
      rcases lt_or_ge j k with hjk | hjk
      · exact hPlow j hjk
      · obtain ⟨d, rfl⟩ : ∃ d, j = d + k := ⟨j - k, by omega⟩
        rw [hPdef, Polynomial.coeff_X_pow_mul]
        exact Polynomial.coeff_eq_zero_of_degree_lt
          (lt_of_lt_of_le hq (by exact_mod_cast (by omega : D.n - k ≤ d)))
    have hPv : ∀ x : ↥D.pts, Proxigap.powChar k x * w x = P.eval (x : F) := by
      intro x
      rw [Proxigap.powChar, hwq x, hPdef, Polynomial.eval_mul, Polynomial.eval_pow,
        Polynomial.eval_X]
    have hnat : p.natDegree < k := by
      rcases eq_or_ne p 0 with rfl | hp0
      · simpa using hk0
      · exact (Polynomial.natDegree_lt_iff_degree_lt hp0).mpr hp
    rw [D.convPairing_swap]
    have hexp : ∀ y : ↥D.pts,
        u (D.invPt y) * (Proxigap.powChar k y * w y)
          = ∑ i ∈ Finset.range k,
              p.coeff i * (((D.invPt y : ↥D.pts) : F) ^ i
                * (Proxigap.powChar k y * w y)) := by
      intro y
      rw [hpu (D.invPt y), Polynomial.eval_eq_sum_range' hnat, Finset.sum_mul]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [Finset.sum_congr rfl fun y _ => hexp y, Finset.sum_comm]
    refine Finset.sum_eq_zero fun i hi => ?_
    rw [← Finset.mul_sum, D.conv_monomial (by have := Finset.mem_range.mp hi; omega) hPdeg hPv,
      hPlow i (Finset.mem_range.mp hi), mul_zero, mul_zero]

/-- **The prize code is isodual for the fold character.**  At `k = n/2` on a
smooth domain of depth `v ≥ 1`, the convolution dual of `RS[F, μ_n, n/2]` is
`χ · RS[F, μ_n, n/2]` with `χ(x) = x^{n/2}` — the **fold character**.  Together
with `isodual_half` this is Law 3's "the fold is the duality", with its pairing
named: it is the group-canonical one, not the standard bilinear one. -/
theorem conv_isodual_half (hv : 1 ≤ D.v) :
    Proxigap.convDualCode D.invPt (Proxigap.RSCode F D.pts (D.n / 2))
      = Proxigap.twistCode (Proxigap.powChar (D.n / 2)) (Proxigap.RSCode F D.pts (D.n / 2)) := by
  have heven : 2 ∣ D.n := by
    rw [Smooth.n]; exact dvd_pow_self 2 (by omega)
  have hn2 : 2 ≤ D.n := by
    rw [Smooth.n]
    calc (2 : ℕ) = 2 ^ 1 := (pow_one 2).symm
      _ ≤ 2 ^ D.v := Nat.pow_le_pow_right (by norm_num) hv
  have h := D.conv_dual_RSCode (k := D.n / 2) (by omega) (by omega)
  rwa [show D.n - D.n / 2 = D.n / 2 by omega] at h

/-- **R28 — THE RATE-½ WEIGHT ENUMERATOR EQUALS ITS DUAL'S, VERBATIM.**

`isodual_half` says `RS[n/2]^⊥ = x · RS[n/2]`, and `twistCode_weight_stratum`
says a nowhere-zero twist is a Hamming isometry.  Together: for every weight `w`
the dual's weight-`w` stratum is the bijective image of the code's, so the two
weight enumerators are **equal term by term**.

The point R28 makes is what is *not* used: the code is **not** self-dual —
`isodual_half` is an equality only *after* the coordinate twist, and this module
computes elsewhere (`§4`) that the untwisted equality fails.  The MacWilliams
fixed-point property holds here for the **monomial** reason — the twist is a
weight-preserving bijection — not the metric one.  That is R28's collapse:
monomial isoduality is as good as self-duality for every weight-enumerator
statement, while being strictly weaker as a code equality. -/
theorem weightEnum_dual_eq_self (hv : 1 ≤ D.v) (w : ℕ) :
    {c ∈ Proxigap.dualCode (Proxigap.RSCode F D.pts (D.n / 2)) | hammingNorm c = w}
      = (fun c => fun x => Proxigap.coordChar x * c x) ''
          {c ∈ Proxigap.RSCode F D.pts (D.n / 2) | hammingNorm c = w} := by
  rw [D.isodual_half hv]
  exact Proxigap.twistCode_weight_stratum (fun x => D.ne_zero_of_mem x.2) _ w

end Smooth

/-! ## 6. The squeeze: metric wall meets algebraic wall -/

section Squeeze

variable {F : Type*} [Field F] [DecidableEq F] {L : Finset F}

omit [Field F] in
/-- Two words that each disagree with `f` in at most `t` places agree with each
other outside a set of size at most `2t` — the triangle inequality, counted. -/
theorem card_disagree_le {t : ℕ} {f c c' : ↥L → F}
    (h : (Finset.univ.filter fun x => c x ≠ f x).card ≤ t)
    (h' : (Finset.univ.filter fun x => c' x ≠ f x).card ≤ t) :
    (Finset.univ.filter fun x => c x ≠ c' x).card ≤ 2 * t := by
  classical
  have hsub : (Finset.univ.filter fun x => c x ≠ c' x)
      ⊆ (Finset.univ.filter fun x => c x ≠ f x)
        ∪ (Finset.univ.filter fun x => c' x ≠ f x) := by
    intro x hx
    have hne : c x ≠ c' x := (Finset.mem_filter.mp hx).2
    by_contra hcon
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and,
      not_or, not_not] at hcon
    exact hne (hcon.1.trans hcon.2.symm)
  calc (Finset.univ.filter fun x => c x ≠ c' x).card
      ≤ ((Finset.univ.filter fun x => c x ≠ f x)
          ∪ (Finset.univ.filter fun x => c' x ≠ f x)).card := Finset.card_le_card hsub
    _ ≤ _ := le_trans (Finset.card_union_le _ _) (by omega)

/-- Two distinct words whose difference is a polynomial of degree `≤ d` agree in
at most `d` places — root counting. -/
theorem card_agree_le_of_degree {d : ℕ} {c c' : ↥L → F} {Q : Polynomial F}
    (hQ : ∀ x : ↥L, c x - c' x = Q.eval (x : F))
    (hne : c ≠ c') (hdeg : Q.degree ≤ (d : WithBot ℕ)) :
    (Finset.univ.filter fun x : ↥L => c x = c' x).card ≤ d := by
  classical
  have hQ0 : Q ≠ 0 := by
    rintro rfl
    refine hne (funext fun x => ?_)
    have h := hQ x
    rw [Polynomial.eval_zero, sub_eq_zero] at h
    exact h
  by_contra hcon
  have hS : ((Finset.univ.filter fun x : ↥L => c x = c' x).image
      (fun x : ↥L => (x : F))).card = (Finset.univ.filter fun x : ↥L => c x = c' x).card :=
    Finset.card_image_of_injective _ (fun a b hab => Subtype.ext hab)
  refine hQ0 (eq_zero_of_eval_eq_zero_on (S := (Finset.univ.filter fun x : ↥L => c x = c' x).image
      (fun x : ↥L => (x : F))) ?_ ?_)
  · rw [hS]
    exact lt_of_le_of_lt hdeg (by exact_mod_cast Nat.lt_of_not_le hcon)
  · intro a ha
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp ha
    rw [← hQ x, (Finset.mem_filter.mp hx).2, sub_self]

/-- **THE SQUEEZE (metric half).**  If two distinct codewords each lie within
Hamming distance `m + 1` of a common word `f`, and their difference has degree
`≤ 2m − 1`, then `n ≤ 4m + 1`. -/
theorem squeeze_metric {m : ℕ} (hm : 0 < m) {f c c' : ↥L → F} {Q : Polynomial F}
    (hQ : ∀ x : ↥L, c x - c' x = Q.eval (x : F))
    (hne : c ≠ c') (hdeg : Q.degree ≤ ((2 * m - 1 : ℕ) : WithBot ℕ))
    (hc : (Finset.univ.filter fun x => c x ≠ f x).card ≤ m + 1)
    (hc' : (Finset.univ.filter fun x => c' x ≠ f x).card ≤ m + 1) :
    L.card ≤ 4 * m + 1 := by
  classical
  have hagree : (Finset.univ.filter fun x : ↥L => c x = c' x).card ≤ 2 * m - 1 :=
    card_agree_le_of_degree hQ hne hdeg
  have hdis : (Finset.univ.filter fun x : ↥L => c x ≠ c' x).card ≤ 2 * (m + 1) :=
    card_disagree_le hc hc'
  have hsplit : (Finset.univ.filter fun x : ↥L => c x = c' x).card
      + (Finset.univ.filter fun x : ↥L => c x ≠ c' x).card = L.card := by
    rw [Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset ↥L))
        (fun x : ↥L => c x = c' x), Finset.card_univ, Fintype.card_coe]
  omega

/-- **THE SQUEEZE.**  The metric wall `n ≤ 4m + 1` and the algebraic wall
`4m ≤ n` (which is `deg(c − c') = 2m − 1 ≤ k − 1 = n/2 − 1`) leave exactly one
integer when `4 ∣ n`: the rung-2 family's coset size is **forced** to be `n/4`.
-/
theorem squeeze_m_eq {n m : ℕ} (hn : 4 ∣ n) (hmetric : n ≤ 4 * m + 1)
    (halg : 4 * m ≤ n) : 4 * m = n := by
  obtain ⟨c, rfl⟩ := hn
  omega

/-- **THE SQUEEZE, packaged for Reed–Solomon.**  Two distinct codewords of
`RS[F, L, 2m]` within Hamming distance `m + 1` of a common word `f`, on a block
length divisible by `4` that is at least `4m` (the algebraic wall
`deg(c − c') ≤ 2m − 1 ≤ k − 1`), force `|L| = 4m` exactly.

This is why the rung-2 family's coset size is `n/4`: the metric wall and the
algebraic wall meet at one lattice point.  Note only **two** of the three family
codewords are used — the third is what makes the configuration a *violation*,
not what pins `m`. -/
theorem squeeze_rs {m : ℕ} (hm : 0 < m) (h4 : 4 ∣ L.card) (halg : 4 * m ≤ L.card)
    {f c c' : ↥L → F} (hc : c ∈ Proxigap.RSCode F L (2 * m))
    (hc' : c' ∈ Proxigap.RSCode F L (2 * m)) (hne : c ≠ c')
    (hdc : (Finset.univ.filter fun x => c x ≠ f x).card ≤ m + 1)
    (hdc' : (Finset.univ.filter fun x => c' x ≠ f x).card ≤ m + 1) :
    4 * m = L.card := by
  obtain ⟨p, hp, hpc⟩ := hc
  obtain ⟨p', hp', hpc'⟩ := hc'
  have hQ : ∀ x : ↥L, c x - c' x = (p - p').eval (x : F) := by
    intro x; rw [Polynomial.eval_sub, ← hpc x, ← hpc' x]
  have hQ0 : p - p' ≠ 0 := by
    intro h
    refine hne (funext fun x => ?_)
    have hx := hQ x
    rw [h, Polynomial.eval_zero, sub_eq_zero] at hx
    exact hx
  have hdeg : (p - p').degree ≤ ((2 * m - 1 : ℕ) : WithBot ℕ) := by
    refine le_trans Polynomial.degree_le_natDegree ?_
    have : (p - p').natDegree < 2 * m :=
      (Polynomial.natDegree_lt_iff_degree_lt hQ0).mpr
        (lt_of_le_of_lt (Polynomial.degree_sub_le _ _) (max_lt hp hp'))
    exact_mod_cast Nat.le_sub_one_of_lt this
  exact squeeze_m_eq h4 (squeeze_metric hm hQ hne hdeg hdc hdc') halg

end Squeeze

/-! ## 7. The participation-ratio pin -/

section Participation

variable {F : Type*} [Field F] [DecidableEq F] {L : Finset F}

/-- Two distinct codewords of `RS[F, L, k]` agree in at most `k − 1` positions. -/
theorem card_agree_le_of_mem_rs {k : ℕ} {c c' : ↥L → F}
    (hc : c ∈ Proxigap.RSCode F L k) (hc' : c' ∈ Proxigap.RSCode F L k) (hne : c ≠ c') :
    (Finset.univ.filter fun x : ↥L => c x = c' x).card ≤ k - 1 := by
  obtain ⟨p, hp, hpc⟩ := hc
  obtain ⟨p', hp', hpc'⟩ := hc'
  have hQ : ∀ x : ↥L, c x - c' x = (p - p').eval (x : F) := by
    intro x; rw [Polynomial.eval_sub, ← hpc x, ← hpc' x]
  have hQ0 : p - p' ≠ 0 := by
    intro h
    refine hne (funext fun x => ?_)
    have hx := hQ x
    rw [h, Polynomial.eval_zero, sub_eq_zero] at hx
    exact hx
  refine card_agree_le_of_degree hQ hne ?_
  refine le_trans Polynomial.degree_le_natDegree ?_
  have hlt : (p - p').natDegree < k :=
    (Polynomial.natDegree_lt_iff_degree_lt hQ0).mpr
      (lt_of_le_of_lt (Polynomial.degree_sub_le _ _) (max_lt hp hp'))
  exact_mod_cast Nat.le_sub_one_of_lt hlt

/-- **THE PARTICIPATION-RATIO PIN.**  Let `Λ` be a list of codewords of
`RS[F, L, k]` carrying a probability weighting `μ`.  The position-averaged
two-replica overlap is pinned by the pair bound `κ = k − 1` and by the
**participation ratio** `Y = Σ_c μ(c)²` alone:

```text
        E_x Q_x  ≤  ρ + (1 − ρ)·Y ,        ρ = (k − 1)/|L| ,
```

where `Q_x = Σ_{c,c'} μ(c)μ(c')·[c(x) = c'(x)]`.  (Equivalently
`Y + (1 − Y)·ρ` — the expression is symmetric in `ρ ↔ Y`.)  The whole content is
the diagonal/off-diagonal split: the diagonal contributes `Y` at agreement `1`,
and every off-diagonal pair is capped at `ρ` by `card_agree_le_of_mem_rs`.  In
particular a list with no dominant codeword (`Y → 0`) has overlap `≤ ρ`, and the
overlap can only approach `1` by concentrating the weight. -/
theorem overlap_le_participation {k : ℕ} (hk : 1 ≤ k) (hkn : k ≤ L.card) (hL : 0 < L.card)
    {Λ : Finset (↥L → F)} (hΛ : ∀ c ∈ Λ, c ∈ Proxigap.RSCode F L k)
    {μ : (↥L → F) → ℚ} (hμ0 : ∀ c, 0 ≤ μ c) (hμ1 : ∑ c ∈ Λ, μ c = 1) :
    (∑ x : ↥L, ∑ c ∈ Λ, ∑ c' ∈ Λ, (if c x = c' x then μ c * μ c' else 0))
        / (L.card : ℚ)
      ≤ ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)
        + (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) * ∑ c ∈ Λ, (μ c) ^ 2 := by
  classical
  set n : ℚ := (L.card : ℚ) with hn
  set κ : ℚ := ((k - 1 : ℕ) : ℚ) with hκ
  set Y : ℚ := ∑ c ∈ Λ, (μ c) ^ 2 with hY
  have hn0 : (0 : ℚ) < n := by rw [hn]; exact_mod_cast hL
  have hκn : κ ≤ n := by
    rw [hκ, hn]; exact_mod_cast (by omega : k - 1 ≤ L.card)
  -- reorganize the triple sum by pairs
  have hswap : (∑ x : ↥L, ∑ c ∈ Λ, ∑ c' ∈ Λ, (if c x = c' x then μ c * μ c' else 0))
      = ∑ c ∈ Λ, ∑ c' ∈ Λ,
          (μ c * μ c') * ((Finset.univ.filter fun x : ↥L => c x = c' x).card : ℚ) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun c' _ => ?_
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    ring
  -- termwise: diagonal is exact, off-diagonal is capped by `κ`
  have hterm : ∀ c ∈ Λ, ∀ c' ∈ Λ,
      (μ c * μ c') * ((Finset.univ.filter fun x : ↥L => c x = c' x).card : ℚ)
        ≤ (μ c * μ c') * κ + (if c = c' then (μ c) ^ 2 * (n - κ) else 0) := by
    intro c hc c' hc'
    by_cases hcc : c = c'
    · subst hcc
      have hall : (Finset.univ.filter fun x : ↥L => c x = c x) = Finset.univ := by simp
      rw [if_pos rfl, hall, Finset.card_univ, Fintype.card_coe, ← hn]
      exact le_of_eq (by ring)
    · rw [if_neg hcc, add_zero]
      have hagr : ((Finset.univ.filter fun x : ↥L => c x = c' x).card : ℚ) ≤ κ := by
        rw [hκ]
        exact_mod_cast card_agree_le_of_mem_rs (hΛ c hc) (hΛ c' hc') hcc
      exact mul_le_mul_of_nonneg_left hagr (mul_nonneg (hμ0 c) (hμ0 c'))
  -- evaluate the majorant
  have hdouble : ∑ c ∈ Λ, ∑ c' ∈ Λ, μ c * μ c' = 1 := by
    rw [← Finset.sum_mul_sum, hμ1]; ring
  have hmaj : ∑ c ∈ Λ, ∑ c' ∈ Λ,
      ((μ c * μ c') * κ + (if c = c' then (μ c) ^ 2 * (n - κ) else 0)) = κ + (n - κ) * Y := by
    have hsplit : ∀ c ∈ Λ, ∑ c' ∈ Λ,
        ((μ c * μ c') * κ + (if c = c' then (μ c) ^ 2 * (n - κ) else 0))
          = (∑ c' ∈ Λ, (μ c * μ c') * κ) + (μ c) ^ 2 * (n - κ) := by
      intro c hc
      rw [Finset.sum_add_distrib, Finset.sum_ite_eq Λ c (fun _ => (μ c) ^ 2 * (n - κ)),
        if_pos hc]
    rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
    have hfac : (∑ c ∈ Λ, ∑ c' ∈ Λ, (μ c * μ c') * κ)
        = (∑ c ∈ Λ, ∑ c' ∈ Λ, μ c * μ c') * κ := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun c _ => (Finset.sum_mul _ _ _).symm
    have h1 : ∑ c ∈ Λ, ∑ c' ∈ Λ, (μ c * μ c') * κ = κ := by
      rw [hfac, hdouble, one_mul]
    rw [h1, ← Finset.sum_mul, ← hY, mul_comm Y]
  -- assemble
  rw [hswap, div_le_iff₀ hn0]
  have hgoal : (κ / n + (1 - κ / n) * Y) * n = κ + (n - κ) * Y := by
    field_simp
  rw [hgoal, ← hmaj]
  exact Finset.sum_le_sum fun c hc => Finset.sum_le_sum fun c' hc' => hterm c hc c' hc'

end Participation

/-! ## 8. The sliver: the prize budget shortfall, to the bit -/

section Sliver

/-- **Wallis, upper half.**  `(2n+1)·C(2n,n)² ≤ 16^n`, i.e. `C(2n,n) ≤ 4^n/√(2n+1)`.
Proved by induction from `Nat.succ_mul_centralBinom_succ`; the step is
`4(2n+3)(2n+1) ≤ 16(n+1)²`, which holds with slack exactly `4`. -/
theorem centralBinom_sq_le : ∀ n : ℕ, (2 * n + 1) * (Nat.centralBinom n) ^ 2 ≤ 16 ^ n
  | 0 => by norm_num [Nat.centralBinom]
  | (n + 1) => by
    have IH := centralBinom_sq_le n
    have hrec := Nat.succ_mul_centralBinom_succ n
    have key : ((n + 1) ^ 2) * ((2 * (n + 1) + 1) * (Nat.centralBinom (n + 1)) ^ 2)
        ≤ ((n + 1) ^ 2) * 16 ^ (n + 1) := by
      have e1 : ((n + 1) ^ 2) * ((2 * (n + 1) + 1) * (Nat.centralBinom (n + 1)) ^ 2)
          = (2 * n + 3) * ((n + 1) * Nat.centralBinom (n + 1)) ^ 2 := by ring
      rw [e1, hrec]
      calc (2 * n + 3) * (2 * (2 * n + 1) * Nat.centralBinom n) ^ 2
          = (4 * (2 * n + 3) * (2 * n + 1)) * ((2 * n + 1) * (Nat.centralBinom n) ^ 2) := by
            ring
        _ ≤ (4 * (2 * n + 3) * (2 * n + 1)) * 16 ^ n := Nat.mul_le_mul_left _ IH
        _ ≤ ((n + 1) ^ 2 * 16) * 16 ^ n := by
            refine Nat.mul_le_mul_right _ ?_
            nlinarith
        _ = ((n + 1) ^ 2) * 16 ^ (n + 1) := by ring
    exact Nat.le_of_mul_le_mul_left key (by positivity)

/-- **Wallis, lower half, sharpened.**  `5·16^n ≤ 4(4n+1)·C(2n,n)²` for `n ≥ 1`,
i.e. `C(2n,n) ≥ (√5/2)·4^n/√(4n+1)`.  The unsharpened `16^n ≤ (4n+1)·C(2n,n)²`
is the best of the family `(an+b)`, and it is **0.003 bits too weak** to place
`C(127,64)` above `2^123`; the factor `5/4` is the `n = 1` slack of the same
induction, and it is exactly enough. -/
theorem five_mul_le_centralBinom_sq {n : ℕ} (hn : 1 ≤ n) :
    5 * 16 ^ n ≤ 4 * (4 * n + 1) * (Nat.centralBinom n) ^ 2 := by
  induction n, hn using Nat.le_induction with
  | base => norm_num [Nat.centralBinom]
  | succ n hn IH =>
    have hrec := Nat.succ_mul_centralBinom_succ n
    have key : ((4 * n + 1) * (n + 1) ^ 2) * (5 * 16 ^ (n + 1))
        ≤ ((4 * n + 1) * (n + 1) ^ 2)
            * (4 * (4 * (n + 1) + 1) * (Nat.centralBinom (n + 1)) ^ 2) := by
      have e1 : ((4 * n + 1) * (n + 1) ^ 2)
            * (4 * (4 * (n + 1) + 1) * (Nat.centralBinom (n + 1)) ^ 2)
          = (4 * (4 * n + 5) * (4 * n + 1)) * ((n + 1) * Nat.centralBinom (n + 1)) ^ 2 := by
        ring
      rw [e1, hrec]
      calc ((4 * n + 1) * (n + 1) ^ 2) * (5 * 16 ^ (n + 1))
          = (80 * (4 * n + 1) * (n + 1) ^ 2) * 16 ^ n := by ring
        _ ≤ (20 * (4 * n + 5) * (2 * n + 1) ^ 2) * 16 ^ n := by
            refine Nat.mul_le_mul_right _ ?_
            nlinarith
        _ = (4 * (4 * n + 5) * (2 * n + 1) ^ 2) * (5 * 16 ^ n) := by ring
        _ ≤ (4 * (4 * n + 5) * (2 * n + 1) ^ 2)
              * (4 * (4 * n + 1) * (Nat.centralBinom n) ^ 2) := Nat.mul_le_mul_left _ IH
        _ = (4 * (4 * n + 5) * (4 * n + 1))
              * (2 * (2 * n + 1) * Nat.centralBinom n) ^ 2 := by ring
    exact Nat.le_of_mul_le_mul_left key (by positivity)

/-- `C(128,64) = 2·C(127,64)`: Pascal plus the symmetry `C(127,63) = C(127,64)`. -/
theorem centralBinom_sixtyFour : Nat.centralBinom 64 = 2 * Nat.choose 127 64 := by
  have hmul : (2 * 64 : ℕ) = 128 := by norm_num
  have h1 : Nat.centralBinom 64 = Nat.choose 128 64 := by rw [Nat.centralBinom, hmul]
  have h2 : Nat.choose 128 64 = Nat.choose 127 63 + Nat.choose 127 64 := by
    rw [show (128 : ℕ) = 127 + 1 from rfl, show (64 : ℕ) = 63 + 1 from rfl]
    exact Nat.choose_succ_succ' 127 63
  have h3 : Nat.choose 127 63 = Nat.choose 127 64 := by
    have h := Nat.choose_symm (n := 127) (k := 64) (by norm_num)
    norm_num at h
    exact h
  omega

/-- **The sliver, lower end.**  `2^123 < C(127,64)`, without evaluating the
39-digit numeral. -/
theorem two_pow_123_lt_choose : 2 ^ 123 < Nat.choose 127 64 := by
  rcases Nat.lt_or_ge (2 ^ 123) (Nat.choose 127 64) with h | h
  · exact h
  · exfalso
    have hlow := five_mul_le_centralBinom_sq (n := 64) (by norm_num)
    rw [centralBinom_sixtyFour] at hlow
    have hsq : (Nat.choose 127 64) ^ 2 ≤ (2 ^ 123) ^ 2 := Nat.pow_le_pow_left h 2
    have h1 : 4 * (4 * 64 + 1) * (2 * Nat.choose 127 64) ^ 2 ≤ 4112 * 2 ^ 246 := by
      calc 4 * (4 * 64 + 1) * (2 * Nat.choose 127 64) ^ 2
          = 4112 * (Nat.choose 127 64) ^ 2 := by ring
        _ ≤ 4112 * (2 ^ 123) ^ 2 := Nat.mul_le_mul_left _ hsq
        _ = 4112 * 2 ^ 246 := by norm_num
    have h2 : (4112 : ℕ) * 2 ^ 246 < 5 * 16 ^ 64 := by norm_num
    omega

/-- **The sliver, upper end.**  `C(127,64) < 2^124`. -/
theorem choose_lt_two_pow_124 : Nat.choose 127 64 < 2 ^ 124 := by
  rcases Nat.lt_or_ge (Nat.choose 127 64) (2 ^ 124) with h | h
  · exact h
  · exfalso
    have hup := centralBinom_sq_le 64
    rw [centralBinom_sixtyFour] at hup
    have hsq : (2 ^ 124) ^ 2 ≤ (Nat.choose 127 64) ^ 2 := Nat.pow_le_pow_left h 2
    have h1 : (516 : ℕ) * 2 ^ 248 ≤ (2 * 64 + 1) * (2 * Nat.choose 127 64) ^ 2 := by
      calc (516 : ℕ) * 2 ^ 248 = 516 * (2 ^ 124) ^ 2 := by norm_num
        _ ≤ 516 * (Nat.choose 127 64) ^ 2 := Nat.mul_le_mul_left _ hsq
        _ = (2 * 64 + 1) * (2 * Nat.choose 127 64) ^ 2 := by ring
    have h2 : (16 : ℕ) ^ 64 < 516 * 2 ^ 248 := by norm_num
    omega

/-- **THE 4.83-BIT SLIVER, PINNED TO ITS BIT.**  The coset family's count at the
prize grid is `C(127,64)`, and the rung-128 budget is `2^128`; the shortfall

```text
        2^4 · C(127,64)  <  2^128  <  2^5 · C(127,64)
```

is strictly between **4 and 5 bits** — the first kernel-checked appearance of the
Stirling sliver.  Its true value is `128 − log₂ C(127,64) = 4.83…`; the `4.83`
itself is `log₂ √(π·64/2)`-shaped, i.e. the Gaussian/local-CLT prefactor, which
is why no exponent-blind tool sees it. -/
theorem sliver_between_four_and_five_bits :
    2 ^ 4 * Nat.choose 127 64 < 2 ^ 128 ∧ (2 : ℕ) ^ 128 < 2 ^ 5 * Nat.choose 127 64 := by
  constructor
  · calc 2 ^ 4 * Nat.choose 127 64 < 2 ^ 4 * 2 ^ 124 :=
        mul_lt_mul_of_pos_left choose_lt_two_pow_124 (by norm_num)
      _ = 2 ^ 128 := by norm_num
  · calc (2 : ℕ) ^ 128 = 2 ^ 5 * 2 ^ 123 := by norm_num
      _ < 2 ^ 5 * Nat.choose 127 64 :=
        mul_lt_mul_of_pos_left two_pow_123_lt_choose (by norm_num)

end Sliver

/-! ## 9. The Fourier operator has order 4 -/

section DFT

variable {F : Type*} [Field F] [DecidableEq F] (D : Smooth F)

namespace Smooth

/-- The domain, summed as an exponent range: `Σ_{j<n} g^{jr} = Σ_{x ∈ μ_n} x^r`. -/
theorem sum_range_pow_mul (r : ℕ) :
    ∑ j ∈ Finset.range D.n, D.g ^ (j * r) = psum D.pts r := by
  rw [psum, Smooth.pts, Finset.sum_image fun a ha b hb h => D.injOn_pow ha hb h]
  exact Finset.sum_congr rfl fun j _ => by rw [← pow_mul]

/-- Reflection `l ↦ −l` on the index group `ℤ/n`. -/
def refl (l : ℕ) : ℕ := (D.n - l) % D.n

omit [DecidableEq F] in
theorem refl_lt {l : ℕ} : D.refl l < D.n := Nat.mod_lt _ D.n_pos

omit [DecidableEq F] in
@[simp] theorem refl_zero : D.refl 0 = 0 := by simp [Smooth.refl]

omit [DecidableEq F] in
theorem refl_of_pos {l : ℕ} (hlp : 0 < l) (hl : l < D.n) : D.refl l = D.n - l := by
  rw [Smooth.refl, Nat.mod_eq_of_lt (by omega)]

omit [DecidableEq F] in
theorem n_dvd_refl_add {l : ℕ} (hl : l < D.n) : D.n ∣ D.refl l + l := by
  rcases Nat.eq_zero_or_pos l with rfl | hlp
  · simp
  · rw [D.refl_of_pos hlp hl]; exact ⟨1, by omega⟩

omit [DecidableEq F] in
theorem refl_refl {l : ℕ} (hl : l < D.n) : D.refl (D.refl l) = l := by
  rcases Nat.eq_zero_or_pos l with rfl | hlp
  · simp
  · rw [D.refl_of_pos hlp hl, D.refl_of_pos (by omega) (by omega)]
    omega

/-- The **discrete Fourier transform** on coefficient vectors, `(Fc)_j = Σ_{i<n} c_i g^{ij}`.
Only the entries `c_i` with `i < n` are read, so this is the DFT of `ℤ/n`. -/
noncomputable def dft (c : ℕ → F) : ℕ → F :=
  fun j => ∑ i ∈ Finset.range D.n, c i * D.g ^ (i * j)

/-- **`F² = n · (reflection)`.**  The whole content is the geometric-sum identity
`Σ_{j<n} g^{j(i+l)} = n·[n ∣ i+l]`, i.e. `psum_pts_of_dvd`/`psum_pts_of_not_dvd`. -/
theorem dft_dft (c : ℕ → F) {l : ℕ} (hl : l < D.n) :
    D.dft (D.dft c) l = (D.n : F) * c (D.refl l) := by
  have step : ∀ j ∈ Finset.range D.n, D.dft c j * D.g ^ (j * l)
      = ∑ i ∈ Finset.range D.n, c i * D.g ^ (j * (i + l)) := by
    intro j _
    rw [Smooth.dft, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [mul_assoc, ← pow_add]
    congr 2
    ring
  have inner : ∀ i : ℕ, ∑ j ∈ Finset.range D.n, c i * D.g ^ (j * (i + l))
      = c i * psum D.pts (i + l) := fun i => by
    rw [← Finset.mul_sum, D.sum_range_pow_mul]
  rw [Smooth.dft, Finset.sum_congr rfl step, Finset.sum_comm,
    Finset.sum_congr rfl fun i _ => inner i, Finset.sum_eq_single (D.refl l)]
  · rw [D.psum_pts_of_dvd (D.n_dvd_refl_add hl)]; ring
  · intro i hi hne
    have hin : i < D.n := Finset.mem_range.mp hi
    have hnd : ¬ D.n ∣ (i + l) := by
      rintro ⟨d, hd⟩
      rcases d with _ | _ | d
      · have hl0 : l = 0 := by omega
        subst hl0
        exact hne (by simp; omega)
      · refine hne ?_
        rw [D.refl_of_pos (by omega) hl]
        omega
      · have h2 : D.n * 2 ≤ D.n * (d + 1 + 1) := Nat.mul_le_mul_left _ (by omega)
        omega
    rw [D.psum_pts_of_not_dvd hnd, mul_zero]
  · intro hnm; exact absurd (Finset.mem_range.mpr D.refl_lt) hnm

/-- **`F⁴ = n²·id`.**  The Fourier operator on `ℤ/n` has order 4 up to the scale
`n²`; its eigenvalues lie in `√n · μ_4`.  This is the "why 4" behind the rung-2
family's four cosets: the self-dual point of the transform is a `μ_4`-torsor, and
the family is labelled by exactly that `μ_4` (`DEEP.md` Layer (b)). -/
theorem dft_iterate_four (c : ℕ → F) {l : ℕ} (hl : l < D.n) :
    D.dft (D.dft (D.dft (D.dft c))) l = (D.n : F) ^ 2 * c l := by
  rw [D.dft_dft _ hl, D.dft_dft _ (D.refl_lt (l := l)), D.refl_refl hl]
  ring

/-! ### The comb is DFT-self-dual -/

omit [DecidableEq F] in
/-- The geometric sum over a primitive `m`-th root: `Σ_{t<m} ζ^{tr} = m·[m ∣ r]`.
This is `psum_pts_of_dvd`/`psum_pts_of_not_dvd` for the subgroup `μ_m`, proved
directly so that no auxiliary `Smooth` structure has to be built. -/
theorem geom_sum_primitiveRoot {ζ : F} {m : ℕ} (hζ : IsPrimitiveRoot ζ m) (r : ℕ) :
    ∑ t ∈ Finset.range m, ζ ^ (t * r) = if m ∣ r then (m : F) else 0 := by
  have hpow : ∀ t : ℕ, ζ ^ (t * r) = (ζ ^ r) ^ t := fun t => by
    rw [← pow_mul, Nat.mul_comm]
  rw [Finset.sum_congr rfl fun t _ => hpow t]
  by_cases hdvd : m ∣ r
  · rw [if_pos hdvd, (hζ.pow_eq_one_iff_dvd r).mpr hdvd, Finset.sum_congr rfl
      (fun t _ => one_pow t), Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one]
  · rw [if_neg hdvd]
    have hne : ζ ^ r - 1 ≠ 0 := by
      rw [sub_ne_zero]
      exact fun h => hdvd ((hζ.pow_eq_one_iff_dvd r).mp h)
    have hgs := geom_sum_mul (ζ ^ r) m
    have hzero : (ζ ^ r) ^ m - 1 = 0 := by
      rw [← pow_mul, Nat.mul_comm, pow_mul, hζ.pow_eq_one, one_pow, sub_self]
    rw [hzero] at hgs
    exact (mul_eq_zero.mp hgs).resolve_right hne

/-- The **comb of `μ_m`**, as a coefficient function: the indicator of the
exponent set `{i : (n/m) ∣ i}` of the subgroup `μ_m ≤ μ_n`.  Its support inside
`range n` has exactly `m` elements. -/
def combExp (m : ℕ) : ℕ → F := fun i => if D.blockCount m ∣ i then 1 else 0

omit [DecidableEq F] in
/-- The exponent support of the `μ_m`-comb is the arithmetic progression
`{(n/m)·t : t < m}`. -/
theorem comb_support {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) :
    ((Finset.range D.n).filter fun i => D.blockCount m ∣ i)
      = (Finset.range m).image fun t => D.blockCount m * t := by
  have hB0 : 0 < D.blockCount m := D.blockCount_pos hm hm0
  have hBm : D.blockCount m * m = D.n := D.blockCount_mul hm
  ext i
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
  constructor
  · rintro ⟨hin, c, rfl⟩
    refine ⟨c, ?_, rfl⟩
    by_contra hcon
    have h1 : D.blockCount m * m ≤ D.blockCount m * c := Nat.mul_le_mul_left _ (by omega)
    omega
  · rintro ⟨t, ht, rfl⟩
    refine ⟨?_, ⟨t, rfl⟩⟩
    have h1 : D.blockCount m * (t + 1) ≤ D.blockCount m * m := Nat.mul_le_mul_left _ ht
    rw [Nat.mul_succ] at h1
    omega

omit [DecidableEq F] in
/-- **COMB SELF-DUALITY (finite Poisson summation).**  The DFT of the `μ_m`-comb
is the `μ_{n/m}`-comb, scaled by `m`:

```text
        (F 1_{μ_m})(l)  =  m · [m ∣ l] .
```

The condition `m ∣ l` is precisely membership in the **annihilator** of `μ_m`,
i.e. the exponent set of `μ_{n/m}`.  Everything is the geometric sum over the
subgroup. -/
theorem dft_combExp {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) (l : ℕ) :
    D.dft (D.combExp m) l = if m ∣ l then (m : F) else 0 := by
  have hrw : D.dft (D.combExp m) l
      = ∑ i ∈ (Finset.range D.n).filter fun i => D.blockCount m ∣ i, D.g ^ (i * l) := by
    rw [Smooth.dft, Finset.sum_filter]
    exact Finset.sum_congr rfl fun i _ => by simp [Smooth.combExp]
  rw [hrw, D.comb_support hm hm0, Finset.sum_image]
  · rw [← geom_sum_primitiveRoot (D.blockGen_isPrimitiveRoot hm hm0) l]
    exact Finset.sum_congr rfl fun t _ => by rw [← pow_mul]; ring_nf
  · intro a _ b _ hab
    exact Nat.eq_of_mul_eq_mul_left (D.blockCount_pos hm hm0) hab

omit [DecidableEq F] in
/-- **The comb family is closed under the DFT, with `m ↔ n/m`** — the
annihilator involution of the divisor lattice.  This is the machine-checked form
of "the crystal is the DFT-self-dual family", and the discrete twin of the
Fourier self-duality of the Gaussian. -/
theorem dft_combExp_eq {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) :
    D.dft (D.combExp m) = fun l => (m : F) * D.combExp (D.blockCount m) l := by
  have hBB : D.blockCount (D.blockCount m) = m := by
    rw [Smooth.blockCount, Smooth.blockCount, Nat.div_div_self hm D.n_ne_zero]
  funext l
  rw [D.dft_combExp hm hm0, Smooth.combExp, hBB]
  by_cases h : m ∣ l <;> simp [h]

/-- The **coset comb**: the indicator of the exponent set of the coset
`g^s · μ_m`, i.e. `{i : i ≡ s mod (n/m)}`. -/
def combCoset (m s : ℕ) : ℕ → F :=
  fun i => if i % D.blockCount m = s % D.blockCount m then 1 else 0

omit [DecidableEq F] in
theorem combCoset_support {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) (s : ℕ) :
    ((Finset.range D.n).filter fun i => i % D.blockCount m = s % D.blockCount m)
      = (Finset.range m).image fun t => s % D.blockCount m + D.blockCount m * t := by
  have hB0 : 0 < D.blockCount m := D.blockCount_pos hm hm0
  have hBm : D.blockCount m * m = D.n := D.blockCount_mul hm
  have hs : s % D.blockCount m < D.blockCount m := Nat.mod_lt _ hB0
  ext i
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
  constructor
  · rintro ⟨hin, hmod⟩
    have hdm : D.blockCount m * (i / D.blockCount m) + i % D.blockCount m = i :=
      Nat.div_add_mod i (D.blockCount m)
    refine ⟨i / D.blockCount m, ?_, ?_⟩
    · by_contra hcon
      have h1 : D.blockCount m * m ≤ D.blockCount m * (i / D.blockCount m) :=
        Nat.mul_le_mul_left _ (by omega)
      omega
    · omega
  · rintro ⟨t, ht, rfl⟩
    have h1 : D.blockCount m * (t + 1) ≤ D.blockCount m * m := Nat.mul_le_mul_left _ ht
    rw [Nat.mul_succ] at h1
    refine ⟨by omega, ?_⟩
    rw [Nat.add_mul_mod_self_left, Nat.mod_mod_of_dvd _ dvd_rfl]

omit [DecidableEq F] in
/-- **The coset comb transforms with a phase.**  Translating the comb by `g^s`
multiplies its transform by the character `g^{sl}`; off the annihilator it is
still zero.  (On the annihilator `m ∣ l` the phase `g^{sl}` is well defined
independently of the representative, since `g^{(n/m)l} = 1` there.) -/
theorem dft_combCoset {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) (s l : ℕ) :
    D.dft (D.combCoset m s) l = if m ∣ l then D.g ^ (s * l) * (m : F) else 0 := by
  have hB0 : 0 < D.blockCount m := D.blockCount_pos hm hm0
  have hrw : D.dft (D.combCoset m s) l
      = ∑ i ∈ (Finset.range D.n).filter
          (fun i => i % D.blockCount m = s % D.blockCount m), D.g ^ (i * l) := by
    rw [Smooth.dft, Finset.sum_filter]
    exact Finset.sum_congr rfl fun i _ => by simp [Smooth.combCoset]
  rw [hrw, D.combCoset_support hm hm0 s, Finset.sum_image]
  · have hsplit : ∀ t ∈ Finset.range m,
        D.g ^ ((s % D.blockCount m + D.blockCount m * t) * l)
          = D.g ^ ((s % D.blockCount m) * l) * (D.g ^ D.blockCount m) ^ (t * l) := by
      intro t _
      rw [← pow_mul, ← pow_add]
      congr 1
      ring
    rw [Finset.sum_congr rfl hsplit, ← Finset.mul_sum,
      geom_sum_primitiveRoot (D.blockGen_isPrimitiveRoot hm hm0) l]
    by_cases hdvd : m ∣ l
    · -- the phase does not see the representative: `g^{(n/m)·l} = 1` when `m ∣ l`
      have hone : (D.g ^ D.blockCount m) ^ l = 1 :=
        (D.blockGen_isPrimitiveRoot hm hm0).pow_eq_one_iff_dvd l |>.mpr hdvd
      have hdec : s * l
          = D.blockCount m * l * (s / D.blockCount m) + s % D.blockCount m * l := by
        conv_lhs => rw [← Nat.div_add_mod s (D.blockCount m)]
        ring
      have h1 : D.g ^ (D.blockCount m * l * (s / D.blockCount m)) = 1 := by
        rw [pow_mul, pow_mul, hone, one_pow]
      have hphase : D.g ^ (s * l) = D.g ^ (s % D.blockCount m * l) := by
        rw [hdec, pow_add, h1, one_mul]
      rw [if_pos hdvd, if_pos hdvd, hphase]
    · rw [if_neg hdvd, if_neg hdvd, mul_zero]
  · intro a _ b _ hab
    simp only [Nat.add_right_inj] at hab
    exact Nat.eq_of_mul_eq_mul_left hB0 hab

/-! ### Support arithmetic: the combs saturate `|supp u|·|supp û| = n` -/

omit [DecidableEq F] in
theorem card_comb_support {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) :
    ((Finset.range D.n).filter fun i => D.blockCount m ∣ i).card = m := by
  rw [D.comb_support hm hm0, Finset.card_image_of_injective _ ?_, Finset.card_range]
  intro a b hab
  exact Nat.eq_of_mul_eq_mul_left (D.blockCount_pos hm hm0) hab

omit [DecidableEq F] in
/-- **The comb saturates the Donoho–Stark product.**  The `μ_m`-comb has `m`
nonzero coefficients and its transform has `n/m`; the product is exactly `n`. -/
theorem comb_support_product {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) :
    ((Finset.range D.n).filter fun i => D.blockCount m ∣ i).card
        * ((Finset.range D.n).filter fun l => m ∣ l).card = D.n := by
  have hBdvd : D.blockCount m ∣ D.n := ⟨m, (D.blockCount_mul hm).symm⟩
  have hB0 : 0 < D.blockCount m := D.blockCount_pos hm hm0
  have hBB : D.blockCount (D.blockCount m) = m := by
    rw [Smooth.blockCount, Smooth.blockCount, Nat.div_div_self hm D.n_ne_zero]
  have h2 : ((Finset.range D.n).filter fun l => m ∣ l).card = D.blockCount m := by
    have := D.card_comb_support hBdvd hB0
    rwa [hBB] at this
  rw [D.card_comb_support hm hm0, h2, Nat.mul_comm]
  exact D.blockCount_mul hm

end Smooth

end DFT

end Proxigap.Domain
