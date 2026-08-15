# THE PRIZE — ROUND 75: CORRECTION — R73/R74 mis-framed an attack-side ledger as the safety half
**2026-08-15.** Following R74's target with a measurement exposed an inconsistency of ~3900 bits,
and tracing it found the error. This round retracts what is wrong, keeps what is proved, and states
the resolution — which is clean and worth having on its own.

> **THE ERROR.** R73 §2 and R74 §3–§4 treated `m = k+q` as the prize's *operating point* and read
> `Λ_max = C(127,64) = 2^{123.17}` against the `2^{128}` budget as a **safety** statement with 4.83
> bits to spare. But
>
> > `δ = 1 − m/n = 0.496093750`, and the **Elias radius is `0.496078605`** — so
> > **`δ` sits `1.5×10⁻⁵` ABOVE the Elias radius.**
>
> At that radius the **annealed** list is already `2^{4039.5}`, over the budget by ~3900 bits.
> **`m = k+q` is an ATTACK point, not a safety point.** Indeed `1 − ρ − 1/256 = 0.49609375` is
> exactly R60's C.7[g]/GREM construction radius — the attack's own value.
>
> **What `C(127,64)` vs `2^{128}` actually asks** is whether an **explicit, structured** family can
> force the violation that the annealed count already guarantees. That is a **constructivity**
> question, and the 4.83-bit sliver is the margin by which the coset-aligned class *fails* to do it —
> which is precisely what `UMIN.NOGO.COSET.CLASS` says. **It was never a safety bound.**
>
> **RETRACTED:** R73 §2's reading of `C(127,64)` as `Λ_max`; R73 §5's "the safety half at the
> operating point ⟸ the mod-`p` transfer"; **R74 §3's hockey-stick ledger and §4's `M ≤ 27` target**,
> which additionally assumed uniform multiplicity 1 across seed sizes — contradicted below.
>
> **STANDS:** R74 §1 (the PTE bound is characteristic-free), R74 §2 (minimal seeds are unique per
> syndrome over `𝔽_p`), R73 §3 (block-freeness = fold survival). All three are self-contained.

---

## 1. The measurement that exposed it

Measuring the actual max multiplicity `M_j` of block-free seeds per syndrome, by seed size:

| `p` | `n` | `q=w` | `j` | `\|S\|` | #block-free | mean | **max `M_j`** |
|---|---|---|---|---|---|---|---|
| 97 | 16 | 2 | 0 | 2 | 120 | 1.000 | **1** |
| 97 | 16 | 2 | 1 | 6 | 7744 | 1.638 | 5 |
| 769 | 16 | 2 | 1 | 6 | 7744 | 1.000 | **1** |
| **97** | **32** | **2** | **1** | **6** | **903 168** | **95.99** | **160** |
| **193** | **32** | **2** | **1** | **6** | **903 168** | **24.25** | **64** |
| 257 | 16 | 4 | 0,1 | 4,12 | 1820, 1680 | 1.000 | **1** |

Two things. **`M_0 = 1` at every one of eight cells** — R74 §2's proof confirmed. And **`M_j` tracks
the annealed mean**: 96 → 160, 24 → 64, 1.0 → 1. **Multiplicity is driven by the mean, not by
structure** — which is what made R74 §4's "uniform multiplicity 1" assumption look wrong.

## 2. The audit, and the 3900-bit gap

The annealed multiplicity at seed size `|S| = q + d₀j` is `C(n,|S|)/p^w`:

| `j` | `\|S\|` | `log₂ M_j` (annealed) | `log₂` term | contribution |
|---|---|---|---|---|
| 0 | 4 096 | **−1 005 822** | 123.17 | 123.2 |
| 20 | 167 936 | −378 976 | 100.88 | 100.9 |
| 55 | 454 656 | −9 296 | 36.31 | 36.3 |
| **60** | **495 616** | **+1 822** | 19.55 | **1 841.9** |
| **63** | **520 192** | **+4 040** | 6.00 | **4 045.5** |

**The multiplicity crosses 1 at `j ≈ 55` and reaches `2^{4040}`.** So the ledger is dominated by the
*largest* seeds, not the smallest, and R74 §3's hockey-stick sum `C(128,64) = 2^{124.17}` — which
assumed multiplicity 1 everywhere — is short by **~3900 bits**, under either reading of `m`.

## 3. The resolution

The crossover is not an accident. For `m < k` every set of size `m` is interpolable and the
agreement-set/codeword correspondence is not a bijection; for `m ≥ k` each `M` gives at most one
codeword, and "interpolable" is exactly `m − k = q` syndrome conditions. So `Λ_max` at
`m = k+q` is `#{M : |M| = m, syndrome = 0}`, whose annealed value is

> `C(n, k+q)/p^q = 2^{4039.5}`.

That is enormous **because the radius is above Elias** — `0.49609375 > 0.49607861`. Everything is
consistent once the point is placed correctly: **at `m = k+q` the list is exponentially large by
counting alone; the only question there is whether an explicit family realises it.** The
`4.83`-bit sliver is the coset class's shortfall in that constructivity question.

**The safety half is untouched and is where it always was**: at `δ ≤` Elias, gated exactly as R67 §3
recorded.

## 4. What survives, restated cleanly

**R74 §1 — the PTE bound is characteristic-free.** `|A| = |B| = a ≤ w`, `p_r(A) = p_r(B)` for
`r ≤ w`, `char > w` ⟹ `A = B`. Newton, one line, no lifting. Verified: zero collisions for every
`a ≤ w` at four cells, first nonzero always at `a = w+1`. **This is classical PTE and it is correct.**

**R74 §2 — minimal seeds are unique per syndrome over `𝔽_p`.** A block-free seed of size `≤ w` is
determined by its syndrome. Verified `M_0 = 1` at 8/8 cells. **Correct, and it does not depend on the
framing.** What is *not* correct is R74's claim about what that buys.

**R73 §3 — block-freeness is fold survival.** `fold^j(S)` = the full `μ_{2^j}`-cosets in `S`
(2400/2400), so block-free ⟺ `τ(S) < log₂d₀`. **A definitional identity, unaffected.**

## 5. The lesson, and it is the arc's recurring one

R59 §8, R60 §4 and now R75 are the same failure: **composing corpus formulas whose definitions I
could only read from one-line ledger entries.** `MILE.SEED.SANDWICH`'s `m`, its syndrome, and the
scope of its `Λ_max` are not recoverable from the ledger text, and two corpus claims give different
values for `m` (`k+q` and `k−q`). I built two rounds on that reading without checking it against an
independent quantity.

**The check that caught it costs one line: compare the radius to the Elias radius.** Any ledger
whose radius sits above Elias is an attack-side ledger, and its numbers cannot be safety bounds. That
test should be run before any future composition.

## 6. Status

| result | status |
|---|---|
| the PTE bound is characteristic-free (R74 §1) | **stands, proved** |
| minimal seeds unique per syndrome over `𝔽_p` (R74 §2) | **stands, proved + verified 8/8** |
| block-freeness = fold survival (R73 §3) | **stands, verified 2400/2400** |
| `Λ_max = C(127,64)`, safety with 4.83 bits (R73 §2) | **RETRACTED** — attack-side, and `δ >` Elias |
| the hockey-stick ledger and `M ≤ 27` (R74 §3–§4) | **RETRACTED** — multiplicity is not 1 at large `j` |
| "the open half is one theorem's mod-`p` transfer" (R73 §5) | **RETRACTED** as stated |

**The prize is not proved**, and the safety half stands exactly where R67 left it.
