/-
# Proxigap.Domain.ForcedSupport — R282's repaired forced-support lemma, machine-checked

R282 adjudicated the orchestrator's *forced-support lemma* and found its congruence
clause **false as stated**: `ord₁₆(31) = 2` with `31 ≡ 7 mod 8`, so the clause
"`f = 2^k` requires `p ≡ 1 mod 2^{v−k}`" drops the `−1` branch of
`(ℤ/2^v)^* = ⟨−1⟩ × ⟨3⟩`.  **The repair, verified exhaustively at `v = 4, 5, 6` and
against >45,000 factored ledger norms with zero exceptions:**

```text
        ord_{2^v}(p) ∣ 2^k   ⟺   p ≡ ±1  (mod 2^{v−k})        (1 ≤ k ≤ v−2)
```

*— "near-admissible" means the ±1 tower.*  This module checks that, and the norm
floor it feeds, with **zero `sorry` and no new axioms**.

## What is proved

**§1–2, the ±1 tower (elementary, self-contained).**  `orderOf_dvd_two_pow_iff`:
for an odd `a : ℤ`, `1 ≤ k` and `k + 2 ≤ v`,

```text
        2^v ∣ a^(2^k) − 1   ⟺   2^{v−k} ∣ a − 1   ∨   2^{v−k} ∣ a + 1 .
```

The forward direction is the content — and it is exactly where the orchestrator's
clause failed, because *both* branches survive.  Two facts drive it: an odd square
is `1 mod 8` (`eight_dvd_sq_sub_one`), which kills the `−1` branch **at every
intermediate level** `a^(2^j)`, `j ≥ 1`, but **not** at the bottom level `j = 0`
— and the bottom level is the statement.  `ZMod.orderOf_dvd_two_pow_iff` is the
same fact in the form R282 states it, on `orderOf (p : ZMod (2^v))`, which is the
residue degree `f`.

**§3, the norm floor.**  `pow_orderOf_dvd_absNorm`: in a cyclotomic field of
conductor `m`, an odd prime `p ∤ m` dividing `absNorm I` divides it to the full
residue degree, `p ^ ord_m(p) ∣ absNorm I` — the prime enters through a prime
`P` above `p`, whose norm is `p^f` (`Ideal.pow_inertiaDeg`) with
`f = ord_m(p)` (mathlib's `IsCyclotomicExtension.Rat.inertiaDeg_eq_of_not_dvd`).
Hence `p^f ≤ B` under a budget `|N(x)| ≤ B` (`pow_orderOf_le_of_dvd_norm`).

**§4, THE FORCED-SUPPORT LEMMA.**  `forced_support`: combining the two, on
`n = 2^v` a prime `p` dividing a norm of budget `B` with `B < p^(2^{k+1})` is
**confined to the ±1 tower**, `p ≡ ±1 mod 2^{v−k}`.  The budget cap enters exactly
as R282 says: `p^f ≤ B` bounds `f`, and `f` is a power of two because it divides
`φ(2^v) = 2^{v−1}`, so `f ∣ 2^k` and the tower congruence fires.

## Fence (R282, in force verbatim)

**THE LEMMA IS BANKED IN ITS REPAIRED FORM ONLY** — the `+1`-only clause may never
be cited.  The budget leg is `q = 1`, `x₁ ≠ 0` (R281's fence travels).  **The prize
constraint is a congruence on a `q = 1` object** and may not be quoted against the
`q = 4096` prize without R247's does-not-exist caveat attached; R282 item c
**refutes** the "generic primes excluded by size alone" claim, and nothing here
revives it.  This module formalizes item b's repaired lemma and *nothing else*:
LEH is registered and never asserted, F3 stands, and the >45,000-norm verification
is evidence for a statement now proved rather than a statement proved here.
Formalizing adds **durability, not bits**: `BIT-GAIN 0.0000`, `A0` untouched, no
route minted.
-/
import Mathlib.NumberTheory.NumberField.Cyclotomic.Ideal
import Mathlib.RingTheory.Ideal.Norm.AbsNorm

namespace Proxigap.Domain.ForcedSupport

/-! ## 1. The 2-adic squaring ladder -/

/-- An odd integer is `±1` mod `2`, hence its square is `1` mod `8`.  This is the
fact that makes the `−1` branch invisible at every *intermediate* level of the
ladder and visible only at the bottom — the exact shape of R282's repair. -/
theorem eight_dvd_sq_sub_one {a : ℤ} (ha : Odd a) : (8 : ℤ) ∣ a ^ 2 - 1 := by
  obtain ⟨t, rfl⟩ := ha
  obtain ⟨s, hs⟩ : Even (t * (t + 1)) := Int.even_mul_succ_self t
  exact ⟨s, by linarith [hs, sq_nonneg t]⟩

/-- **Going up the ladder, one rung.**  If `a ≡ ±1 mod 2^d` (`d ≥ 1`) then
`a² ≡ 1 mod 2^{d+1}`: one factor of `a² − 1 = (a−1)(a+1)` carries `2^d`, the
other is even because `a` is odd. -/
theorem dvd_sq_sub_one_of_dvd {a : ℤ} {d : ℕ} (hd : 1 ≤ d)
    (h : (2 : ℤ) ^ d ∣ a - 1 ∨ (2 : ℤ) ^ d ∣ a + 1) :
    (2 : ℤ) ^ (d + 1) ∣ a ^ 2 - 1 := by
  have hfac : a ^ 2 - 1 = (a - 1) * (a + 1) := by ring
  have h2d : (2 : ℤ) ∣ (2 : ℤ) ^ d := dvd_pow_self 2 (by omega)
  rcases h with h | h
  · have h2 : (2 : ℤ) ∣ a + 1 := by
      obtain ⟨c, hc⟩ := h2d.trans h
      exact ⟨c + 1, by linarith⟩
    rw [hfac, pow_succ]
    exact mul_dvd_mul h h2
  · have h2 : (2 : ℤ) ∣ a - 1 := by
      obtain ⟨c, hc⟩ := h2d.trans h
      exact ⟨c - 1, by linarith⟩
    rw [hfac, pow_succ, mul_comm (a - 1) (a + 1)]
    exact mul_dvd_mul h h2

/-- **Going down the ladder, one rung.**  If `2^{m+1} ∣ a² − 1` for odd `a` then
`a ≡ ±1 mod 2^m`.  Exactly one of `a ∓ 1` is `2 mod 4`, and the odd cofactor is
cancelled by coprimality — *this is the step that produces the `±`, and dropping
it is the orchestrator's error.* -/
theorem dvd_sub_one_or_add_one_of_dvd_sq_sub_one {a : ℤ} (ha : Odd a) {m : ℕ}
    (h : (2 : ℤ) ^ (m + 1) ∣ a ^ 2 - 1) :
    (2 : ℤ) ^ m ∣ a - 1 ∨ (2 : ℤ) ^ m ∣ a + 1 := by
  obtain ⟨t, rfl⟩ := ha
  rcases Int.even_or_odd t with ⟨s, hs⟩ | ⟨s, hs⟩
  · -- `t` even: `a ≡ 1 mod 4`, so `a + 1 = 2·(odd)` and the `2^m` lands on `a − 1`
    left
    have hcop : IsCoprime ((2 : ℤ) ^ m) (2 * s + 1) :=
      (IsCoprime.pow_left ⟨-s, 1, by ring⟩)
    refine hcop.dvd_of_dvd_mul_right ?_
    have hrw : (2 * t + 1) ^ 2 - 1 = (2 * t + 1 - 1) * (2 * s + 1) * 2 := by
      subst hs; ring
    rw [hrw, pow_succ] at h
    exact (mul_dvd_mul_iff_right (by norm_num : (2 : ℤ) ≠ 0)).mp h
  · -- `t` odd: `a ≡ 3 mod 4`, so `a − 1 = 2·(odd)` and the `2^m` lands on `a + 1`
    right
    have hcop : IsCoprime ((2 : ℤ) ^ m) (2 * s + 1) :=
      (IsCoprime.pow_left ⟨-s, 1, by ring⟩)
    refine hcop.dvd_of_dvd_mul_right ?_
    have hrw : (2 * t + 1) ^ 2 - 1 = (2 * t + 1 + 1) * (2 * s + 1) * 2 := by
      subst hs; ring
    rw [hrw, pow_succ] at h
    exact (mul_dvd_mul_iff_right (by norm_num : (2 : ℤ) ≠ 0)).mp h

/-- **The `−1` branch is impossible above an odd square.**  `8 ∤ b² + 1`, so no
power `2^n` with `n ≥ 3` divides `b² + 1`.  This is what collapses the ladder's
intermediate levels to the `+1` branch while leaving the bottom level free. -/
theorem not_dvd_sq_add_one {b : ℤ} (hb : Odd b) {n : ℕ} (hn : 3 ≤ n) :
    ¬ (2 : ℤ) ^ n ∣ b ^ 2 + 1 := by
  intro h
  have h8 : (8 : ℤ) ∣ b ^ 2 + 1 :=
    dvd_trans (by simpa using pow_dvd_pow (2 : ℤ) hn) h
  have h8' : (8 : ℤ) ∣ b ^ 2 - 1 := eight_dvd_sq_sub_one hb
  have hdiff : (b ^ 2 + 1) - (b ^ 2 - 1) = 2 := by ring
  have : (8 : ℤ) ∣ 2 := hdiff ▸ dvd_sub h8 h8'
  omega

/-! ## 2. The ±1 tower -/

/-- **Up the whole ladder.**  `a ≡ ±1 mod 2^d` (`d ≥ 1`) forces
`a^(2^k) ≡ 1 mod 2^{d+k}` for every `k ≥ 1`. -/
theorem dvd_pow_two_pow_sub_one {a : ℤ} {d : ℕ} (hd : 1 ≤ d)
    (h : (2 : ℤ) ^ d ∣ a - 1 ∨ (2 : ℤ) ^ d ∣ a + 1) :
    ∀ k, 1 ≤ k → (2 : ℤ) ^ (d + k) ∣ a ^ (2 ^ k) - 1 := by
  intro k hk
  induction k, hk using Nat.le_induction with
  | base => simpa using dvd_sq_sub_one_of_dvd hd h
  | succ k hk ih =>
    have hstep : (2 : ℤ) ^ (d + k + 1) ∣ (a ^ (2 ^ k)) ^ 2 - 1 :=
      dvd_sq_sub_one_of_dvd (by omega) (Or.inl ih)
    have hpow : (a ^ (2 ^ k)) ^ 2 = a ^ (2 ^ (k + 1)) := by
      rw [← pow_mul, pow_succ]
    rw [hpow] at hstep
    have hidx : d + (k + 1) = d + k + 1 := by omega
    rw [hidx]
    exact hstep

/-- **Down the whole ladder — the repaired direction.**  For odd `a`, `1 ≤ k` and
`2 ≤ d`, `2^{d+k} ∣ a^(2^k) − 1` forces `a ≡ ±1 mod 2^d`.

The induction peels squares from the *outside*: `not_dvd_sq_add_one` removes the
`−1` option at every intermediate rung (there the argument is itself a square),
and the option survives only at the very last peel, `k = 1`, where it becomes the
`±` of the conclusion. -/
theorem dvd_sub_one_or_add_one_of_dvd_pow_two_pow {d : ℕ} (hd : 2 ≤ d) :
    ∀ k, 1 ≤ k → ∀ a : ℤ, Odd a → (2 : ℤ) ^ (d + k) ∣ a ^ (2 ^ k) - 1 →
      (2 : ℤ) ^ d ∣ a - 1 ∨ (2 : ℤ) ^ d ∣ a + 1 := by
  intro k hk
  induction k, hk using Nat.le_induction with
  | base =>
    intro a ha h
    exact dvd_sub_one_or_add_one_of_dvd_sq_sub_one ha (by simpa using h)
  | succ k hk ih =>
    intro a ha h
    have hpow : a ^ (2 ^ (k + 1)) = (a ^ (2 ^ k)) ^ 2 := by
      rw [← pow_mul, pow_succ]
    rw [hpow, show d + (k + 1) = (d + k) + 1 from rfl] at h
    have hodd : Odd (a ^ (2 ^ k)) := ha.pow
    rcases dvd_sub_one_or_add_one_of_dvd_sq_sub_one hodd h with h' | h'
    · exact ih a ha h'
    · -- the `−1` branch dies: `a^(2^k)` is itself an odd square for `k ≥ 1`
      exfalso
      obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
      have hsq : a ^ (2 ^ (j + 1)) = (a ^ (2 ^ j)) ^ 2 := by
        rw [← pow_mul, pow_succ]
      rw [hsq] at h'
      exact not_dvd_sq_add_one (ha.pow) (by omega) h'

/-- **THE ±1 TOWER (R282's repair), over `ℤ`.**  For odd `a`, `1 ≤ k` and
`k + 2 ≤ v`:

```text
        2^v ∣ a^(2^k) − 1   ⟺   2^{v−k} ∣ a − 1   ∨   2^{v−k} ∣ a + 1 .
```

The orchestrator's clause kept only the first disjunct; `ord₁₆(31) = 2` with
`31 ≡ 7 mod 8` is the counterexample, and it lives in the second. -/
theorem two_pow_dvd_pow_two_pow_sub_one_iff {a : ℤ} (ha : Odd a) {v k : ℕ}
    (hk : 1 ≤ k) (hkv : k + 2 ≤ v) :
    (2 : ℤ) ^ v ∣ a ^ (2 ^ k) - 1 ↔
      ((2 : ℤ) ^ (v - k) ∣ a - 1 ∨ (2 : ℤ) ^ (v - k) ∣ a + 1) := by
  have hvk : v - k + k = v := by omega
  constructor
  · intro h
    exact dvd_sub_one_or_add_one_of_dvd_pow_two_pow (by omega) k hk a ha (by rwa [hvk])
  · intro h
    have := dvd_pow_two_pow_sub_one (d := v - k) (by omega) h k hk
    rwa [hvk] at this

/-! ## 3. The residue degree, and the tower on `ZMod (2^v)` -/

open scoped Nat

/-- **THE ±1 TOWER as R282 states it**: on the residue degree
`f = ord_{2^v}(p) = orderOf (p : ZMod (2^v))`,

```text
        ord_{2^v}(p) ∣ 2^k   ⟺   p ≡ ±1  (mod 2^{v−k})        (1 ≤ k, k + 2 ≤ v).
```
-/
theorem orderOf_dvd_two_pow_iff {p : ℕ} (hp : Odd p) {v k : ℕ}
    (hk : 1 ≤ k) (hkv : k + 2 ≤ v) :
    orderOf ((p : ZMod (2 ^ v))) ∣ 2 ^ k ↔
      ((p : ℤ) ≡ 1 [ZMOD 2 ^ (v - k)] ∨ (p : ℤ) ≡ -1 [ZMOD 2 ^ (v - k)]) := by
  have hodd : Odd (p : ℤ) := by exact_mod_cast hp
  haveI : NeZero (2 ^ v) := ⟨by positivity⟩
  have key : orderOf ((p : ZMod (2 ^ v))) ∣ 2 ^ k ↔ (2 : ℤ) ^ v ∣ (p : ℤ) ^ 2 ^ k - 1 := by
    rw [orderOf_dvd_iff_pow_eq_one, ← sub_eq_zero,
      show ((p : ZMod (2 ^ v)) ^ 2 ^ k - 1)
          = ((((p : ℤ) ^ 2 ^ k - 1 : ℤ)) : ZMod (2 ^ v)) by push_cast; ring,
      ZMod.intCast_zmod_eq_zero_iff_dvd]
    norm_cast
  have flip : ∀ x y : ℤ, (2 : ℤ) ^ (v - k) ∣ x - y → x ≡ y [ZMOD 2 ^ (v - k)] :=
    fun _ _ h => Int.ModEq.symm (Int.modEq_iff_dvd.mpr h)
  rw [key, two_pow_dvd_pow_two_pow_sub_one_iff hodd hk hkv]
  constructor
  · rintro (h | h)
    · exact Or.inl (flip _ _ h)
    · exact Or.inr (flip _ _ (by simpa using h))
  · rintro (h | h)
    · exact Or.inl (by simpa using Int.modEq_iff_dvd.mp h.symm)
    · exact Or.inr (by simpa using Int.modEq_iff_dvd.mp h.symm)

/-- **THE COUNTEREXAMPLE THAT FORCED THE REPAIR, machine-checked.**  R282's
`ord₁₆(31) = 2` with `31 ≡ 7 mod 8`: the residue degree divides `2^1`, so the
orchestrator's clause would demand `31 ≡ 1 mod 2^{4−1} = 8`, and it does not.
The `+1`-only form of the congruence clause is therefore **FALSE**, and no round
may cite it. -/
theorem plus_one_clause_false :
    ¬ ∀ p v k : ℕ, Odd p → 1 ≤ k → k + 2 ≤ v →
        orderOf ((p : ZMod (2 ^ v))) ∣ 2 ^ k → (p : ℤ) ≡ 1 [ZMOD 2 ^ (v - k)] := by
  intro h
  have h31 : orderOf (((31 : ℕ) : ZMod (2 ^ 4))) ∣ 2 ^ 1 :=
    orderOf_dvd_iff_pow_eq_one.mpr (by decide)
  have := h 31 4 1 (Nat.odd_iff.mpr (by norm_num)) (by norm_num) (by norm_num) h31
  revert this
  decide

/-- The `−1` branch of the repaired clause is what `31` satisfies — the tower is
genuinely two-sided. -/
theorem thirtyOne_mem_minus_branch : ((31 : ℕ) : ℤ) ≡ -1 [ZMOD 2 ^ (4 - 1)] := by decide

/-- **The residue degree on a 2-power conductor is a power of two**, because it
divides `φ(2^v) = 2^{v−1}`.  This is what lets a *size* bound on `p^f` be turned
into a *divisibility* `f ∣ 2^k`, which is the hypothesis the tower consumes. -/
theorem orderOf_eq_two_pow {p v : ℕ} (hp : Odd p) (hv : 1 ≤ v) :
    ∃ j, j ≤ v - 1 ∧ orderOf ((p : ZMod (2 ^ v))) = 2 ^ j := by
  haveI : NeZero (2 ^ v) := ⟨by positivity⟩
  have h2p : ¬ (2 ∣ p) := by rw [Nat.two_dvd_ne_zero]; exact Nat.odd_iff.mp hp
  have hcop : Nat.Coprime p (2 ^ v) :=
    Nat.Coprime.pow_right _ (Nat.prime_two.coprime_iff_not_dvd.mpr h2p).symm
  set u : (ZMod (2 ^ v))ˣ := ZMod.unitOfCoprime p hcop with hu_def
  have hu : ((u : ZMod (2 ^ v))) = (p : ZMod (2 ^ v)) := ZMod.coe_unitOfCoprime p hcop
  have hord : orderOf ((p : ZMod (2 ^ v))) = orderOf u := by rw [← hu, orderOf_units]
  have hdvd : orderOf u ∣ Fintype.card ((ZMod (2 ^ v))ˣ) := orderOf_dvd_card
  rw [ZMod.card_units_eq_totient, Nat.totient_prime_pow Nat.prime_two hv] at hdvd
  have hdvd' : orderOf ((p : ZMod (2 ^ v))) ∣ 2 ^ (v - 1) := by
    rw [hord]; simpa using hdvd
  obtain ⟨j, hj, hje⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hdvd'
  exact ⟨j, hj, hje⟩

/-! ## 4. The norm floor: an odd prime enters a cyclotomic norm to the full
residue degree -/

open NumberField

section NormFloor

variable {m : ℕ} [NeZero m] {K : Type*} [Field K] [NumberField K]
  [IsCyclotomicExtension {m} ℚ K]

/-- **THE NORM FLOOR.**  In the cyclotomic field of conductor `m`, an odd prime
`p ∤ m` that divides the norm of an ideal divides it **to the full residue
degree**:

```text
        p ∣ N(I)   ⟹   p^{ord_m(p)} ∣ N(I) .
```

`p` can only enter through a prime `P` of `𝓞 K` above it
(`Ideal.exists_isMaximal_dvd_of_dvd_absNorm'`), and `N(P) = p^{f(P)}`
(`Ideal.pow_inertiaDeg`) with `f(P) = ord_m(p)` — mathlib's cyclotomic splitting
machinery, `IsCyclotomicExtension.Rat.inertiaDeg_eq_of_not_dvd`.  This is the
divisibility half of R282 item b, which the adjudication already called "a clean
theorem at general `q`". -/
theorem pow_orderOf_dvd_absNorm {p : ℕ} (hp : p.Prime) (hpm : ¬ p ∣ m)
    (I : Ideal (𝓞 K)) (hI : p ∣ Ideal.absNorm I) :
    p ^ orderOf ((p : ZMod m)) ∣ Ideal.absNorm I := by
  haveI : Fact p.Prime := ⟨hp⟩
  obtain ⟨P, hPmax, hPunder, hPdvd⟩ := Ideal.exists_isMaximal_dvd_of_dvd_absNorm' hp I hI
  haveI : P.IsPrime := hPmax.isPrime
  haveI : P.LiesOver (Ideal.span {(p : ℤ)}) := ⟨hPunder.symm⟩
  have h1 : p ^ P.inertiaDeg ℤ = Ideal.absNorm P := Ideal.pow_inertiaDeg p P
  have h2 : P.inertiaDeg ℤ = orderOf ((p : ZMod m)) :=
    IsCyclotomicExtension.Rat.inertiaDeg_eq_of_not_dvd p K P hpm
  rw [← h2, h1]
  exact map_dvd Ideal.absNorm hPdvd

/-- **The budget cap on the norm floor.**  With `N(I) ≤ B`, the floor becomes a
ceiling on the residue degree: `p^{ord_m(p)} ≤ B`. -/
theorem pow_orderOf_le_of_dvd_absNorm {p : ℕ} (hp : p.Prime) (hpm : ¬ p ∣ m)
    {I : Ideal (𝓞 K)} (hI0 : I ≠ ⊥) (hI : p ∣ Ideal.absNorm I) {B : ℕ}
    (hB : Ideal.absNorm I ≤ B) :
    p ^ orderOf ((p : ZMod m)) ≤ B :=
  le_trans
    (Nat.le_of_dvd
      (Nat.pos_of_ne_zero fun h => hI0 (Ideal.absNorm_eq_zero_iff.mp h))
      (pow_orderOf_dvd_absNorm hp hpm I hI))
    hB

/-- The same, for the norm of an element — the form the ledger's norms take. -/
theorem pow_orderOf_le_of_dvd_norm {p : ℕ} (hp : p.Prime) (hpm : ¬ p ∣ m)
    {x : 𝓞 K} (hx : x ≠ 0) (hdvd : (p : ℤ) ∣ Algebra.norm ℤ x) {B : ℕ}
    (hB : (Algebra.norm ℤ x).natAbs ≤ B) :
    p ^ orderOf ((p : ZMod m)) ≤ B := by
  have hspan : Ideal.absNorm (Ideal.span {x}) = (Algebra.norm ℤ x).natAbs :=
    Ideal.absNorm_span_singleton x
  refine pow_orderOf_le_of_dvd_absNorm hp hpm (I := Ideal.span {x}) ?_ ?_ (by rw [hspan]; exact hB)
  · simpa [Ideal.span_singleton_eq_bot] using hx
  · rw [hspan]
    simpa using Int.natAbs_dvd_natAbs.mpr hdvd

end NormFloor

/-! ## 5. THE REPAIRED FORCED-SUPPORT LEMMA -/

/-- **THE REPAIRED FORCED-SUPPORT LEMMA (R282 item b).**

On the 2-power conductor `n = 2^v`, an odd prime `p` dividing the norm of a
nonzero `x ∈ ℤ[ζ_n]` whose norm is capped by a budget `B` is **confined to the
±1 tower**: if the budget cannot reach `p^{2^{k+1}}`, then

```text
        p ≡ ±1   (mod 2^{v−k}) .
```

The two halves compose exactly as R282 describes them.  The **norm floor** says
`p` enters only through `p^f` with `f = ord_{2^v}(p)` the residue degree, so the
budget forces `p^f ≤ B < p^{2^{k+1}}`, i.e. `f < 2^{k+1}`; `f` is a power of two
(`orderOf_eq_two_pow`), so `f ∣ 2^k`; and then the **repaired congruence
clause** — `ord ∣ 2^k ⟺ p ≡ ±1 mod 2^{v−k}` (`orderOf_dvd_two_pow_iff`) — fires.

**The `±` is the repair and is not removable.**  The orchestrator's `+1`-only
form is refuted by `ord₁₆(31) = 2` with `31 ≡ 7 mod 8`; both branches occur, and
this statement may only ever be cited in the two-sided form. -/
theorem forced_support {v : ℕ} {K : Type*} [Field K] [NumberField K]
    [IsCyclotomicExtension {2 ^ v} ℚ K]
    {p : ℕ} (hp : p.Prime) (hodd : Odd p) {k : ℕ} (hk : 1 ≤ k) (hkv : k + 2 ≤ v)
    {x : 𝓞 K} (hx : x ≠ 0) (hdvd : (p : ℤ) ∣ Algebra.norm ℤ x)
    {B : ℕ} (hB : (Algebra.norm ℤ x).natAbs ≤ B) (hbudget : B < p ^ 2 ^ (k + 1)) :
    (p : ℤ) ≡ 1 [ZMOD 2 ^ (v - k)] ∨ (p : ℤ) ≡ -1 [ZMOD 2 ^ (v - k)] := by
  haveI : NeZero (2 ^ v) := ⟨by positivity⟩
  -- `p` is odd, hence coprime to the conductor
  have hpm : ¬ p ∣ 2 ^ v := by
    intro h
    have : p = 2 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp
      (hp.dvd_of_dvd_pow h)
    rw [this] at hodd
    exact (Nat.not_odd_iff_even.mpr even_two) hodd
  -- the norm floor under the budget
  have hle : p ^ orderOf ((p : ZMod (2 ^ v))) ≤ B :=
    pow_orderOf_le_of_dvd_norm (m := 2 ^ v) hp hpm hx hdvd hB
  -- the budget caps the residue degree
  have hlt : orderOf ((p : ZMod (2 ^ v))) < 2 ^ (k + 1) :=
    (Nat.pow_lt_pow_iff_right hp.one_lt).mp (lt_of_le_of_lt hle hbudget)
  -- and the residue degree is a power of two, so the cap is a divisibility
  obtain ⟨j, _, hje⟩ := orderOf_eq_two_pow hodd (by omega : 1 ≤ v)
  rw [hje] at hlt
  have hjk : j ≤ k := by
    have := (Nat.pow_lt_pow_iff_right (one_lt_two)).mp hlt
    omega
  have hfd : orderOf ((p : ZMod (2 ^ v))) ∣ 2 ^ k := by
    rw [hje]; exact pow_dvd_pow 2 hjk
  exact (orderOf_dvd_two_pow_iff hodd hk hkv).mp hfd

end Proxigap.Domain.ForcedSupport
