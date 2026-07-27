# The counting threshold survives the null correction — and it is **tight**, saturated by the blocks

*2026-07-27. `THE_COUNTING_THRESHOLD_AND_WHAT_IS_LEFT.md` derives `γ > 0.7925/log₂ n` from the
uniform-syndrome count `Σ_a C(n,a)C(n−a,a) = 3^n` against `2p^w`. That numerator is exactly the null
`NEG.PTE.UNIFORM.NULL` refutes, and `PTE.VANISHING.STRATUM` shows most solutions have some conditions
holding identically, so their true codimension is below `w`. At `n=32, w=4` the codim-3 term already
beats the generic one by `2×` at `p=1153` and `4.4×` at `p=2689`, and the gap widens with `p`. So the
threshold had to be recomputed. It comes out **unchanged**, for a reason that is a one-paragraph
theorem rather than a computation. Script:* `experiments/counting_threshold_stratified.py`.

---

## 1. The stratified restatement

Write `F(X) = Σ_i δ_i X^i` with `δ = 1_A − 1_B` ternary. For `n = 2^v`,

```text
   f_r ≡ 0  identically in Z[ζ_n]    ⟺    Φ_{n / 2^{v₂(r)}}  divides  F ,
```

so **one** divisibility frees **every** `r` at the same 2-adic level `e = v₂(r)` at once. For a set
`S` of levels put

```text
   Φ_S = ∏_{e∈S} Φ_{n/2^e} ,      D = deg Φ_S = n·frac_S ,      frac_S = Σ_{e∈S} 2^{−(e+1)} ,
   N_S = #{ ternary δ : Φ_S | F } ,     c_S = #{r ≤ w : v₂(r) ∈ S} = w·frac_S + O(1) .
```

The stratum's own counting threshold solves `N_S = p^{w − c_S}`, i.e. with `p ≥ n²` and `w = γn`

> `γ_S  =  log N_S / ( 2 n (1 − frac_S) log n )`,   against   `γ_gen = log 3 / (2 log n)`.

A stratum raises the barrier iff `γ_S > γ_gen`, i.e. iff `N_S > 3^{n(1−frac_S)}`.

## 2. `[THM]` It never does — and the extremal case is the block family

> **Theorem.** `N_S ≤ 3^{n(1 − frac_S)}`, with **equality exactly when `S = {0,1,…,j}` is a prefix**.

*Proof.* `Φ_S` divides `X^n − 1` and has constant term `±1`, so `Φ_S | F` with `deg F < n` means
`F = Φ_S·g` for a unique `g` with `deg g < n − D`. Recover `g` by long division **from the bottom**:
`g_0` is determined by `F_0`, then `g_1` by `F_1` and `g_0`, and so on. At each of the `n − D` steps
the only freedom is the value of one coefficient of `F`, which is ternary — three choices. Hence
`N_S ≤ 3^{n−D}`.

For a prefix `S = {0,…,j}`, `Φ_S = (X^n − 1)/(X^m − 1) = 1 + X^m + ⋯ + X^{n−m}` with `m = n/2^{j+1}`.
Its shifts have **disjoint supports**, so `F = Φ_S·g` is ternary iff `g` is, giving exactly
`3^m = 3^{n−D}`. `∎`

> ### `[COROLLARY]` `γ_S ≤ γ_gen` for every stratum, with equality exactly at the prefixes.
> The factor `(1 − frac_S)` **cancels exactly** between the entropy the stratum gives up and the
> conditions it buys. The corpus's `γ > 0.7925/log₂ n` is therefore unchanged by the null correction.

And it is now known **tight**: the bound is saturated, and the saturating family is
`Φ_S = (X^n−1)/(X^m−1)`, i.e. `δ` constant on each residue class mod `m` — which is precisely
`PTE.COSET.FAMILY`, the block construction, seen from the counting side. The counting threshold and
the block family are the same object.

## 3. `[MEASURED]` Verification

Every multi-level row is computed two ways in the script itself — a DP over one block, and
exhaustive enumeration of all `3^s` labellings — with an assertion that they agree. `G_S` is the per-block count, `s = 2^{e_max+1}`, `K = Σ_{e∈S} 2^{e_max−e}` the
number of independent constraints in a block.

**Single levels** (`G_s > 3^{s−1} ⟺ P_s = G_s/3^s > 1/3`):

| `e` | `s` | `G_s` | `P_s` | vs `1/3` | `γ_e/γ_gen` |
|---|---|---|---|---|---|
| 0 | 2 | 3 | `1/3` **exactly** | `=` | **1.000000** |
| 1 | 4 | 19 | 0.234568 | `<` | 0.893381 |
| 2 | 8 | 1107 | 0.168724 | `<` | 0.911463 |
| 3 | 16 | 5196627 | 0.120721 | `<` | 0.938367 |
| 4 | 32 | 159114492071763 | 0.085868 | `<` | 0.960175 |
| 5 | 64 | — | 0.060896 | `<` | 0.975438 |
| 6 | 128 | — | 0.043124 | `<` | 0.985342 |
| 7 | 256 | — | 0.030515 | `<` | 0.991465 |

(`e = 7` is computed separately; the script stops at `e = 6` to keep its runtime under a minute.)

The single-level ratios rise toward `1` but never reach it; only `e=0` is exactly neutral.

**Multi-level** (all `S ⊆ {0,1,2}`, each cross-checked against brute force):

| `S` | `s` | `K` | `G_S` | `3^{s−K}` | `γ_S/γ_gen` |
|---|---|---|---|---|---|
| `{0}` | 2 | 1 | 3 | 3 | **1.000000** |
| `{0,1}` | 4 | 3 | 3 | 3 | **1.000000** |
| `{0,1,2}` | 8 | 7 | 3 | 3 | **1.000000** |
| `{1,2}` | 8 | 3 | 115 | 243 | 0.863805 |
| `{0,2}` | 8 | 5 | 19 | 27 | 0.893381 |
| `{1}` | 4 | 1 | 19 | 27 | 0.893381 |
| `{2}` | 8 | 1 | 1107 | 2187 | 0.911463 |

Exactly as the theorem predicts: `G_S ≤ 3^{s−K}` throughout, equality only at the prefixes
`{0}, {0,1}, {0,1,2}`, where `G_S = 3` — the three constant labellings of a block.

> ### `[NOTE]` A first version of the multi-level DP tracked one accumulator **per level** rather
> than per `(level, class)`. A block of size `2^{e_max+1}` contains `2^{e_max−e}` distinct level-`e`
> classes, each of which must vanish separately, so that version imposed a strictly weaker
> constraint and reported spurious ratios up to `4.32` — i.e. an apparent `4×` correction to a
> frontier claim. It was caught by cross-checking the DP against brute-force enumeration, which is
> now run on every row.

## 4. What this does to `MILE.GAS.INDEX`

The gas index `G = C(n,a)C(n−a,a)/(2p^w)` *is* the uniform null, so `NEG.PTE.UNIFORM.NULL` applies to
it directly: it is wrong per-cell, in both directions, and the ratio `observed/G` is not a
meaningful statistic at fixed `(n,w,a,p)`. What §2 shows is that the *aggregate* conclusion it was
used for — the `γ ~ 1/log n` threshold — is nevertheless correct, and correct for a reason the index
itself does not contain.

So the claim splits cleanly:

| | status |
|---|---|
| `Σ_a G` predicts the regime, `8/8` settings | **stands**, and now has a proof rather than a fit |
| the threshold `γ > 0.7925/log₂ n` | **stands**, and is **tight** with extremizer identified |
| `G` predicts individual rows (`21/26`) | **sharpened** to `22/22` on `G ≥ n`, §5 |
| the five row misses, four at odd `a`, as "parity suppression" | **refuted** — they are the `G < n` rows, §5 |

## 5. `[RESOLVED]` The odd-`a` anomaly is not about parity — it is about **resolution**

The corpus logs "odd-`a` suppression of PTE solutions" as `[UNEXPLAINED]`, from four of five row-level
misses landing at odd `a`. Before looking, note what the derivations here do **not** predict:

* the coset family occupies sizes that are multiples of a divisor `d | n` with `d > w` — for
  `n = 2^v` those are powers of two, hence even — **but the census excludes coset pairs**, so this
  gives no parity prediction for the quantity actually measured;
* the near-coset construction `A = C ⊔ S`, `B = C′ ⊔ S′` matches iff `(S,S′)` is itself a PTE pair,
  which by rigidity needs `|S| ≥ w+1`; that reaches every size `≥ d + w + 1` **of either parity**.

So the null is: `observed/G` is parity-independent. And with only five misses, a `4/1` split has
probability `5/16 = 0.31` under a fair coin — it was never evidence on its own.

**Measured**, 50 rows across `n ∈ {16,32}`, `w ∈ {2,3}`, three primes each:

| | rows | zeros | `Σ G` | `Σ observed` | ratio |
|---|---|---|---|---|---|
| even `a` | 26 | 8 | 8 221 964 | 8 225 944 | **1.000** |
| odd `a` | 24 | 11 | 1 691 180 | 1 686 224 | **0.997** |

Parity does nothing. The real split is elsewhere — solutions come in **dilation orbits of size `n`**,
so the observable is quantized in units of `n`, and the index's resolution is `E[orbits] = G/n`:

| | rows | zeros | `Σ G` | `Σ observed` | ratio |
|---|---|---|---|---|---|
| `G ≥ n` (`E[orbits] ≥ 1`) | 22 | **0** | 9 913 028 | 9 911 936 | **1.000** |
| `G < n` (`E[orbits] < 1`) | 28 | 19 (8 even, 11 odd) | 116.3 | 232 | 1.995 |

> ### `[FINDING]` `GAS.INDEX.RESOLUTION`
> The gas index is **exact where it has resolution** — `ratio = 1.000` over 22 rows spanning `G` from
> `32` to `2.9×10⁶`, with **not one miss**. Every miss lies in `G < n`, where `E[orbits] < 1` and the
> modal outcome is `0` regardless of parity: the largest `G` with zero observed is `15.3`, giving
> `E[orbits] = 0.95` at `n=16`. The `8`-even/`11`-odd split of the zeros is balanced.
>
> The corpus's own diagnostic — *"all five misses at `G ∈ (1,16)`"* — was the right observation
> attached to the wrong variable. `G ∈ (1,16)` **is** `G < n`; the misses are a resolution limit, not
> a parity effect.

And the reason the misses *correlate* with odd `a` is mechanical, not arithmetic: `G` is smallest at
the extreme sizes, and the smallest admissible size is `a = w+1`, whose parity is **opposite** to
`w`'s. The corpus's settings run `w = 2,3,2,4,3,5,6,7` — mostly even — so their minimal-`G` cells are
mostly at odd `a`. Nothing about odd `a` suppresses anything.

This also strengthens the index rather than weakening it: `21/26` rows becomes **`22/22` rows where
the index is applicable**, with the applicability criterion `G ≥ n` derived rather than fitted.

| claim | tag |
|---|---|
| `N_S ≤ 3^{n(1−frac_S)}` for every stratum `S` | **[THM]** |
| equality iff `S` is a prefix `{0,…,j}` | **[THM]** |
| `γ_S ≤ γ_gen`; the counting threshold is unchanged by the null correction | **[THM]** |
| the threshold is **tight**, saturated by the coset/block family | **[THM]** |
| `G` as a per-cell predictor where `G ≥ n` | **[MEASURED]** ratio `1.000`, `22/22`, no misses |
| `G` as a per-cell predictor where `G < n` | **[FALSE]** — below the orbit-quantisation resolution |
| odd-`a` suppression | **[REFUTED]** — zeros split `8` even / `11` odd; every miss is a `G < n` row |
