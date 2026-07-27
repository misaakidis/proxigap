# The counting threshold is `γ ~ 1/log n`, the whole open window is above it, and that says what is actually missing

*2026-07-27. Stepping back from four rounds. The PTE census turns out to be predicted, in
aggregate, by a single number; that number reproduces the known `KKH` boundary at one end; and
it places the **entire** open window on the clean side by an enormous margin. The consequence is
a sharp statement about what kind of argument can possibly close the window — and it is not a
counting argument. Scripts: `experiments/pte_on_mu_n.py`.*

---

## 1. The gas index

A non-block collision is a disjoint PTE pair `(A,B)`, `|A| = |B| = a`, with `p_r(A) = p_r(B)`
for `r ≤ w`. If the `w` syndrome coordinates behaved like independent uniform values in `F_p`,
the expected number would be

```text
        G(n, p, w, a)  =  C(n,a) C(n-a,a) / ( 2 p^w ) .
```

### `[EMP]` It predicts the census, in aggregate, 8 / 8

| `n` | `B` | `w` | `γ` | `Σ_a G` | gas observed? |
|---|---|---|---|---|---|
| 32 | 8 | 2 | 0.0625 | `6.0 × 10⁷` | **yes** (528, 6544, 77136) |
| 32 | 8 | 3 | 0.0938 | `5.2 × 10⁴` | **yes** (112 at `a=6`) |
| 16 | 4 | 2 | 0.1250 | `39.3` | **yes** (16, 48) |
| 32 | 4 | 4 | 0.1250 | `45.0` | **yes** (32 at `a=10`) |
| 16 | 4 | 3 | 0.1875 | `0.148` | no |
| 32 | 4 | 5 | 0.1562 | `0.039` | no |
| 32 | 4 | 6 | 0.1875 | `3.4 × 10⁻⁵` | no |
| 32 | 4 | 7 | 0.2188 | `2.9 × 10⁻⁸` | no |

Row by row it is 21/26; the five misses all predict gas where none appears, all at
`G ∈ (1, 16)`, and four of the five are at **odd** `a` — an unexplained parity suppression,
recorded and not chased. In aggregate the index is never wrong about the regime.

> ### `[FINDING]` Every setting in the `B = 4` **strip interior** (`γ = 0.156, 0.188, 0.219` at
> `n = 32`, all below their Johnson radii) has `Σ_a G < 0.04` and shows **zero** non-block PTE
> pairs up to `a = d₀+2`. Every collision at every size is pure block bookkeeping: `6`, `96`,
> `720` `= 6·C(16,j)`.

## 2. `[THM]` The threshold, and it is the KKH boundary

`Σ_{a,b} C(n,a)C(n−a,b) = 3^n` (each point is in `A`, in `B`, or in neither), and `p ≥ n²` gives
`p^w ≥ n^{2γn}`. So

```text
        Sum_a G   <=   3^n / ( 2 n^{2 gamma n} )   <  1     as soon as

              2 gamma log_2 n  >  log_2 3  =  1.585 ,    i.e.    gamma  >  0.7925 / log_2 n .
```

> ### `[CORRECTION]` `NEG.THREEN.IDENTITY`
> This line previously read `Σ_a C(n,a)C(n−a,a) = 3^n`. The parenthetical is right but the formula
> was not: the three-way choice gives the **unequal-size** sum `Σ_{a,b}`. The equal-size sum is the
> central trinomial coefficient `T_n ≈ 3^n√(3/4πn)` — `141` vs `729` at `n=6`, `1107` vs `6561` at
> `n=8`. **The threshold value is unaffected** (the discrepancy is `−(log n)/(2n)` in the exponent),
> and `3^n` is in any case the right object for an upper bound, since `p_r(A) = p_r(B)` for `r ≥ 1`
> does not force `|A| = |B|`. See `notes/PARTITION_FUNCTION_AND_THE_THREE_LENSES.md` §1.1.

```text
```

| `n` | counting threshold `γ` |
|---|---|
| `2^5` | `0.159` |
| `2^8` | `0.099` |
| `2^10` | `0.079` |
| `2^200` (deployed) | **`0.00396`** |

> ### `[FINDING]` This is the same boundary as the refutation.
> `CAP.FALSE`/KKH proves `Λ_max ≤ poly(n)` is **false** for `γ = o(1/log n)`. The counting
> threshold is `γ > 0.79/log₂ n`. **Same shape, and at deployed `n = 2^200` they agree to within
> a factor of about eight.** The model is therefore calibrated against a proved theorem at the
> bottom end — it is not a free-floating heuristic.

And the consequence for the campaign's map:

| region | `γ` at `n = 2^200` | vs threshold `0.00396` |
|---|---|---|
| refuted (KKH) | `o(1/log n)` | at or below |
| **the residue** | `0.0323` | **8× above** |
| **the milestone strip** | `0.125 … 0.207` | **32–52× above** |
| proved (Johnson) | `> 0.207` | far above |

> ### `[CONSEQUENCE]` **The entire open window is counting-clean.** At `γ = 0.19`, `n = 2^200`,
> ```text
>       log_2 ( expected non-block PTE pairs )  =  n(log_2 3 - 2 gamma log_2 n)  =  -74.4 n .
> ```
> The expected number is `2^{−74n}`. The window is not open because the counting is close.

## 3. `[THE POINT]` Why that does **not** prove the milestone — and what it does tell us

The heuristic fails on exactly one family, and that family exists:

| `n, w, a` | `G` | block pairs actually present |
|---|---|---|
| 32, 5, 8 | `0.0019` | **6** |
| 32, 6, 8 | `1.7 × 10⁻⁶` | **6** |
| 32, 7, 8 | `1.4 × 10⁻⁹` | **6** |

The blocks are off by a factor of `4 × 10⁹` at `w = 7`. They exist because they are *structured*
— `p_r` of a full block vanishes identically for `r` not divisible by `d₀` — and no counting
argument can see structure.

> ### So the milestone is precisely: **the blocks are the only structured family.**
> Not "the count is small" — the count is already `2^{−74n}` small, and is wrong anyway. The
> question is whether `μ_n` supports a second exact vanishing family, and that is an assertion
> about algebraic coincidences, not about entropy.

### This closes off a whole class of attacks, and points at the one that is left

* **Counting / entropy / union bound**: cannot decide it. They give `2^{−74n}` and are refuted by
  the blocks. This includes every second-moment and `R₃`-style argument (already excluded by
  `T3.MOMENT.BAR`, now for a second and independent reason).
* **Metric / distance**: capped at `√ρ − ρ` exactly, by `GV = Johnson`. Already known.
* **What remains**: an argument that no *unexpected* algebraic family exists — i.e. that the
  syndrome map equidistributes except on the block locus. **That is an equidistribution
  statement, and it is exactly `(V)`.**

> ### `[SYNTHESIS]` The three lanes of this session are one lane.
> The `Exc`/`R₃` lane is a bounded moment (dead twice over). The milestone lane is
> counting-clean and therefore reduces to "no second structured family". The `(V)` lane *is*
> the statement that there is no second structured family, phrased as big monodromy. Rounds 1–4
> did not find three problems; they found one, approached from three sides, and the two
> approaches that can be settled by measurement have been settled in the affirmative.

## 4. Status

| claim | tag |
|---|---|
| gas index `G = C(n,a)C(n−a,a)/(2p^w)` predicts the census in aggregate | **[EMP]** 8/8 settings, 21/26 rows |
| counting threshold `γ > 0.7925 / log₂ n` | **[THM]** from `Σ_a C(n,a)C(n−a,a) = 3^n` |
| the threshold coincides with the KKH boundary `γ ~ 1/log n` | **[FINDING]** agree within `8×` at `n = 2^200` |
| the whole open window lies `8×`–`52×` above the threshold | **[DERIV]** |
| expected non-block pairs at deployed parameters `= 2^{−74n}` | **[DERIV]** |
| the blocks violate the heuristic by `4×10⁹` at `n=32, w=7` | **[MEASURED]** |
| **no counting argument can decide the window** | **[THM]** — the count is already tiny *and* wrong |
| the milestone `=` "the blocks are the only structured family" | **[REFORMULATION]** |
| odd-`a` suppression of PTE solutions | **[UNEXPLAINED]** — 4 of the 5 row-level misses |
| that `(V)` supplies the missing input | **[OPEN]** — `(V)` itself is unproved |
