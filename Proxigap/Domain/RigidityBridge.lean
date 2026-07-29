/-
# Proxigap.Domain.RigidityBridge — from an arithmetic hypothesis to the prize

`ROUTES.md` R15's target.  `Anchored` showed that **rigidity ⟹ the prize**; this
module reduces rigidity itself to an explicit *arithmetic* statement about the
prime, so that the whole programme reads as a single implication whose hypothesis
is checkable one pair at a time.

## The divisibility form of the certificate (§1)

`HistogramStability.eval_ne_zero_of_bezout` was stated with `|c| < p`.  Its real
hypothesis is `p ∤ c` — the Bezout evaluation gives `(c : F) = 0`, i.e. `p ∣ c`,
and nothing about size is used.  `eval_ne_zero_of_not_dvd` is that version, and it
is strictly stronger: a prime far below `|c|` still separates as long as it misses
`c`.  This matters, because the census primes *are* below the uniform bound and
the whole point of `pairSep` was to be checked, not compared.

```text
        p ∤ Res(Φ_n, f)   ⟹   f(g) ≠ 0 in every field of characteristic p
```

## The bridge (§2)

```text
   IF  every non-block pair (A,B) of the band has a row r ≤ q with
         (a)  Φ_n ∤ σ_r(A) − σ_r(B)          [the char-0 difference is nonzero]
         (b)  p ∤ pairSep n r A B            [the prime misses that row's resultant]
   THEN every char-p same-syndrome pair of the band is block-structured.
```

`rigidity_of_pairSep`.  The proof is the contrapositive of §1 applied rowwise:
a char-`p` collision at a row whose resultant `p` misses forces a char-`0`
collision at that row, contradicting (a).

Hypothesis (a) is what `Domain.Crystal`'s char-`0` PTE rigidity supplies for
non-block pairs — a non-block pair *cannot* have `Φ_n` dividing every row
difference, since that is exactly the coset-union conclusion.  It is left as a
hypothesis here rather than derived, because Crystal is stated in the power-sum
vocabulary and this module is in the polynomial (`expPoly`/`syn0`) one; see the
scope note below.

## The endpoint (§3)

`fibre_lt_budget_of_rigid` composes `Anchored.prize_fibre_le_choose_pred` with
`Anchored.rigidity_implies_prize`: at the prize parameters (`|M| = 520192`,
block size `2^13`, `128` blocks, `64` full blocks per member) rigidity alone puts
every fibre **strictly below `2^128`**.  Chaining §2 into it gives

```text
   IF  every non-block band pair has a row where `p` misses its `pairSep`
   THEN the list size at (n, q, p) is below the budget.
```

which is the implication R15's valuation attack will try to discharge the
hypothesis of.

## Scope, stated honestly

Two links are hypotheses here, not theorems:

* **Crystal glue.**  (a) above is Crystal's contrapositive, but transporting it
  costs a vocabulary change (`psum`/`Ew` vs `expPoly`); it is left as an input.
* **Band-to-fibre transfer.**  §2 concludes "the *exponent pair* is
  block-structured"; `Anchored.RigidPair` is about the *domain sets*
  `M ∖ M'`, `M' ∖ M`.  The two are the same statement in different coordinates,
  but the translation is not written here — `fibre_lt_budget_of_rigid` therefore
  takes `RigidPair` as its hypothesis, and the composed statement
  `prize_of_rigid_band` names the transfer explicitly.

Everything else is proved.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R15, `ANCHORED.RIGIDITY.IMPLIES.PRIZE.THM`, `PAIRSEP.CERTIFICATE.THM`.*
-/
import Proxigap.Domain.HistogramStability
import Proxigap.Domain.Anchored

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The divisibility form of the certificate -/

/-- **The certificate, in its real form.**  A prime that *misses* the Bezout
constant separates — no size comparison is involved. -/
theorem eval_ne_zero_of_not_dvd {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n)
    {c : ℤ} {A B f : Polynomial ℤ}
    (hbez : A * cyclotomic n ℤ + B * f = Polynomial.C c) (hnd : ¬ (p : ℤ) ∣ c) :
    Polynomial.eval₂ (Int.castRingHom F) g f ≠ 0 := by
  intro hzero
  have hcyc : Polynomial.eval₂ (Int.castRingHom F) g (cyclotomic n ℤ) = 0 := by
    rw [Polynomial.eval₂_eq_eval_map, map_cyclotomic]
    exact isRoot_cyclotomic_iff.mpr hg
  have hev := congrArg (Polynomial.eval₂ (Int.castRingHom F) g) hbez
  simp only [Polynomial.eval₂_add, Polynomial.eval₂_mul, Polynomial.eval₂_C, hcyc, hzero,
    mul_zero, add_zero] at hev
  have hcF : ((c : ℤ) : F) = 0 := by simpa using hev.symm
  exact hnd ((CharP.intCast_eq_zero_iff F p c).mp hcF)

/-- The same, with the canonical constant: `p ∤ Res(Φ_n, f)` separates. -/
theorem eval_ne_zero_of_not_dvd_sepRes {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n)
    {f : Polynomial ℤ} (hnd : ¬ (p : ℤ) ∣ sepRes n f) :
    Polynomial.eval₂ (Int.castRingHom F) g f ≠ 0 := by
  obtain ⟨A, B, hbez⟩ := exists_bezout_resultant hn f
  refine eval_ne_zero_of_not_dvd hg (A := A) (B := B) ?_ hnd
  rw [← hbez]; ring

/-- **Rowwise separation for a pair.**  If the prime misses the row's resultant
and the char-`0` difference is nonzero, the char-`p` syndromes differ at that
row. -/
theorem psum_ne_of_not_dvd_pairSep {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n) (r : ℕ)
    (A B : Finset ℕ) (hnd : ¬ (p : ℤ) ∣ pairSep n r A B) :
    ∑ a ∈ A, g ^ (r * a) ≠ ∑ b ∈ B, g ^ (r * b) := by
  have hne := eval_ne_zero_of_not_dvd_sepRes hg hn (f := expPoly r A - expPoly r B) hnd
  rw [Polynomial.eval₂_sub, eval_expPoly, eval_expPoly, sub_ne_zero] at hne
  exact hne

/-! ## 2. The bridge -/

/-- **THE RIGIDITY BRIDGE.**  If every non-block pair of the band has a row on
which the prime misses that row's resultant, then every char-`p` same-syndrome
pair of the band is block-structured.

`Blk` is an abstract block predicate and `band` an abstract finite family, so the
statement composes with whatever notion of "block-structured at scale `d₀(q)`"
the consumer uses. -/
theorem rigidity_of_pairSep {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n) (q : ℕ)
    (band : Finset (Finset ℕ × Finset ℕ)) (Blk : Finset ℕ → Finset ℕ → Prop)
    (H : ∀ P ∈ band, ¬ Blk P.1 P.2 → ∃ r ∈ Finset.Icc 1 q,
        ¬ cyclotomic n ℤ ∣ (expPoly r P.1 - expPoly r P.2) ∧
          ¬ (p : ℤ) ∣ pairSep n r P.1 P.2) :
    ∀ P ∈ band, (∀ r ∈ Finset.Icc 1 q,
        ∑ a ∈ P.1, g ^ (r * a) = ∑ b ∈ P.2, g ^ (r * b)) → Blk P.1 P.2 := by
  intro P hP hcoll
  by_contra hblk
  obtain ⟨r, hr, -, hnd⟩ := H P hP hblk
  exact psum_ne_of_not_dvd_pairSep hg hn r P.1 P.2 hnd (hcoll r hr)

/-! ## 3. The endpoint: arithmetic hypothesis ⟹ below the budget -/

/-- **Rigidity at the prize parameters puts every fibre below the budget.**
`Anchored.prize_fibre_le_choose_pred` gives the `C(127,64)` ceiling — the pure
branch is empty because `2^13 ∤ 520192` — and `Anchored.rigidity_implies_prize`
puts that below `2^128`, with a factor of `16` to spare. -/
theorem fibre_lt_budget_of_rigid {α ι : Type*} [DecidableEq α] [DecidableEq ι]
    {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = 64)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = 2 ^ 13)
    (hm : ∀ M ∈ Fib, M.card = 520192) (hne : Fib.Nonempty)
    (hB : (L.image blk).card = 128) :
    Fib.card < 2 ^ 128 := by
  have hceil : Fib.card ≤ Nat.choose ((L.image blk).card - 1) 64 :=
    prize_fibre_le_choose_pred hsub hrig hj hD hm hne
  rw [hB] at hceil
  have h127 : (128 - 1 : ℕ) = 127 := by norm_num
  rw [h127] at hceil
  exact rigidity_implies_prize (hceil.trans (Nat.le_add_right _ 1))

/-- **THE COMPOSED IMPLICATION.**  Arithmetic hypothesis on `p` ⟹ the list size
at the prize parameters is below the budget.

The two named inputs are the ones §2's scope note isolates: `hCrystal` is
Crystal's char-`0` contrapositive (a non-block pair has a row with nonzero
char-`0` difference), and `htransfer` is the coordinate change from
"block-structured exponent pair" to `Anchored.RigidPair` on domain sets. -/
theorem prize_of_rigid_band {F : Type*} [Field F] {p : ℕ} [CharP F p] {n : ℕ}
    [NeZero (n : F)] {g : F} (hg : IsPrimitiveRoot g n) (hn : 0 < n) (q : ℕ)
    (band : Finset (Finset ℕ × Finset ℕ)) (Blk : Finset ℕ → Finset ℕ → Prop)
    {α ι : Type*} [DecidableEq α] [DecidableEq ι]
    {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    -- the arithmetic hypothesis: `p` misses a row resultant of every non-block pair
    (harith : ∀ P ∈ band, ¬ Blk P.1 P.2 → ∃ r ∈ Finset.Icc 1 q,
        ¬ cyclotomic n ℤ ∣ (expPoly r P.1 - expPoly r P.2) ∧
          ¬ (p : ℤ) ∣ pairSep n r P.1 P.2)
    -- Crystal's char-0 side and the coordinate change, named
    (htransfer : (∀ P ∈ band, (∀ r ∈ Finset.Icc 1 q,
        ∑ a ∈ P.1, g ^ (r * a) = ∑ b ∈ P.2, g ^ (r * b)) → Blk P.1 P.2) →
      ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = 64)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = 2 ^ 13)
    (hm : ∀ M ∈ Fib, M.card = 520192) (hne : Fib.Nonempty)
    (hB : (L.image blk).card = 128) :
    Fib.card < 2 ^ 128 :=
  fibre_lt_budget_of_rigid hsub
    (htransfer (rigidity_of_pairSep hg hn q band Blk harith)) hj hD hm hne hB

end Proxigap.Domain
