# K3: which exponent sets survive the fold? — block-alignment, and why RS is doubly forced

*2026-07-26. Answers `GAP_LEDGER.md` K3, the gate on M8's twisted-window result. The answer is a
clean general statement about FRI that applies far beyond our corner.
Script: `experiments/fold_stability_exponents.py`. `[NOVELTY UNCHECKED]`.*

---

## 1. The fold acts on exponent sets by `t ↦ ⌊t/2⌋`

Write `f(X) = f_e(X²) + X f_o(X²)`. An exponent `2j` lands in `f_e` with exponent `j`; an exponent
`2j+1` lands in `f_o` with exponent `j`. The fold `f' = f_e + βf_o` therefore has exponent set

```text
T'  =  { ⌊t/2⌋ : t ∈ T }   ⊆  ℤ/(n/2) .
```

**So the fold identity survives *structurally* for any cyclic code** — this was never the issue.
The issue is the **rate**.

> ### Theorem (fold stability) `[THM]`
> Since `⌊·/2⌋` is 2-to-1,
> ```text
> |T'|  ≥  ⌈|T|/2⌉ ,
> ```
> with **equality iff `T` is a union of dyadic blocks `{2j, 2j+1}`** ("block-aligned").
>
> `n` halves at every fold. So **the rate `|T|/n` is preserved exactly when `T` is block-aligned,
> and strictly increases otherwise.** To preserve it for `r` rounds, `T` must be a union of
> **aligned dyadic intervals of length `2^r`**.

---

## 2. Measured: rate `|T|/n` per round, `n = 64` `[VERIFIED]`

| exponent set | round 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **RS interval `{0..15}`** (block-aligned) | **0.250** | **0.250** | **0.250** | **0.250** | **0.250** |
| interval `{1..16}` (**shifted — misaligned**) | 0.250 | 0.281 | 0.312 | 0.375 | **0.500** |
| syndrome window `{1,2}` | 0.031 | 0.062 | 0.062 | 0.125 | 0.250 |
| twisted `{1,6}` (`u=3`) | 0.031 | 0.062 | 0.125 | 0.125 | 0.250 |
| twisted `{1,14}` (`u=7`) | 0.031 | 0.062 | 0.125 | 0.250 | 0.250 |

> **Only the aligned interval holds its rate.** A *shifted* interval — still an interval! — doubles
> its rate over four rounds. Alignment, not intervalness, is the operative property.

And block-alignment is rare. Over all subsets of `ℤ/16`:

| `\|T\|` | fraction that halve the dimension |
|---|---|
| 2 | **6.7 %** (8/120) |
| 3 | 20.0 % (112/560) |
| 4 | **1.5 %** (28/1820) |

---

## 3. Why RS, doubly

Two independent measured reasons, one per axis:

| axis | requirement | who satisfies it |
|---|---|---|
| **syndrome tightness** | *Newton-consecutive* — `(p₁,p₂) ⟹ (e₁,e₂)` exactly | the consecutive window; worth **2–3 orders of magnitude** in `Exc` (`keyed_window_measured.md` §3) |
| **fold rate** | *dyadic block-aligned* | the interval `{0,…,k−1}` with `2^r | k`; generic sets fail at ~98 % (§2) |

> **RS's interval starting at `0` with `2^r | k` is the canonical set meeting both.** "Why this
> defining set and not another cyclic code" now has a two-part answer, each half measured rather
> than asserted. Worth putting in the paper — it is the kind of thing readers assume is convention.

---

## 4. Verdict on M8, stated honestly

The fold-stability theorem does **not** settle M8's twisted window, because the two objects are at
different levels:

- **§2 constrains the deployed code's exponent set.** Any proposal to replace RS's interval by
  another cyclic code is heavily constrained: it must be block-aligned or the rate blows up.
- **M8's `{1,2u}` is the *syndrome window of the reduction*, not the deployed code's exponent set.**
  It does not follow that twisting it is illegitimate.

> **What remains, and it is the actual gate:** trace where the window `{1,…,w}` enters the reduction
> (`bridging_lemma.md`, `cluster_count_covered_cells_degree_stratified.md`) and determine whether it
> is *forced* by the code or is a free choice of the analysis. If forced → M8 is a fact about the
> arithmetic object only. If free → M8 is a design-time improvement, subject to the prime-dependence
> caveat.
>
> **I have not traced this, and will not claim either way.** K3 is therefore *partly* answered: the
> general fold-stability question is settled; the specific legitimacy of twisting the reduction's
> window is not.

---

## 5. Status

| item | tag |
|---|---|
| fold acts on exponent sets by `T ↦ ⌊T/2⌋`; identity survives for **any** cyclic code | **[THM]** |
| `\|T'\| ≥ ⌈\|T\|/2⌉`, equality **iff block-aligned** ⟹ rate preserved iff block-aligned | **[THM, VERIFIED]** |
| a **shifted** interval `{1..16}` doubles its rate in 4 rounds — alignment ≠ intervalness | **[VERIFIED]** |
| block-alignment is rare: 6.7 % / 20 % / 1.5 % of 2-, 3-, 4-subsets of `ℤ/16` | **[VERIFIED]** |
| **"why RS" = Newton-consecutive (syndrome) + block-aligned (fold)**, both measured | **[DERIV + MEASURED]** |
| does the *reduction's* window `{1..w}` have to be consecutive? | **[OPEN — the real gate on M8]** |
| novelty of §1–2 against the corpus | **[UNCHECKED]** |
