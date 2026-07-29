/-
# Proxigap.Domain.HistogramStability — the census is a theorem for all large `p`

**Superintegrability.**  At a fixed domain order `n` and syndrome depth `q`, the
fibre-count histogram of the syndrome map is *characteristic-zero determined*:
there is a bound `N = histBound n q S`, depending only on `(n, q, S)` and not on
the field, such that for **every** prime `p > N` and every field of
characteristic `p` carrying a primitive `n`-th root, the char-`p` histogram
equals the char-`0` histogram.  A single exhaustive census at one prime above `N`
is therefore a proof for all of them — and anything genuinely `p`-dependent must
occur below `N`.

## The three steps

**1. One pair, one order** (`exists_bound_pair`).  For exponent sets `A, B` and
an order `r`, char-`0` agreement of the power sums is `Φ_n ∣ (Σ_A X^{ra} −
Σ_B X^{rb})` — the polynomial statement of `p_r(A) = p_r(B)` in `ℤ[ζ_n]`, with no
number field in sight.  Char-`0` agreement always reduces to char `p`
(`Φ_n(g) = 0` at a primitive root).  The converse is the content: if
`Φ_n ∤ f` then `Φ_n` and `f` are coprime over `ℚ` (`cyclotomic.irreducible_rat`),
so Bezout plus clearing denominators gives

```text
        A·Φ_n + B·f = c ,        c ∈ ℤ ∖ {0}                (exists_bezout_cyclotomic)
```

and evaluating at `g` with `Φ_n(g) = f(g) = 0` forces `(c : F) = 0`, i.e.
`p ∣ c`, i.e. `p ≤ |c|`.  So any prime above `|c|` separates
(`eval_ne_zero_of_bezout`).  This is the norm argument with the norm replaced by
a Bezout constant — the same integer up to sign, but reachable without
developing resultants or `ℤ[ζ_n]`.

**2. Finite union** (`exists_bound_forall`).  There are finitely many triples
`(A, B, r)`, so a single `N` works for all of them at once.

**3. The histogram is a function of the collision relation alone**
(`histogram_eq_of_rel_eq`).  The fibre partition — hence the multiset of all
fibre cardinalities `N(z)` — is determined by the relation `A ~ B ⟺ syndromes
agree`, so step 2 upgrades from "every collision matches char 0" to "the entire
histogram matches char 0" (`exists_bound_histogram_stable`).

## The constant, made canonical and computable

The Bezout constant of step 1 is not canonical.  Mathlib's resultant makes it so:
`exists_mul_add_mul_eq_C_resultant` puts `Res(Φ_n, f)` inside the ideal `(Φ_n, f)`,
and `resultant_ne_zero` (over `ℚ`, transported by `resultant_map_map`) makes it
nonzero exactly when `Φ_n ∤ f`.  So

```text
        sepRes n f  :=  Res(Φ_n, f)        (= ± ∏_{ζ primitive} f(ζ))
```

is *computable from `f`*, and `eval_ne_zero_of_lt_sepRes` says: any prime above
`|sepRes n f|` separates.  Per witness pair this is

```text
        pairSep n r A B  :=  Res(Φ_n, σ_r(A) − σ_r(B))
```

— **one integer per pair, a decidable check** (`pair_iff_of_lt_pairSep`).  The
main theorem `histogram_stable_of_gt` takes exactly that as its hypothesis, and
`explicitBound n q S` (the max over the family, via
`pairSep_natAbs_le_explicitBound`) packages it uniformly.

**What is still open.**  The *a priori* bound `|Res(Φ_n, f)| ≤ (2t)^{φ(n)}` — the
archimedean half — is not proved here.  With resultants now in mathlib the route
is visible: map to `ℂ`, split `Φ_n` (`resultant_prod_left` over its linear
factors, `resultant_X_sub_C_right` for each), so `Res(Φ_n, f) = ∏_{ζ} f(ζ)`, and
each `|f(ζ)| ≤ 2t` because `f` is a `±1`-combination of at most `2t` roots of
unity.  That is the remaining work; it needs the splitting of `cyclotomic n ℂ`
and a `Complex.abs` product bound, and nothing deeper.  Until then the *uniform*
`(2t)^{φ(n)}` statement is unavailable — but the *per-instance* constant is not
only available, it is sharper, which is what a census actually needs.

## What it adjudicates

The live census reports `p`-dependent sporadic behaviour at small primes
(`v5_q2_t4`: `p = 97` carries 62 sporadic pairs in the argmax fibre, `p = 193`
clean).  This module is the adjudicator: compute `pairSep 32 r A B` for the
sporadic pair, compare with `97`.  If `97` exceeds it, the sporadic is *not*
`p`-dependent noise but a genuine char-`0` coincidence; if not, it is below
threshold and carries no information about char `0`.  Note the a-priori bound
would not settle this either way at these parameters: `φ(32) = 16` and `t = 4`
give `(2t)^{φ(n)} = 8^16 = 2^48`, far above both census primes — which is exactly
why the per-instance constant is the useful one.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `R10`, the superintegrability transfer.*
-/
import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots
import Mathlib.RingTheory.Localization.Integral
import Mathlib.RingTheory.Polynomial.Resultant.Basic
import Proxigap.Domain.Isodual

open Polynomial

namespace Proxigap.Domain


/-- Divisibility by `Φ_n` is the same question over `ℤ` and over `ℚ` (`Φ_n` is
monic, so `%ₘ` commutes with the coefficient map). -/
theorem not_dvd_map {n : ℕ} {f : Polynomial ℤ} (hf : ¬ cyclotomic n ℤ ∣ f) :
    ¬ (cyclotomic n ℚ) ∣ f.map (Int.castRingHom ℚ) := by
  have hmonic : (cyclotomic n ℤ).Monic := cyclotomic.monic n ℤ
  have hmapΦ : (cyclotomic n ℤ).map (Int.castRingHom ℚ) = cyclotomic n ℚ := map_cyclotomic n _
  intro hdvd
  refine hf ?_
  rw [← Polynomial.modByMonic_eq_zero_iff_dvd hmonic]
  have h1 : (f %ₘ cyclotomic n ℤ).map (Int.castRingHom ℚ)
      = f.map (Int.castRingHom ℚ) %ₘ cyclotomic n ℚ := by
    rw [← hmapΦ, Polynomial.map_modByMonic _ hmonic]
  have h2 : f.map (Int.castRingHom ℚ) %ₘ cyclotomic n ℚ = 0 :=
    (Polynomial.modByMonic_eq_zero_iff_dvd (hmapΦ ▸ hmonic.map _)).mpr hdvd
  rw [h2] at h1
  exact Polynomial.map_injective _ Int.cast_injective (by simpa using h1)

/-- Bezout over `ℤ` against the cyclotomic polynomial (existential constant). -/
theorem exists_bezout_cyclotomic {n : ℕ} (hn : 0 < n) {f : Polynomial ℤ}
    (hf : ¬ (cyclotomic n ℤ) ∣ f) :
    ∃ (c : ℤ) (A B : Polynomial ℤ), c ≠ 0 ∧
      A * cyclotomic n ℤ + B * f = Polynomial.C c := by
  classical
  have hmapΦ : (cyclotomic n ℤ).map (Int.castRingHom ℚ) = cyclotomic n ℚ := map_cyclotomic n _
  have hfQ : ¬ (cyclotomic n ℚ) ∣ f.map (Int.castRingHom ℚ) := not_dvd_map hf
  have hirr : Irreducible (cyclotomic n ℚ) := cyclotomic.irreducible_rat hn
  obtain ⟨a, b, hab⟩ := (hirr.coprime_iff_not_dvd).mpr hfQ
  -- clear denominators
  obtain ⟨d₁, hd₁M, hd₁⟩ := IsLocalization.integerNormalization_spec (nonZeroDivisors ℤ) a
  obtain ⟨d₂, hd₂M, hd₂⟩ := IsLocalization.integerNormalization_spec (nonZeroDivisors ℤ) b
  set A : Polynomial ℤ := IsLocalization.integerNormalization (nonZeroDivisors ℤ) a with hA
  set B : Polynomial ℤ := IsLocalization.integerNormalization (nonZeroDivisors ℤ) b with hB
  refine ⟨d₁ * d₂, Polynomial.C d₂ * A, Polynomial.C d₁ * B,
    mul_ne_zero (nonZeroDivisors.ne_zero hd₁M) (nonZeroDivisors.ne_zero hd₂M), ?_⟩
  refine Polynomial.map_injective (Int.castRingHom ℚ) Int.cast_injective ?_
  simp only [algebraMap_int_eq] at hd₁ hd₂
  push_cast [Polynomial.map_add, Polynomial.map_mul, Polynomial.map_C, hmapΦ, hd₁, hd₂,
    eq_intCast, Polynomial.C_eq_intCast, Polynomial.map_intCast]
  linear_combination ((d₁ : ℚ[X]) * (d₂ : ℚ[X])) * hab

/-! ### From the Bezout certificate to a prime bound -/

/-- If a prime exceeds the Bezout constant, it cannot kill `f` at a primitive
`n`-th root: `p ∣ c` would follow, and `0 < |c| < p`. -/
theorem eval_ne_zero_of_bezout {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n)
    {c : ℤ} {A B f : Polynomial ℤ} (hc : c ≠ 0)
    (hbez : A * cyclotomic n ℤ + B * f = Polynomial.C c) (hlt : c.natAbs < p) :
    Polynomial.eval₂ (Int.castRingHom F) g f ≠ 0 := by
  intro hzero
  have hcyc : Polynomial.eval₂ (Int.castRingHom F) g (cyclotomic n ℤ) = 0 := by
    rw [Polynomial.eval₂_eq_eval_map, map_cyclotomic]
    exact isRoot_cyclotomic_iff.mpr hg
  have hev := congrArg (Polynomial.eval₂ (Int.castRingHom F) g) hbez
  simp only [Polynomial.eval₂_add, Polynomial.eval₂_mul, Polynomial.eval₂_C, hcyc, hzero,
    mul_zero, add_zero] at hev
  have hcF : ((c : ℤ) : F) = 0 := by
    simpa using hev.symm
  have hdvd : (p : ℤ) ∣ c := (CharP.intCast_eq_zero_iff F p c).mp hcF
  have hple : (p : ℤ) ≤ |c| := Int.le_of_dvd (abs_pos.mpr hc) ((dvd_abs _ _).mpr hdvd)
  have : (p : ℤ) ≤ (c.natAbs : ℤ) := by rwa [Int.abs_eq_natAbs] at hple
  omega

/-- Every polynomial not divisible by `Φ_n` has a prime bound beyond which it
never vanishes at a primitive `n`-th root, in any field. -/
theorem exists_bound_eval_ne_zero {n : ℕ} (hn : 0 < n) {f : Polynomial ℤ}
    (hf : ¬ cyclotomic n ℤ ∣ f) :
    ∃ N : ℕ, ∀ (F : Type) [Field F] (p : ℕ) (_ : CharP F p) (_ : NeZero (n : F)) (g : F),
      IsPrimitiveRoot g n → N < p → Polynomial.eval₂ (Int.castRingHom F) g f ≠ 0 := by
  obtain ⟨c, A, B, hc, hbez⟩ := exists_bezout_cyclotomic hn hf
  exact ⟨c.natAbs, fun F _ p _ _ g hg hlt => eval_ne_zero_of_bezout hg hc hbez hlt⟩

/-! ### The explicit constant: the resultant -/

/-- **The separation constant, made canonical**: the resultant of `Φ_n` against
`f`.  Up to sign this is `∏_{ζ primitive} f(ζ)`, it is *computable* from `f`, and
it is the Bezout constant of `exists_bezout_resultant`. -/
noncomputable def sepRes (n : ℕ) (f : Polynomial ℤ) : ℤ :=
  (cyclotomic n ℤ).resultant f (Nat.totient n) f.natDegree

/-- The resultant sits in the ideal `(Φ_n, f)` — mathlib's
`exists_mul_add_mul_eq_C_resultant`. -/
theorem exists_bezout_resultant {n : ℕ} (hn : 0 < n) (f : Polynomial ℤ) :
    ∃ A B : Polynomial ℤ, cyclotomic n ℤ * A + f * B = Polynomial.C (sepRes n f) := by
  have hdeg : (cyclotomic n ℤ).natDegree = Nat.totient n := natDegree_cyclotomic n ℤ
  obtain ⟨p, q, -, -, h⟩ := exists_mul_add_mul_eq_C_resultant (cyclotomic n ℤ) f
    (le_of_eq hdeg) (le_refl f.natDegree) (Or.inl (Nat.totient_pos.mpr hn).ne')
  exact ⟨p, q, h⟩

/-- And it is nonzero exactly when `Φ_n ∤ f`. -/
theorem sepRes_ne_zero {n : ℕ} (hn : 0 < n) {f : Polynomial ℤ}
    (hf : ¬ cyclotomic n ℤ ∣ f) : sepRes n f ≠ 0 := by
  have hmapΦ : (cyclotomic n ℤ).map (Int.castRingHom ℚ) = cyclotomic n ℚ := map_cyclotomic n _
  have hdegΦ : (cyclotomic n ℚ).natDegree = Nat.totient n := natDegree_cyclotomic n ℚ
  have hdegf : (f.map (Int.castRingHom ℚ)).natDegree = f.natDegree :=
    Polynomial.natDegree_map_eq_of_injective Int.cast_injective f
  have hirr : Irreducible (cyclotomic n ℚ) := cyclotomic.irreducible_rat hn
  have hcop : IsCoprime (cyclotomic n ℚ) (f.map (Int.castRingHom ℚ)) :=
    (hirr.coprime_iff_not_dvd).mpr (not_dvd_map hf)
  have hQ : (cyclotomic n ℚ).resultant (f.map (Int.castRingHom ℚ)) (Nat.totient n) f.natDegree
      ≠ 0 := by
    have := resultant_ne_zero (cyclotomic n ℚ) (f.map (Int.castRingHom ℚ)) hcop
    rwa [hdegΦ, hdegf] at this
  intro h0
  refine hQ ?_
  have hmm := resultant_map_map (f := cyclotomic n ℤ) (g := f) (m := Nat.totient n)
    (n := f.natDegree) (Int.castRingHom ℚ)
  rw [hmapΦ] at hmm
  rw [hmm, sepRes] at *
  simp [h0]

/-- The defining equation, kept as a lemma because `sepRes` is sealed below.
Consumers that need the *resultant* structure — the product formula over the
primitive roots, say — go through this. -/
theorem sepRes_def (n : ℕ) (f : Polynomial ℤ) :
    sepRes n f = (cyclotomic n ℤ).resultant f (Nat.totient n) f.natDegree := rfl

attribute [irreducible] sepRes

/-- **The explicit separation.**  A prime above `|Res(Φ_n, f)|` cannot kill `f`
at a primitive `n`-th root.  The constant is canonical and computable — this is
the per-instance certificate. -/
theorem eval_ne_zero_of_lt_sepRes {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n)
    {f : Polynomial ℤ} (hf : ¬ cyclotomic n ℤ ∣ f) (hlt : (sepRes n f).natAbs < p) :
    Polynomial.eval₂ (Int.castRingHom F) g f ≠ 0 := by
  obtain ⟨A, B, hbez⟩ := exists_bezout_resultant hn f
  refine eval_ne_zero_of_bezout hg (sepRes_ne_zero hn hf) (A := A) (B := B) ?_ hlt
  rw [← hbez]; ring

/-! ### Taking one bound over a finite family -/

/-- A uniform bound over a finite index set. -/
theorem exists_bound_forall {ι : Type*} [DecidableEq ι] (T : Finset ι) (P : ι → ℕ → Prop)
    (h : ∀ i ∈ T, ∃ N : ℕ, ∀ p, N < p → P i p) :
    ∃ N : ℕ, ∀ i ∈ T, ∀ p, N < p → P i p := by
  classical
  induction T using Finset.induction with
  | empty => exact ⟨0, by simp⟩
  | insert a T ha IH =>
      obtain ⟨N₁, hN₁⟩ := IH fun i hi => h i (Finset.mem_insert_of_mem hi)
      obtain ⟨N₂, hN₂⟩ := h a (Finset.mem_insert_self a T)
      refine ⟨max N₁ N₂, fun i hi p hp => ?_⟩
      rcases Finset.mem_insert.mp hi with rfl | hi
      · exact hN₂ p (lt_of_le_of_lt (le_max_right _ _) hp)
      · exact hN₁ i hi p (lt_of_le_of_lt (le_max_left _ _) hp)

/-! ### Histograms are determined by the collision relation -/

open scoped Classical in
/-- The fibre partition of `s` under `f`. -/
noncomputable def fibres {α β : Type*} (s : Finset α) (f : α → β) : Finset (Finset α) :=
  s.image (fun a => s.filter (fun b => f b = f a))

/-- The histogram: the multiset of fibre sizes of `f` on `s`. -/
noncomputable def histogram {α β : Type*} (s : Finset α) (f : α → β) : Multiset ℕ :=
  (fibres s f).val.map Finset.card

/-- **The histogram is a function of the collision relation alone.** -/
theorem fibres_eq_of_rel_eq {α β γ : Type*} (s : Finset α) (f : α → β) (h' : α → γ)
    (h : ∀ a ∈ s, ∀ b ∈ s, (f a = f b ↔ h' a = h' b)) :
    fibres s f = fibres s h' := by
  classical
  refine Finset.image_congr fun a ha => ?_
  ext b
  simp only [Finset.mem_filter]
  exact and_congr_right fun hb => h b hb a ha

theorem histogram_eq_of_rel_eq {α β γ : Type*} (s : Finset α) (f : α → β) (h' : α → γ)
    (h : ∀ a ∈ s, ∀ b ∈ s, (f a = f b ↔ h' a = h' b)) :
    histogram s f = histogram s h' := by
  rw [histogram, histogram, fibres_eq_of_rel_eq s f h' h]

/-! ### Syndromes -/

/-- `expPoly r A = ∑_{a ∈ A} X^{r a}`: at a primitive `n`-th root it is `p_r(A)`. -/
noncomputable def expPoly (r : ℕ) (A : Finset ℕ) : Polynomial ℤ := ∑ a ∈ A, Polynomial.X ^ (r * a)

theorem eval_expPoly {F : Type*} [Field F] (g : F) (r : ℕ) (A : Finset ℕ) :
    Polynomial.eval₂ (Int.castRingHom F) g (expPoly r A) = ∑ a ∈ A, g ^ (r * a) := by
  simp [expPoly, Polynomial.eval₂_finsetSum]

/-- The characteristic-`p` syndrome of an exponent set. -/
def synP {F : Type*} [Field F] (g : F) (q : ℕ) (A : Finset ℕ) : Fin q → F :=
  fun r => ∑ a ∈ A, g ^ (((r : ℕ) + 1) * a)

/-- The characteristic-`0` syndrome: the residues mod `Φ_n` of the exponent
polynomials.  Two sets have the same char-`0` syndrome iff their power sums agree
in `ℤ[ζ_n]`. -/
noncomputable def syn0 (n q : ℕ) (A : Finset ℕ) : Fin q → Polynomial ℤ :=
  fun r => expPoly ((r : ℕ) + 1) A %ₘ cyclotomic n ℤ

theorem syn0_eq_iff {n q : ℕ} (A B : Finset ℕ) :
    syn0 n q A = syn0 n q B ↔
      ∀ r : Fin q, cyclotomic n ℤ ∣ (expPoly ((r : ℕ) + 1) A - expPoly ((r : ℕ) + 1) B) := by
  have hmonic : (cyclotomic n ℤ).Monic := cyclotomic.monic n ℤ
  constructor
  · intro h r
    have hr := congrFun h r
    simp only [syn0] at hr
    rw [← Polynomial.modByMonic_eq_zero_iff_dvd hmonic, Polynomial.sub_modByMonic, hr, sub_self]
  · intro h
    funext r
    have hr := (Polynomial.modByMonic_eq_zero_iff_dvd hmonic).mpr (h r)
    rw [Polynomial.sub_modByMonic] at hr
    simpa only [syn0] using sub_eq_zero.mp hr

/-! ### The stability theorem -/

/-- One pair, one order: the char-`p` syndrome coincidence is the char-`0` one,
for every large prime. -/
theorem exists_bound_pair (n : ℕ) (hn : 0 < n) (r : ℕ) (A B : Finset ℕ) :
    ∃ N : ℕ, ∀ p : ℕ, N < p →
      ∀ (F : Type) [Field F] (_ : CharP F p) (_ : NeZero (n : F)) (g : F),
        IsPrimitiveRoot g n →
        ((∑ a ∈ A, g ^ (r * a) = ∑ b ∈ B, g ^ (r * b))
          ↔ cyclotomic n ℤ ∣ (expPoly r A - expPoly r B)) := by
  by_cases hdvd : cyclotomic n ℤ ∣ (expPoly r A - expPoly r B)
  · refine ⟨0, fun p _ F _ _ hne g hg => ?_⟩
    obtain ⟨k, hk⟩ := id hdvd
    have hcyc : Polynomial.eval₂ (Int.castRingHom F) g (cyclotomic n ℤ) = 0 := by
      rw [Polynomial.eval₂_eq_eval_map, map_cyclotomic]
      exact isRoot_cyclotomic_iff.mpr hg
    have h0 : Polynomial.eval₂ (Int.castRingHom F) g (expPoly r A - expPoly r B) = 0 := by
      rw [hk, Polynomial.eval₂_mul, hcyc, zero_mul]
    rw [Polynomial.eval₂_sub, eval_expPoly, eval_expPoly, sub_eq_zero] at h0
    exact ⟨fun _ => hdvd, fun _ => h0⟩
  · obtain ⟨N, hN⟩ := exists_bound_eval_ne_zero hn hdvd
    refine ⟨N, fun p hp F _ hchar hne g hg => ?_⟩
    have hne0 := hN F p hchar hne g hg hp
    rw [Polynomial.eval₂_sub, eval_expPoly, eval_expPoly, sub_ne_zero] at hne0
    exact ⟨fun h => absurd h hne0, fun h => absurd h hdvd⟩

/-- **SUPERINTEGRABILITY OF THE FIBRE HISTOGRAM.**

Fix the domain order `n`, the syndrome depth `q`, and a finite family `S` of
exponent sets.  There is a bound `N`, depending only on `(n, q, S)`, such that for
**every** prime `p > N` and every field of characteristic `p` carrying a
primitive `n`-th root:

* the characteristic-`p` syndrome collision relation on `S` **is** the
  characteristic-`0` one, and
* the whole fibre histogram — the multiset of all fibre cardinalities `N(z)` —
  equals the characteristic-`0` histogram.

So a single exhaustive census at one prime above `N` is a proof for all of them,
and anything genuinely `p`-dependent must occur below `N`. -/
theorem exists_bound_histogram_stable (n q : ℕ) (hn : 0 < n) (S : Finset (Finset ℕ)) :
    ∃ N : ℕ, ∀ p : ℕ, N < p →
      ∀ (F : Type) [Field F] (_ : CharP F p) (_ : NeZero (n : F)) (g : F),
        IsPrimitiveRoot g n →
        (∀ A ∈ S, ∀ B ∈ S, (synP g q A = synP g q B ↔ syn0 n q A = syn0 n q B))
          ∧ histogram (S : Finset (Finset ℕ)) (synP g q)
              = histogram (S : Finset (Finset ℕ)) (syn0 n q) := by
  classical
  obtain ⟨N, hN⟩ := exists_bound_forall ((S ×ˢ S) ×ˢ (Finset.univ : Finset (Fin q)))
    (fun i p => ∀ (F : Type) [Field F] (_ : CharP F p) (_ : NeZero (n : F)) (g : F),
      IsPrimitiveRoot g n →
        ((∑ a ∈ i.1.1, g ^ (((i.2 : ℕ) + 1) * a) = ∑ b ∈ i.1.2, g ^ (((i.2 : ℕ) + 1) * b))
          ↔ cyclotomic n ℤ ∣
              (expPoly ((i.2 : ℕ) + 1) i.1.1 - expPoly ((i.2 : ℕ) + 1) i.1.2)))
    (fun i _ => exists_bound_pair n hn ((i.2 : ℕ) + 1) i.1.1 i.1.2)
  refine ⟨N, fun p hp F _ hchar hne g hg => ?_⟩
  have hrel : ∀ A ∈ S, ∀ B ∈ S, (synP g q A = synP g q B ↔ syn0 n q A = syn0 n q B) := by
    intro A hA B hB
    rw [syn0_eq_iff]
    constructor
    · intro h r
      have hi := hN ((A, B), r)
        (Finset.mem_product.mpr ⟨Finset.mem_product.mpr ⟨hA, hB⟩, Finset.mem_univ _⟩)
        p hp F hchar hne g hg
      exact hi.mp (congrFun h r)
    · intro h
      funext r
      have hi := hN ((A, B), r)
        (Finset.mem_product.mpr ⟨Finset.mem_product.mpr ⟨hA, hB⟩, Finset.mem_univ _⟩)
        p hp F hchar hne g hg
      exact hi.mpr (h r)
  exact ⟨hrel, histogram_eq_of_rel_eq S _ _ hrel⟩

/-! ### The explicit bound -/

/-- The per-pair, per-order separation constant, computable from the pair. -/
noncomputable def pairSep (n r : ℕ) (A B : Finset ℕ) : ℤ :=
  sepRes n (expPoly r A - expPoly r B)

/-- **Per-instance certificate.**  Once `p` exceeds `|pairSep n r A B|` — a number
computable from `(A, B, r, n)` alone, and typically far below any uniform bound —
the char-`p` syndromes of `A` and `B` at order `r` agree exactly when the char-`0`
ones do.  This is what certifies an individual sporadic witness as
sub-threshold. -/
theorem pair_iff_of_lt_pairSep {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n) (r : ℕ)
    (A B : Finset ℕ) (hlt : (pairSep n r A B).natAbs < p) :
    ((∑ a ∈ A, g ^ (r * a) = ∑ b ∈ B, g ^ (r * b))
      ↔ cyclotomic n ℤ ∣ (expPoly r A - expPoly r B)) := by
  by_cases hdvd : cyclotomic n ℤ ∣ (expPoly r A - expPoly r B)
  · obtain ⟨k, hk⟩ := id hdvd
    have hcyc : Polynomial.eval₂ (Int.castRingHom F) g (cyclotomic n ℤ) = 0 := by
      rw [Polynomial.eval₂_eq_eval_map, map_cyclotomic]
      exact isRoot_cyclotomic_iff.mpr hg
    have h0 : Polynomial.eval₂ (Int.castRingHom F) g (expPoly r A - expPoly r B) = 0 := by
      rw [hk, Polynomial.eval₂_mul, hcyc, zero_mul]
    rw [Polynomial.eval₂_sub, eval_expPoly, eval_expPoly, sub_eq_zero] at h0
    exact ⟨fun _ => hdvd, fun _ => h0⟩
  · have hne0 := eval_ne_zero_of_lt_sepRes hg hn hdvd hlt
    rw [Polynomial.eval₂_sub, eval_expPoly, eval_expPoly, sub_ne_zero] at hne0
    exact ⟨fun h => absurd h hne0, fun h => absurd h hdvd⟩

/-- **SUPERINTEGRABILITY, WITH AN EXPLICIT PER-PAIR BOUND.**  If the prime
exceeds every per-pair resultant `|Res(Φ_n, σ_r(A) − σ_r(B))|` — a *decidable
check*, one integer per witness pair — then the char-`p` collision relation on
`S` **is** the char-`0` one, and the whole fibre histogram equals the char-`0`
histogram.  No existential anywhere: the hypothesis is checkable on the nose. -/
theorem histogram_stable_of_gt (n q : ℕ) (hn : 0 < n) (S : Finset (Finset ℕ))
    {F : Type*} [Field F] {p : ℕ} [CharP F p] [NeZero (n : F)] {g : F}
    (hg : IsPrimitiveRoot g n)
    (hp : ∀ A ∈ S, ∀ B ∈ S, ∀ r : Fin q, (pairSep n ((r : ℕ) + 1) A B).natAbs < p) :
    (∀ A ∈ S, ∀ B ∈ S, (synP g q A = synP g q B ↔ syn0 n q A = syn0 n q B))
      ∧ histogram (S : Finset (Finset ℕ)) (synP g q)
          = histogram (S : Finset (Finset ℕ)) (syn0 n q) := by
  classical
  have hrel : ∀ A ∈ S, ∀ B ∈ S, (synP g q A = synP g q B ↔ syn0 n q A = syn0 n q B) := by
    intro A hA B hB
    rw [syn0_eq_iff]
    have hpair : ∀ r : Fin q,
        ((∑ a ∈ A, g ^ (((r : ℕ) + 1) * a) = ∑ b ∈ B, g ^ (((r : ℕ) + 1) * b))
          ↔ cyclotomic n ℤ ∣ (expPoly ((r : ℕ) + 1) A - expPoly ((r : ℕ) + 1) B)) :=
      fun r => pair_iff_of_lt_pairSep hg hn _ A B (hp A hA B hB r)
    exact ⟨fun h r => (hpair r).mp (congrFun h r), fun h => funext fun r => (hpair r).mpr (h r)⟩
  exact ⟨hrel, histogram_eq_of_rel_eq S _ _ hrel⟩

/-- On a smooth domain, with the explicit per-pair bound. -/
theorem smooth_histogram_stable_of_gt {F : Type} [Field F] [DecidableEq F] {p : ℕ}
    [CharP F p] (D : Smooth F) (q : ℕ) (S : Finset (Finset ℕ))
    (hp : ∀ A ∈ S, ∀ B ∈ S, ∀ r : Fin q, (pairSep D.n ((r : ℕ) + 1) A B).natAbs < p) :
    histogram (S : Finset (Finset ℕ)) (synP D.g q)
      = histogram (S : Finset (Finset ℕ)) (syn0 D.n q) := by
  haveI : NeZero ((D.n : ℕ) : F) := ⟨D.natCast_n_ne_zero⟩
  exact (histogram_stable_of_gt D.n q D.n_pos S D.isRoot' hp).2

/-- The **uniform** explicit bound: the largest per-pair resultant over the
family.  Computable, unlike `histBound`. -/
noncomputable def explicitBound (n q : ℕ) (S : Finset (Finset ℕ)) : ℕ :=
  ((S ×ˢ S) ×ˢ (Finset.univ : Finset (Fin q))).sup
    (fun i : (Finset ℕ × Finset ℕ) × Fin q => (pairSep n ((i.2 : ℕ) + 1) i.1.1 i.1.2).natAbs)

theorem pairSep_natAbs_le_explicitBound {n q : ℕ} {S : Finset (Finset ℕ)}
    {A B : Finset ℕ} (hA : A ∈ S) (hB : B ∈ S) (r : Fin q) :
    (pairSep n ((r : ℕ) + 1) A B).natAbs ≤ explicitBound n q S := by
  unfold explicitBound
  exact Finset.le_sup (b := ((A, B), r))
    (f := fun i : (Finset ℕ × Finset ℕ) × Fin q => (pairSep n ((i.2 : ℕ) + 1) i.1.1 i.1.2).natAbs)
    (Finset.mem_product.mpr ⟨Finset.mem_product.mpr ⟨hA, hB⟩, Finset.mem_univ _⟩)

/-- The uniform form of `histogram_stable_of_gt`. -/
theorem histogram_stable_of_gt_explicitBound (n q : ℕ) (hn : 0 < n) (S : Finset (Finset ℕ))
    {F : Type*} [Field F] {p : ℕ} [CharP F p] [NeZero (n : F)] {g : F}
    (hg : IsPrimitiveRoot g n) (hp : explicitBound n q S < p) :
    histogram (S : Finset (Finset ℕ)) (synP g q)
      = histogram (S : Finset (Finset ℕ)) (syn0 n q) :=
  (histogram_stable_of_gt n q hn S hg
    (fun _ hA _ hB r => lt_of_le_of_lt (pairSep_natAbs_le_explicitBound hA hB r) hp)).2

/-- The bound itself, as a function of `(n, q, S)`. -/
noncomputable def histBound (n q : ℕ) (hn : 0 < n) (S : Finset (Finset ℕ)) : ℕ :=
  Classical.choose (exists_bound_histogram_stable n q hn S)

theorem histBound_spec (n q : ℕ) (hn : 0 < n) (S : Finset (Finset ℕ)) :
    ∀ p : ℕ, histBound n q hn S < p →
      ∀ (F : Type) [Field F] (_ : CharP F p) (_ : NeZero (n : F)) (g : F),
        IsPrimitiveRoot g n →
        (∀ A ∈ S, ∀ B ∈ S, (synP g q A = synP g q B ↔ syn0 n q A = syn0 n q B))
          ∧ histogram (S : Finset (Finset ℕ)) (synP g q)
              = histogram (S : Finset (Finset ℕ)) (syn0 n q) :=
  Classical.choose_spec (exists_bound_histogram_stable n q hn S)

/-- **On a smooth domain.**  `Smooth.g` is a primitive `n`-th root and
`(n : F) ≠ 0` (`Smooth.natCast_n_ne_zero`), so the histogram of the syndrome map
on any finite family of exponent sets is the characteristic-`0` histogram as soon
as `p` exceeds `histBound`. -/
theorem smooth_histogram_stable {F : Type} [Field F] [DecidableEq F] {p : ℕ} [CharP F p]
    (D : Smooth F) (q : ℕ) (S : Finset (Finset ℕ))
    (hp : histBound D.n q D.n_pos S < p) :
    histogram (S : Finset (Finset ℕ)) (synP D.g q)
      = histogram (S : Finset (Finset ℕ)) (syn0 D.n q) := by
  haveI : NeZero ((D.n : ℕ) : F) := ⟨D.natCast_n_ne_zero⟩
  exact (histBound_spec D.n q D.n_pos S p hp F inferInstance inferInstance D.g D.isRoot').2

end Proxigap.Domain
