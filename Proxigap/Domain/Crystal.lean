/-
# Proxigap.Domain.Crystal — the 2-power PTE rigidity theorem

**The move graph is crystalline outright.**  `ROUTES.md` §C1 (`[THM-ℤ]`) states,
and this module proves:

> Let `n = 2^v`, let `A, B` be disjoint subsets of `μ_n ⊂ K` for a
> characteristic-zero field `K`, with `p_r(A) = p_r(B)` for `1 ≤ r ≤ q`, and let
> `E := d₀(q) ≤ n` be the least 2-power exceeding `q`.  Then `A` and `B` are
> **unions of cosets of `μ_E`**; in particular `E ∣ |A|`.

This is the exact converse of `Vanishing.Ew_union_blocks`, which supplies the
`⟸` direction (a full block is invisible to `E_w`).  Together the two make
`PTE.IDENTITY.REGIME` a theorem rather than a limit statement — **on 2-power
domains in characteristic zero**, and only there; see "What is not covered".

## The four parts

| part | statement | content |
|---|---|---|
| 1 | `coeff_eq_coeff_of_tilePoly_dvd` | pure `ℤ[X]`: a multiple of the tiling polynomial has `n/E`-periodic coefficients |
| 2 | `tilePoly_dvd_of_vanishing` | cyclotomic descent: vanishing at `ζ^{2^l}`, `l < L`, forces `S ∣ F` over `ℤ` |
| 3 | `pte_index_biUnion`, `pte_index_card_dvd` | the combinatorial conclusion, on index sets `A ⊆ range (2^v)` |
| 4 | `Smooth.pte_eq_biUnion_block`, `Smooth.d0_dvd_card_of_isPTE` | the repo bridge, under an explicit `CharZero F` |

`tilePoly E m = ∑_{i<E} X^{i·m}` is `(X^n − 1)/(X^m − 1)` for `n = E·m`.

**Part 1 is stronger than `ROUTES.md` asked for.**  The suggested statement
carried a hypothesis "every coefficient of `F` lies in `{−1,0,1}`" and concluded
the same for the cofactor `V`.  That hypothesis is not needed: the periodicity

```text
        coeff F (i·m + s)  =  coeff F s          (i < E, s < m)
```

holds for *every* `F` of degree `< n` divisible by `tilePoly E m`, because the
degree bound already forces `deg V < m` and the `E` shifted copies of `V` cannot
overlap.  The `{−1,0,1}` clause is kept as the corollary
`coeff_mem_of_tilePoly_dvd`, since that is the shape §C1 quotes.

**Part 2 telescopes by induction, not by a coprimality argument.**  The naive
route — each `Φ_{2^{v−j}}` divides `F`, the `Φ`'s are pairwise coprime, so their
product divides — needs irreducibility of cyclotomic polynomials plus a UFD
argument in `ℤ[X]`.  The induction avoids both.  Carrying
`tilePoly (2^l) (2^{v−l}) ∣ F` as the invariant, write `F = T_l · G`; at
`η = ζ^{2^l}` (a primitive `2^{v−l}`-th root) every summand of `T_l` equals `1`
because `η^{2^{v−l}} = ζ^n = 1`, so `T_l(η) = 2^l ≠ 0`; hence `F(η) = 0` gives
`G(η) = 0`, and `minpoly ℤ η = Φ_{2^{v−l}} = X^{2^{v−l−1}} + 1` divides **`G`**.
One factor is peeled per step and nothing has to be proved coprime.

**Only the powers `r = 2^l`, `l < L`, of the PTE hypothesis are used** —
`log₂ q + 1` of the `q` equations.  In particular `r = 0`, i.e. `|A| = |B|`, is
*not* used: the `r = 1` step already pins the top cyclotomic factor.  So
`IsPTE`'s `card_eq` field is inert for this theorem, and `pte_index_biUnion` does
not assume it.

## Why 2-power, and what is not covered

The telescoping is 2-power-specific: for general `n` the lcm of the `Φ_{n_r}`
does not collapse to a single `(X^n − 1)/(X^{n/E} − 1)`.

**Characteristic `p` is not covered, and that is the open problem, not an
omission.**  Every statement here carries `CharZero K` (resp. `CharZero F`)
explicitly.  `ROUTES.md` §C2 measures the gap: over `F` with `|F| = 2^256` the
algebraic integer `F(ζ_ℂ)` has modulus `≤ 2t` in a field of degree `2^19`, so
killing it needs `p > (2t)^{2^19} ≈ 2^{7 340 032}`.  The repo's own exotic mod-`p`
triple at `n = 88` is the standing warning.  **No theorem in this module may be
applied to the prize field.**  What §C2 supplies instead is a counting margin
(the non-crystalline region is annealed-dead by ~910 000 bits); that is not a
proof and is not formalized here.

## Consequences recorded in `ROUTES.md`

`E > q` together with `E ∣ t` gives `t ≥ E ≥ q + 1`
(`Smooth.d0_le_card_of_isPTE`), strictly strengthening the in-repo PTE floor
(`IsPTE`'s `a ≥ w+1`); and every window `(jE, (j+1)E)` of half-sizes is empty,
not merely the first one.

corpus: `PTE.IDENTITY.REGIME`; `ROUTES.md` §C1, §C2.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Vanishing
import Mathlib.RingTheory.Polynomial.Cyclotomic.Basic
import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 0. A range-splitting helper -/

/-- Splitting a range of even length into its even and odd halves. -/
private theorem sum_range_two_mul' {M : Type*} [AddCommMonoid M] (g : ℕ → M) (t : ℕ) :
    ∑ i ∈ range (2 * t), g i = ∑ i ∈ range t, (g (2 * i) + g (2 * i + 1)) := by
  induction t with
  | zero => simp
  | succ t ih =>
      have h : 2 * (t + 1) = 2 * t + 1 + 1 := by ring
      rw [h, Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ, ih]
      abel

/-! ## 1. The tiling polynomial, and the tiling lemma

`tilePoly E m = ∑_{i<E} X^{i·m}` is `(X^{E·m} − 1)/(X^m − 1)`.  Everything in
this section is elementary `ℤ[X]` and mentions no root of unity. -/

/-- **The tiling polynomial** `S_{E,m}(X) = ∑_{i<E} X^{i·m}`. -/
noncomputable def tilePoly (E m : ℕ) : Polynomial ℤ := ∑ i ∈ range E, X ^ (i * m)

@[simp] theorem tilePoly_one (m : ℕ) : tilePoly 1 m = 1 := by simp [tilePoly]

/-- **The doubling recursion**, the engine of the telescoping in Part 2:
`S_{2E,m} = S_{E,2m} · (X^m + 1)`. -/
theorem tilePoly_two_mul (E m : ℕ) :
    tilePoly (2 * E) m = tilePoly E (2 * m) * (X ^ m + 1) := by
  rw [tilePoly, tilePoly, sum_range_two_mul' (fun k => (X : Polynomial ℤ) ^ (k * m)) E,
    Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  have h1 : 2 * i * m = i * (2 * m) := by ring
  have h2 : (2 * i + 1) * m = i * (2 * m) + m := by ring
  rw [h1, h2, pow_add]
  ring

/-- The coefficients of a multiple of the tiling polynomial: `E` shifted copies
of the cofactor. -/
theorem coeff_tilePoly_mul (E m k : ℕ) (V : Polynomial ℤ) :
    (tilePoly E m * V).coeff k
      = ∑ i ∈ range E, if i * m ≤ k then V.coeff (k - i * m) else 0 := by
  rw [tilePoly, Finset.sum_mul, finsetSum_coeff]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_comm ((X : Polynomial ℤ) ^ (i * m)) V, coeff_mul_X_pow']

/-- **The degree bound forces a short cofactor.**  If `S_{E,m}·V` has degree
`< E·m` then `deg V < m`; otherwise the topmost copy would run past the top. -/
theorem natDegree_lt_of_tilePoly_mul {E m n : ℕ} (hE : 0 < E) (hm : 0 < m)
    (hn : n = E * m) {V : Polynomial ℤ} (hdeg : (tilePoly E m * V).natDegree < n) :
    V.natDegree < m := by
  by_contra hcon
  rw [Nat.not_lt] at hcon
  have hV : V ≠ 0 := by
    rintro rfl
    rw [Polynomial.natDegree_zero] at hcon
    omega
  set d : ℕ := V.natDegree with hd
  set e : ℕ := E - 1 with he
  set k : ℕ := e * m + d with hk
  have hsum : (∑ i ∈ range E, if i * m ≤ k then V.coeff (k - i * m) else 0)
      = (if e * m ≤ k then V.coeff (k - e * m) else 0) := by
    refine Finset.sum_eq_single_of_mem e (Finset.mem_range.mpr (by omega)) ?_
    intro i hi hie
    have hiE : i < E := Finset.mem_range.mp hi
    have hle : i * m ≤ e * m := Nat.mul_le_mul_right m (by omega)
    rw [if_pos (by omega)]
    refine coeff_eq_zero_of_natDegree_lt ?_
    have hsub : (e - i) * m = e * m - i * m := by rw [Nat.sub_mul]
    have hge : m ≤ (e - i) * m := Nat.le_mul_of_pos_left m (by omega)
    omega
  have hcoeff : (tilePoly E m * V).coeff k = V.coeff d := by
    rw [coeff_tilePoly_mul, hsum, if_pos (by omega)]
    congr 1
    omega
  have hlead : V.coeff d ≠ 0 := by
    rw [hd, Polynomial.coeff_natDegree]
    exact Polynomial.leadingCoeff_ne_zero.mpr hV
  have hkle : k ≤ (tilePoly E m * V).natDegree :=
    Polynomial.le_natDegree_of_ne_zero (by rw [hcoeff]; exact hlead)
  have hEm : e * m + m = E * m := by
    have h1 : e + 1 = E := by omega
    calc e * m + m = (e + 1) * m := by ring
      _ = E * m := by rw [h1]
  omega

/-- **PART 1 — the tiling lemma.**

If `S_{E,m}` divides `F` and `deg F < n = E·m`, then the coefficients of `F` are
periodic with period `m`:

```text
        coeff F (i·m + s)  =  coeff F s ,          i < E ,  s < m .
```

Equivalently `supp F = (supp F ∩ [0,m)) + m·{0,…,E−1}`: the support of `F` is a
union of the `E`-element arithmetic progressions of difference `m`.  No
hypothesis on the size of the coefficients is needed. -/
theorem coeff_eq_coeff_of_tilePoly_dvd {E m n : ℕ} (hE : 0 < E) (hm : 0 < m)
    (hn : n = E * m) {F : Polynomial ℤ} (hdeg : F.natDegree < n)
    (hdvd : tilePoly E m ∣ F) {i s : ℕ} (hi : i < E) (hs : s < m) :
    F.coeff (i * m + s) = F.coeff s := by
  obtain ⟨V, rfl⟩ := hdvd
  have hVdeg : V.natDegree < m := natDegree_lt_of_tilePoly_mul hE hm hn hdeg
  have key : ∀ j, j < E → (tilePoly E m * V).coeff (j * m + s) = V.coeff s := by
    intro j hj
    have hsum : (∑ i' ∈ range E,
          if i' * m ≤ j * m + s then V.coeff (j * m + s - i' * m) else 0)
        = (if j * m ≤ j * m + s then V.coeff (j * m + s - j * m) else 0) := by
      refine Finset.sum_eq_single_of_mem j (Finset.mem_range.mpr hj) ?_
      intro i' hi' hne
      have hi'E : i' < E := Finset.mem_range.mp hi'
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have hle : i' * m ≤ j * m := Nat.mul_le_mul_right m (le_of_lt hlt)
        rw [if_pos (by omega)]
        refine coeff_eq_zero_of_natDegree_lt ?_
        have hsub : (j - i') * m = j * m - i' * m := by rw [Nat.sub_mul]
        have hge : m ≤ (j - i') * m := Nat.le_mul_of_pos_left m (by omega)
        omega
      · refine if_neg ?_
        have hle : (j + 1) * m ≤ i' * m := Nat.mul_le_mul_right m (by omega)
        have hexp : (j + 1) * m = j * m + m := by ring
        omega
    rw [coeff_tilePoly_mul, hsum, if_pos (by omega)]
    congr 1
    omega
  rw [key i hi]
  have h0 := key 0 hE
  rw [Nat.zero_mul, Nat.zero_add] at h0
  exact h0.symm

/-- The `{−1,0,1}` form quoted in `ROUTES.md` §C1: the cofactor inherits the
coefficient range, because each of its coefficients *is* a coefficient of `F`. -/
theorem coeff_mem_of_tilePoly_dvd {E m n : ℕ} (hE : 0 < E) (hm : 0 < m)
    (hn : n = E * m) {F : Polynomial ℤ} (hdeg : F.natDegree < n)
    (hdvd : tilePoly E m ∣ F) (hcoeff : ∀ j, F.coeff j ∈ ({-1, 0, 1} : Set ℤ)) :
    ∃ V : Polynomial ℤ, F = tilePoly E m * V ∧ V.natDegree < m ∧
      ∀ j, V.coeff j ∈ ({-1, 0, 1} : Set ℤ) := by
  obtain ⟨V, hV⟩ := hdvd
  have hdeg' : (tilePoly E m * V).natDegree < n := by rw [← hV]; exact hdeg
  have hVdeg : V.natDegree < m := natDegree_lt_of_tilePoly_mul hE hm hn hdeg'
  refine ⟨V, hV, hVdeg, fun j => ?_⟩
  by_cases hj : j < m
  · have hsum : (∑ i' ∈ range E,
        if i' * m ≤ 0 * m + j then V.coeff (0 * m + j - i' * m) else 0)
        = (if 0 * m ≤ 0 * m + j then V.coeff (0 * m + j - 0 * m) else 0) := by
      refine Finset.sum_eq_single_of_mem 0 (Finset.mem_range.mpr hE) ?_
      intro i' hi' hne
      refine if_neg ?_
      have h1 : 1 * m ≤ i' * m := Nat.mul_le_mul_right m (by omega)
      have h2 : (1 : ℕ) * m = m := by ring
      have h3 : (0 : ℕ) * m = 0 := by ring
      omega
    have h0 : (tilePoly E m * V).coeff (0 * m + j) = V.coeff j := by
      rw [coeff_tilePoly_mul, hsum, if_pos (by omega)]
      congr 1
      omega
    rw [Nat.zero_mul, Nat.zero_add] at h0
    rw [← h0, ← hV]
    exact hcoeff j
  · rw [coeff_eq_zero_of_natDegree_lt (by omega)]
    simp

/-! ## 2. Cyclotomic descent

`Φ_{2^{t+1}} = X^{2^t} + 1`, and a `ℤ`-polynomial vanishing at a primitive
`2^{t+1}`-th root of unity in a characteristic-zero field is divisible by it. -/

section Cyclotomic

variable {K : Type*} [Field K] [CharZero K]

/-- `Φ_{2^{t+1}} = X^{2^t} + 1`. -/
theorem cyclotomic_two_pow_succ (t : ℕ) :
    cyclotomic (2 ^ (t + 1)) ℤ = X ^ (2 ^ t) + 1 := by
  rw [cyclotomic_prime_pow_eq_geom_sum Nat.prime_two, Finset.sum_range_succ,
    Finset.sum_range_one]
  ring

/-- **The descent step.**  A primitive `2^{t+1}`-th root of unity in a
characteristic-zero field has minimal polynomial `X^{2^t} + 1` over `ℤ`, so that
factor divides every integer polynomial vanishing there. -/
theorem X_pow_add_one_dvd_of_aeval_eq_zero {t : ℕ} {η : K}
    (hη : IsPrimitiveRoot η (2 ^ (t + 1))) {G : Polynomial ℤ}
    (h : aeval η G = 0) : (X ^ (2 ^ t) + 1 : Polynomial ℤ) ∣ G := by
  have hpos : 0 < 2 ^ (t + 1) := pow_pos (by norm_num) _
  rw [← cyclotomic_two_pow_succ t, cyclotomic_eq_minpoly hη hpos]
  exact minpoly.isIntegrallyClosed_dvd (hη.isIntegral hpos) h

/-- **PART 2 — the telescoping.**

If `F ∈ ℤ[X]` vanishes at `ζ^{2^l}` for every `l < L`, where `ζ` is a primitive
`2^v`-th root of unity in a characteristic-zero field and `L ≤ v`, then

```text
        S_{2^L,\,2^{v−L}}  =  (X^{2^v} − 1)/(X^{2^{v−L}} − 1)    divides   F
```

in `ℤ[X]`.  Proved by induction on `L`, peeling one cyclotomic factor per step;
see the module docstring for why no coprimality argument is needed. -/
theorem tilePoly_dvd_of_vanishing {v : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ v))
    {F : Polynomial ℤ} :
    ∀ L, L ≤ v → (∀ l < L, aeval (ζ ^ (2 ^ l)) F = 0) →
      tilePoly (2 ^ L) (2 ^ (v - L)) ∣ F := by
  intro L
  induction L with
  | zero => intro _ _; simp
  | succ l ih =>
      intro hL hvan
      obtain ⟨G, hG⟩ := ih (by omega) (fun j hj => hvan j (by omega))
      have hsplit : (2 : ℕ) ^ v = 2 ^ l * 2 ^ (v - l) := by
        rw [← pow_add]; congr 1; omega
      have hη : IsPrimitiveRoot (ζ ^ (2 ^ l)) (2 ^ (v - l)) :=
        IsPrimitiveRoot.pow (pow_pos (by norm_num) _) hζ hsplit
      have hηone : (ζ ^ (2 ^ l)) ^ (2 ^ (v - l)) = 1 := hη.pow_eq_one
      have hT : aeval (ζ ^ (2 ^ l)) (tilePoly (2 ^ l) (2 ^ (v - l)))
          = (((2 : ℕ) ^ l : ℕ) : K) := by
        rw [tilePoly, map_sum]
        rw [Finset.sum_congr rfl (fun i _ => by
          rw [map_pow, aeval_X, mul_comm, pow_mul, hηone, one_pow])]
        simp
      have hFη : aeval (ζ ^ (2 ^ l)) F = 0 := hvan l (by omega)
      have hTne : (((2 : ℕ) ^ l : ℕ) : K) ≠ 0 :=
        Nat.cast_ne_zero.mpr (pow_pos (by norm_num) l).ne'
      have hGη : aeval (ζ ^ (2 ^ l)) G = 0 := by
        rw [hG, map_mul, hT] at hFη
        exact (mul_eq_zero.mp hFη).resolve_left hTne
      have hvl : v - l = (v - (l + 1)) + 1 := by omega
      obtain ⟨W, hW⟩ : (X ^ (2 ^ (v - (l + 1))) + 1 : Polynomial ℤ) ∣ G := by
        refine X_pow_add_one_dvd_of_aeval_eq_zero ?_ hGη
        rw [← hvl]; exact hη
      refine ⟨W, ?_⟩
      rw [hG, hW, ← mul_assoc]
      congr 1
      have h1 : (2 : ℕ) ^ (l + 1) = 2 * 2 ^ l := by ring
      have h2 : (2 : ℕ) * 2 ^ (v - (l + 1)) = 2 ^ (v - l) := by
        rw [← pow_succ']; congr 1; omega
      rw [h1, tilePoly_two_mul, h2]

end Cyclotomic

/-! ## 3. The combinatorial conclusion, on index sets

`A, B ⊆ range (2^v)` are the exponent sets of subsets of `μ_n`.  Working with
exponents keeps the statement independent of which field the roots of unity live
in, which is what lets Part 4 name the characteristic hypothesis explicitly
rather than smuggle it in through `Smooth`. -/

/-- Pushing an image through a `biUnion` (stated locally: the mathlib lemma of
this name pushes an image out of the *index* set, not out of the family). -/
private theorem image_biUnion' {α β : Type*} [DecidableEq α] [DecidableEq β]
    (T : Finset ℕ) (t : ℕ → Finset α) (f : α → β) :
    (T.biUnion t).image f = T.biUnion fun s => (t s).image f := by
  ext x
  simp only [Finset.mem_image, Finset.mem_biUnion]
  constructor
  · rintro ⟨a, ⟨s, hs, ha⟩, rfl⟩; exact ⟨s, hs, a, ha, rfl⟩
  · rintro ⟨s, hs, a, ha, rfl⟩; exact ⟨a, ⟨s, hs, ha⟩, rfl⟩

/-- The `E`-element arithmetic progression of difference `m` through `s`: the
index-set avatar of a coset of `μ_E`. -/
def prog (m E s : ℕ) : Finset ℕ := (range E).image (fun i => s + i * m)

theorem card_prog {m E s : ℕ} (hm : 0 < m) : (prog m E s).card = E := by
  rw [prog, Finset.card_image_of_injOn, card_range]
  intro a _ b _ hab
  have hab' : s + a * m = s + b * m := hab
  exact Nat.eq_of_mul_eq_mul_right hm (by omega)

theorem mem_prog {m E s i : ℕ} (hi : i < E) : s + i * m ∈ prog m E s :=
  Finset.mem_image_of_mem _ (Finset.mem_range.mpr hi)

/-- **The indicator polynomial** `∑_{a ∈ A} X^a`. -/
noncomputable def indPoly (A : Finset ℕ) : Polynomial ℤ := ∑ a ∈ A, X ^ a

theorem coeff_indPoly (A : Finset ℕ) (j : ℕ) :
    (indPoly A).coeff j = if j ∈ A then 1 else 0 := by
  rw [indPoly, finsetSum_coeff]
  simp [Polynomial.coeff_X_pow, Finset.sum_ite_eq]

/-- **The PTE difference polynomial** `∑_{a∈A} X^a − ∑_{b∈B} X^b`. -/
noncomputable def pteDiff (A B : Finset ℕ) : Polynomial ℤ := indPoly A - indPoly B

theorem coeff_pteDiff (A B : Finset ℕ) (j : ℕ) :
    (pteDiff A B).coeff j = (if j ∈ A then 1 else 0) - (if j ∈ B then 1 else 0) := by
  rw [pteDiff, coeff_sub, coeff_indPoly, coeff_indPoly]

theorem coeff_pteDiff_eq_one {A B : Finset ℕ} (hdisj : Disjoint A B) {j : ℕ}
    (hj : j ∈ A) : (pteDiff A B).coeff j = 1 := by
  rw [coeff_pteDiff, if_pos hj, if_neg (Finset.disjoint_left.mp hdisj hj), sub_zero]

theorem mem_of_coeff_pteDiff_eq_one {A B : Finset ℕ} {j : ℕ}
    (h : (pteDiff A B).coeff j = 1) : j ∈ A := by
  by_contra hj
  rw [coeff_pteDiff, if_neg hj] at h
  split_ifs at h <;> omega

/-- The coefficients of a PTE difference polynomial lie in `{−1,0,1}` — the
hypothesis §C1 attaches to the tiling lemma. -/
theorem coeff_pteDiff_mem (A B : Finset ℕ) (j : ℕ) :
    (pteDiff A B).coeff j ∈ ({-1, 0, 1} : Set ℤ) := by
  rw [coeff_pteDiff]
  split_ifs <;> simp

theorem natDegree_pteDiff_lt {A B : Finset ℕ} {n : ℕ} (hn : 0 < n)
    (hA : A ⊆ range n) (hB : B ⊆ range n) : (pteDiff A B).natDegree < n := by
  rcases eq_or_ne (pteDiff A B) 0 with h | h
  · rw [h]; simpa using hn
  · by_contra hcon
    rw [Nat.not_lt] at hcon
    refine (mt Polynomial.leadingCoeff_eq_zero.mp h) ?_
    rw [Polynomial.leadingCoeff, coeff_pteDiff, if_neg, if_neg, sub_zero]
    · exact fun hmem => absurd (Finset.mem_range.mp (hB hmem)) (by omega)
    · exact fun hmem => absurd (Finset.mem_range.mp (hA hmem)) (by omega)

section Index

variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem aeval_pteDiff (A B : Finset ℕ) {η : K} :
    aeval η (pteDiff A B) = (∑ a ∈ A, η ^ a) - ∑ b ∈ B, η ^ b := by
  simp [pteDiff, indPoly, map_sum]

/-- **PART 3 — the closure statement.**

`A` is closed under moving by the difference `m = 2^{v−L}`: from any `a ∈ A` the
whole progression `a mod m + m·{0,…,2^L−1}` lies in `A`. -/
theorem pte_index_closed {v L : ℕ} (hL : L ≤ v) {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ v)) (hB : B ⊆ range (2 ^ v)) (hdisj : Disjoint A B)
    {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ v))
    (hpow : ∀ l < L, ∑ a ∈ A, (ζ ^ a) ^ (2 ^ l) = ∑ b ∈ B, (ζ ^ b) ^ (2 ^ l))
    {a : ℕ} (ha : a ∈ A) {i : ℕ} (hi : i < 2 ^ L) :
    a % 2 ^ (v - L) + i * 2 ^ (v - L) ∈ A := by
  set m : ℕ := 2 ^ (v - L) with hm
  set E : ℕ := 2 ^ L with hE
  have hmpos : 0 < m := pow_pos (by norm_num) _
  have hEpos : 0 < E := pow_pos (by norm_num) _
  have hnpos : 0 < 2 ^ v := pow_pos (by norm_num) _
  have hn : (2 : ℕ) ^ v = E * m := by rw [hE, hm, ← pow_add]; congr 1; omega
  have hvan : ∀ l < L, aeval (ζ ^ (2 ^ l)) (pteDiff A B) = 0 := by
    intro l hl
    rw [aeval_pteDiff, sub_eq_zero]
    have hrw : ∀ S : Finset ℕ,
        ∑ x ∈ S, (ζ ^ (2 ^ l)) ^ x = ∑ x ∈ S, (ζ ^ x) ^ (2 ^ l) :=
      fun S => Finset.sum_congr rfl fun x _ => by rw [← pow_mul, ← pow_mul, Nat.mul_comm]
    rw [hrw A, hrw B]
    exact hpow l hl
  have hdvd : tilePoly E m ∣ pteDiff A B := tilePoly_dvd_of_vanishing hζ L hL hvan
  have hdeg : (pteDiff A B).natDegree < 2 ^ v := natDegree_pteDiff_lt hnpos hA hB
  have hper : ∀ i' < E, ∀ s' < m,
      (pteDiff A B).coeff (i' * m + s') = (pteDiff A B).coeff s' :=
    fun _ hi' _ hs' =>
      coeff_eq_coeff_of_tilePoly_dvd (n := 2 ^ v) hEpos hmpos hn hdeg hdvd hi' hs'
  have haq : a % m < m := Nat.mod_lt _ hmpos
  have halt : a < 2 ^ v := Finset.mem_range.mp (hA ha)
  have hadiv : a / m < E := by
    rw [Nat.div_lt_iff_lt_mul hmpos]
    rw [hn] at halt; omega
  have hares : a / m * m + a % m = a := by
    rw [Nat.mul_comm]; exact Nat.div_add_mod a m
  have hone : (pteDiff A B).coeff (a % m) = 1 := by
    have hx := hper _ hadiv _ haq
    rw [hares] at hx
    rw [← hx]
    exact coeff_pteDiff_eq_one hdisj ha
  refine mem_of_coeff_pteDiff_eq_one (B := B) ?_
  rw [Nat.add_comm (a % m) (i * m), hper _ hi _ haq]
  exact hone

/-- **PART 3 — the coset decomposition.**  `A` is the union of the progressions
through its own residues: the index form of "`A` is a union of cosets of
`μ_E`". -/
theorem pte_index_biUnion {v L : ℕ} (hL : L ≤ v) {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ v)) (hB : B ⊆ range (2 ^ v)) (hdisj : Disjoint A B)
    {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ v))
    (hpow : ∀ l < L, ∑ a ∈ A, (ζ ^ a) ^ (2 ^ l) = ∑ b ∈ B, (ζ ^ b) ^ (2 ^ l)) :
    A = (A.image (· % 2 ^ (v - L))).biUnion (prog (2 ^ (v - L)) (2 ^ L)) := by
  classical
  have hmpos : 0 < 2 ^ (v - L) := pow_pos (by norm_num) _
  have hn : (2 : ℕ) ^ v = 2 ^ L * 2 ^ (v - L) := by rw [← pow_add]; congr 1; omega
  ext a
  simp only [Finset.mem_biUnion, Finset.mem_image]
  constructor
  · intro ha
    have halt : a < 2 ^ v := Finset.mem_range.mp (hA ha)
    have hadiv : a / 2 ^ (v - L) < 2 ^ L := by
      rw [Nat.div_lt_iff_lt_mul hmpos]
      rw [hn] at halt; omega
    refine ⟨a % 2 ^ (v - L), ⟨a, ha, rfl⟩, ?_⟩
    have hres : a % 2 ^ (v - L) + a / 2 ^ (v - L) * 2 ^ (v - L) = a := by
      rw [Nat.add_comm, Nat.mul_comm]; exact Nat.div_add_mod a _
    have hmem := mem_prog (m := 2 ^ (v - L)) (E := 2 ^ L) (s := a % 2 ^ (v - L))
      (i := a / 2 ^ (v - L)) hadiv
    rwa [hres] at hmem
  · rintro ⟨s, ⟨a₀, ha₀, rfl⟩, hmem⟩
    obtain ⟨i, hi, hxi⟩ := Finset.mem_image.mp hmem
    rw [← hxi]
    exact pte_index_closed hL hA hB hdisj hζ hpow ha₀ (Finset.mem_range.mp hi)

/-- **PART 3 — `E ∣ |A|`.**  The progressions through distinct residues are
disjoint and each has exactly `E = 2^L` elements. -/
theorem pte_index_card_dvd {v L : ℕ} (hL : L ≤ v) {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ v)) (hB : B ⊆ range (2 ^ v)) (hdisj : Disjoint A B)
    {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ v))
    (hpow : ∀ l < L, ∑ a ∈ A, (ζ ^ a) ^ (2 ^ l) = ∑ b ∈ B, (ζ ^ b) ^ (2 ^ l)) :
    2 ^ L ∣ A.card := by
  classical
  have hmpos : 0 < 2 ^ (v - L) := pow_pos (by norm_num) _
  have hres : ∀ (s : ℕ), s < 2 ^ (v - L) → ∀ x ∈ prog (2 ^ (v - L)) (2 ^ L) s,
      x % 2 ^ (v - L) = s := by
    intro s hs x hx
    obtain ⟨i, -, hxi⟩ := Finset.mem_image.mp hx
    rw [← hxi, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hs]
  have hdisjprog : ∀ s ∈ A.image (· % 2 ^ (v - L)), ∀ s' ∈ A.image (· % 2 ^ (v - L)),
      s ≠ s' → Disjoint (prog (2 ^ (v - L)) (2 ^ L) s) (prog (2 ^ (v - L)) (2 ^ L) s') := by
    intro s hs s' hs' hne
    obtain ⟨a, -, rfl⟩ := Finset.mem_image.mp hs
    obtain ⟨a', -, rfl⟩ := Finset.mem_image.mp hs'
    rw [Finset.disjoint_left]
    intro x hx hx'
    exact hne ((hres _ (Nat.mod_lt _ hmpos) x hx).symm.trans (hres _ (Nat.mod_lt _ hmpos) x hx'))
  rw [pte_index_biUnion hL hA hB hdisj hζ hpow, Finset.card_biUnion hdisjprog]
  exact Finset.dvd_sum fun s _ => by rw [card_prog hmpos]

end Index

/-! ## 4. The repo bridge — under an explicit `CharZero F`

`Smooth F` says nothing about the characteristic of `F`, and the prize field has
characteristic `p`.  Every statement below therefore carries `[CharZero F]` as a
hypothesis *on the instantiation*, never as an assumption about the prize
parameters. -/

namespace Smooth

section Transport

variable {F : Type*} [Field F] [DecidableEq F] (D : Smooth F)

/-- The exponent set of a subset of the domain. -/
def idx (A : Finset F) : Finset ℕ := (range D.n).filter fun i => D.g ^ i ∈ A

theorem idx_subset (A : Finset F) : D.idx A ⊆ range D.n := Finset.filter_subset _ _

theorem injOn_idx (A : Finset F) :
    Set.InjOn (fun i => D.g ^ i) (D.idx A : Set ℕ) := fun _ ha _ hb hab =>
  D.injOn_pow (D.idx_subset A ha) (D.idx_subset A hb) hab

theorem image_idx {A : Finset F} (hA : A ⊆ D.pts) :
    (D.idx A).image (fun i => D.g ^ i) = A := by
  ext x
  simp only [Finset.mem_image, idx, Finset.mem_filter, Finset.mem_range]
  constructor
  · rintro ⟨i, ⟨-, hi⟩, rfl⟩; exact hi
  · intro hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp (hA hx)
    exact ⟨i, ⟨Finset.mem_range.mp hi, hx⟩, rfl⟩

theorem card_idx {A : Finset F} (hA : A ⊆ D.pts) : (D.idx A).card = A.card := by
  conv_rhs => rw [← D.image_idx hA]
  rw [Finset.card_image_of_injOn (D.injOn_idx A)]

theorem disjoint_idx {A B : Finset F} (h : Disjoint A B) :
    Disjoint (D.idx A) (D.idx B) := by
  rw [Finset.disjoint_left]
  intro i hi hi'
  exact Finset.disjoint_left.mp h (Finset.mem_filter.mp hi).2 (Finset.mem_filter.mp hi').2

theorem psum_eq_sum_idx {A : Finset F} (hA : A ⊆ D.pts) (r : ℕ) :
    psum A r = ∑ i ∈ D.idx A, (D.g ^ i) ^ r := by
  rw [psum]
  conv_lhs => rw [← D.image_idx hA]
  rw [Finset.sum_image (D.injOn_idx A)]

/-- The block `g^s·μ_E` is the image of the index progression through `s`: the
repo's `block` **is** `prog`, transported along `i ↦ g^i`. -/
theorem block_eq_image_prog (E s : ℕ) :
    D.block E s = (prog (D.blockCount E) E s).image (fun i => D.g ^ i) := by
  rw [block, prog, Finset.image_image]
  exact Finset.image_congr fun i _ => by simp [Nat.mul_comm]

end Transport

section CharZeroBridge

variable {F : Type*} [Field F] [DecidableEq F] [CharZero F] (D : Smooth F)

omit [CharZero F] in
/-- The power-sum hypothesis Part 3 needs, extracted from `IsPTE`. -/
private theorem pow_two_pow_of_isPTE {q : ℕ} (hq : 0 < q) {A B : Finset F}
    (hA : A ⊆ D.pts) (hB : B ⊆ D.pts) (hpte : IsPTE q A B) :
    ∀ l < Nat.log 2 q + 1, ∑ a ∈ D.idx A, ((D.g ^ a : F)) ^ (2 ^ l)
      = ∑ b ∈ D.idx B, ((D.g ^ b : F)) ^ (2 ^ l) := by
  intro l hl
  have hle : 2 ^ l ≤ q :=
    le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) (Nat.pow_log_le_self 2 hq.ne')
  rw [← D.psum_eq_sum_idx hA, ← D.psum_eq_sum_idx hB]
  exact hpte.psum_eq (2 ^ l) (Nat.one_le_pow _ _ (by norm_num)) hle

omit [DecidableEq F] [CharZero F] in
private theorem log_succ_le_v {q : ℕ} (hEn : d0 q ≤ D.n) : Nat.log 2 q + 1 ≤ D.v := by
  by_contra hcon
  rw [Nat.not_le] at hcon
  have h1 : (2 : ℕ) ^ D.v < 2 ^ (Nat.log 2 q + 1) :=
    Nat.pow_lt_pow_right (by norm_num) (by omega)
  have h2 : D.n < d0 q := by simpa [Smooth.n, d0] using h1
  omega

/-- **THE 2-POWER PTE RIGIDITY THEOREM, in the repo's vocabulary.**

A PTE-`q` pair on a 2-power domain over a **characteristic-zero** field consists
of unions of `μ_E`-cosets, `E = d₀(q)`:

```text
        A  =  ⋃_{s ∈ S} g^s · μ_E ,        S ⊆ {0, …, n/E − 1} .
```

This is the exact converse of `Vanishing.Ew_union_blocks`.  The characteristic
hypothesis is not removable — see the module docstring and `ROUTES.md` §C2. -/
theorem pte_eq_biUnion_block {q : ℕ} (hq : 0 < q) (hEn : d0 q ≤ D.n)
    {A B : Finset F} (hA : A ⊆ D.pts) (hB : B ⊆ D.pts) (hpte : IsPTE q A B) :
    ∃ S : Finset ℕ, (∀ s ∈ S, s < D.blockCount (d0 q)) ∧
      A = S.biUnion (D.block (d0 q)) := by
  classical
  have hLv : Nat.log 2 q + 1 ≤ D.v := D.log_succ_le_v hEn
  have hE : d0 q = 2 ^ (Nat.log 2 q + 1) := rfl
  have hmb : D.blockCount (d0 q) = 2 ^ (D.v - (Nat.log 2 q + 1)) := by
    rw [blockCount, Smooth.n, hE, Nat.pow_div hLv (by norm_num)]
  have hbi := pte_index_biUnion (K := F) (v := D.v) (L := Nat.log 2 q + 1) hLv
    (D.idx_subset A) (D.idx_subset B) (D.disjoint_idx hpte.disj) D.isRoot'
    (D.pow_two_pow_of_isPTE hq hA hB hpte)
  set S : Finset ℕ := (D.idx A).image (· % 2 ^ (D.v - (Nat.log 2 q + 1))) with hS
  refine ⟨S, ?_, ?_⟩
  · intro s hs
    obtain ⟨a, -, rfl⟩ := Finset.mem_image.mp hs
    rw [hmb]
    exact Nat.mod_lt _ (pow_pos (by norm_num) _)
  · have h1 : A = (D.idx A).image (fun i => D.g ^ i) := (D.image_idx hA).symm
    have hfun : (fun s => (prog (2 ^ (D.v - (Nat.log 2 q + 1)))
          (2 ^ (Nat.log 2 q + 1)) s).image (fun i => D.g ^ i))
        = D.block (d0 q) := by
      funext s
      rw [D.block_eq_image_prog (d0 q) s, hmb, hE]
    rw [h1, hbi, image_biUnion', hfun]

/-- **`E ∣ t`**: the half-size of any PTE-`q` pair on a characteristic-zero
2-power domain is divisible by `d₀(q)`. -/
theorem d0_dvd_card_of_isPTE {q : ℕ} (hq : 0 < q) (hEn : d0 q ≤ D.n)
    {A B : Finset F} (hA : A ⊆ D.pts) (hB : B ⊆ D.pts) (hpte : IsPTE q A B) :
    d0 q ∣ A.card := by
  classical
  have hLv : Nat.log 2 q + 1 ≤ D.v := D.log_succ_le_v hEn
  have h := pte_index_card_dvd (K := F) (v := D.v) (L := Nat.log 2 q + 1) hLv
    (D.idx_subset A) (D.idx_subset B) (D.disjoint_idx hpte.disj) D.isRoot'
    (D.pow_two_pow_of_isPTE hq hA hB hpte)
  rwa [D.card_idx hA] at h

/-- **The PTE floor, strengthened.**  A nonempty PTE-`q` pair has half-size at
least `d₀(q) > q`, so the window `[q+1, d₀(q)−1]` of half-sizes is empty — and so
is every window `(jE, (j+1)E)`. -/
theorem d0_le_card_of_isPTE {q : ℕ} (hq : 0 < q) (hEn : d0 q ≤ D.n)
    {A B : Finset F} (hA : A ⊆ D.pts) (hB : B ⊆ D.pts) (hpte : IsPTE q A B)
    (hne : A.Nonempty) : d0 q ≤ A.card :=
  Nat.le_of_dvd (Finset.card_pos.mpr hne) (D.d0_dvd_card_of_isPTE hq hEn hA hB hpte)

end CharZeroBridge

end Smooth

/-! ## 5. Non-vacuity of the characteristic-zero hypothesis

`Domain/Instances.lean` witnesses the `Λ_max` track over `F17` and `F97`, both of
characteristic `p`; nothing there can instantiate §4.  `μ_{2^v} ⊂ ℂ` can, at every
depth — which is also the sharpest way to say what §4 *is*: a statement about `ℂ`
and its subfields, not about the prize field. -/

/-- A characteristic-zero smooth domain of every depth: `μ_{2^v} ⊂ ℂ`, generated
by `exp(2πi/2^v)`. -/
noncomputable def complexSmooth (v : ℕ) : Smooth ℂ :=
  ⟨v, Complex.exp (2 * Real.pi * Complex.I / ((2 ^ v : ℕ) : ℂ)),
    Complex.isPrimitiveRoot_exp _ (by positivity)⟩

@[simp] theorem complexSmooth_n (v : ℕ) : (complexSmooth v).n = 2 ^ v := rfl

end Proxigap.Domain
