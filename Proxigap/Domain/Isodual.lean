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

end Smooth

/-! ## 5. The squeeze: metric wall meets algebraic wall -/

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

end Proxigap.Domain
