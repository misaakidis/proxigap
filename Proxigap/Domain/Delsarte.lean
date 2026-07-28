/-
# Proxigap.Domain.Delsarte — the test-function bound, without characters, and its floor

The linear-programming (Delsarte) method bounds a list by a **test function**:
find `g : F^n → ℚ` with

```text
        g ≥ 1 on the ball of radius r ,      ĝ ≥ 0 ,
```

and then `|Λ(C, r/n, f)| ≤ Σ_{u ∈ f+C} g(u)`, which Poisson summation turns into
something independent of `f` because the positive `ĝ` kills the phases.

## No characters are needed

The positivity condition `ĝ ≥ 0` is *automatic* for an **autocorrelation**

```text
        g(u)  =  (h ⋆ h̃)(u)  =  Σ_x h(x)·h(x + u) ,        ĝ = |ĥ|² ,
```

and for that class the whole argument can be run without ever mentioning a
character.  Writing `H` for the periodization `H(x) = Σ_{c∈C} h(x + c)`, two
elementary steps replace Poisson summation entirely:

```text
   (Fubini)          Σ_x H(x)·H(x+f)  =  |C| · Σ_{e ∈ C} g(f + e)
   (Cauchy–Schwarz)  Σ_x H(x)·H(x+f)  ≤  Σ_x H(x)²  =  |C| · Σ_{e ∈ C} g(e)
```

— the second because `Σ_x (H(x) − H(x+f))² ≥ 0` and `x ↦ x+f` is a bijection.
Dividing by `|C|` gives the bound, uniformly in `f`:

```text
        max_f |Λ(C, r/n, f)|   ≤   Σ_{e ∈ C} g(e) .            (delsarte_le)
```

Everything is a finite sum of rationals.  No `AddChar`, no Poisson summation, no
Krawtchouk polynomials — the positivity that those are usually needed for is
built into the shape of `g`.

## Attribution and scope

None of the mechanism is new.  Delsarte's method [Del73] is standardly posed over
the cone of **positive semidefinite** functions, and `ĝ = |ĥ|² ≥ 0` for an
autocorrelation is Bochner's criterion; writing test functions as squares is how
the classical LP polynomials are built — MRRW's and Levenshtein's are
`c·(x−s)·K_k(x,s)²` (Barg–Nogin, arXiv:0809.0091, §2.2).  The inequality
`Σ_{e∈C} g(f+e) ≤ Σ_{e∈C} g(e)` is "the periodization of a positive definite
function is maximized at 0"; over lattices it is Banaszczyk's `ρ(Λ−t) ≤ ρ(Λ)`,
and the code version on exactly this machinery is Debris-Alazard–Ducas–Resch–
Tillich, *Smoothing Codes and Lattices* (arXiv:2205.10552), Def. 2.2 / Cor. 2.4.
Delsarte LP has already been applied to **list decoding**: Ashikhmin–Barg–Litsyn
(list size 2, 2000) and Polyanskiy (all odd list sizes, arXiv:1409.7765).

**Scope.** `delsarte_le` assumes `h ≥ 0` *pointwise*, which is strictly stronger
than `ĝ ≥ 0` with `g ≥ 0`.  Over a finite abelian group every `g` with `ĝ ≥ 0` is
an autocorrelation, so that restriction is free — but `h ≥ 0` is not, and it is
`h ≥ 0`, not the absence of Krawtchouk machinery, that leaves the ball indicator
as the only test function reachable here.  Weakening the hypothesis to
`∀ u, 0 ≤ autocorr h u` (what the proof actually uses) would admit signed test
functions with no character theory at all.

## The floor is trivial, and it is not a fact about Delsarte

The method has a hard floor, and the floor is exactly last round's bound
(`FirstMoment.lean`).  Summing the constraint over the ball gives
`(Σ_x h(x))² = Σ_u g(u) ≥ V(δ)`, and Chebyshev gives
`Σ_x H(x)² ≥ (Σ_x H(x))²/|F|^n = |C|²(Σ_x h)²/|F|^n`.  Together:

```text
        Σ_{e ∈ C} g(e)   ≥   |C| · V(δ) / |F|^n   =   the average list size .
```

(`average_le_sum_autocorr`.)  **This is the trivial direction and says nothing
about the LP method.**  `delsarte_le` bounds `max_f |Λ|` from above and
`FirstMoment.sum_listSize` bounds it from below by the average, so chaining the
two gives the statement in two lines; the Chebyshev route below is a longer proof
of something already implied by two imported theorems.  Every sound upper bound
on the maximum exceeds the average — a Johnson bound, a Ramsey bound, anything.
So it does **not** bound what test functions can achieve, and the earlier claim
in this repository that "the LP route cannot improve on `FirstMoment.lean`" was
wrong.

The genuine statement of that type is Samorodnitsky, *On the optimum of
Delsarte's linear program*, J. Combin. Theory Ser. A 96(2):261–287 (2001): the LP
optimum *strictly exceeds* Gilbert–Varshamov and is at least the average of GV
and MRRW.  No analogue of that is proved here.

## And in practice it is far worse

Measured (`experiments/delsarte_ball.py`).  The only test function available
without Krawtchouk machinery is a scaled ball indicator `h = λ·1_{B_s}` with
`s = r/2`; the constraint forces `λ² = 1/C(2s,s)`, and its `e = 0` term alone is
`V_s/C(2s,s)`.  At `ρ = 1/2`, `|F| = 2^256`, and the radius the first moment
actually certifies:

```text
        n        floor        ball bound ≥      overshoot
     1024      2^250.6         2^65343.3        2^65092.6
     4096      2^249.5        2^261374.0       2^261124.4
     2^16      2^244.8       2^4181987.8      2^4181743.0
     2^20      2^199.5      2^66911809.1     2^66911609.5
```

The floor sits just above the budget `2^128` — that is what the first moment
refutes with — and the ball function overshoots it by a factor of order
`|F|^{(n−k)/2}`, certifying nothing at all.  Closing that gap needs the
Levenshtein/MRRW test functions built from Christoffel–Darboux kernels of
Krawtchouk polynomials, and those *do* require the character theory this module
avoids.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.FirstMoment

namespace Proxigap.Domain

open Finset

section Delsarte

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The **autocorrelation** of a test function, `g = h ⋆ h̃`.  Its Fourier
transform is `|ĥ|² ≥ 0`, so this is exactly the class of test functions for which
Delsarte positivity is free. -/
def autocorr (h : (ι → F) → ℚ) (u : ι → F) : ℚ := ∑ x : ι → F, h x * h (x + u)

/-- The **periodization** of `h` over the code. -/
def periodize (C : Finset (ι → F)) (h : (ι → F) → ℚ) (x : ι → F) : ℚ :=
  ∑ c ∈ C, h (x + c)

omit [DecidableEq F] in
theorem autocorr_nonneg {h : (ι → F) → ℚ} (hnn : ∀ x, 0 ≤ h x) (u : ι → F) :
    0 ≤ autocorr h u :=
  Finset.sum_nonneg fun x _ => mul_nonneg (hnn x) (hnn _)

omit [DecidableEq F] in
/-- `Σ_u g(u) = (Σ_x h(x))²` — the autocorrelation has the same total mass,
squared. -/
theorem sum_autocorr (h : (ι → F) → ℚ) :
    ∑ u : ι → F, autocorr h u = (∑ x : ι → F, h x) ^ 2 := by
  classical
  have hin : ∀ x : ι → F, ∑ u : ι → F, h x * h (x + u) = h x * ∑ y : ι → F, h y := by
    intro x
    rw [← Finset.mul_sum]
    congr 1
    exact Fintype.sum_equiv (Equiv.addLeft x) _ _ (fun u => rfl)
  simp only [autocorr]
  rw [Finset.sum_comm, Finset.sum_congr rfl fun x _ => hin x, ← Finset.sum_mul, sq]

/-! ## 1. The two elementary steps that replace Poisson summation -/

section Code

variable (C : Finset (ι → F))

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Closure of the code under negation, from `0 ∈ C` and closure under
subtraction. -/
theorem neg_mem_of_sub (hzero : (0 : ι → F) ∈ C)
    (hsub : ∀ a ∈ C, ∀ b ∈ C, a - b ∈ C) {a : ι → F} (ha : a ∈ C) : -a ∈ C := by
  simpa using hsub 0 hzero a ha

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
theorem add_mem_of_sub (hzero : (0 : ι → F) ∈ C)
    (hsub : ∀ a ∈ C, ∀ b ∈ C, a - b ∈ C) {a b : ι → F} (ha : a ∈ C) (hb : b ∈ C) :
    a + b ∈ C := by
  simpa using hsub a ha (-b) (neg_mem_of_sub C hzero hsub hb)

omit [DecidableEq F] in
/-- **The Fubini step.**  `Σ_x H(x)·H(x+f) = |C| · Σ_{e ∈ C} g(f + e)`.

This is what Poisson summation is usually invoked for; here it is a change of
summation order and one translation of the index. -/
theorem sum_periodize_mul (h : (ι → F) → ℚ) (hzero : (0 : ι → F) ∈ C)
    (hsub : ∀ a ∈ C, ∀ b ∈ C, a - b ∈ C) (f : ι → F) :
    ∑ x : ι → F, periodize C h x * periodize C h (x + f)
      = (C.card : ℚ) * ∑ e ∈ C, autocorr h (f + e) := by
  classical
  have hstep : ∀ x : ι → F, periodize C h x * periodize C h (x + f)
      = ∑ c ∈ C, ∑ c' ∈ C, h (x + c) * h (x + f + c') := by
    intro x
    simp only [periodize, Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
  rw [Finset.sum_congr rfl fun x _ => hstep x, Finset.sum_comm]
  have hinner : ∀ c ∈ C, ∑ x : ι → F, ∑ c' ∈ C, h (x + c) * h (x + f + c')
      = ∑ e ∈ C, autocorr h (f + e) := by
    intro c hc
    rw [Finset.sum_comm]
    have hone : ∀ c' ∈ C, ∑ x : ι → F, h (x + c) * h (x + f + c')
        = autocorr h (f + (c' - c)) := by
      intro c' _
      refine Fintype.sum_equiv (Equiv.addRight c) _ _ (fun x => ?_)
      show h (x + c) * h (x + f + c') = h (x + c) * h (x + c + (f + (c' - c)))
      congr 2
      abel
    rw [Finset.sum_congr rfl hone]
    refine Finset.sum_nbij' (fun c' => c' - c) (fun e => e + c) ?_ ?_ ?_ ?_ ?_
    · exact fun c' hc' => hsub c' hc' c hc
    · exact fun e he => add_mem_of_sub C hzero hsub he hc
    · exact fun c' _ => by abel
    · exact fun e _ => by abel
    · exact fun c' _ => rfl
  rw [Finset.sum_congr rfl hinner, Finset.sum_const, nsmul_eq_mul]

omit [DecidableEq F] in
/-- **The Cauchy–Schwarz step.**  `Σ_x H(x)·H(x+f) ≤ Σ_x H(x)²`.

Proof: `Σ_x (H(x) − H(x+f))² ≥ 0`, and `x ↦ x + f` permutes the summation. -/
theorem sum_periodize_mul_le (h : (ι → F) → ℚ) (f : ι → F) :
    ∑ x : ι → F, periodize C h x * periodize C h (x + f)
      ≤ ∑ x : ι → F, periodize C h x ^ 2 := by
  classical
  set H : (ι → F) → ℚ := periodize C h with hH
  have hshift : ∑ x : ι → F, H (x + f) ^ 2 = ∑ x : ι → F, H x ^ 2 :=
    Fintype.sum_equiv (Equiv.addRight f) _ _ (fun x => rfl)
  have hexp : ∑ x : ι → F, (H x - H (x + f)) ^ 2
      = ∑ x : ι → F, H x ^ 2 - 2 * (∑ x : ι → F, H x * H (x + f))
        + ∑ x : ι → F, H (x + f) ^ 2 := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun x _ => by ring
  have hnn : (0 : ℚ) ≤ ∑ x : ι → F, (H x - H (x + f)) ^ 2 :=
    Finset.sum_nonneg fun x _ => sq_nonneg _
  rw [hexp, hshift] at hnn
  linarith

omit [DecidableEq F] in
/-- **The Delsarte bound**, in the form the two steps give it. -/
theorem sum_autocorr_shift_le (h : (ι → F) → ℚ) (hzero : (0 : ι → F) ∈ C)
    (hsub : ∀ a ∈ C, ∀ b ∈ C, a - b ∈ C) (hC : 0 < C.card) (f : ι → F) :
    ∑ e ∈ C, autocorr h (f + e) ≤ ∑ e ∈ C, autocorr h e := by
  have hCq : (0 : ℚ) < (C.card : ℚ) := by exact_mod_cast hC
  have h0 := sum_periodize_mul C h hzero hsub (0 : ι → F)
  simp only [zero_add] at h0
  have hf := sum_periodize_mul C h hzero hsub f
  have hcs := sum_periodize_mul_le C h f
  have hsq : ∑ x : ι → F, periodize C h x ^ 2
      = (C.card : ℚ) * ∑ e ∈ C, autocorr h e := by
    rw [← h0]
    exact Finset.sum_congr rfl fun x _ => by rw [add_zero, sq]
  rw [hf, hsq] at hcs
  exact le_of_mul_le_mul_left hcs hCq

end Code

/-! ## 2. The bound on the list -/

/-- **The test-function bound on the list size.**

For any `h ≥ 0` whose autocorrelation dominates `1` on the ball of radius `δ`,

```text
        |Λ(C, δ, f)|   ≤   Σ_{e ∈ C} g(e)          for every f.
```

The right-hand side does not mention `f` — that is the whole point of the
method, and here it comes from Cauchy–Schwarz rather than from positivity of a
Fourier transform. -/
theorem delsarte_le (C : Finset (ι → F)) {δ : ℚ} (h : (ι → F) → ℚ)
    (hnn : ∀ x, 0 ≤ h x)
    (hdom : ∀ u : ι → F, Proxigap.relDist u 0 ≤ δ → 1 ≤ autocorr h u)
    (hzero : (0 : ι → F) ∈ C) (hsub : ∀ a ∈ C, ∀ b ∈ C, a - b ∈ C)
    (hC : 0 < C.card) (f : ι → F) :
    (Proxigap.listCount C δ f : ℚ) ≤ ∑ e ∈ C, autocorr h e := by
  classical
  refine le_trans ?_ (sum_autocorr_shift_le C h hzero hsub hC f)
  have hbij : ∑ e ∈ C, autocorr h (f + e) = ∑ c ∈ C, autocorr h (f - c) := by
    refine Finset.sum_nbij' (fun e => -e) (fun c => -c) ?_ ?_ ?_ ?_ ?_
    · exact fun e he => neg_mem_of_sub C hzero hsub he
    · exact fun c hc => neg_mem_of_sub C hzero hsub hc
    · exact fun e _ => neg_neg e
    · exact fun c _ => neg_neg c
    · exact fun e _ => by rw [sub_neg_eq_add]
  rw [hbij]
  have hlow : ∀ c ∈ C.filter (fun c => Proxigap.relDist f c ≤ δ),
      (1 : ℚ) ≤ autocorr h (f - c) := by
    intro c hc
    refine hdom _ ?_
    have hd := (Finset.mem_filter.mp hc).2
    have hfe : ((univ : Finset ι).filter fun i => (f - c) i ≠ (0 : ι → F) i)
        = (univ : Finset ι).filter fun i => f i ≠ c i := by
      refine Finset.filter_congr fun i _ => ?_
      simp [sub_eq_zero]
    rw [Proxigap.relDist_eq_div, hfe, ← Proxigap.relDist_eq_div]
    exact hd
  calc (Proxigap.listCount C δ f : ℚ)
      = ∑ _c ∈ C.filter (fun c => Proxigap.relDist f c ≤ δ), (1 : ℚ) := by
        rw [Finset.sum_const, nsmul_eq_mul, mul_one, Proxigap.listCount]
    _ ≤ ∑ c ∈ C.filter (fun c => Proxigap.relDist f c ≤ δ), autocorr h (f - c) :=
        Finset.sum_le_sum hlow
    _ ≤ ∑ c ∈ C, autocorr h (f - c) :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun c _ _ => autocorr_nonneg hnn _)

/-! ## 3. The floor: the method cannot beat the first moment -/

/-- **The Delsarte bound is at least the average list size.**

Summing the domination constraint over the ball gives `(Σ_x h)² ≥ V(δ)`, and
Chebyshev gives `Σ_x H² ≥ (Σ_x H)²/|F|^n`.  Together the bound is at least
`|C|·V(δ)/|F|^n` — exactly the first moment of `FirstMoment.sum_listSize`.

So the test-function method has a hard floor, and the floor is the bound already
proved by counting.  No choice of `h` escapes it. -/
theorem average_le_sum_autocorr (C : Finset (ι → F)) {δ : ℚ} (h : (ι → F) → ℚ)
    (hnn : ∀ x, 0 ≤ h x)
    (hdom : ∀ u : ι → F, Proxigap.relDist u 0 ≤ δ → 1 ≤ autocorr h u)
    (hzero : (0 : ι → F) ∈ C) (hsub : ∀ a ∈ C, ∀ b ∈ C, a - b ∈ C)
    (hC : 0 < C.card) :
    (C.card : ℚ) * (Proxigap.ballVol δ (0 : ι → F) : ℚ)
        / (Fintype.card (ι → F) : ℚ)
      ≤ ∑ e ∈ C, autocorr h e := by
  classical
  have hCq : (0 : ℚ) < (C.card : ℚ) := by exact_mod_cast hC
  have hNq : (0 : ℚ) < (Fintype.card (ι → F) : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := ι → F)
  -- the mass of `h` is at least the ball volume, squared
  have hmass : (Proxigap.ballVol δ (0 : ι → F) : ℚ) ≤ (∑ x : ι → F, h x) ^ 2 := by
    rw [← sum_autocorr h]
    calc (Proxigap.ballVol δ (0 : ι → F) : ℚ)
        = ∑ _u ∈ (univ : Finset (ι → F)).filter
            (fun u => Proxigap.relDist u 0 ≤ δ), (1 : ℚ) := by
          rw [Finset.sum_const, nsmul_eq_mul, mul_one, Proxigap.ballVol]
      _ ≤ ∑ u ∈ (univ : Finset (ι → F)).filter
            (fun u => Proxigap.relDist u 0 ≤ δ), autocorr h u :=
          Finset.sum_le_sum fun u hu => hdom u (Finset.mem_filter.mp hu).2
      _ ≤ ∑ u : ι → F, autocorr h u :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
            (fun u _ _ => autocorr_nonneg hnn _)
  -- the periodization has `|C|` times the mass
  have hper : ∑ x : ι → F, periodize C h x = (C.card : ℚ) * ∑ x : ι → F, h x := by
    simp only [periodize]
    rw [Finset.sum_comm]
    have : ∀ c ∈ C, ∑ x : ι → F, h (x + c) = ∑ x : ι → F, h x := fun c _ =>
      Fintype.sum_equiv (Equiv.addRight c) _ _ (fun x => rfl)
    rw [Finset.sum_congr rfl this, Finset.sum_const, nsmul_eq_mul]
  -- Chebyshev
  have hcheb : (∑ x : ι → F, periodize C h x) ^ 2
      ≤ (Fintype.card (ι → F) : ℚ) * ∑ x : ι → F, periodize C h x ^ 2 := by
    have := sq_sum_le_card_mul_sum_sq (s := (univ : Finset (ι → F)))
      (f := periodize C h)
    rwa [Finset.card_univ] at this
  -- and the square sum is |C| times the bound
  have hsq : ∑ x : ι → F, periodize C h x ^ 2
      = (C.card : ℚ) * ∑ e ∈ C, autocorr h e := by
    have h0 := sum_periodize_mul C h hzero hsub (0 : ι → F)
    simp only [zero_add] at h0
    rw [← h0]
    exact Finset.sum_congr rfl fun x _ => by rw [add_zero, sq]
  rw [hper, hsq] at hcheb
  have hkey : (C.card : ℚ) * (∑ x : ι → F, h x) ^ 2
      ≤ (Fintype.card (ι → F) : ℚ) * ∑ e ∈ C, autocorr h e := by
    have hl : ((C.card : ℚ) * ∑ x : ι → F, h x) ^ 2
        = (C.card : ℚ) * ((C.card : ℚ) * (∑ x : ι → F, h x) ^ 2) := by ring
    have hr : (Fintype.card (ι → F) : ℚ) * ((C.card : ℚ) * ∑ e ∈ C, autocorr h e)
        = (C.card : ℚ) * ((Fintype.card (ι → F) : ℚ) * ∑ e ∈ C, autocorr h e) := by
      ring
    rw [hl, hr] at hcheb
    exact le_of_mul_le_mul_left hcheb hCq
  rw [div_le_iff₀ hNq]
  calc (C.card : ℚ) * (Proxigap.ballVol δ (0 : ι → F) : ℚ)
      ≤ (C.card : ℚ) * (∑ x : ι → F, h x) ^ 2 :=
        mul_le_mul_of_nonneg_left hmass (le_of_lt hCq)
    _ ≤ (Fintype.card (ι → F) : ℚ) * ∑ e ∈ C, autocorr h e := hkey
    _ = (∑ e ∈ C, autocorr h e) * (Fintype.card (ι → F) : ℚ) := mul_comm _ _

end Delsarte

end Proxigap.Domain
