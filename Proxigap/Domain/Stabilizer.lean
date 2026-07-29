/-
# Proxigap.Domain.Stabilizer — the crystal comb IS a stabilizer state

`StoneVonNeumann` gave the clock–shift pair `IsWeylPair ζ n A B` abstractly.  This
module takes a factorization `n = d·b` and reads the resulting **stabilizer
group** off the same relations.  The finding is that the two halves of the
program's vocabulary — the qudit-Pauli one and the crystal one — are the *same
object*, and the bridge is the chain condition:

```text
   A^b  and  B^d  commute   ⟺   ζ^{b·d} = 1   ⟺   n ∣ b·d   ⟸   d·b = n exactly
```

**The abelianness of the stabilizer is literally `D·B = n`.**  Nothing else is
used: no Heisenberg group, no `ℂ`, no irreducibility.  `commute_stab` is the
whole of it, and everything below is bookkeeping on top.

## What is proved

* **`IsWeylPair.pow_mul_pow`** — the general commutation `A^s B^t = ζ^{st} B^t A^s`,
  two inductions on `IsWeylPair.comm`;
* **`IsWeylPair.commute_stab`** — `Commute (A^b) (B^d)` under `d·b = n`.  This is
  the reason the stabilizer group exists at all;
* **`IsWeylPair.pow_stab_A/B`** — `(A^b)^d = 1` and `(B^d)^b = 1`: each generator
  has order dividing its cofactor;
* **`IsWeylPair.commute_stabElem`** — the generated set is **abelian**, and
  **`IsWeylPair.stabElem_reduce`** — every product `(A^b)^i (B^d)^j` equals one
  with `i < d`, `j < b`: the group has **order dividing `d·b = n`**.  In
  stabilizer-code language this is the `[[1,0]]_n` case — `n−k` independent
  generators with `k = 0` logical dits, hence code dimension `1`;
* **`combVec`** — the *coset comb twisted by a character*,
  `w_{r,s} = Σ_{i<b} ν^{b−i} · B^{r+i·d} v` with `ν = ζ^{d·s}`, and its two
  eigenvalue equations `clock_combVec`, `shift_combVec`:

```text
        A^b w_{r,s} = ζ^{r·b} · w_{r,s}          B^d w_{r,s} = ζ^{d·s} · w_{r,s}
```

* **`combVec_zero`** — at the trivial character `s = 0` the vector is the *plain*
  comb `Σ_{i<b} B^{r+i·d} v` over the arithmetic progression `r, r+d, …`, which is
  exactly `Crystal`'s block `prog d b` in operator form.  So:
  **crystal comb = joint eigenvector of the stabilizer = stabilizer state**,
  machine-checked;
* **`combVec_ne_zero`** and **`combVec_character_inj`** — the `d·b = n` pairs
  `(r,s)` carry pairwise *distinct* eigenvalue pairs, so the `n` combs are `n`
  joint eigenvectors of an `n`-dimensional module with distinct joint characters.

## What is NOT proved, and why it is named

`finrank` of a single joint eigenspace is **not** computed here.  The clean route
is via coordinates in `IsWeylPair.basisOrbit`: `A^b w = ζ^{rb} w` forces the
support of `w` into `{j : j ≡ r (mod d)}` — *the crystal block* — and `B^d w = ν w`
then pins the `b` coordinates to one scalar, giving dimension exactly `1`.  That
argument needs the basis-coordinate API and irreducibility; the distinct-character
half (`combVec_character_inj`) is what is delivered, and it is the half the
stabilizer reading actually uses.  Recorded rather than faked.

Everything is over a general field `K` with a primitive `n`-th root, exactly as
`StoneVonNeumann` — **no `ℂ`**, so the analysis quarantine is untouched.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `STABILIZER.CRYSTAL.THM`, `ST.SVN.FINITE`.*
-/
import Proxigap.Domain.StoneVonNeumann

namespace Proxigap.Domain

open Finset

section Stabilizer

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
variable {ζ : K} {n : ℕ} {A B : Module.End K V}

/-! ## 1. The commutation law, and the chain condition as abelianness -/

/-- One shift past a power of the clock. -/
theorem IsWeylPair.mul_pow_right (h : IsWeylPair ζ n A B) (t : ℕ) :
    A * B ^ t = (ζ ^ t) • (B ^ t * A) := by
  induction t with
  | zero => simp
  | succ t ih =>
      calc A * B ^ (t + 1) = (A * B ^ t) * B := by rw [pow_succ, mul_assoc]
        _ = ((ζ ^ t) • (B ^ t * A)) * B := by rw [ih]
        _ = (ζ ^ t) • (B ^ t * (A * B)) := by rw [smul_mul_assoc, mul_assoc]
        _ = (ζ ^ t) • (B ^ t * (ζ • (B * A))) := by rw [h.comm]
        _ = (ζ ^ (t + 1)) • (B ^ (t + 1) * A) := by
            rw [mul_smul_comm, smul_smul, pow_succ, mul_comm (ζ ^ t) ζ, ← mul_assoc,
              ← pow_succ]

/-- **THE COMMUTATION LAW.**  `A^s B^t = ζ^{st} B^t A^s` — the phase is the
product of the exponents, which is the only fact the stabilizer construction
needs. -/
theorem IsWeylPair.pow_mul_pow (h : IsWeylPair ζ n A B) (s t : ℕ) :
    A ^ s * B ^ t = (ζ ^ (s * t)) • (B ^ t * A ^ s) := by
  induction s with
  | zero => simp
  | succ s ih =>
      calc A ^ (s + 1) * B ^ t = A ^ s * (A * B ^ t) := by rw [pow_succ, mul_assoc]
        _ = A ^ s * ((ζ ^ t) • (B ^ t * A)) := by rw [h.mul_pow_right]
        _ = (ζ ^ t) • ((A ^ s * B ^ t) * A) := by rw [mul_smul_comm, mul_assoc]
        _ = (ζ ^ t) • (((ζ ^ (s * t)) • (B ^ t * A ^ s)) * A) := by rw [ih]
        _ = (ζ ^ ((s + 1) * t)) • (B ^ t * A ^ (s + 1)) := by
            rw [smul_mul_assoc, smul_smul, mul_assoc, ← pow_succ, ← pow_add]
            congr 2
            ring

/-- **THE STABILIZER EXISTS BECAUSE `d·b = n`.**  `A^b` and `B^d` commute exactly
because their commutator phase is `ζ^{b·d} = ζ^n = 1`.  This is the program's
chain condition, in the qudit-Pauli costume. -/
theorem IsWeylPair.commute_stab (h : IsWeylPair ζ n A B) (hζ : IsPrimitiveRoot ζ n)
    {d b : ℕ} (hdb : d * b = n) : Commute (A ^ b) (B ^ d) := by
  have hbd : b * d = n := by rw [Nat.mul_comm]; exact hdb
  have := h.pow_mul_pow b d
  rw [hbd, hζ.pow_eq_one, one_smul] at this
  exact this

/-- The clock generator has order dividing `d`. -/
theorem IsWeylPair.pow_stab_A (h : IsWeylPair ζ n A B) {d b : ℕ} (hdb : d * b = n) :
    (A ^ b) ^ d = 1 := by
  rw [← pow_mul, Nat.mul_comm, hdb, h.pow_A]

/-- The shift generator has order dividing `b`. -/
theorem IsWeylPair.pow_stab_B (h : IsWeylPair ζ n A B) {d b : ℕ} (hdb : d * b = n) :
    (B ^ d) ^ b = 1 := by
  rw [← pow_mul, hdb, h.pow_B]

/-! ## 2. The stabilizer group: abelian, of order dividing `n` -/

/-- **THE STABILIZER IS ABELIAN.**  Any two words in the two generators commute.
`⟨A^b, B^d⟩` is a maximal abelian subgroup of the `n`-dit Pauli group avoiding
the scalars — the `[[1,0]]_n` stabilizer code. -/
theorem IsWeylPair.commute_stabElem (h : IsWeylPair ζ n A B) (hζ : IsPrimitiveRoot ζ n)
    {d b : ℕ} (hdb : d * b = n) (i j i' j' : ℕ) :
    Commute ((A ^ b) ^ i * (B ^ d) ^ j) ((A ^ b) ^ i' * (B ^ d) ^ j') := by
  have cXY : Commute (A ^ b) (B ^ d) := h.commute_stab hζ hdb
  have cX : Commute ((A ^ b) ^ i) ((A ^ b) ^ i') := (Commute.refl _).pow_pow _ _
  have c1 : Commute ((A ^ b) ^ i) ((B ^ d) ^ j') := cXY.pow_pow _ _
  have c2 : Commute ((B ^ d) ^ j) ((A ^ b) ^ i') := cXY.symm.pow_pow _ _
  have c3 : Commute ((B ^ d) ^ j) ((B ^ d) ^ j') := (Commute.refl _).pow_pow _ _
  exact (cX.mul_right c1).mul_left (c2.mul_right c3)

/-- **THE ORDER DIVIDES `d·b = n`.**  Every word reduces to one with exponents in
range: the generated group has at most `d·b = n` elements, which is the
stabilizer-code count `n − k` generators with `k = 0`. -/
theorem IsWeylPair.stabElem_reduce (h : IsWeylPair ζ n A B) {d b : ℕ} (hdb : d * b = n)
    (hd : 0 < d) (hb : 0 < b) (i j : ℕ) :
    ∃ i' < d, ∃ j' < b, (A ^ b) ^ i * (B ^ d) ^ j = (A ^ b) ^ i' * (B ^ d) ^ j' := by
  refine ⟨i % d, Nat.mod_lt _ hd, j % b, Nat.mod_lt _ hb, ?_⟩
  have hA : (A ^ b) ^ i = (A ^ b) ^ (i % d) := by
    conv_lhs => rw [← Nat.div_add_mod i d]
    rw [pow_add, pow_mul, h.pow_stab_A hdb, one_pow, one_mul]
  have hB : (B ^ d) ^ j = (B ^ d) ^ (j % b) := by
    conv_lhs => rw [← Nat.div_add_mod j b]
    rw [pow_add, pow_mul, h.pow_stab_B hdb, one_pow, one_mul]
  rw [hA, hB]

/-! ## 3. The joint eigenvectors: the crystal comb, twisted by a character -/

/-- Powers of an eigenvector's operator scale by powers of the eigenvalue. -/
theorem apply_pow_smul {T : Module.End K V} {w : V} {μ : K} (hw : T w = μ • w) :
    ∀ m : ℕ, (T ^ m) w = (μ ^ m) • w := by
  intro m
  induction m with
  | zero => simp
  | succ m ih =>
      rw [pow_succ', Module.End.mul_apply, ih, map_smul, hw, smul_smul, ← pow_succ]

/-- **THE COSET COMB, TWISTED BY A CHARACTER.**

`w_{r,s} = Σ_{i<b} ν^{b−i} · B^{r+i·d} v` with `ν = ζ^{d·s}`: a comb over the coset
`r + d·ℤ` of the order-`d` subgroup, weighted by the character `i ↦ ν^{−i}`
(written `ν^{b−i}` to keep every exponent in `ℕ`). -/
noncomputable def combVec (ζ : K) (B : Module.End K V) (v : V) (d b r s : ℕ) : V :=
  ∑ i ∈ range b, ((ζ ^ (d * s)) ^ (b - i)) • ((B ^ (r + i * d)) v)

/-- **THE PLAIN COMB IS THE CRYSTAL BLOCK.**  At the trivial character `s = 0`
the twisted comb is `Σ_{i<b} B^{r+i·d} v` — the operator form of `Crystal`'s
arithmetic progression `prog d b` based at `r`.  Combined with the two eigenvalue
equations below: **the crystal block is a stabilizer state.** -/
theorem combVec_zero (ζ : K) (B : Module.End K V) (v : V) (d b r : ℕ) :
    combVec ζ B v d b r 0 = ∑ i ∈ range b, (B ^ (r + i * d)) v := by
  simp [combVec]

/-- **THE CLOCK EIGENVALUE.**  `A^b w_{r,s} = ζ^{r·b} w_{r,s}` — the eigenvalue
depends only on `r mod d`, which is exactly why the eigenspaces are the crystal
blocks. -/
theorem clock_combVec (h : IsWeylPair ζ n A B) (hζ : IsPrimitiveRoot ζ n)
    {d b : ℕ} (hdb : d * b = n) {v : V} (hv : A v = v) (r s : ℕ) :
    (A ^ b) (combVec ζ B v d b r s) = (ζ ^ (r * b)) • combVec ζ B v d b r s := by
  have hbd : b * d = n := by rw [Nat.mul_comm]; exact hdb
  have key : ∀ i : ℕ, (A ^ b) ((B ^ (r + i * d)) v)
      = (ζ ^ (r * b)) • ((B ^ (r + i * d)) v) := by
    intro i
    have heig : A ((B ^ (r + i * d)) v) = (ζ ^ (r + i * d)) • ((B ^ (r + i * d)) v) := by
      simpa using h.apply_pow (μ := 1) (by simpa using hv) (r + i * d)
    rw [apply_pow_smul heig b, ← pow_mul]
    congr 1
    rw [add_mul, pow_add, show i * d * b = b * d * i by ring, hbd, pow_mul ζ n i,
      hζ.pow_eq_one, one_pow, mul_one]
  rw [combVec, map_sum, Finset.smul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [map_smul, key i, smul_comm]

/-- **THE SHIFT EIGENVALUE.**  `B^d w_{r,s} = ζ^{d·s} w_{r,s}` — the character
index `s` is read off by the shift, which is the second stabilizer generator. -/
theorem shift_combVec (h : IsWeylPair ζ n A B) (hζ : IsPrimitiveRoot ζ n)
    {d b : ℕ} (hdb : d * b = n) (v : V) (r s : ℕ) :
    (B ^ d) (combVec ζ B v d b r s) = (ζ ^ (d * s)) • combVec ζ B v d b r s := by
  have hbd : b * d = n := by rw [Nat.mul_comm]; exact hdb
  set ν : K := ζ ^ (d * s) with hν
  set g : ℕ → V := fun i => (ν ^ (b - i)) • ((B ^ (r + i * d)) v) with hg
  have hνb : ν ^ b = 1 := by
    rw [hν, ← pow_mul, show d * s * b = d * b * s by ring, hdb, pow_mul, hζ.pow_eq_one, one_pow]
  have hwrap : (B ^ (r + b * d)) v = (B ^ r) v := by
    rw [show r + b * d = r + n by rw [hbd], pow_add, Module.End.mul_apply, h.pow_B]
    simp
  have hg0 : g 0 = g b := by
    show (ν ^ (b - 0)) • ((B ^ (r + 0 * d)) v) = (ν ^ (b - b)) • ((B ^ (r + b * d)) v)
    rw [Nat.sub_zero, Nat.sub_self, pow_zero, one_smul, hwrap, hνb, one_smul, Nat.zero_mul,
      Nat.add_zero]
  have hshift : ∑ i ∈ range b, g (i + 1) = ∑ i ∈ range b, g i := by
    have h1 := Finset.sum_range_succ' g b
    have h2 := Finset.sum_range_succ g b
    rw [h2, hg0] at h1
    exact (add_right_cancel h1).symm
  have hterm : ∀ i ∈ range b, (B ^ d) (g i) = ν • g (i + 1) := by
    intro i hi
    have hib : i + 1 ≤ b := Finset.mem_range.mp hi
    have hstep : (B ^ d) ((B ^ (r + i * d)) v) = (B ^ (r + (i + 1) * d)) v := by
      rw [← Module.End.mul_apply, ← pow_add]
      congr 1
      ring
    show (B ^ d) ((ν ^ (b - i)) • ((B ^ (r + i * d)) v))
        = ν • ((ν ^ (b - (i + 1))) • ((B ^ (r + (i + 1) * d)) v))
    rw [map_smul, hstep, smul_smul, ← pow_succ', show b - (i + 1) + 1 = b - i from by omega]
  calc (B ^ d) (combVec ζ B v d b r s) = ∑ i ∈ range b, (B ^ d) (g i) := by
        rw [combVec, map_sum]
    _ = ∑ i ∈ range b, ν • g (i + 1) := Finset.sum_congr rfl hterm
    _ = ν • ∑ i ∈ range b, g (i + 1) := by rw [Finset.smul_sum]
    _ = ν • ∑ i ∈ range b, g i := by rw [hshift]
    _ = ν • combVec ζ B v d b r s := by rw [combVec]

/-! ## 4. The `n` combs are nonzero and carry pairwise distinct joint characters -/

/-- **THE JOINT CHARACTERS ARE DISTINCT.**  For `r, r' < d` and `s, s' < b` the
eigenvalue pairs `(ζ^{r·b}, ζ^{d·s})` agree only when `(r,s) = (r',s')`.  So the
`d·b = n` combs carry `n` distinct joint characters — the stabilizer's character
group is the full dual, which is the `k = 0` count. -/
theorem combVec_character_inj (hζ : IsPrimitiveRoot ζ n) {d b : ℕ} (hdb : d * b = n)
    (hd : 0 < d) (hb : 0 < b) {r r' s s' : ℕ} (hr : r < d) (hr' : r' < d)
    (hs : s < b) (hs' : s' < b)
    (hA : ζ ^ (r * b) = ζ ^ (r' * b)) (hB : ζ ^ (d * s) = ζ ^ (d * s')) :
    r = r' ∧ s = s' := by
  have hrb : r * b < n := hdb ▸ mul_lt_mul_of_pos_right hr hb
  have hr'b : r' * b < n := hdb ▸ mul_lt_mul_of_pos_right hr' hb
  have hds : d * s < n := hdb ▸ mul_lt_mul_of_pos_left hs hd
  have hds' : d * s' < n := hdb ▸ mul_lt_mul_of_pos_left hs' hd
  exact ⟨Nat.eq_of_mul_eq_mul_right hb (hζ.pow_inj hrb hr'b hA),
    Nat.eq_of_mul_eq_mul_left hd (hζ.pow_inj hds hds' hB)⟩

/-- **THE COMB IS A GENUINE STATE.**  It is a combination of `b` distinct members
of the linearly independent orbit `(B^j v)_{j<n}` with all coefficients units, so
it is nonzero.  Together with `clock_combVec`/`shift_combVec`: the crystal block
`{r, r+d, …, r+(b−1)d}` really is a joint eigenvector of the stabilizer. -/
theorem combVec_ne_zero [FiniteDimensional K V] (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (h : IsWeylPair ζ n A B) {v : V} (hv0 : v ≠ 0) (hv : A v = v)
    {d b r s : ℕ} (hdb : d * b = n) (hd : 0 < d) (hb : 0 < b) (hrd : r < d) :
    combVec ζ B v d b r s ≠ 0 := by
  classical
  have hbd : b * d = n := by rw [Nat.mul_comm]; exact hdb
  have hrange : ∀ i : ℕ, i < b → r + i * d < n := by
    intro i hi
    calc r + i * d < d + i * d := by omega
      _ = (i + 1) * d := by ring
      _ ≤ b * d := Nat.mul_le_mul_right d (by omega)
      _ = n := hbd
  have hνb : (ζ ^ (d * s)) ^ b = 1 := by
    rw [← pow_mul, show d * s * b = d * b * s by ring, hdb, pow_mul, hζ.pow_eq_one, one_pow]
  set f : Fin b → Fin n := fun i => ⟨r + (i : ℕ) * d, hrange i i.2⟩ with hf
  have hfinj : Function.Injective f := by
    intro x y hxy
    have hval : r + (x : ℕ) * d = r + (y : ℕ) * d := congrArg Fin.val hxy
    exact Fin.ext (Nat.eq_of_mul_eq_mul_right hd (by omega))
  have hli' := (h.linearIndependent_orbit hn hζ hv0 hv).comp f hfinj
  intro hzero
  have hunfold : ∀ i : Fin b,
      ((fun j : Fin n => (B ^ (j : ℕ)) v) ∘ f) i = (B ^ (r + (i : ℕ) * d)) v := fun _ => rfl
  have hsum : ∑ i : Fin b, ((ζ ^ (d * s)) ^ (b - (i : ℕ))) •
      ((fun j : Fin n => (B ^ (j : ℕ)) v) ∘ f) i = 0 := by
    simp only [hunfold]
    rw [Fin.sum_univ_eq_sum_range
      (fun i => ((ζ ^ (d * s)) ^ (b - i)) • ((B ^ (r + i * d)) v)) b]
    exact hzero
  have hcoef := linearIndependent_iff'.mp hli' Finset.univ
    (fun i => ((ζ ^ (d * s)) ^ (b - (i : ℕ)))) hsum ⟨0, hb⟩ (Finset.mem_univ _)
  simp only [Nat.sub_zero] at hcoef
  rw [hνb] at hcoef
  exact one_ne_zero hcoef

end Stabilizer

end Proxigap.Domain
