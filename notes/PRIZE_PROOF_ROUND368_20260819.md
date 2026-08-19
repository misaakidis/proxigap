# THE PRIZE — ROUND 368 (the deciding data point, and a reconciliation): **`n = 32` lands — the small-`p` background is exactly as predicted (`480` against `471`), which *validates* R365's closed form; the middle pencil's family excess keeps growing (`7.90×`); but the T4-relevant quantity, `\max_j|Φ(ℱ_j)|` against the crystal, stays inside `+0.61` bits at all six orders** — **(368-A)** at `n = 32`, prize shape (`s_0 = 18, k = 16, m = 14`, rate exactly `1/2`), `p ≈ 10^6`: the `j=1` family reads `11920` where char-`0` says `\binom{16}{7} = 11440`, an excess of **`480` against a predicted small-`p` background of `\binom{32}{14}/p = 471`** — so the contamination is understood to `2 \%`, R142's warning is reproduced a third time, and **the closed form `(3^{8}-1)/2 = 3280` is the true antipodal image** (measured `3424`, i.e. `3280` + background); **(368-B)** the middle pencil at `n = 32` gives family `723280` and image `15768` with grain `4` exactly as R364-C predicts — but the family is **`7.90×` its reflection prediction `\tfrac n4\binom{n/2}{m/2} = 91520`**, continuing `1.13, 1.75, 2.69, 4.98, 5.23, 7.90` at `n = 12,…,32`: **the sporadic species named in R364-G are the growing term, and they have not stopped**; **(368-C)** consequently the two-power like-for-like gap is **not** flat: `-0.15` bits at `n = 16`, `+2.27` at `n = 32` (against the *true* antipodal image `3280`), so R364's hoped-for constant `1`-bit structural gap is **withdrawn**; **(368-D, the reconciliation)** but T4 does not care about that gap — it cares about `\max_{\rm pencils}\#\{\text{bad }γ\}` against `2^{127}`, and measured against the campaign's own crystal count that maximum is `-0.21, -0.49, -0.18, +0.61, +0.13, +0.46` bits at `n = 12,16,20,24,28,32` — **six orders inside `[-0.5, +0.61]`**, i.e. `\;\max_j|Φ(ℱ_j)| ≈ \binom{n/2}{m/2}\;`, which at the prize gives `2^{124.15\ldots124.76}` against `2^{127}` and **a margin of `2.2`–`2.85` bits**; **(368-E)** so the campaign's long-quoted `2.85` bits is, after all, the right order of magnitude for the MCA side — **but not for the reason it was believed**: the antipodal pencil's image is `2^{100.44}` (`26.6` bits of margin, R365-C), and it is the *middle* pencil, discovered only in R362, whose image climbs back up to the crystal. Two errors were cancelling

**2026-08-19.** The `n = 32` run launched in R364 completed; this round records it and reconciles
R362–R367. No new computation launched.

---

## 1. 368-A — `n = 32`, and why the numbers are trustworthy

```
n = 32   s0 = 18   k = 16  (rate 1/2)   m = |T| = 14   delta = 14/32   crystal C(16,7) = 11440
  j  w=j+1   g  grain |    |F_j|   orbF |  |image|  orbI  exact  0? |    D   bits vs crystal
  1      2   2     16 |    11920    730 |     3424   214   True  No  | 3.41       -1.74   antipodal
  7      8   8      4 |   723280  22960 |    15768  3942   True  No  | 5.82       +0.46   MIDDLE
```

The `j=1` family should be **exactly** the antipodal sets, `\binom{16}{7} = 11440` (R366-G proves
`e_1(T) = 0 \iff T = -T` in char `0` at two-power orders). It reads `11920`. The excess is `480`;
the predicted small-`p` background is `\binom{32}{14}/p = 471{,}435{,}600/10^6 ≈ 471`. **Agreement to
`2 \%`.** Two consequences:

1. The `n = 32` row is **contaminated** — it was run at `p ≈ 10^6` because `\binom{32}{14} = 471`M
   made a larger prime infeasible; R142's small-`p` inflation is reproduced for the third time
   (R361-B at `n=16`, R364 at smaller orders, here).
2. The contamination being *exactly* the heuristic **validates the char-`0` closed form**: the true
   antipodal image at `n = 32` is `\;(3^{8}-1)/2 = 3280\;` (R365-A), and `3424 - 3280 = 144` is
   background. Grain `16` is confirmed (`3280 = 205×16`, `3424 = 214×16`).

## 2. 368-B/C — the sporadic species have not stopped growing

| `n` | 12 | 16 | 20 | 24 | 28 | **32** |
|---|---|---|---|---|---|---|
| middle family | 51 | 392 | 2820 | 23640 | 110047 | **723280** |
| reflection prediction `\tfrac n4\binom{n/2}{m/2}` | 45 | 224 | 1050 | 4752 | 21021 | **91520** |
| **excess** | `1.13×` | `1.75×` | `2.69×` | `4.98×` | `5.23×` | **`7.90×`** |
| in bits | 0.18 | 0.81 | 1.43 | 2.32 | 2.39 | **2.98** |

R364-G named this as the live threat once the grain question closed; `n = 32` confirms it is live.
The two-power line, like for like against the **true** antipodal image:

> ### `n = 16`: `\;-0.15` bits.  `n = 32`: `\;\log_2(15768/3280) = +2.27` bits.

**R364's hoped-for constant `1`-bit structural gap is withdrawn.** What R364 *proved* stands
untouched: the grain at the middle is `4` at every order (confirmed again at `n = 32`), and the
`n/4` family gain is exactly its own discount. What has failed is the assumption that the family
sits at its reflection prediction.

## 3. 368-D — but T4 asks a different question, and that one is stable

T4 bounds `\max_{\rm pencils}\#\{\text{bad }γ\}` against `ε^*|𝔽| = 2^{127}`. Measured against the
campaign's own crystal count `\binom{n/2}{m/2}` — the number the ledger has always used —
the maximum over **all** rung-2 monomial pencils is:

| `n` | 12 | 16 | 20 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|
| `\arg\max_j` | 1 | 1 | 4 (mid) | 5 (mid) | 6 (mid) | 7 (mid) |
| `\max_j|Φ(ℱ_j)|` | 13 | 40 | 185 | 1209 | 3281 | 15768 |
| crystal | 15 | 56 | 210 | 792 | 3003 | 11440 |
| **bits over crystal** | `-0.21` | `-0.49` | `-0.18` | `+0.61` | `+0.13` | `+0.46` |

> ### Six orders, spread `[-0.49, +0.61]`, no trend. The empirical law is `\;\max_j\#\{\text{bad }γ\} ≈ \binom{n/2}{m/2}\;` — the crystal count, which is precisely what the campaign has priced T4 against since R111. At `n = 256` that reads `2^{124.15}` to `2^{124.76}`, against `2^{127}`: **a margin of `2.24`–`2.85` bits.**

Note that the two growing quantities cancel in this ratio: the middle family grows *above* the
reflection prediction by `2.98` bits at `n = 32`, and its own grain discount plus fibre degeneracy
(`g\!\cdot\!D = 8×5.82 = 46.6`) absorbs it. That cancellation is *measured*, not explained — it is the
next thing to understand.

## 4. 368-E — the reconciliation of R362 → R368

```
delta* = 126/256, n = 256, k = 128, allowance eps*|F| = 2^127

  LIST side       max fibre of the address map      C(128,65)   = 2^124.15   margin  2.85 bits
  MCA, antipodal  number of fibres (R365-A, exact)  (3^64-1)/2  = 2^100.44   margin 26.60 bits
  MCA, middle     empirical: back up to the crystal ~2^124.15..124.76        margin  2.24-2.85
  MCA = T4        max over pencils                  the middle one           margin ~2.2 bits
```

So the campaign's `2.85` bits was numerically right for the MCA side and **wrong in its reason**:
it was read off the *family* (equivalently, off the list side's max fibre), while the antipodal
pencil — the object it was attributed to — is `24` bits smaller. What restores the number is the
middle-`e` pencil, which nobody knew about before R362. Two errors were cancelling, and both are
now named:

* **R365-A** (proved): antipodal MCA `= (3^{n/4}-1)/2`, far below the crystal.
* **R362/R368** (measured): the middle pencil climbs back to the crystal, at six orders.

## 5. Status

```
368-A  n = 32 landed; contamination 480 vs predicted 471 -- understood, and it VALIDATES the
       closed form (true antipodal image 3280 = (3^8-1)/2, grain 16 confirmed).
368-B  middle family excess 1.13x .. 7.90x, still growing: the sporadic (non-cell-closed)
       species of R366-G are the live term.
368-C  two-power like-for-like gap -0.15 (n=16) -> +2.27 (n=32).  R364's constant-1-bit
       structural gap WITHDRAWN.  R364-C's grain theorem stands (grain 4 confirmed at n=32).
368-D  max over all rung-2 monomial pencils vs the crystal: -0.21,-0.49,-0.18,+0.61,+0.13,
       +0.46 bits at n = 12..32.  Empirical law: max #bad gamma ~ crystal => margin 2.2-2.85
       bits at the prize.
368-E  the campaign's 2.85 bits is right for MCA but for the wrong reason; the antipodal
       pencil is 26.6 bits safe and the MIDDLE pencil is what sits at the crystal.
OPEN   why max image ~ crystal (the cancellation is measured, not explained); the sporadic
       species count at n = 256; all-lines; char-p; and the standing T3/T5/(H)/O1/O2.
```

## Fences

The `n = 32` row was computed at `p ≈ 10^6` and is contaminated; every conclusion drawn from it
uses either the char-`0` corrected value (`3280`) or a quantity where the `0.07 \%` background is
immaterial (the middle family). It was **not** re-run at large `p` — `\binom{32}{14} = 471`M made
that infeasible in the time available — so the middle image `15768` carries an unquantified
background of at most `\sim471` values (`≤ 3 \%`, i.e. `≤ 0.04` bits). 368-D's "empirical law" is
six small orders with no proof and no mechanism; it is **not** a bound, and the two orders that
exceed the crystal (`n = 24, 32`) are the two where the sporadic excess is largest. The
extrapolation of either trend to `n = 256` is unjustified in both directions: the excess trend
alone would predict failure, the ratio trend alone would predict a `2.2`-bit pass, and nothing
here decides between them. All statements are for **monomial** pencils at rung 2.

**The prize is not proved.** The deciding computation decided less than hoped: it confirmed the
closed form, confirmed the grain theorem, killed the constant-gap hope, and left T4 exactly where
the ledger has always had it — at the crystal count, with two or three bits of room, for a reason
the campaign only now understands.
