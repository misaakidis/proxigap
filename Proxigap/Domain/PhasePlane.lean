/-
# Proxigap.Domain.PhasePlane — R22's beyond-Johnson point, and where the chain breaks

R22 finds that R15's ungated criterion fires for every `δ ≤ 0.459224 = 1.568×`
Johnson at `L = 256`, and asks for the full chain to be re-instantiated there:
R15 criterion → `RigidPair` → Anchored ceiling → `Dictionary` transfer →
list-size bound.

**It does not compose, and the breaks are not at the link R22 flagged.**  Two
links are missing, both decisive, and both are reported here rather than papered
over.  What *does* compose is recorded below: the parameter arithmetic at the new
point is clean and small, and the conditional composition is exact.

## The parameters at `(δ, L) = (0.4592, 256)`, `n = 2^20`, `ρ = ½`

```text
   q  = 42782            D = d0(q) = 2^16 = 65536        B = n/D = 16
   m  = δn = 481506      D ∤ m  (481506 = 7·65536 + 22754)  ⟹ ANCHORED branch forced
   j  = ⌊m/D⌋ = 7        ceiling = C(B−1, j) + 1 = C(15,7) + 1 = 6436
```

Everything here is small: unlike the prize instance (`C(127,64)`), the ceiling at
the beyond-Johnson point is an explicit six-thousand-and-change, and every step of
the block arithmetic is `decide`-able.  `blockParams_beyondJohnson` records it.

## BREAK 1 — the archimedean norm bound: **proved at row 1, false at row 2**

`orbit_rigid_of_norm_lt_split` fires on `hsize : |sepRes …| < p^{M k}`, one
condition per dyadic row `2^k ≤ q`.  R22 discharges all of them at once with

```text
        |N(x_r)|  ≤  (2√t)^{φ(n)}          (Parseval / AM–GM over ℂ)
```

`NormBound` now **proves that estimate — for `r = 1` only** and unconditionally:
`natAbs_sepRes_expPoly_sq_le` gives `|sepRes n (Σ_A X^a − Σ_B X^b)|² ≤ (4t)^{φ(n)}`
for any disjoint pair of `t`-sets in `range n` with `n ≤ 2φ(n)`.  Instantiated
here, `sepRes_sq_lt_BJ` discharges `hsize` at the row that matters most, and
`archBound_row_one_BJ` is the exact firing arithmetic:

```text
        (4t)^{φ(n)} = 1926024^{2^19} < 2^{10952192} = 2^{256·q}      [PROVED]
```

with `t = m = 481506`, `φ(2^20) = 2^19`, `q = 42782` — a margin of **3584 bits
out of 10,948,608**, i.e. `0.033%`.  R22's region is real, and it is that thin.

### BREAK 1b — the twisted rows, and why they are a *new* break

The `(4t)` energy is `Σ_j c_j² ≤ 2t` for the coefficient vector reduced mod
`X^n − 1`.  At the twisted row `x_{2^k} = twistPoly f (2^k)` that reduction is
`2^k`-to-one (`a ↦ 2^k·a mod n`), so the worst-case energy is `2^k·2t` and the
constant is `1 + ½log₂t + k/2`, not `1 + ½log₂t`.  Equivalently
`|sepRes n (twistPoly f 2^k)| = |sepRes (n/2^k) f|^{2^k}` is a *relative* norm and
the subfield collides exponents — R16.2's "relative norms strictly lose",
located.  The cost here is decisive and is machine-checked:

```text
        row 2:  (8t)^{φ(n)} = 3852048^{2^19} > 2^{256·q}            [PROVED]
```

(`archBound_row_two_fails_BJ`), and it fails by **516,608 bits**, against the
3,584 bits row 1 had to spare — a factor of 144.  The criterion is exactly
scale-invariant across rows *if* the energy stays `2t` (both sides of
`φ(n/2^k)·c < (q/2^{k+1})·L` halve together), so the entire obstruction is the
collision penalty, and it is `2^{18−k}·k` bits against `3584/2^k` available.

`Rigidity15.dyadic_rows_of_orbit_rigid` needs the rows `2^l` for `l < L`, and at
this point the block scale `D = 2^16` forces `L = 16` — every row from `2^0` to
`2^15`.  So **BREAK 1 is repaired at `l = 0` and open for `1 ≤ l ≤ 15`**, and
`fibre_le_beyondJohnson` does **not** become rigidity-free.  What would close it
is a per-pair energy hypothesis (`Σ_j c_j² ≤ 2t` after reduction mod `n/2^l`),
which is a genuine structural condition on the pair — and note its extremal
case, `A` a union of full fibres, is exactly the block-structured/crystal case
the conclusion is about.

## BREAK 2 — `Dictionary` gives fibre ≤ list, and the deliverable needs list ≤ fibre

R22's caveat 1 names `Dictionary.card_fibre_le_listSize` as the transfer.  Its
direction is

```text
        |fibre|  ≤  listSize                    (card_fibre_le_listSize)
```

and the deliverable `listSize ≤ C(B−1,j)+1` needs the **converse**, which
`Dictionary`'s own module docstring states is *not proved and not expected to
follow*.  The obstruction is structural, not a gap at these parameters:
`mem_fibre_iff_agreement` matches the fibre at layer `w` with codewords whose
agreement set has size **exactly** `m = k+w`, while the list at radius
`δ = (n−m)/n` contains every codeword with agreement `≥ m`.  So the honest
relation is a *sum over layers*

```text
        listSize  ≤  Σ_{w' ≤ w} |fibre_{w'}|
```

and each layer carries its own radius, hence its own `q`, hence its own
`D = d0(q)` and its own `B` — the parameter-threading trap, in its sharpest form:
the block scale is not constant along the sum.  A beyond-Johnson *list* bound
therefore needs the ceiling at every layer `w' ≤ w` and a summation argument, not
a re-instantiation of one ceiling.

## What is proved here

* `blockParams_beyondJohnson` — the block arithmetic at the new point, including
  that `D ∤ m` so the anchored branch is forced (`Anchored`'s two-branch law);
* `archBound_row_one_BJ` / `archBound_row_two_fails_BJ` — the firing arithmetic,
  exact, with every explicit numeral under 2,700 bits (the `2`-power routing:
  `x^{2^19} = (x^{128})^{4096}`, so no numeral tactic ever sees the full
  10.9-million-bit quantity);
* `sepRes_sq_lt_BJ` — BREAK 1's `hsize` discharged at row 1, unconditionally;
* `fibre_le_beyondJohnson` — the composed ceiling **conditional on rigidity**:
  any fibre of subsets of the right shape has at most `C(15,7) = 6435` members;
* `beyond_johnson_conditional` — the full chain with the two breaks named as
  hypotheses, so the shape of the missing work is explicit.

**No unconditional beyond-Johnson claim is made**, and the verdict on
"rigidity-free" is **no**: row 1 fires by 0.033% and row 2 fails by 4.7%.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R22.3, R22.4 caveat 1, R15.4, `ANCHORED.RIGIDITY.IMPLIES.PRIZE.THM`.*
-/
import Proxigap.Domain.Anchored
import Proxigap.Domain.Dictionary
import Proxigap.Domain.NormBound

namespace Proxigap.Domain

open Finset

namespace PhasePlane

/-- R22's beyond-Johnson band width at `L = 256`, `n = 2^20`, `ρ = ½`. -/
def qBJ : ℕ := 42782

/-- The layer size `m = δn` at that point. -/
def mBJ : ℕ := 481506

/-- The block scale `D = d0(q)`. -/
theorem d0_qBJ : d0 qBJ = 65536 := by
  have hlog : Nat.log 2 qBJ = 15 :=
    Nat.log_eq_of_pow_le_of_lt_pow (by norm_num [qBJ]) (by norm_num [qBJ])
  rw [d0, hlog]
  norm_num

/-- The block count `B = n/D = 16`. -/
theorem blockCount_BJ : (2 ^ 20) / d0 qBJ = 16 := by
  rw [d0_qBJ]; norm_num

/-- **The anchored branch is forced**: `D ∤ m`, so `Anchored`'s two-branch law
lands on `C(B−1, j)` and no purity hypothesis is needed.

**R71 note (2026-07-30).**  The `C(B−1,j)+1` form quoted in this file's header is
the *census* law A1, which R71 falsified at `j ≥ 2` and repaired to `C(B,j)`.
Nothing here depends on it: the Lean statements are the two-branch forms of
`Anchored`, and this one carries the `¬ D ∣ m` hypothesis that makes the pure
branch — the one R71's counterexamples inhabit — empty. -/
theorem not_dvd_BJ : ¬ d0 qBJ ∣ mBJ := by
  rw [d0_qBJ, mBJ]
  decide

/-- The full-block budget `j = ⌊m/D⌋ = 7`. -/
theorem jBJ : mBJ / d0 qBJ = 7 := by
  rw [d0_qBJ, mBJ]

/-- **The ceiling at the beyond-Johnson point** — small, unlike the prize's
`C(127,64)`. -/
theorem ceiling_BJ : Nat.choose ((2 ^ 20 / d0 qBJ) - 1) (mBJ / d0 qBJ) + 1 = 6436 := by
  rw [blockCount_BJ, jBJ]
  decide

/-! ## The archimedean firing arithmetic

`NormBound`'s `|sepRes|² ≤ (4t)^{φ(n)}` against `p^q ≈ 2^{256·q}`, at
`(n, q, t) = (2^20, 42782, 481506)`.  Two engineering points, both load-bearing:

* the quantities compared are 10.9 million bits wide, so the `2`-power routing
  `x^{2^19} = (x^{128})^{4096}` is used to keep every numeral a tactic actually
  evaluates under 2,700 bits;
* `φ(2^20)` is written **factored as `128 * 4096`, never as `Nat.totient (2^20)`**,
  in every exponent.  In exponent position the `Nat.reducePow` simproc reaches
  through and tries to evaluate `Nat.totient 1048576` by enumerating a million
  residues — a multi-gigabyte trap of exactly the shape the `Nat.choose` rule
  warns about.  `totient_two_pow_twenty` is the dictionary entry that lets
  `NormBound`'s output be rewritten into the safe form immediately. -/

/-- `φ(2^20) = 2^19`, factored the way the routing consumes it. -/
theorem totient_two_pow_twenty : Nat.totient (2 ^ 20) = 128 * 4096 := by
  rw [Nat.totient_prime_pow Nat.prime_two (by norm_num)]
  norm_num

set_option exponentiation.threshold 4000 in
/-- The row-1 comparison, scaled down by the exponent `4096`. -/
theorem archBound_row_one_scaled : (1926024 : ℕ) ^ 128 < 2 ^ 2673 := by norm_num

set_option exponentiation.threshold 4000 in
/-- The row-2 comparison, scaled down by the exponent `4096` — the *failure*
direction. -/
theorem archBound_row_two_scaled : (2 : ℕ) ^ 2800 < 3852048 ^ 128 := by norm_num

/-- **BREAK 1'S FIRING ARITHMETIC, ROW 1.**  `(4t)^{φ(n)} < 2^{256·q}` at the
beyond-Johnson point: the archimedean bound clears the multiplicity budget, by
3,584 bits out of 10,948,608 — a margin of `0.033%`. -/
theorem archBound_row_one_BJ : (4 * mBJ) ^ (128 * 4096) < 2 ^ (256 * qBJ) := by
  have h4 : 4 * mBJ = 1926024 := by norm_num [mBJ]
  have hexp : 2673 * 4096 ≤ 256 * qBJ := by norm_num [qBJ]
  have hA : ((1926024 : ℕ) ^ 128) ^ 4096 < ((2 : ℕ) ^ 2673) ^ 4096 :=
    Nat.pow_lt_pow_left archBound_row_one_scaled (by norm_num)
  have hB : (2 : ℕ) ^ (2673 * 4096) ≤ 2 ^ (256 * qBJ) :=
    Nat.pow_le_pow_right (by norm_num) hexp
  rw [h4, pow_mul 1926024 128 4096]
  calc ((1926024 : ℕ) ^ 128) ^ 4096 < ((2 : ℕ) ^ 2673) ^ 4096 := hA
    _ = (2 : ℕ) ^ (2673 * 4096) := (pow_mul 2 2673 4096).symm
    _ ≤ (2 : ℕ) ^ (256 * qBJ) := hB

/-- **BREAK 1b, MACHINE-CHECKED.**  At the twisted row `2^1` the worst-case
energy doubles, and `(8t)^{φ(n)} > 2^{256·q}`: the criterion *fails*, by 516,608
bits.  The margin row 1 had was 3,584 — so the collision penalty overshoots by a
factor of 144 already at the first twist, and there are fifteen twists to go. -/
theorem archBound_row_two_fails_BJ : 2 ^ (256 * qBJ) < (8 * mBJ) ^ (128 * 4096) := by
  have h8 : 8 * mBJ = 3852048 := by norm_num [mBJ]
  have hexp : 256 * qBJ ≤ 2800 * 4096 := by norm_num [qBJ]
  have hA : (2 : ℕ) ^ (256 * qBJ) ≤ 2 ^ (2800 * 4096) :=
    Nat.pow_le_pow_right (by norm_num) hexp
  have hB : ((2 : ℕ) ^ 2800) ^ 4096 < ((3852048 : ℕ) ^ 128) ^ 4096 :=
    Nat.pow_lt_pow_left archBound_row_two_scaled (by norm_num)
  rw [h8, pow_mul 3852048 128 4096]
  calc (2 : ℕ) ^ (256 * qBJ) ≤ (2 : ℕ) ^ (2800 * 4096) := hA
    _ = ((2 : ℕ) ^ 2800) ^ 4096 := pow_mul 2 2800 4096
    _ < ((3852048 : ℕ) ^ 128) ^ 4096 := hB

/-- **BREAK 1, DISCHARGED AT ROW 1.**  For *every* disjoint pair of `t`-sets in
`range (2^20)` with `t ≤ m = 481506`, the first-row separation resultant obeys

```text
        |sepRes (2^20) (Σ_A X^a − Σ_B X^b)|²  <  2^{256·q}
```

unconditionally — no rigidity, no primality, no `native_decide`.  This is the
`hsize` input of `Rigidity15.orbit_rigid_of_mult_of_norm_lt` at `r = 1`, at R22's
beyond-Johnson parameters, and it is the half of BREAK 1 that closes. -/
theorem sepRes_sq_lt_BJ {t : ℕ} {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ 20)) (hB : B ⊆ range (2 ^ 20)) (hdisj : Disjoint A B)
    (hcA : A.card = t) (hcB : B.card = t) (ht : t ≤ mBJ) :
    (sepRes (2 ^ 20) (expPoly 1 A - expPoly 1 B)).natAbs ^ 2 < 2 ^ (256 * qBJ) := by
  have hb := natAbs_sepRes_expPoly_sq_le (n := 2 ^ 20) (t := t) (by norm_num) hA hB hdisj
    hcA hcB (by rw [totient_two_pow_twenty]; norm_num)
  rw [totient_two_pow_twenty] at hb
  exact lt_of_le_of_lt
    (hb.trans (Nat.pow_le_pow_left (Nat.mul_le_mul_left 4 ht) (128 * 4096)))
    archBound_row_one_BJ

/-- **THE ANCHORED CEILING AT THE NEW POINT, conditional on rigidity.**

This is the one link that *does* re-instantiate cleanly: `Anchored`'s general
`card_fibre_le_choose_pred_of_not_dvd` applies verbatim with the new block scale
`D = 2^16` and the new layer `m = 481506`, and the anchored branch is forced by
`not_dvd_BJ`.  The prize instance's `2^13 ∤ 520192` and this point's
`2^16 ∤ 481506` are the same fact at different parameters. -/
theorem fibre_le_beyondJohnson {α ι : Type*} [DecidableEq α] [DecidableEq ι]
    {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = 7)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = d0 qBJ)
    (hm : ∀ M ∈ Fib, M.card = mBJ) (hne : Fib.Nonempty)
    (hB : (L.image blk).card = 16) :
    Fib.card ≤ 6435 := by
  have h := card_fibre_le_choose_pred_of_not_dvd hsub hrig hj hD hm not_dvd_BJ hne
  rw [hB] at h
  exact h.trans (by decide)

/-- **THE CHAIN, with both breaks named.**

`hArch` is BREAK 1 — the archimedean bound `|N(x_1)| ≤ (2√t)^{φ(n)}`, delivered
here in the only form the criterion consumes, namely as the `hsize` input already
evaluated at the parameters.  `hLayer` is BREAK 2 — the list-to-fibre direction,
which `Dictionary` does not provide and which genuinely requires a sum over
layers with a *different* block scale in each.

With both supplied the conclusion is immediate; without them nothing about list
size follows.  Stating it this way makes the remaining work exactly two named
lemmas rather than a re-instantiation. -/
theorem beyond_johnson_conditional {α ι : Type*} [DecidableEq α] [DecidableEq ι]
    {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)} {Λ : ℕ}
    (hArch : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = 7)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = d0 qBJ)
    (hm : ∀ M ∈ Fib, M.card = mBJ) (hne : Fib.Nonempty)
    (hB : (L.image blk).card = 16)
    (hLayer : Λ ≤ Fib.card + 1) :
    Λ ≤ 6436 := by
  have := fibre_le_beyondJohnson hsub hArch hj hD hm hne hB
  omega

end PhasePlane

end Proxigap.Domain
