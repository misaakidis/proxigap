# **⚠ PREDICTION REFUTED: the partial-credit sector is POPULATED.** At `(32,16,2)`, `q=97`, generic
# `f` carries **`350–420` words at agreement `≥ 19`, ALL of them with `F ≤ 8`** — i.e. entirely in
# the partial-credit sector, reaching the combinatorial floor `F = 3`. The prediction "zero or
# near-zero words in the partial-credit sector for every `f`" is false for random dense `f` and for
# the monomial `a_{23}`.
# **BUT THE COUNTS ARE THE ANNEALED BACKGROUND, NOT STRUCTURE.** Annealed at this cell and radius
# is `334.9`; the measured `B_{13}` are `322, 338, 346, 352` — `0.96–1.05×` background. **Nothing
# found exceeds the background, so this is not a counterexample-shaped object against `δ*`; it is
# the generic coset doing what counting says it must.**
# **And the structured words behave exactly as the theorem requires: the lifted shell word and the
# product-pin gap word have `B_w = 0` for EVERY `w ≤ 13` — no words at agreement `≥ 19` at all.**
# **J1 re-confirmed a fourth time.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic.*

## 1. The F-spectrum census, `(32,16,2)`, `q = 97`

Agreement `≥ 2·9+1 = 19` ⟺ weight `≤ 13`. Fibres of `x ↦ x^2` are `\{i, i+16\}`;
`F = \#` fibres disjoint from the error support. Aligned sector `F ≥ 10`; partial-credit `F ≤ 9`.
Enumeration is exact — `nw_mitm.enumerate_w` retains the surviving meet-in-the-middle pairs and was
validated against the counter (`N_{13} = 326` both ways).

| `f` | `B_w`, `w ≤ 13` | subsets | **F-spectrum** | `\min F` | **partial-credit count** |
|---|---|---|---|---|---|
| **lifted shell `a_{16}+a_{30}`** | `\{\}` | `0` | — | — | **`0`** ✔ |
| **product-pin gap `a_{16}+a_{31}`** | `\{\}` | `0` | — | — | **`0`** ✔ |
| dense `μ_2`-invariant (8 even positions) | `\{12: 1\}` | `1` | `\{15: 1\}` | `15` | **`0`** ✔ |
| monomial `a_{23}` | `\{13: 352\}` | `352` | `\{4:128, 5:128, 6:32, 7:64\}` | `4` | **`352`** ⚠ |
| random dense `0` | `\{12:4, 13:338\}` | `422` | `\{3:3, 4:37, 5:124, 6:150, 7:91, 8:17\}` | **`3`** | **`422`** ⚠ |
| random dense `1` | `\{12:2, 13:322\}` | `364` | `\{3:5, 4:63, 5:135, 6:116, 7:38, 8:7\}` | **`3`** | **`364`** ⚠ |
| random dense `2` | `\{12:1, 13:346\}` | `367` | `\{3:2, 4:52, 5:137, 6:123, 7:49, 8:4\}` | **`3`** | **`367`** ⚠ |

`F = 3` is the combinatorial floor: `|T| = 13` can touch at most `13` of the `16` fibres, so
`F ≥ 3` always. **The generic spectrum reaches it.**

## 2. The reading — background, not structure

| `f` | measured `B_{13}` | annealed at `d=13` | ratio |
|---|---|---|---|
| monomial `a_{23}` | `352` | `334.91` | `1.051` |
| random dense `0` | `338` | `334.91` | `1.009` |
| random dense `1` | `322` | `334.91` | `0.961` |
| random dense `2` | `346` | `334.91` | `1.033` |

> **Every populated row sits within `5%` of the annealed count.** The partial-credit sector is not
> empty, but it is filled at exactly the rate blind counting predicts — `C(32,13)`-many supports
> against `q^{16}` syndromes. **No `f` I could construct puts anything above background there, so
> nothing here is counterexample-shaped against `δ*`.** The honest statement of the residue is
> therefore not *"the partial-credit sector is empty"* but *"the partial-credit sector carries only
> the annealed term"* — a weaker but still usable input, and one that needs an annealed-level
> argument rather than an emptiness argument.

> **The structured rows are the theorem's own regime and they are clean:** the lifted shell word
> and the product-pin gap word have **no words at all** with `w ≤ 13` — `B_{13} = B_{12} = B_{11} =
> \dots = 0`. That is the fourth independent confirmation of J1, now with the full `w ≤ 13` range
> rather than the top three weights. The dense `μ_2`-invariant word carries a single weight-`12`
> word and it is **maximally aligned** (`F = 15`).

**A structural note worth having.** The monomial `a_{23}` has an `F`-spectrum supported on
`\{4,5,6,7\}` with a conspicuously quantised shape (`128, 128, 32, 64` — all multiples of `32`),
against the random rows' smooth unimodal spectra peaking at `F = 5`–`6`. **Torus symmetry survives
into the `F`-stratification for symmetric `f`**, which may be the handle if an annealed-level bound
on the partial-credit sector is wanted.

## 3. Standing

**BIT-GAIN 0.0000.** One prediction refuted, one residue restated, J1 confirmed again.

Owned: the **exact `F`-spectrum census** at `(32,16,2)`, `q=97`, over seven adversarial `f`,
with the subset enumerator validated against the counter; **the refutation of partial-credit
emptiness** (`350–420` words at `F ≤ 8`, floor `F = 3` reached); **the demonstration that those
counts are the annealed background** (`0.96–1.05×`), so no counterexample to `δ*` is present; and
**J1 re-confirmed for the shell and gap words across the whole `w ≤ 13` range**.

**Not claimed:** that no `f` exists with a super-annealed partial-credit count — seven `f` is not a
search; item `2` of the brief (the `u=32` level-2 max) — **not run**, budget exhausted on item `1`
as instructed.
