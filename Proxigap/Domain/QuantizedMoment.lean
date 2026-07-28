/-
# Proxigap.Domain.QuantizedMoment — the second moment cannot see block quantization

`ROUTES.md` §C3 ("Seeds") asks what a *quantized overlap* buys the second-moment
machinery. The setting: a list `Λ` of codewords, each agreeing with `f` on at
least `m` points, and a cap `κ` on pairwise co-agreement. The classical bound is
already in this repository — `Proxigap.johnson_card_bound` (Cassuto–Bruck Thm 1),
in the division-free arrangement

```text
        |Λ| · (m² − n·κ)  ≤  n · (m − κ) ,        valid when  n·κ < m² .
```

Dividing by `n` gives exactly `ROUTES.md` C3's `L·(m²/n − κ) ≤ m − κ`. So §2
below is a **transport, not a new proof**: it restates the existing bound in the
`Smooth`/`agreementSet` vocabulary of `Coupling`/`Cocycle`, where `Λ`, `f` and
the overlaps live, and records the dictionary (`agreeQ ↔ agreementSet`,
`interQ ↔ agreementSet ∩ agreementSet`, and `Coupling.sum_covMult_sq` as the very
double sum `johnson_card_bound` builds internally).

## What is new here

§3 substitutes the **quantized** cap `κ = m − E`, which is what PTE rigidity
supplies: if every symmetric difference between two agreement configurations is a
union of full `μ_E`-cosets (`E = d0 q`), then no two agreement sets can overlap in
more than `m − E` points. The conclusion is `|Λ|·(m²/n − m + E) ≤ E`, and its
non-vacuity condition is

```text
        E  >  m·(n − m)/n .
```

§4 evaluates it. At the prize parameters (`n = 2^20`, `k = 2^19`, gain `q = 4096`,
`m = k + q = 528384`, `E = d0 q = 8192`) the threshold is `262128` against a
quantum of `8192`, so the bound is **vacuous by the exact rational factor**

```text
        262128 / 8192  =  16383/512  =  32 − 1/512  =  31.998046875 .
```

*(`ROUTES.md` first reported this as "32.00"; that was two-decimal rounding of the
exact `16383/512`, and `262128 = 32·8192 − 16`, not `+16`. The wording there has
been corrected. Nothing downstream changes: the deficit is a hair under 32.)*

§4 also proves the **general** statement, which is stronger than the single
numeric instance: the threshold has the closed form `n/4 − q²/n`, while the
quantum is `E ≤ 2q`, so the bound is vacuous for **every** gain `q ≤ 8192` — i.e.
at every radius the prize's budget can reach, not merely at `q = 4096`. Making the
route work would need `q ≈ (√5 − 2)·n/2 ≈ 0.118·n`, fifteen times past the
budget's ceiling and far above capacity.

## What this settles, and what it hands on

This is the quantitative half of `NOGLASS.DEFICIT.THIRTYTWO`, machine-checked.
The hypothesis `quantizedOverlap` is exactly what 2-power PTE rigidity
(`ROUTES.md` §C1, sibling formalization) supplies over characteristic zero; this
module is deliberately agnostic about where it comes from, so the two can be
composed without either waiting on the other.

The negative reading is the useful one. `JOHNSON.THREE.CONSTRAINTS` says metric
arguments cap at Johnson; §3–§4 say *by how much* on the quantized route, and the
number is a factor `≈ n/(8q)`. Any bound that crosses Johnson must therefore
amplify the lower bound on `Σ_{c≠c'}|A_c ∩ A_{c'}|` by that factor — the third
moment provably cannot (`TRIPLE.MOMENT.SPLIT`, `Triple.spread_triple_ge`), which
leaves the PSD/character family of `Embedding.gram_psd` (route R6) as the only
door, now with a number to beat instead of a hope.

corpus: `NOGLASS.DEFICIT.THIRTYTWO`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Cocycle
import Proxigap.Johnson

namespace Proxigap.Domain

open Finset

/-! ## 1. The dictionary: `agreementSet` ↔ `Johnson`'s `agreeQ` / `interQ` -/

section Dictionary

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {α : Type*} [DecidableEq α]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- `Johnson.agreeQ` counts the agreement set of `Coupling`/`Cocycle`.  The only
difference is the orientation of the equation inside the filter. -/
theorem agreeQ_eq_card_agreementSet (f c : ↥D.pts → α) :
    Proxigap.agreeQ f c = ((D.agreementSet f c).card : ℚ) := by
  classical
  have hset : (univ.filter fun i : ↥D.pts => c i = f i)
      = D.agreementSet f c := by
    ext i
    simp only [Smooth.agreementSet, Finset.mem_filter, Finset.mem_univ, true_and]
    exact eq_comm
  rw [Proxigap.agreeQ, hset]

omit [Fintype F] in
/-- `Johnson.interQ` counts the intersection of two agreement sets. -/
theorem interQ_eq_card_inter (f c c' : ↥D.pts → α) :
    Proxigap.interQ f c c'
      = ((D.agreementSet f c ∩ D.agreementSet f c').card : ℚ) := by
  classical
  have hset : (univ.filter fun i : ↥D.pts => c i = f i ∧ c' i = f i)
      = D.agreementSet f c ∩ D.agreementSet f c' := by
    ext i
    simp only [Smooth.agreementSet, Finset.mem_filter, Finset.mem_inter,
      Finset.mem_univ, true_and]
    exact ⟨fun h => ⟨h.1.symm, h.2.symm⟩, fun h => ⟨h.1.symm, h.2.symm⟩⟩
  rw [Proxigap.interQ, hset]

omit [Fintype F] in
/-- **The bridge to the covering multiplicity.**  `Coupling.sum_covMult_sq` is
literally the double sum that `Proxigap.johnson_card_bound` forms internally, so
the two second-moment accounts are the same object. -/
theorem sum_covMult_sq_eq_sum_interQ [Fintype α]
    (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) :
    ((∑ x, D.covMult Λ f x ^ 2 : ℕ) : ℚ)
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, Proxigap.interQ f c c' := by
  classical
  rw [D.sum_covMult_sq Λ f]
  push_cast
  exact Finset.sum_congr rfl fun c _ =>
    Finset.sum_congr rfl fun c' _ => (D.interQ_eq_card_inter f c c').symm

end Smooth

end Dictionary

/-! ## 2. The second-moment bound in the domain's vocabulary

`Proxigap.johnson_card_bound` already **is** deliverable 1; these are its two
restatements — division-free, and in `ROUTES.md` C3's `m²/n` form. -/

section SecondMoment

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {α : Type*} [DecidableEq α]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- **The overlap bound, division-free.**  A list whose members each agree with
`f` on `≥ m` points and pairwise co-agree on `≤ κ` points satisfies

```text
        |Λ| · (m² − n·κ)  ≤  n · (m − κ) ,
```

whenever the Johnson-type non-vacuity condition `n·κ < m²` holds.

This is `Proxigap.johnson_card_bound` (Cassuto–Bruck Thm 1) transported into the
`agreementSet` vocabulary — not a new proof. -/
theorem card_le_of_overlap_le
    {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α} {m κ : ℚ}
    (hn : 0 < D.n) (hκ : 0 ≤ κ) (hκm : κ ≤ m)
    (hm : ∀ c ∈ Λ, m ≤ ((D.agreementSet f c).card : ℚ))
    (hov : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      ((D.agreementSet f c ∩ D.agreementSet f c').card : ℚ) ≤ κ)
    (hJ : (D.n : ℚ) * κ < m ^ 2) :
    (Λ.card : ℚ) * (m ^ 2 - (D.n : ℚ) * κ) ≤ (D.n : ℚ) * (m - κ) := by
  classical
  have hcard : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, D.card_pts]
  have hn' : 0 < Fintype.card ↥D.pts := by rw [hcard]; exact hn
  have key := Proxigap.johnson_card_bound (r := f) (S := Λ) (a := m) (b := κ)
    hn' hκ hκm
    (fun c hc => by rw [D.agreeQ_eq_card_agreementSet]; exact hm c hc)
    (fun c hc c' hc' hne => by
      rw [D.interQ_eq_card_inter]; exact hov c hc c' hc' hne)
    (by rw [hcard]; exact hJ)
  rwa [hcard] at key

omit [Fintype F] in
/-- **`ROUTES.md` C3's form**: `L · (m²/n − κ) ≤ m − κ`. -/
theorem card_le_of_overlap_le_div
    {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α} {m κ : ℚ}
    (hn : 0 < D.n) (hκ : 0 ≤ κ) (hκm : κ ≤ m)
    (hm : ∀ c ∈ Λ, m ≤ ((D.agreementSet f c).card : ℚ))
    (hov : ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
      ((D.agreementSet f c ∩ D.agreementSet f c').card : ℚ) ≤ κ)
    (hJ : (D.n : ℚ) * κ < m ^ 2) :
    (Λ.card : ℚ) * (m ^ 2 / (D.n : ℚ) - κ) ≤ m - κ := by
  have hn0 : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast hn
  have key := D.card_le_of_overlap_le hn hκ hκm hm hov hJ
  have hid : m ^ 2 / (D.n : ℚ) - κ = (m ^ 2 - (D.n : ℚ) * κ) / (D.n : ℚ) := by
    field_simp
  rw [hid, ← mul_div_assoc, div_le_iff₀ hn0]
  have hcomm : (m - κ) * (D.n : ℚ) = (D.n : ℚ) * (m - κ) := mul_comm _ _
  linarith [key, hcomm]

end Smooth

end SecondMoment

/-! ## 3. The quantized version

`κ := m − E`: two agreement sets cannot overlap in more than `m − E` points,
because their symmetric difference contains at least one whole `μ_E`-block. -/

section Quantized

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {α : Type*} [DecidableEq α]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- **The quantized overlap hypothesis.**  This is what 2-power PTE rigidity
supplies: every pair of distinct list members differs by at least one full
`μ_E`-coset, so their co-agreement with `f` is at most `m − E`. -/
def QuantizedOverlap (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) (m E : ℚ) : Prop :=
  ∀ c ∈ Λ, ∀ c' ∈ Λ, c ≠ c' →
    ((D.agreementSet f c ∩ D.agreementSet f c').card : ℚ) ≤ m - E

omit [Fintype F] in
/-- **The quantized second-moment bound.**  `L · (m²/n − (m − E)) ≤ E`. -/
theorem card_le_of_quantizedOverlap
    {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α} {m E : ℚ}
    (hn : 0 < D.n) (hE : 0 ≤ E) (hEm : E ≤ m)
    (hm : ∀ c ∈ Λ, m ≤ ((D.agreementSet f c).card : ℚ))
    (hq : D.QuantizedOverlap Λ f m E)
    (hJ : (D.n : ℚ) * (m - E) < m ^ 2) :
    (Λ.card : ℚ) * (m ^ 2 / (D.n : ℚ) - (m - E)) ≤ E := by
  have key := D.card_le_of_overlap_le_div (m := m) (κ := m - E) hn (by linarith)
    (by linarith) hm hq hJ
  linarith [key]

omit [Fintype F] [DecidableEq α] in
/-- **The vacuous regime is visibly vacuous, not false.**  When the non-vacuity
condition fails the conclusion still *holds*, with nothing in it: the left side is
non-positive.  Stating this separately is the point — it makes the failure mode
explicit rather than hiding it behind an unsatisfiable hypothesis. -/
theorem card_le_of_quantizedOverlap_vacuous
    {Λ : Finset (↥D.pts → α)} {m E : ℚ}
    (hE : 0 ≤ E) (hvac : m ^ 2 / (D.n : ℚ) - (m - E) ≤ 0) :
    (Λ.card : ℚ) * (m ^ 2 / (D.n : ℚ) - (m - E)) ≤ E :=
  le_trans (mul_nonpos_of_nonneg_of_nonpos (by positivity) hvac) hE

omit [Fintype F] [DecidableEq F] [DecidableEq α] in
/-- **The non-vacuity threshold, isolated.**  The quantized bound says something
exactly when the quantum `E` exceeds `m·(n − m)/n`. -/
theorem quantized_nonvacuous_iff {m E : ℚ} (hn : 0 < D.n) :
    0 < m ^ 2 / (D.n : ℚ) - (m - E) ↔ m * ((D.n : ℚ) - m) / (D.n : ℚ) < E := by
  have hn0 : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast hn
  have hid : m * ((D.n : ℚ) - m) / (D.n : ℚ) = m - m ^ 2 / (D.n : ℚ) := by
    field_simp
  rw [hid]
  constructor <;> intro h <;> linarith

omit [Fintype F] in
/-- In the non-vacuous regime, the explicit list-size cap. -/
theorem card_le_div_of_quantizedOverlap
    {Λ : Finset (↥D.pts → α)} {f : ↥D.pts → α} {m E : ℚ}
    (hn : 0 < D.n) (hE : 0 ≤ E) (hEm : E ≤ m)
    (hm : ∀ c ∈ Λ, m ≤ ((D.agreementSet f c).card : ℚ))
    (hq : D.QuantizedOverlap Λ f m E)
    (hpos : 0 < m ^ 2 / (D.n : ℚ) - (m - E)) :
    (Λ.card : ℚ) ≤ E / (m ^ 2 / (D.n : ℚ) - (m - E)) := by
  have hn0 : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast hn
  have h1 : m - E < m ^ 2 / (D.n : ℚ) := by linarith
  rw [lt_div_iff₀ hn0] at h1
  have hcomm : (m - E) * (D.n : ℚ) = (D.n : ℚ) * (m - E) := mul_comm _ _
  have hJ : (D.n : ℚ) * (m - E) < m ^ 2 := by linarith [h1, hcomm]
  exact (le_div_iff₀ hpos).mpr (D.card_le_of_quantizedOverlap hn hE hEm hm hq hJ)

end Smooth

end Quantized

/-! ## 4. The deficit: exact rational arithmetic at the prize parameters -/

section Deficit

/-- **The threshold in closed form.**  With `n = 2^20` and `m = 2^19 + q` the
non-vacuity threshold `m(n−m)/n` is `n/4 − q²/n` — always close to `n/4`,
whatever the gain `q`. -/
theorem threshold_closed_form (q : ℚ) :
    ((2 : ℚ) ^ 19 + q) * ((2 : ℚ) ^ 20 - ((2 : ℚ) ^ 19 + q)) / (2 : ℚ) ^ 20
      = (2 : ℚ) ^ 18 - q ^ 2 / (2 : ℚ) ^ 20 := by
  ring

/-! `Smooth.d0_le_two_mul` (already in `Domain/Basic.lean`) is the input the next
theorem needs: the block quantum `d0 q` is at most `2q`. -/

/-- **The route is vacuous at every gain the budget can reach**, not merely at
`q = 4096`.  For any gain `q ≤ 8192` and any quantum `E ≤ 2q` — which `d0 q`
always satisfies (`d0_le_two_mul`) — the quantized second moment says nothing.

`q = 8192` is already past the top of the open window: the grand-challenge budget
caps the usable gain at `4095` (`UMIN.NOGO.COSET.CLASS`), and `q = 8191` is the
most optimistic target ever proposed for it. -/
theorem quantized_vacuous_of_small_gain {q E : ℚ}
    (hq0 : 0 < q) (hq : q ≤ 8192) (hE : E ≤ 2 * q) :
    ((2 : ℚ) ^ 19 + q) ^ 2 / (2 : ℚ) ^ 20 - (((2 : ℚ) ^ 19 + q) - E) < 0 := by
  have hsq : q ^ 2 ≤ 8192 * q := by nlinarith
  have hexp : ((2 : ℚ) ^ 19 + q) ^ 2 / (2 : ℚ) ^ 20 - (((2 : ℚ) ^ 19 + q) - E)
      = E - (2 : ℚ) ^ 18 + q ^ 2 / (2 : ℚ) ^ 20 := by ring
  rw [hexp]
  nlinarith [hq0, hq, hE, hsq]

/-! ### The prize instance: `n = 2^20`, `k = 2^19`, `q = 4096`, `m = 528384`,
`E = 8192`. -/

/-- `m²/n = 266256` exactly. -/
theorem prize_msq_div_n : (528384 : ℚ) ^ 2 / (2 : ℚ) ^ 20 = 266256 := by norm_num

/-- **(i) Johnson vacuity.**  With the unquantized cap `κ = k − 1 = 524287`, the
non-vacuity condition `n·κ < m²` fails — this is Johnson being vacuous above its
radius, as a machine-checked inequality. -/
theorem prize_johnson_vacuous :
    ¬ ((2 : ℚ) ^ 20 * 524287 < (528384 : ℚ) ^ 2) := by norm_num

/-- The same, in the `m²/n` form: `m²/n − (k−1) = −258031 < 0`. -/
theorem prize_johnson_slack :
    (528384 : ℚ) ^ 2 / (2 : ℚ) ^ 20 - 524287 = -258031 := by norm_num

/-- **(ii) The non-vacuity threshold** `m·(n − m)/n = 262128`, exactly. -/
theorem prize_threshold :
    (528384 : ℚ) * ((2 : ℚ) ^ 20 - 528384) / (2 : ℚ) ^ 20 = 262128 := by norm_num

/-- **The quantized bound is vacuous at the prize parameters too**: with
`E = d0 4096 = 8192` the non-vacuity condition `n·(m − E) < m²` fails. -/
theorem prize_quantized_vacuous :
    ¬ ((2 : ℚ) ^ 20 * (528384 - 8192) < (528384 : ℚ) ^ 2) := by norm_num

/-- And its slack: `m²/n − (m − E) = −253936 < 0`. -/
theorem prize_quantized_slack :
    (528384 : ℚ) ^ 2 / (2 : ℚ) ^ 20 - (528384 - 8192) = -253936 := by norm_num

/-- **(iii) The deficit, exactly.**  Threshold over quantum is `16383/512`. -/
theorem prize_deficit : (262128 : ℚ) / 8192 = 16383 / 512 := by norm_num

/-- The same as a single computation from the parameters. -/
theorem prize_deficit_from_params :
    ((528384 : ℚ) * ((2 : ℚ) ^ 20 - 528384) / (2 : ℚ) ^ 20) / 8192 = 16383 / 512 := by
  norm_num

/-- **It is `32 − 1/512`, not `32`.**  `262128 = 32·8192 − 16`. -/
theorem prize_deficit_eq : (16383 : ℚ) / 512 = 32 - 1 / 512 := by norm_num

theorem prize_deficit_lt_32 : (16383 : ℚ) / 512 < 32 := by norm_num

/-- It rounds to `32.00` at two decimals — the value reported in `ROUTES.md` §C3. -/
theorem prize_deficit_rounds : (31995 : ℚ) / 1000 < 16383 / 512 ∧
    (16383 : ℚ) / 512 < 32005 / 1000 := by
  constructor <;> norm_num

/-- `262128 = 32 · 8192 − 16`, the arithmetic behind the rounding. -/
theorem prize_threshold_vs_32E : (262128 : ℚ) = 32 * 8192 - 16 := by norm_num

end Deficit

end Proxigap.Domain
