# CONTEXT — the `w = 2` sporadic sector: what is established

Standing reference for the `w = 2` face (`syndrome = (p_1, p_2)`, `d_0 = 4`). Everything here
is established data with its status marked. **BIT-GAIN ON `harith`: ZERO** — nothing below
bounds `Λ_max`, `Exc` or `N_sp`.

**Placement first, because it governs how everything else may be used.** All of it sits at
`w = 2` with `m` fixed, hence `γ = w/n = O(1/n)` and `ρ = (m−w)/n = O(1/n)` — the origin of
the `(ρ, γ)` plane. The open window is `ρ = Θ(1)`, `γ = Θ(1)`, and
`degree_capacity_dichotomy.md:118–121` records the two domains as **disjoint**. `TARGET.N8`'s
only ledger edge is *implies `GAP.MUNIFORM` **under** "the j=2 rung generalises in j"* — that
under-clause carries the load.

---

## 1. The coordinate dictionary `[EXACT]`

```
γ = w/n = (1−δ) − ρ = capacity − δ        ρ = k/n = (m−w)/n        m/n = ρ + γ = 1 − δ
```

* `m` is the **agreement size**, `m = (1−δ)n` (`dictionary_m_w_delta_rho.md:16`), and the
  locator correspondence proves `agr(R_M, f_z) = |M| = m` exactly
  (`locator_correspondence.md:41–59`).
* `w = m − k` (`dictionary_m_w_delta_rho.md:9`, `core_object.md:11–17`).
* **`γ` contains no `m`.** `MILE.DUALITY` gives `Λ_max(m,w) = Λ_max(n−m,w)`, i.e.
  `(ρ,γ) ↦ (1−ρ−2γ, γ)` — `m` reflects, `γ` is fixed.
* **Fixed `m` caps `γ`:** `k ≥ 1` forces `w ≤ m−1`, so `γ ≤ (m−1)/n`. Constant `γ` requires
  `w = Θ(n)` hence `m = Θ(n)`.

## 2. A sporadic solution IS a nonzero short lattice vector `[THM]`

For `S ⊆ ℤ/32`, with `r ∈ ℤ/16` and `s ∈ ℤ/8`:

```
a_r = [r∈S] + [r+16∈S] ∈ {0,1,2}      (antipodal SUM)
c_r = [r∈S] − [r+16∈S] ∈ {−1,0,1}     (antipodal DIFFERENCE)
b_s = a_s − a_{s+8}     ∈ {−2..2}
```

Since `Φ_32 = X^16+1` gives `ζ^{16+r} = −ζ^r`, and `η = ζ²` has order 16 with `Φ_16 = Y^8+1`:

```
p_1 = Σ_j ζ^j    = Σ_{r<16} c_r ζ^r      ← depends ONLY on c
p_2 = Σ_j ζ^{2j} = Σ_{s<8}  b_s η^s      ← depends ONLY on b
```

with `a_r ≡ c_r (mod 2)`, `|c_r| ≤ a_r`, `|S| = Σ a_r`. Each condition is **one linear
condition mod `p`**, so

```
Λ_1 = {c ∈ ℤ^16 : Σ c_r ζ^r ≡ 0}      index p, covolume p
Λ_2 = {b ∈ ℤ^8  : Σ b_s η^s ≡ 0}      index p, covolume p
```

**Characteristic-zero vanishing is exactly the zero vector** (`p_1 = 0` over ℚ ⟺ `c = 0`;
`p_2 = 0` ⟺ `b = 0`). Hence **sporadic = a nonzero short vector in a lattice of covolume `p`.**
At general `n = 2^v` the dimensions are `φ(n) = 2^{v−1}` and `φ(n/2) = 2^{v−2}`.

Two types, both observed: `b = 0` (`p_2` vanishes in char 0, only `p_1` a mod-`p` accident) and
`b ≠ 0` (both accidents).

## 3. The `z = 0` fibre at `(n,m) = (32,8)` `[THM, enumerated]`

```
60  =  28  +  32
       ↑      ↑
    Λ_0 = C(n/4,2), the unions of two μ_4-cosets, exactly the char-0 vanishing 8-subsets
                    SPORADIC: exactly ONE free dilation orbit, size 32, trivial stabiliser
```

* Dilation by `ζ^t` is **index translation mod n**, so orbits are combinatorial.
* `Λ_0 = 28` splits into **four** orbits, sizes `4, 8, 8, 8`. Total sup = **five orbits**.
* `G3` (`general_crystal_theorems_G1-G4.md:271–328`) proves the full symmetry group of the
  fibre structure is **exactly** the dilation group of order `n`, and states that orbit-events
  are the correct statistical unit.
* **Membership is `p`-dependent, the count is not.** Representatives
  `(0,1,5,6,13,24,25,30)` at `p = 1153` and `(0,1,9,19,22,24,27,30)` at `p = 1217` — the two
  32-element families are **disjoint**.
* Block-free `c = 0` count, two independent routes agreeing:
  `C(16,4) − [8·C(14,2) − C(8,2)] = 1820 − 700 = 1120`, and the exhaustive census gives 280
  subsets containing index 0 → 35 classes → `35 × 32 = 1120`.

## 4. `N_sp` at `m = 8`, complete windows `[MEASURED]`

| `n` | `Λ_0` | result |
|---|---|---|
| 16 | 6 | `N_sp = 0` at **all 15** primes — the sector is empty |
| 32 | 28 | `N_sp = 1` at **8** primes (1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001), `0` at the other 15; mean 0.348 |

* Identity: `max_z N_8(z) = Λ_0 + n·N_sp`, with the sup at `z = 0` verified at `n = 16, 32`.
* Annealed expectation `E[N_sp] = C(n,m)/(n p²)`; window mean **0.0822** against measured
  **0.348** — a 4.2× excess, **unexplained**.
* Thirteen congruence and power-residue tests (`p mod 64/128/256`, `v_2(p−1)`, `p mod 3/5/7`,
  whether 2 is a quadratic/fourth/eighth power, `ord(2) mod 32`, window position) **all fail
  to separate** the 8 from the 15.
* Of the corpus's censused exceptional family `{1217, 1249, 2113, 2273, 2657}` (a `w = 4`
  census), three have `N_sp = 1` here and two do not.

## 5. Annealed accuracy `[MEASURED]`

**One two-term law fits every moment.** `M_m = D_m + (n^{2m} − D_m)/p²`, with `D_m` the exact
diagonal by partition type. Measured `M_m/(D_m + annealed)` at `n = 32`, `m = 2..8`:
`0.9996, 0.9957, 0.9980, 1.0207, 1.0417, 1.0289, 1.0130` — **within 4% at every `m`.**

**`Σ_z N_m(z)²` against `C(n,m) + C(n,m)²/p²`:** within **8%** at every `m` from 3 to 8.

**`m = 8` over complete windows:**

| `n` | primes | all subsets (median / max) | block-free (median / max) |
|---|---|---|---|
| 16 | 15 | 1.0671 / 1.2008 | **1.0006** / 1.0934 |
| 32 | 23 | 1.0726 / 1.6783 | 1.0494 / 1.5787 |
| 64 | 49 | 1.0016 / 1.1443 | 1.0013 / 1.1410 |

Worst-case sequence `1.09 → 1.58 → 1.14` (block-free): **peaks at `n = 32`, does not grow.**

## 6. The capacity line `[EXACT identification]`

The crossing `C(n,m) = p²` is simultaneously:

* **one object per syndrome cell** (average fibre size 1);
* **`A = 1`** in R13's annealed criterion;
* **`F = 0`** in R13's Boltzmann form, tagged `[EXACT]` at `DEEP.md:1613–1633` —
  `p^{−q} = e^{−βE}` with `E = q`, `β = log p`, `T = 1/log p`; `Ω = e^S` with
  `S = log[C(n,t)C(n−t,t)]`; `A = e^{S−βE}`; and `A < 1 ⟺ F := E − TS > 0`.

`p_cross = √C(n,m)` lands **below** the window at `n = 16` (113), **inside** it at `n = 32`
(3243 in `[1024,4096]`), **above** it at `n = 64` (66529) — and the worst annealed ratios track
that placement exactly. Since `p_cross ≈ n⁴/√(8!)` exceeds `4n²` for `n > 28.3`, **`n = 32` is
the unique exposed size and the fit improves with `n`.**

## 7. `Q_4`, the block-direction surface energy `[THM + MEASURED]`

```
Q_4(S) = Σ over μ_4-cosets of k_B(4 − k_B),      k(4−k) = 0, 3, 4, 3, 0  for k = 0..4
```

Zero for **empty or full** cosets, maximal at half-filling — **full blocks are free**, which is
why they are the extremal fibre. Tracked by the bivariate generating function whose block factor
is `e_0 + e_1 T y³ + e_2 T² y⁴ + e_3 T³ y³ + e_4 T⁴`.

Annealed ratio by stratum, `n = 32`, `p = 1153`, `m = 8`:

```
Q_4:    0     6     8    10    12    14    16    18    20    22    24
Ω:     28  5376  6048 96768 179200 483840 1811040 2623488 3870720 1376256 65536
ratio: 28.0  5.98  7.11  4.31  2.08  1.46  1.24  1.26  1.08  1.05  1.12
1/T:  .876  .059 1.386  .308  .497  .660  .185  .195  −.517 −1.522  --
```

* `Ω` sums to `C(32,8) = 10518300` exactly.
* **The excess is carried by low surface energy** and is localised: `Q_4 ≤ 10` is 1.03% of
  configurations and carries every large ratio.
* **Entropy maximum at `Q_4 = 20`**, so `1/T = 0` there — positive `T` below, **negative `T`
  above**. Same bounded-spectrum structure the corpus banks for `Q_2`
  (`T(B) = n/ln((n/2−B)/B)`, infinite at `B = n/4`, negative beyond).
* **The ratio tracks temperature, not energy**: 28.0 at the ground state, 1.047 near the
  entropy maximum, back up to 1.123 in the negative-temperature region. Annealed is exact at
  infinite temperature and degrades at both extremes — block-like order at the bottom,
  **transversal** order at the top (`d = 1` forces one element per coset, `4^8 = 65536`
  configurations = exactly the `Q_4 = 24` stratum, ratio 1.1233).
* **`Q_2` is the fold defect.** `DEEP.md:7055` banks `Q(c) = (n/2)Σ_x(c(x) − c(x+n/2))²` with
  surface tension `n/2`; that is `univ/Completeness.lean`'s `l2Sq_defect_eq_odd_energy`,
  `2‖f‖² − ‖Tf‖² = Σ|f(y) − f(−y)|²`. **The fold's information loss is a surface energy.**
* `Q_d = 0 ⟺` invariance under `μ_d`, so the tensions form a tower matching the level tower,
  and **`dark ⊆ zero-tension` strictly**.

## 8. Filtering: block-freeness is essentially optimal `[MEASURED]`

At `n = 32`, `p = 1153`, `m = 8` (exact `max_z` by inverse 2D FFT per threshold):

```
filter        count      frac     max_z  max_{z≠0}   rho
ALL        10518300  1.00000      60.0       33.0    7.58
Q_4 ≥ 6    10518272  1.00000      33.0       33.0    4.17
Q_4 ≥ 12   10410080  0.98971      32.0       25.0    4.09
BLOCK-FREE 10354528  0.98443      32.0       25.0    4.11
```

* **No threshold gets `max_z` below 32**, because the floor is the sporadic `z=0` fibre, which
  has generic surface energy.
* The cheapest filter is the best: deleting `2.7×10⁻⁶` of the population (the 28 blocks) drops
  `max_z` from 60 to 33; everything after is marginal.
* `TARGET.N8`'s sup is at `z = 0` even after block removal (32 there against 25 at `z ≠ 0`),
  whereas C1 takes `max` over `z ≠ 0` — **two different suprema**, separated by C1's exclusion.
* Curiosity: at `n = 16`, `Q_4 ≥ 16` is exactly "two elements from each of the four cosets",
  `6⁴ = 1296` configurations, with **`max_z = 1`** — perfectly equidistributed.

## 9. The short-vector count is a complete exponential sum `[EXACT]`

```
#{b ∈ {−2..2}^8 : Σ b_s η^s ≡ 0 mod p}  =  (1/p) Σ_t ∏_{s<8} D_5(t η^s),
D_5(x) = sin(5πx/p)/sin(πx/p)
```

verified against direct enumeration at all 23 window primes, error `≤ 8.5×10⁻¹²`. The `t = 0`
term is the Gaussian `5^8/p`.

* **The counts are Gaussian, and dimension controls the fluctuation.** Ratio to main term across
  23 primes: `Λ_1` (dim 16, box `{−1,0,1}^16`) runs **0.974–1.005**; `Λ_2` (dim 8, box
  `{−2..2}^8`) runs **0.830–1.329**. Same covolume, half the dimension, an order of magnitude
  worse concentration — **`p_2` is the binding condition, and the binding factor is dimension.**
* **Minkowski forces nothing:** box volume `4^8 = 65536` against `2^8 p = 256p`, so a nonzero
  point is guaranteed only for `p ≤ 256` while the window starts at 1024. Existence is a genuine
  question, consistent with `N_sp = 0` at fifteen of twenty-three primes.
* **The deviation is carried by a few percent of `t`.** Grouping `t` by how many of its eight
  orbit points fall in `|rep| ≤ p/10`: at `p = 1153` bands 3–4 hold 22% of `t` and carry
  **90.1%** of `Σ|prod|`; at `p = 4001` band 4 alone holds 6% and carries **77.7%**;
  `corr(band, log|prod|) = 0.6244, 0.6417`. The orbit itself is **equidistributed** (mean band
  1.597, 1.600 against the random rate 1.6).
* So *bounding* rather than *estimating* the count reduces to: **how many `t` can have at least
  `k` of their eight orbit points in a band of width `p/5`?** — the distribution of a
  multiplicative subgroup in short intervals.

**Two corpus items already carry the pieces**, unconnected to `N_sp` or `TARGET.N8`:
`rs-list-decoding-smooth-domains-notes.md:239` has this lattice family (dimension 16, targets in
`{−2..2}`) used for **LLL search**; `lit_verify_A536_deep_research.md:232` has the **counting**
literature — *"random rank-`j` lattices / kernels in `𝔽_p^n` … the number of solutions in a box
of side `≍ p^{j/n}` (the Minkowski scale)"*.

## 10. The `ℓ²` side — the moment ladder `[THM + MEASURED]`

`M_k := (1/p²) Σ_{u,v} |S(u,v)|^{2k}`, `S(u,v) = Σ_{x∈μ_n} e_p(ux + vx²)`.

* `M_1 = n` (Parseval). **`M_2 = 2n² − n` exactly and `p`-independently — proved**: two power
  sums determine a 2-multiset (Newton), so the count is `2(n²−n) + n`. Verified at nine `(n,p)`.
* **`D_3`'s leading term is `6n³ = 3!·n³`, the complex-Gaussian sixth moment**, so
  `Exc = R_3 − D_3` is exactly the **local-CLT residual** and Conj:SA says `S(u,v)` is Gaussian
  at the sixth moment to within a constant of the main term.
* **`k = 3` is the first moment at which the syndrome map fails to be injective on multisets** —
  two equations cannot pin a 3-multiset — and `Exc` counts exactly that failure. That is why
  Conj:SA is `m = 3`.
* **Hölder is a transport theorem in `m`.** `log M_k` is convex, so
  `M_3 ≤ M_2^{(K−3)/(K−2)} M_K^{1/(K−2)}`, and with `M_2` exact the `n`-exponent is
  `(3K−6)/(K−2) = 3` **exactly for every `K`**. Usable **only at `K = 4`**: the Gaussian law
  holds only up to the crossover `n^m/m! ≈ p²`, since the annealed term `n^{2K−4}` beats
  `K!n^K` for `K > 4`. Measured `M_m/(m!n^m)` at `n = 32`:
  `0.984, 0.954, 0.941, 1.086, 1.990, 6.014, 21.427` for `m = 2..8`.
* **The `√π` is measured on the exponential-sum side.** `mean|S|/√n` divided by `√π/2` gives
  `1.003655, 1.002391, 1.001528, 1.000582` at `n = 8, 16, 32, 64` — monotone to 1, the Rayleigh
  constant. `DEEP` independently reads the 4.83-bit sliver as a `√π`.
* **The object is Mansfield–Mudgal's `J_s`** — *A Quadratic Vinogradov Mean Value Theorem in
  Finite Fields*, arXiv:2310.02950, *Q. J. Math.* **75**:3 (2024) 1007–1029. Their generic order
  `|A|^{2s−3}` is the **interval** count (an interval's first equation has `~n^{2s−1}` integer
  solutions with no mod-`p` wrapping); a **random** set gives `n^{2s}/p²`. **`μ_n` measures at
  the random value**, so the claim needed is "no additive structure", not "beats random".
* `|Γ| ~ √p`: Kowalski (arXiv:2401.04756) records that character decomposition makes each piece
  a Gauss sum of modulus **exactly `√p`**, so crude Weil is non-trivial only for `|H| ≫ √p` —
  our `n ~ √p` sits at that threshold, matching `DEEP`'s birthday diagnosis and
  `THE_RESIDUE`'s "completed Weil vacuous" from a third direction.
* **`GAP.SA.TO.C1` (banked four times):** `Exc` is an `ℓ²` functional, `Λ_max` is `ℓ^∞`. The
  `ℓ²→ℓ^∞` step costs a union bound over `~p²` fibres, i.e. a factor `≥ log p` — *"exactly the
  one factor `log n` that is the entire residual"*.

## 11. C1's inequality and the cone measure `[EXACT]`

`STATUS_convolution_residual_inequality.md` §3, for `4 | m`, `m ≤ n/2`, `p` in-phase, every
`z ≠ 0`:

```
Σ_{j≥1} N_{4j}(z) · C(N−j−1, K−j)  ≤  C(N,K) = Λ_0 ,     N = n/4, K = m/4
```

with `N_{4j}(z)` counted on **block-free** sets. Dividing by `Λ_0` gives
`Σ_j N_{4j}(z)·f_j ≤ 1` with the **shape factor**

```
f_j = C(N−j−1, K−j)/C(N,K) = (N−K)·(K)_j/(N)_{j+1}   (falling factorials)
    ≈ (1−x)·x^j   for large N at fixed fill fraction x = m/n
```

**and `Σ_{j=1}^{K} f_j = m/n` exactly** — verified to 10 decimals at `(n,m) = (32,8), (32,16),
(64,8), (64,32), (256,64)`. So `f_j/x` is a probability measure on shells (a geometric **cone
measure**) and C1 reads `E_π[N_{4j}(z)] ≤ n/m`, which is where the `(n/4−m/4+1)/(m/4)` bound
comes from.

The mean of `W(z) := Σ_j N_{4j}(z) C(N−j−1,K−j)` is dominated by its `j = K` term, whose mean is
`C(n,m)/p²`, so the mean condition is `C(n,m)/p² ≲ C(n/4,m/4)`, i.e.
**`p ≳ p_min := √(C(n,m)/C(n/4,m/4))`** — a free-energy positivity condition. At `n = 2^20`,
`m = 8`: `p_min = 2^{54.9}`, comfortably inside the challenge's `p < 2^256`.

## 12. What Λ_max would be, if the sporadic count were bounded `[arithmetic]`

At fixed `m` and `p ≥ n²`, using `max_z N_m = Λ_0 + n·N_sp`:

| | value | status |
|---|---|---|
| `Λ_0 = C(n/4, m/4)` | `~ n^{m/4}` | exact, char-0, `p`-independent |
| `n·N_sp ≈ C(n,m)/p²` | `≤ n^{m−4}` | annealed |

At `n = 2^20`, `log_2 Λ_0` is `18.0, 35.0, 51.4, 67.4, 83.1` at `m = 4, 8, 12, 16, 20` — degree
`m/4` — but **262,135 bits at `m = n/2`**, so the block term alone is exponential once `m` grows
with `n`.

**And the crossover explains why `m = 4` is the closed rung:** at `p = 2^40`, `log_2 Λ_0` against
`log_2(C(n,m)/p²)` is `18.0` vs `−4.6` at `m = 4`, then `35.0` vs `64.7` at `m = 8`. **At `m = 4`
the annealed sporadic count is below one configuration**, so `Λ_max = Λ_0` exactly and no
counting is needed. From `m = 8` up the sporadic term dominates.

---

## Machinery worth reusing

* **`S(·,v)` is a length-`p` DFT** of `f_v(x) = e_p(vx²)·1_{μ_n}(x)`, so all `p` values of `u`
  come from one FFT — `p² log p` instead of `p² n`, ~30×, which is what makes `n = 64` reachable.
* **`Σ_z N_m(z)²` needs no enumeration:** `N̂_m(u,v)` is the elementary symmetric polynomial
  `e_m` of the phases `φ_x = e_p(ux+vx²)`, built from `∏_x (1 + Tφ_x)`; Parseval then gives the
  sum. Cost `n·m·p²` with no subsets.
* **Block-free = truncate each block's factor at degree 3**, since
  `∏_{x∈B}(1+Tφ_x) = 1 + e_1T + e_2T² + e_3T³ + e_4T⁴` and deleting the full-block term deletes
  exactly the `T⁴` coefficient. Replaces inclusion–exclusion everywhere.
* **`Q_4` is a second variable on the same product:** block factor
  `e_0 + e_1Ty³ + e_2T²y⁴ + e_3T³y³ + e_4T⁴`, and the `y`-polynomial is the density of states.
* **Full histograms by one inverse 2D FFT** of the `e_m` grid, giving exact `max_z`.
* **The `z = 0` fibre by meet-in-the-middle** on the index set: hash every subset of the lower
  half by `(size, p_1, p_2)`, look up the complement — `2·2^{n/2}` evaluations, no `C(n,m)`.
* **Norms in `ℤ[ζ_32]` exactly**: `Φ_32 = X^16+1` makes reduction a sign flip, so multiplication
  by `f(ζ)` is a 16×16 integer matrix and the norm is its determinant (Bareiss).
* **Resultants are translation-invariant** (`N(ζ) = ζ^{256} = 1`), so no canonicalisation is
  needed when censusing translation classes.

## Open, in order of value

1. **Bound the short-vector count** — now a named problem (multiplicative subgroup in short
   intervals, at the Minkowski scale), with the literature already verified in
   `lit_verify_A536_deep_research.md:232` and unconnected to this target.
2. **The 4.2× excess** of bad primes over the annealed rate at `n = 32` — unexplained, and the
   same shape as the annealed-ratio excesses.
3. **Resolve the tension**: the corpus places `γ = 2/n` inside a strip where
   `Λ_max ≤ poly(n)` is recorded FALSE, while direct measurement at `(n = 2^20, m = 8, w = 2)`
   gives `Λ_0 + n·N_sp = O(n^4)`, polynomial. Both cannot describe the same quantity at the same
   parameters.
4. **`m`-uniformity** — the binding difficulty by the corpus's own statement, and the axis
   nothing here touches.
