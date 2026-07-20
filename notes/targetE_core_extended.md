# Extending the irreducible core to `s=128`: the bound holds, the wording doesn't

*2026-07-20. `targetE_irreducible_core.md` reduces Target E to
`max_p excess(p,s) ≤ C·s³`, on the strength of `max_p excess/s³ = 0.14, 0.14,
0.28` at `s = 16, 32, 64` — "bounded (`≤ ~0.3`), with no decay and no growth".
Three points, with the last one double the first two, and the `s=64` value itself
a 4× upward correction of an earlier undersampled figure. So: extend it, and test
whether the max is stable.*

---

## 1. Calibration `[MEASURED]`

Reproducing the note's own rows first, since a claim about a maximum depends
entirely on which primes were enumerated. Band `[0.5, 8]s²`, exhaustive, no
striding:

| `s` | 16 | 32 | 64 |
|---|---|---|---|
| `#p` (note) | 32 | 56 | 102 |
| `#p` (here) | **32** | **56** | **102** |
| `max exc/s³` (note) | 0.14 | 0.14 | 0.28 |
| `max exc/s³` (here) | **0.141** | **0.141** | **0.281** |

Exact match, so this is the same object and the same band.

## 2. `s = 128` `[MEASURED]` — the bound holds

| `s` | 16 | 32 | 64 | **128** |
|---|---|---|---|---|
| `max_p exc/s³` | 0.141 | 0.141 | 0.281 | **0.086** |
| argmax `p` | 337 | 577 | 7937 | 65537 |

`0.086 < 0.28`: **the `≤ ~0.3` bound survives** the extension. This is the fourth
point the note did not have, and it does not break the claim.

(`prize_quantifiers_over_p_s.md` has `0.033` and `0.020` at `s = 128, 256` — those
are undersampled, as the `s=64` correction already showed; the properly enumerated
`s=128` value is `0.086`, not `0.033`. `s=256` remains un-remeasured.)

## 3. The max is band-stable `[MEASURED]` — this is the real support

A maximum over an arbitrary window is worth nothing if widening the window keeps
finding worse primes. It does not:

| `s` | `[0.5,2]s²` | `[0.5,8]s²` | `[0.5,16]s²` | `[0.5,32]s²` |
|---|---|---|---|---|
| 64 | 0.281 (22 p) | 0.281 (102 p) | 0.281 (199 p) | **0.281 (368 p)** |
| 128 | 0.033 (40 p) | 0.086 (174 p) | **0.086 (339 p)** | — |

At `s=64` the max is unmoved from 22 primes to **368**. At `s=128` it rises once
(`[0.5,2] → [0.5,8]`, catching `p=65537` at `p/s² = 4.00`) and then saturates
through 339 primes. **This is stronger evidence for boundedness than the original
three points were**, and it was not in the note.

## 4. But "no decay and no growth" is over-read `[CORRECTION]`

The four values are `0.141, 0.141, 0.281, 0.086`. That is not a plateau — it is
flat, then a spike, then a drop to below the start. Each maximum is attained at a
*single* prime (`p = 7937` at `s=64`; `p = 65537` at `s=128`), so these are
extreme-value statistics on 100–350 samples, not a trend.

> What is supported: **`max_p exc/s³ ≤ 0.3` at every `s` measured**, robustly.
> What is not: "no decay and no growth". Four spike-driven points do not
> establish the shape of the envelope, only its height so far.

The distinction matters because the note's argument needs only the bound — the
`≍`-form — and the bound is the part that holds up. Nothing downstream depends on
the envelope being flat.

## 5. Route (B) — a 2-adic invariant — `[REFUTED]` as stated

`463c9e0` names as unexplored: *"a 2-adic invariant separating good primes
(excess=0) from bad"*. The two argmax primes are suggestive —
`7937 − 1 = 2⁸·31` and `65537 − 1 = 2¹⁶`, both with `v₂(p−1) > log₂ s`. Testing
`v₂(p−1)` as the separator, over the full `[0.5,8]s²` band:

| `s` | `v₂(p−1)` classes and `max exc/s³` |
|---|---|
| 32 | `5`: 0.070 · `6`: **0.141** · `7`: 0.070 · `8`: **0.000** · `9`: **0.000** |
| 64 | `6`: 0.062 · `7`: 0.070 · `8`: **0.281** · `9`: 0.035 · `10`: **0.000** · `11`: **0.000** |
| 128 | `7`: 0.040 · `8`: 0.033 · `9`: 0.022 · `10`: 0.033 · `16`: **0.086** |

**Not a separator.** The largest `v₂` classes give excess *zero* at `s=32` (`v₂ =
8, 9`) and `s=64` (`v₂ = 10, 11`), which is the opposite of the hypothesis. The
fraction with `excess > 0` is roughly flat in `v₂` (`s=128`: `0.35, 0.30, 0.36,
0.19, 0.20, 0.33`). The apparent pattern in the two argmax primes is a
single-prime coincidence — at `s=128`, `v₂ = 16` contains exactly one prime.

## 6. Not established

- `s = 256`. The old undersampled table has `0.020`; it has not been redone, and
  the `s=64` history says undersampled values there are not to be trusted.
- That the bound is `0.3` rather than, say, `0.5`. Four values with one at `0.281`
  do not pin a constant; they show it has not exceeded `0.3` in ~700 primes.
- Any *other* 2-adic invariant. §5 refutes `v₂(p−1)` specifically, not route (B).
- Why `p = 7937` is bad at `s = 64`. It is the same prime that produced the
  worst `K` in `tower_induction_lemma.md` §11 — a recurring bad prime across two
  unrelated statistics, which is a fact I can report and cannot explain.
