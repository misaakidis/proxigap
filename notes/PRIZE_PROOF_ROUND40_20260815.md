# THE PRIZE, RIGOROUSLY — ROUND 40: the Johnson-window sweep closes, and the sporadic sector is exhausted
**2026-08-15.** Two registered jobs completed: the random sweep of radii between Johnson and
`n−k−1` (stopped at 56 cells), and R39 §5's stratified re-run of the six nulls.

> **Both close.**
> 1. **No radius in the Johnson window is special.** 56 cells, 0 errors, `n ∈ {8,…,32}`,
>    `σ ∈ {1,…,4}`, `q ∈ [41, 1249]`, position `x = σ/σ_J ∈ [0.17, 0.97]`. The capped five-term
>    model tracks the measured maximum `B` to **`0.97–1.556×` everywhere**, with mean ratio
>    `1.00–1.19` in every decile bin of `x`, every `σ`, and every `v₂(σ)`.
> 2. **The sporadic sector is exhausted.** Stratified by Shubnikov type, it is exactly three strata:
>    a white-noise majority that nulls on all six probes, and two structured minorities **both fully
>    explained by theorems already in hand** — `(1,2)` by R-Y, `(2,2)` by R-X.

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. The sweep: no special radius

The instrument sampled `(q,n,k,σ)` at random from the open window `σ ∈ [1, σ_J)`, ran the seeded
adversarial search exactly, and compared with the five-term model **capped at the trivial bound
`B ≤ q+1`**.

| slice | mean ratio | max |
|---|---|---|
| `x ∈ [0.1,0.2) … [0.9,1.0)` (9 bins) | 1.000, 1.000, 1.050, 1.035, 1.082, 1.115, 1.188, 1.134, 1.000 | 1.556 |
| `σ = 1, 2, 3, 4` | 0.983, 1.086, 1.133, 1.121 | 1.556 |
| `v₂(σ) = 0, 1, 2` | 1.052, 1.086, 1.121 | 1.556 |

**Nothing is an outlier.** The model is a *lower*-bound construction, so ratios slightly above 1 are
expected — the search finds a little more than the named mechanisms supply. The answer to the
question that launched the sweep is therefore negative and clean: **there is no distinguished radius
between Johnson and `n−k−1`.**

Two structural facts did come out of it.

- **`σ = 1` saturates the trivial cap.** `8/14` cells hit `B = q+1` exactly, the rest just below —
  Corollary `P-P3′` confirmed directly: at surplus 1 the rank-`≤1` condition on a `2×1` matrix is
  vacuous, so every agreement set witnesses a direction and `B` fills the projective line.
- **The model's misses cluster where the tower is poor.** Excluding `σ = 1`, the mean ratio by
  `gcd(n,k)` — which is exactly the set of levels the model's quotient term can use:

  | `gcd(n,k)` | 1 | 2 | 4 | 5 | 8 | 10 |
  |---|---|---|---|---|---|---|
  | cells | 6 | 19 | 8 | 5 | 1 | 2 |
  | mean ratio | **1.289** | 1.032 | 1.114 | 1.167 | 1.101 | 0.968 |

  The model under-predicts by `~29%` when `gcd(n,k) = 1` and by `~3%` when the tower has a level to
  use. Six cells is indicative, not established — but the direction is the expected one, and it
  matters for the prize because there `gcd(n,k) = gcd(2^{20}, 2^{19}) = 2^{19}`: **maximally rich, so
  the model is in its accurate regime at deployed parameters.** That is a modest piece of support for
  the season's corrected threshold table.

## 2. The six nulls, stratified — and the sector closes

R39 found that pooling hid a structured minority. Re-run with the sector split by Shubnikov type
`(|H|, |H'|)`:

| cell | stratum | `M` | `Φ_∞` | homo% | `τ` | `σ²(n/2)` | levels `‖g^{(ℓ)}‖²` |
|---|---|---|---|---|---|---|---|
| `(16,2,4)` | **(1,1)** | 1440 | 17.46 | 0.8 | 0.547 | 0.778 | 8.35, 8.64, 8.95, 8.76 |
| | **(1,2)** | 40 | 13.39 | **100.0** | 0.488 | 0.875 | **16.00, 0, 0, 0** |
| | **(2,2)** | 8 | 29.66 | 0.0 | **1.438** | **0.000** | **0, 24.00, 8.00, 16.00** |
| | crystal | 6 | **0.00** | 100.0 | 2.438 | 0.000 | 0, 0, 42.67, 42.67 |
| | random | 1200 | 16.87 | 2.4 | 0.550 | 0.788 | 8.62, 8.60, 8.04, 8.54 |
| `(32,2,4)` | **(1,1)** | 39008 | 16.02 | 0.1 | 0.653 | 0.859 | 8.30, 8.10, 8.45, 7.95, 8.72 |
| | **(1,2)** | 144 | 15.99 | **100.0** | 0.580 | 0.986 | **16.00, 0, 0, 0, 0** |
| | **(2,2)** | 48 | 23.39 | 0.0 | **1.719** | **0.000** | **0, 16.00, 18.67, 18.67, 16.00** |
| | random | 1200 | 16.71 | 0.2 | 0.634 | 0.882 | 8.25, 8.16, 8.53, 8.44, 7.67 |

### 2.1 The generic stratum `(1,1)` nulls on every probe

`Φ_∞` `17.46` vs random `16.87`; homometry `0.8%` vs `2.4%`; `τ` `0.547` vs `0.550`; `σ²(n/2)`
`0.778` vs `0.788`; level energies flat and equal. Four cells, six probes, no separation anywhere.
**The registered kill criterion is met for the majority — it is white noise.**

### 2.2 The `(1,2)` stratum is exactly Theorem R-Y, with two bonuses

Its level profile is `(16, 0, 0, 0)` — one layer line, as R-Y requires. Two further facts fall out,
both forced rather than measured:

- **100% homometric, in all three cells.** Antisymmetry means `F_{i+t₀} = −F_i`, i.e. **`B = A + t₀`**:
  the two components are *translates*, so their difference multisets coincide identically. This also
  explains the corpus's `0/62` homometry result — that family simply contained no antisymmetric
  member.
- **The bispectrum vanishes identically.** With all weight on level 0, a band-avoiding triangle needs
  `j, k, j+k` all odd, which is impossible. **A third-order selection rule**, free from R-Y.

### 2.3 The `(2,2)` stratum is Theorem R-X's depth-1 pullback

Level 0 is **exactly empty**, so `F̂(r) = 0` for every odd `r`, so `F_{i+n/2} = F_i`: the pair is a
**pullback of depth 1** — R32's Theorem R-X with `L = 1`, which is a crystal only if `2^L > w`, false
here. Two signatures follow and are measured exactly:

- `σ²(n/2) = 0.000` exactly, in all four cells: `A` is invariant under rotation by `n/2`, so every
  half-window contains exactly `a/2` points. **Perfect hyperuniformity at the half-window, forced.**
- `τ` elevated to `1.44–1.72` against random's `0.55–0.64` and crystal's `2.44–2.72` — the stratum
  sits *between* disorder and crystal, which is what a partial pullback is.

### 2.4 Verdict

> **The sporadic sector is exhausted.** It decomposes into exactly three Shubnikov strata; the
> majority (`96.7–99.5%`) is white noise on every probe built in Rounds 25–38; and both structured
> minorities are **consequences of the symmetry classification already proved** — `(1,2)` of Theorem
> R-Y, `(2,2)` of Theorem R-X. No probe is left that could find something the classification does
> not already predict.

This is the honest end of the probing programme. Combined with R38 §3's maximum-entropy argument —
the band carries `w·log₂p` bits and nothing else — and R37's `χ → 0` placement, the three lines of
reasoning agree: **there is no hidden structure in the sporadic sector to find, and the difficulty is
not concealed there.**

## 3. What this leaves

R36 §5's route table is unchanged, minus one row: probing the sporadic sector is now closed alongside
line decoding. What remains from LANDING's own list is **derandomising the random-domain capacity
results** (`[GG25]` Thm 4.15, `[ABF26]` open direction §7.6) and **list bounds for smooth domains**,
which `[BCHKS25]` Thm 1.9 names as the prerequisite for any MCA result beyond Johnson.

## 4. Fences

§1's ratios use the model **capped at `q+1`**; the uncapped form is meaningless at `σ = 1` and its
omission was the correction recorded in R31 §9.3. `maxB` is a bounded adversarial search, hence a
lower bound, so every ratio is a lower bound on the true one; the sweep's negative conclusion is
therefore "no cell where the search *beat* the model badly", not "no cell where the true maximum
does". The `gcd(n,k)` table has 6 cells in its leading row and is labelled indicative. §2's numbers
are exact computations over the **complete** sporadic population at one prime per cell, stratified
with no sampling except a 1200-cap on `(1,1)` at `(32,2,4)` and the random control. `(32,3,4)` has no
`(1,2)` stratum, so the antisymmetric row is measured in three cells, not four. The claims in §2.2
and §2.3 that the signatures are *forced* are proved in the text; the measurements confirm rather than
establish them. **The prize is not proved.**
