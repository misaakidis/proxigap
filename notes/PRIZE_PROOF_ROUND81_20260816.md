# THE PRIZE — ROUND 81: the rounding gap, mapped
**2026-08-16.** A parallel sweep of 226 cells (4 workers, ~35 min) over the open residue of R-C′ —
the rounding gap `w+2 ≤ s ≤ d₀−1` (R66). Every hit re-verified directly against the band condition.

> **THE MAP.** The gap is populated at **exactly 2 of 226 cells**, and both sit at the smallest
> admissible prime:
>
> | `n` | `p` | `w` | `s` | `d₀` | solutions | **orbits** | cosets | non-coset | orbit 1st moment | obs/pred |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 256 | 257 | 4 | 6 | 8 | 256 | **1** | 0 | **256** | 0.3501 | 2.86 |
> | 128 | 257 | 4 | 7 | 8 | 128 | **1** | 0 | **128** | 0.2000 | 5.00 |
>
> **One rotation orbit each.** The first cell is R50's witness, now shown to be the *only* orbit
> there; the second is new (`s = 7`, the far end of the gap at `w = 4`).
>
> **THE TRANSITION IS SHARP AND THE ORBIT FIRST MOMENT LOCATES IT.** Across all 226 cells, the
> largest first moment with **no** solution is `0.011`; the smallest with a solution is `0.20`.
> Where solutions exist the law `n^{s−1}/(s!p^w)` predicts `0.35` and `0.20` orbits against `1`
> observed — **within 3–5×**, and on the right side of 1 in both directions everywhere else.
>
> **AND THERE IS A CEILING THAT IS NOT AN ARTEFACT.** The domain forces `p ≥ n+1`, so the first
> moment is capped at its value at `p_min`. Of eleven `(n,w,s)` families swept, that cap exceeds
> `0.02` for only the two populated ones. **The gap is empty by counting almost everywhere, and
> that is structural.**

---

## 1. What was swept

Eleven `(n,w,s)` families in the gap, each swept densely in `p` from the smallest prime `≡ 1 mod n`
upward until the orbit first moment had fallen ~9 orders — so each family traces the whole
transition. Exhaustive meet-in-the-middle; **every hit re-verified against `p_r(S) = 0`, `r = 1..w`,
directly.**

| `(n,w,s)` | cells | max 1st moment | cells with solutions | largest 1st moment with **no** solution |
|---|---|---|---|---|
| (32,4,6) | 23 | 0.00053 | 0 | 0.00053 |
| (32,4,7) | 30 | 0.0024 | 0 | 0.0024 |
| (64,4,6) | 25 | 0.0011 | 0 | 0.0011 |
| (64,4,7) | 30 | 0.0098 | 0 | 0.0098 |
| (128,4,6) | 29 | 0.0109 | 0 | **0.0109** |
| **(128,4,7)** | 30 | **0.200** | **1** | 0.0052 |
| **(256,4,6)** | 26 | **0.350** | **1** | 0.0044 |
| (32,5,7), (64,5,7), (128,5,7), (512,4,6) | 53 | ≤ 0.00078 | 0 | — |

## 2. The ceiling, and why the gap is nearly empty

`ℒ = μ_n ⊂ 𝔽_p^×` forces `n ∣ p−1`, hence **`p ≥ n+1`**. So

> `orbit first moment = n^{s−1}/(s!·p^w) ≤ n^{s−1}/(s!·(n+1)^w)`,

and since the gap requires `s ≤ d₀−1 ≤ 2w−1`, the exponent of `n` in the numerator is at most
`2w−2` against `w` in the denominator — the ratio only becomes order 1 for large `n` **and** `p` at
its floor. Swept: the cap exceeds `0.02` at exactly two of eleven families.

> **This is not a limitation of the search. It is a property of the object**: a smooth domain cannot
> be small relative to its field, so the counting measure of the rounding gap is tiny except in a
> narrow corner. And the corner is exactly where R50's witness lives.

## 3. What the solutions are

| `n` | `p` | `w` | `s` | point groups | `τ` histogram | `τ≥1` among solutions | `τ≥1` among random `s`-sets |
|---|---|---|---|---|---|---|---|
| 256 | 257 | 4 | 6 | `{1: 256}` | `{0: 256}` | **0.00** | 0.0585 |
| 128 | 257 | 4 | 7 | `{1: 128}` | `{0: 128}` | **0.00** | 0.1573 |

Both orbits are **non-coset, trivial point group, `τ = 0`** — sporadic in every sense the programme
has defined, and consistent with R58 §4 (accidental, not symmetry-forced) and with R65 §4's identity
`τ ≥ 1 ⟺ nontrivial point group`.

**But the sample size is 2, not 384.** All 256 sets at the first cell are one rotation orbit, and
rotation preserves both the point group and `τ`. So the point-group and `τ` columns are **one
independent observation per cell**, and the apparent "anti-enrichment" against the random baselines
(`0.00` vs `0.059` and `0.157`) is not significant. Recorded so it is not later read as a signal.

## 4. What this settles, and what it does not

**Settles.**
- **R50's witness is the unique orbit at its cell** — the `(256,257,4,6)` gap contains exactly one
  rotation class, not a family.
- **A second witness exists**, at `(128,257,4,7)`: the gap is populated at both ends (`s = w+2` and
  `s = d₀−1`), not only at the trinomial end R48 reduced.
- **The orbit first moment (R58 §3) survives its first real test across a transition**: it is within
  3–5× where solutions exist, and every cell below `0.011` is empty. R58 tested five cells at one
  side; this tests 226 across the crossing.

**Does not settle.** Nothing about deployed parameters. The whole swept region has `p ≥ 97` and
`n ≤ 512`, and the prize sits at `n = 2^20`, `p ≈ 2^255`, where the same first moment reads
`2^{−975103}`. **The measurement confirms the law in the only regime where it can be checked, and
`MILE.NO.COUNTING` still forbids the inference from law to fixed instance.**

## 5. Harness notes

Three defects were caught in my own sweep before it was trusted, and are recorded because two of them
would have silently produced a *wrong* map:

1. **The int64 syndrome key capped `w·log₂p ≤ 62`**, silently excluding almost every `w ≥ 8` cell
   (at `w = 8`, only `p ≤ 215` survived). Replaced by a structured-view lexicographic sort — no
   packing, no bound.
2. **The prime window was mis-centred.** Targeting the crossover `p* = (n^{s−1}/s!)^{1/w}` fails
   because `p*` is *below* the smallest admissible prime for most families (`p* = 14.7` at
   `(32,4,6)`, against `p_min = 97`). Replaced by a dense sweep upward from `p_min`.
3. **A first grid of 187 cells was almost entirely uninformative** — only one had a first moment
   above `0.01`. That run was not wasted: it produced §2's ceiling, which is what retargeted the
   sweep.

Every reported hit is re-verified directly against the band condition, so no result rests on the
meet-in-the-middle being correct.

## 6. Fences

226 of 252 cells; the outstanding 26 are the `(512,4,6)` family, whose first moments are all
`≤ 1.4×10⁻⁵` and which therefore cannot change §1 or §3 — they are reported when they land, but the
map is not conditional on them. §2's ceiling argument uses `d₀ ≤ 2w`, proved in R57. §3's sample size
is **two**, and the point-group/`τ` columns must not be quoted as `384` observations. §4's "unique
orbit" is unique *within the swept `(n,p,w,s)` cell*, not across `p`. The orbit first moment is a
heuristic whose two predecessors were refuted (R50, R51); this round tests it, and passing 226 cells
is evidence, not proof. **The prize is not proved.**
