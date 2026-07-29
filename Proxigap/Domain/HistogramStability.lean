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

## What it adjudicates

The live census reports `p`-dependent sporadic behaviour at small primes
(`v5_q2_t4`: `p = 97` carries 62 sporadic pairs in the argmax fibre, `p = 193`
clean).  This theorem is exactly the adjudicator: **every such phenomenon is
below `histBound`**, and none of it survives.  The bound here is existential —
it is `|c|` maximised over the finitely many Bezout constants — so it does *not*
yet certify that `p = 97` at `n = 32` is above threshold; an explicit
`normBound(n,t,q) = (2t)^{φ(n)}` (the genuine norm bound, `|N(x)| ≤ (2t)^{φ(n)}`
for a difference of at most `2t` roots of unity) is the natural follow-up and
would settle that numerically.  **Round 1 delivers the existential form.**

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `R10`, the superintegrability transfer.*
-/
import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots
import Mathlib.RingTheory.Localization.Integral
import Proxigap.Domain.Isodual

open Polynomial

namespace Proxigap.Domain


/-- Bezout over `ℤ` against the cyclotomic polynomial. -/
theorem exists_bezout_cyclotomic {n : ℕ} (hn : 0 < n) {f : Polynomial ℤ}
    (hf : ¬ (cyclotomic n ℤ) ∣ f) :
    ∃ (c : ℤ) (A B : Polynomial ℤ), c ≠ 0 ∧
      A * cyclotomic n ℤ + B * f = Polynomial.C c := by
  classical
  -- pass to `ℚ[X]`, where `Φ_n` is irreducible
  have hmonic : (cyclotomic n ℤ).Monic := cyclotomic.monic n ℤ
  have hmapΦ : (cyclotomic n ℤ).map (Int.castRingHom ℚ) = cyclotomic n ℚ := map_cyclotomic n _
  have hfQ : ¬ (cyclotomic n ℚ) ∣ f.map (Int.castRingHom ℚ) := by
    intro hdvd
    refine hf ?_
    rw [← Polynomial.modByMonic_eq_zero_iff_dvd hmonic]
    have h1 : (f %ₘ cyclotomic n ℤ).map (Int.castRingHom ℚ)
        = f.map (Int.castRingHom ℚ) %ₘ cyclotomic n ℚ := by
      rw [← hmapΦ, Polynomial.map_modByMonic _ hmonic]
    have h2 : f.map (Int.castRingHom ℚ) %ₘ cyclotomic n ℚ = 0 :=
      (Polynomial.modByMonic_eq_zero_iff_dvd (hmapΦ ▸ hmonic.map _)).mpr hdvd
    rw [h2] at h1
    exact Polynomial.map_injective _ (Int.cast_injective) (by simpa using h1)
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
