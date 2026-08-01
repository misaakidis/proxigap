# CONTEXT — the `w = 2` sporadic sector: what is established

Standing reference for the `w = 2` face (syndrome `(p_1, p_2)`, `d_0 = 4`). Established data
only, each item status-marked. **BIT-GAIN ON `harith`: ZERO** — nothing below bounds
`Λ_max`, `Exc` or `N_sp`.

**Placement first, because it governs how everything else may be used.** All of it sits at
`w = 2` with `m` fixed, hence `γ = w/n = O(1/n)` and `ρ = (m−w)/n = O(1/n)` — the origin of
the `(ρ, γ)` plane. The open window is `ρ = Θ(1)`, `γ = Θ(1)`, and
`degree_capacity_dichotomy.md:118–121` records the two domains as **disjoint**. `TARGET.N8`'s
only ledger edge is *implies `GAP.MUNIFORM` **under** "the j=2 rung generalises in j"* — that
under-clause carries the load.

---

# PART A — the object

## A1. The coordinate dictionary `[EXACT]`

```
γ = w/n = (1−δ) − ρ = capacity − δ        ρ = k/n = (m−w)/n        m/n = ρ + γ = 1 − δ
```

* `m` is the **agreement size**, `m = (1−δ)n` (`dictionary_m_w_delta_rho.md:16`); the locator
  correspondence proves `agr(R_M, f_z) = |M| = m` exactly (`locator_correspondence.md:41–59`).
* `w = m − k` (`dictionary_m_w_delta_rho.md:9`, `core_object.md:11–17`).
* **`γ` contains no `m`.** `MILE.DUALITY`: `Λ_max(m,w) = Λ_max(n−m,w)`, i.e.
  `(ρ,γ) ↦ (1−ρ−2γ, γ)` — `m` reflects, `γ` is fixed.
* **Fixed `m` caps `γ`:** `k ≥ 1` forces `w ≤ m−1`, so `γ ≤ (m−1)/n`. Constant `γ` needs
  `w = Θ(n)` hence `m = Θ(n)`.

## A2. A sporadic solution IS a nonzero short lattice vector `[THM]`

For `S ⊆ ℤ/32`, with `r ∈ ℤ/16` and `s ∈ ℤ/8`:

```
a_r = [r∈S] + [r+16∈S] ∈ {0,1,2}      (antipodal SUM)
c_r = [r∈S] − [r+16∈S] ∈ {−1,0,1}     (antipodal DIFFERENCE)
b_s = a_s − a_{s+8}     ∈ {−2..2}
```

`Φ_32 = X^16+1` gives `ζ^{16+r} = −ζ^r`, and `η = ζ²` has order 16 with `Φ_16 = Y^8+1`, so

```
p_1 = Σ_j ζ^j    = Σ_{r<16} c_r ζ^r      ← depends ONLY on c
p_2 = Σ_j ζ^{2j} = Σ_{s<8}  b_s η^s      ← depends ONLY on b
```

with `a_r ≡ c_r (mod 2)`, `|c_r| ≤ a_r`, `|S| = Σ a_r`. Each is **one linear condition mod
`p`**, so `Λ_1 = {c ∈ ℤ^16 : Σ c_r ζ^r ≡ 0}` and `Λ_2 = {b ∈ ℤ^8 : Σ b_s η^s ≡ 0}` each have
index `p`. **Char-0 vanishing is exactly the zero vector.** Hence **sporadic = a nonzero short
vector in a lattice of covolume `p`.** At `n = 2^v` the dimensions are `2^{v−1}` and `2^{v−2}`.

## A3. They are IDEALS, not generic lattices `[THM]`

Under `ℤ^8 ≅ ℤ[η] = ℤ[ζ_16]`, `Λ_2` **is** the ideal `𝔭 = (p, η−u)`, a **degree-1 prime**
(`p ≡ 1 mod 32` splits completely). Likewise `Λ_1 = (p, ζ−z)` in `ℤ[ζ_32]`. Consequences:

* **The power basis of `ℤ[ζ_{2^k}]` is orthogonal under the Minkowski embedding**, so the
  coefficient `ℓ²`-norm is the geometric norm up to `φ(n)`, plain LLL **is** Minkowski
  reduction, and — combined with `c_r ∈ {−1,0,1}` making `Σc_r²` the number of broken
  antipodal pairs — **`Q_2 = n·‖c‖²`: the surface energy IS `n` times the squared lattice
  norm.** "Short vector" and "low surface energy" are the same statement.
* Multiplication by a root of unity preserves every archimedean absolute value, so **short
  vectors come in `μ_n`-orbits**. That is why the sporadic sector is one free orbit.
* `ℤ[ζ_16]` has class number 1, so `𝔭 = (π)` is principal.
* **Minkowski forces nothing:** box `[−2,2]^8` has volume `4^8 = 65536` against `2^8 p = 256p`,
  so a nonzero point is guaranteed only for `p ≤ 256`, while the window starts at 1024.
* **AM-GM floor:** `p ≤ |N(β)| ≤ (Σb_s²)^{d/2}` gives `Σ_s b_s² ≥ p^{2/d}`, hence
  `Q_2 ≥ n·p^{2/φ(n)}` — a *derived* minimum surface energy for a nucleus. Tight for rational
  integers. **Vacuous at the prize** (`p^{2/2^18} → 1`): the high-dimension wall, same as
  ideal-SVP.

## A4. The tree levels ARE the subgroup chain `[EXACT]`

The 2-adic ultrametric makes `ℤ/32` the boundary of a depth-5 binary tree whose level-`k` cells
are the residues mod `2^k`. So

```
level 3 (mod 8)  = the μ_4-cosets = THE BLOCKS
level 4 (mod 16) = THE ANTIPODAL PAIRS
```

`c_r` is one coordinate per level-4 node, so **`Q_2 = n·Σc_r²` literally counts unbalanced
level-4 nodes**, and `Q_4` is the level-3 imbalance. **The tension tower and the tree-level
imbalance profile are one object.**

---

# PART B — what is measured

## B1. The `z = 0` fibre at `(n,m) = (32,8)` `[THM, enumerated]`

```
60  =  28  +  32
       Λ_0 = C(n/4,2): unions of two μ_4-cosets = exactly the char-0 vanishing 8-subsets
             SPORADIC: exactly ONE free dilation orbit, size 32, trivial stabiliser
```

Dilation by `ζ^t` is **index translation mod n**. `Λ_0` splits into **four** orbits of sizes
`4,8,8,8`; total sup = **five orbits**. `G3` proves the full symmetry group of the fibre
structure is **exactly** the dilation group of order `n`, and that orbit-events are the correct
statistical unit. **Membership is `p`-dependent, the count is not**: representatives
`(0,1,5,6,13,24,25,30)` at `p=1153` and `(0,1,9,19,22,24,27,30)` at `p=1217` are **disjoint**
families. Block-free `c = 0` count, two agreeing routes: `C(16,4) − [8C(14,2) − C(8,2)] = 1120`,
and the census gives 280 subsets containing index 0 → 35 classes → `35×32 = 1120`.

## B2. `N_sp` at `m = 8`, complete windows `[MEASURED]`

| `n` | `Λ_0` | result |
|---|---|---|
| 16 | 6 | `N_sp = 0` at **all 15** primes — the sector is empty |
| 32 | 28 | `N_sp = 1` at **8** (1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001), `0` at 15 |

`max_z N_8(z) = Λ_0 + n·N_sp`, sup at `z=0` verified at `n = 16, 32`. Thirteen congruence and
power-residue tests **all fail to separate** the 8 from the 15.

## B3. Annealed accuracy `[MEASURED]`

**One two-term law fits every moment:** `M_m = D_m + (n^{2m} − D_m)/p²`. At `n = 32`,
`m = 2..8`: `0.9996, 0.9957, 0.9980, 1.0207, 1.0417, 1.0289, 1.0130` — within **4%** at every
`m`. `Σ_z N_m(z)²` against `C(n,m) + C(n,m)²/p²`: within **8%** at every `m` from 3 to 8.

| `n` | primes | all subsets (median / max) | block-free (median / max) |
|---|---|---|---|
| 16 | 15 | 1.0671 / 1.2008 | **1.0006** / 1.0934 |
| 32 | 23 | 1.0726 / 1.6783 | 1.0494 / 1.5787 |
| 64 | 49 | 1.0016 / 1.1443 | 1.0013 / 1.1410 |

Worst-case `1.09 → 1.58 → 1.14` (block-free): **peaks at `n = 32`, does not grow.**

## B4. The capacity line `[EXACT identification]`

`C(n,m) = p²` is simultaneously **one object per syndrome cell**, **`A = 1`** in R13's annealed
criterion, and **`F = 0`** in its Boltzmann form (`DEEP.md:1613–1633`, `[EXACT]`):
`p^{−q} = e^{−βE}` with `E = q`, `β = log p`, `T = 1/log p`; `Ω = e^S`; `A < 1 ⟺ F = E−TS > 0`.

`p_cross = √C(n,m)` is **below** the window at `n=16` (113), **inside** at `n=32` (3243),
**above** at `n=64` (66529) — and the worst annealed ratios track that exactly. Since
`p_cross ≈ n⁴/√(8!) > 4n²` for `n > 28.3`, **`n = 32` is the unique exposed size and the fit
improves with `n`.**

---

# PART C — the energy picture

## C1. `Q_4`, the block-direction surface energy `[THM + MEASURED]`

`Q_4(S) = Σ_{μ_4-cosets} k_B(4−k_B)`, with `k(4−k) = 0, 3, 4, 3, 0` — zero for **empty or
full** cosets, maximal at half-filling, so **full blocks are free**. Tracked by the bivariate
generating function with block factor `e_0 + e_1Ty³ + e_2T²y⁴ + e_3T³y³ + e_4T⁴`.

```
Q_4:    0     6     8    10    12    14    16    18    20    22    24
Ω:     28  5376  6048 96768 179200 483840 1811040 2623488 3870720 1376256 65536
ratio: 28.0  5.98  7.11  4.31  2.08  1.46  1.24  1.26  1.08  1.05  1.12
1/T:  .876  .059 1.386  .308  .497  .660  .185  .195  −.517 −1.522  --
```

`Ω` sums to `C(32,8)` exactly. The excess is carried by **low surface energy** and is localised
(`Q_4 ≤ 10` is 1.03% of configurations). **Entropy maximum at `Q_4 = 20`** so `1/T = 0` there —
positive `T` below, **negative `T` above**, the same bounded-spectrum structure banked for `Q_2`
(`T(B) = n/ln((n/2−B)/B)`). **The ratio tracks temperature, not energy**: 28.0 at the ground
state, 1.047 near the entropy maximum, **back up to 1.123** in the negative-temperature region.
Annealed is exact at infinite temperature and degrades at both extremes — block-like order at
the bottom, **transversal** order at the top (`d = 1` forces one element per coset, `4^8 = 65536`
configurations = exactly the `Q_4 = 24` stratum, ratio 1.1233).

`Q_2` is the **fold defect**: `DEEP.md:7055` banks `Q(c) = (n/2)Σ_x(c(x) − c(x+n/2))²` with
tension `n/2`, which is `univ/Completeness.lean`'s `l2Sq_defect_eq_odd_energy`. And
`Q_d = 0 ⟺` invariance under `μ_d`, so the tensions form a tower matching the level tower, with
**`dark ⊆ zero-tension` strictly**.

## C2. There is no nucleation barrier `[MEASURED]`

At `T = 1/log p` (`log p ≈ 7.05` at `p=1153`), `F(Q_4) = Q_4 − S/log p`:

```
Q_4:   0      6      8     10     12     20     24
F:  −0.47   4.78   6.77   8.37  10.28  17.85  22.43
```

**Monotone increasing — no critical nucleus, no barrier.** The blocks are the equilibrium ground
state; sporadics are Boltzmann-suppressed excitations. Barrierless nucleation is the
**perfect-wetting limit `f(θ) → 0`**, and that is mechanistically **why the annealed model is
accurate**: no barrier ⟹ no rare-event statistics ⟹ purely entropic counts. Barrier height,
critical radius, incubation time and the Zeldovich factor all transfer **nothing**.

## C3. Filtering: block-freeness is essentially optimal `[MEASURED]`

```
filter        count      frac     max_z  max_{z≠0}   rho
ALL        10518300  1.00000      60.0       33.0    7.58
Q_4 ≥ 6    10518272  1.00000      33.0       33.0    4.17
Q_4 ≥ 12   10410080  0.98971      32.0       25.0    4.09
BLOCK-FREE 10354528  0.98443      32.0       25.0    4.11
```

**No threshold gets `max_z` below 32** — the floor is the sporadic `z=0` fibre, which has generic
surface energy. The cheapest filter is the best: deleting `2.7×10⁻⁶` of the population drops
`max_z` from 60 to 33. `TARGET.N8`'s sup is at `z = 0` even after block removal (32 vs 25),
whereas C1 takes `max` over `z ≠ 0` — **two different suprema**. Curiosity: at `n = 16`,
`Q_4 ≥ 16` is exactly "two from each of the four cosets", `6⁴ = 1296` configurations, with
**`max_z = 1`** — perfectly equidistributed.

---

# PART D — the discriminator and the template

## D1. `λ_1(Λ_1)² ∈ {4,5}`, and the split is the outcome `[MEASURED]`

Computed exactly (meet-in-the-middle over `{−1,0,1}^16`; the box argument certifies globality
since any vector with `Σc² < 7` has all `|c_r| ≤ 1`), `λ_1(Λ_1)²` **takes only two values across
the whole window** — 4 at eleven primes, 5 at twelve — and:

```
λ_1² = 5   ⟹   N_sp = 0        12 of 12
N_sp > 0   ⟹   λ_1² = 4         8 of 8      (false positives 2273, 2593, 3137)
```

`P(all 8 hot among the 11) = C(11,8)/C(23,8) = 0.000337`. **In surface-energy terms the
invariant is the minimum interface cost: `Q_2 = 32·4 = 128` versus `160` — four broken
antipodal pairs versus five.** *If the cheapest available interface costs five broken pairs
rather than four, no nucleus forms.* The `Λ_2` criterion (`λ_1(Λ_2)` in the ramified prime,
4/4 at 1409, 2113, 2689, 4001) is **subsumed**: all four also have `λ_1(Λ_1)² = 4`. Parity is a
corollary — `Σc² ≡ Σc (mod 2)`, so `λ_1² = 4` **is** `λ_1 ∈ (1−ζ)`, the ramified prime.

**Archimedean skew does NOT separate**: slack `1.3129 ± 0.1274` vs `1.2305 ± 0.0959`,
log-profile skew `0.3025 ± 0.0937` vs `0.3323 ± 0.0742` (bad primes slightly *less* skewed),
`K2`/Gaussian `1.0434 ± 0.1614` vs `1.0560 ± 0.1067`. Every range overlaps. **The discriminating
form is arithmetic, not metric.**

## D2. The two-valuedness is Poisson `[MEASURED]`

Minimal vectors are **always free `μ_32`-orbits of size exactly 32** at all 23 primes (kissing
numbers 32/64/96/128 = 32 × orbit count). Expected orbits at squared length `L` is
`C(16,L)2^L/(32p)`:

```
L = 3 : 140/p  ∈ [0.035, 0.121]     L = 4 : 910/p ∈ [0.227, 0.789]     L = 5 : 4368/p ∈ [1.09, 3.79]
```

Observed: `L=3` **never**; `L=4` at 11/23 against 7.74 predicted (1.4 sd); `L=5` otherwise.
**Ordinary Poisson statistics on orbit counts, not structure.**

## D3. The annealed excess is entirely in the template group `[MEASURED]`

The annealed rate predicts **1.77** window primes with `N_sp > 0`; **eight** are observed.
Split by `λ_1²`:

```
λ_1² = 5  (12 primes):   expected 0.70    OBSERVED 0    ← annealed EXACT
λ_1² = 4  (11 primes):   expected 1.07    OBSERVED 8    ← 7.5× EXCESS
```

Under conditional independence *given `p`* the joint would be 0.73 and the hot-with-`L=5` count
1.04; observed 8 and 0. **So it is not a shared `p`-dependence.** This locates the 4.2× excess
that had been open for several rounds: **heterogeneous versus homogeneous nucleation** — a
length-4 minimal vector is a cheap interface template, and where one exists the sporadic rate
runs 7.5× random; where the cheapest interface costs five, the count is exactly random.

## D4. The nucleus IS the template `[MEASURED, exact at n=32]`

At all eight hot primes, the sporadic's antipodal-difference vector satisfies exactly one of:

```
c = ζ^a · λ_1              at 1249 (a=8), 2689 (a=10), 4001 (a=13)      Σc² = 4
c = ζ^a · (i−1) · λ_1      at 1153 (0), 1217 (3), 1409 (5), 2113 (1), 3457 (0)   Σc² = 8
```

No prime fails both; none admits another form. Since the sporadic sector is one free orbit, a
representative determines it entirely. **`i − 1 = ζ^8 − 1` has `|1−i|_σ = √2` at every place**,
so multiplication doubles the squared norm exactly (`4 → 8`) — which is why only these two
lengths occur. As ideals `(1−ζ^8) = (1−ζ)^8`, a power of **the ramified prime** — the same prime
whose parity discriminated hot from cold, reappearing as the multiplier that builds the nucleus.

> **The ultrametric fixes the ENERGY, not the POSITION.** Energy: `Q_2 = 128` or `256`, the two
> rungs differing by exactly the factor 2 that `(1−ζ)^8` contributes. Position: the free
> rotation `ζ^a`. And templates are **spread, not clustered** — supports occupy 3 or 4 of the 8
> blocks and both parities (profiles `[1,2,3,4,4]`, `[1,2,4,4,4]`, `[1,2,2,3,4]`). Low surface
> energy means **few unbalanced nodes**, not nodes gathered in one branch.

## D5. At `n = 64` the form survives — as the ground state only `[MEASURED]`

Analogue: dim 32, `i = ζ^16`, `(1−ζ^16) = (1−ζ)^16`, same exact `4 → 8` doubling.

```
p = 4289   λ² = 4   (i−1)·λ        →   64 sporadics  (one μ_64-orbit)
p = 4673   λ² = 4   (i−1)·λ        →   64
p = 4993   λ² = 4   λ              →   64
p = 4801   λ² = 4   BOTH forms     →  128            (two orbits)
p = 4481   λ² = 5   NO TEMPLATE    →    0
```

Four of four where a length-4 template exists, zero of one where it does not — **independently
reproducing the 4-vs-5 discriminator at a second `n`.** But the annealed expectation is **3.76
orbits** while the construction gives one or two, so **"every nucleus is a template multiple"
was an artifact of `n = 32` having at most one nucleus.** The general statement: **the template
is the ground-state nucleus**, with higher-energy nuclei alongside it as the count grows.

## D6. And none of it scales `[EXACT arithmetic]`

`E[N_sp] = C(n,m)/(n p²) ≈ n^{m−5}/m!` at `p ~ n²`, which **grows in `n` for every `m ≥ 6`.**
So the regime where `N_sp` can vanish — the only regime where a discriminator is testable —
shrinks to `m ≤ 5`, i.e. `m = 4`, already closed by the conic. At `n = 64` the mean is 3.76 at
`m = 8`; at the prize it is `≈ 2^44.7`. **At prize scale every prime is "bad", there is no
dichotomy to predict, and the question is the SIZE of `N_sp`, not its vanishing.**

*General caution: a dichotomy observed at `n = 32` may be an artifact of the annealed mean
sitting below one there. Before investing in a discriminator, check whether the event still
occurs at the parameters of interest.*

---

# PART E — external contact

## E1. FRI's odd part IS the surface variable `[EXACT]`

FRI folds by `f(x) = f_e(x²) + x·f_o(x²)`, keeping `f_e + βf_o`. With `y = x²` and the antipodal
pair `{x,−x} = {ζ^r, ζ^{r+n/2}}`:

```
f_e(η^r) = (f(ζ^r) + f(ζ^{r+n/2}))/2       = a_r / 2
f_o(η^r) = (f(ζ^r) − f(ζ^{r+n/2}))/(2ζ^r)  = c_r / (2ζ^r)
```

So `‖c‖² = 4‖f_o‖²` and **`Q_2 = 4n·‖f_o‖²` — the surface tension is the energy of FRI's odd
part**, the part the fold compresses into a single random combination. **A sporadic nucleus is
a configuration whose FRI odd part is a minimal vector of `Λ_1`.** Each FRI round descends one
level of the 2-adic tree; each consistency check reads one antipodal pair, i.e. one coordinate
of `c`. This makes `Q_2` **protocol-visible**. (The corpus already banks "FRI folding is
literally our fold", `FRI_TRANSFER.md:65`, and tracks `e_2` of the odd part,
`coset_Nt_geometry_primer.md:251`.) **Structural correspondence only — nothing here bears on
FRI's soundness error.**

## E2. The count is a complete exponential sum `[EXACT]`

```
#{b ∈ {−2..2}^8 : Σ b_s η^s ≡ 0 mod p}  =  (1/p) Σ_t ∏_{s<8} D_5(t η^s),
D_5(x) = sin(5πx/p)/sin(πx/p)
```

verified to `≤ 8.5×10⁻¹²` at all 23 primes; the `t = 0` term is the Gaussian `5^8/p`. **Counts
are Gaussian and dimension controls the fluctuation:** `Λ_1` (dim 16) ratio **0.974–1.005**;
`Λ_2` (dim 8) ratio **0.830–1.329**. Same covolume, half the dimension, an order of magnitude
worse concentration — **the binding factor is dimension.** The deviation is carried by a few
percent of `t`: at `p = 1153` bands 3–4 hold 22% of `t` and carry **90.1%** of `Σ|prod|`; at
`p = 4001` band 4 alone holds 6% and carries **77.7%**; `corr(band, log|prod|) = 0.62, 0.64`.
The orbit itself is **equidistributed** (mean band 1.60 = the random rate). So *bounding* rather
than *estimating* reduces to: **how many `t` have ≥ `k` of eight orbit points in a band of width
`p/5`?** — the distribution of a multiplicative subgroup in short intervals.

Two corpus items already carry pieces, unconnected to `N_sp`:
`rs-list-decoding-smooth-domains-notes.md:239` (this lattice family, LLL **search**) and
`lit_verify_A536_deep_research.md:232` (the **counting** literature — *"random rank-`j` lattices
/ kernels in `𝔽_p^n` … solutions in a box of side `≍ p^{j/n}` (the Minkowski scale)"*).

## E3. The Platonic test verifies, and correlates with nothing `[VERIFIED]`

`DEEP.md:8363` (not adjudicated) asserts: tetra/cube/octa need only `{0,±1}`, embedding for
every odd `p`; icosa/dodeca need `φ` hence `√5`, embedding iff `p ≡ ±1 mod 5`; admissibility
gives `ζ_8` hence `i` and `√2` free; and `p* = 3·2^408+1` is `≡ −1 mod 5` and `≡ 1 mod 8`.
**All checked**: reciprocity gives `(5|p) = (p|5)`, verified at every prime 7–4000;
`ord(2) mod 5 = 4` and `408 ≡ 0 mod 4` so `p* ≡ 4 ≡ −1 mod 5`; `p* ≡ 1 mod 8`; `√2 = ζ_8 + ζ_8^{-1}`
present at all 23 window primes. **But the condition correlates with nothing**: 11 of 23 host
the icosahedron, with `λ_1² = 4` at 4/11 vs 7/12 and `N_sp > 0` at 4/11 vs 4/12. *Arithmetic
verified; `DEEP.md:8363` itself remains R133's job, and its ADE discussion is untouched.*

---

# PART F — the `ℓ²` side

## F1. The moment ladder `[THM + MEASURED]`

`M_k := (1/p²) Σ_{u,v} |S(u,v)|^{2k}`, `S(u,v) = Σ_{x∈μ_n} e_p(ux + vx²)`.

* `M_1 = n` (Parseval). **`M_2 = 2n² − n` exactly and `p`-independently — proved**: two power
  sums determine a 2-multiset, so the count is `2(n²−n) + n`.
* **`D_3`'s leading term is `6n³ = 3!·n³`**, the Gaussian sixth moment, so `Exc` is the
  **local-CLT residual** and Conj:SA says `S(u,v)` is Gaussian at the sixth moment to within a
  constant.
* **`k = 3` is the first moment at which the syndrome map fails to be injective on multisets**
  — that is why Conj:SA is `m = 3`.
* **Hölder is a transport theorem in `m`.** `M_3 ≤ M_2^{(K−3)/(K−2)} M_K^{1/(K−2)}`, and with
  `M_2` exact the `n`-exponent is `3` **for every `K`**. Usable **only at `K = 4`**: measured
  `M_m/(m!n^m)` at `n=32` is `0.984, 0.954, 0.941, 1.086, 1.990, 6.014, 21.427`.
* **The `√π` is measured**: `mean|S|/√n ÷ (√π/2)` = `1.003655, 1.002391, 1.001528, 1.000582` at
  `n = 8,16,32,64` — the Rayleigh constant, monotone to 1.
* **The object is Mansfield–Mudgal's `J_s`** (*Q. J. Math.* **75**:3 (2024) 1007–1029). Their
  generic order `|A|^{2s−3}` is the **interval** count; a **random** set gives `n^{2s}/p²`, and
  **`μ_n` measures at the random value** — so the claim needed is "no additive structure", not
  "beats random".
* `|Γ| ~ √p` is a known barrier (Kowalski arXiv:2401.04756: each character piece is a Gauss sum
  of modulus **exactly `√p`**), matching DEEP's birthday diagnosis from a third direction.
* **`GAP.SA.TO.C1` (banked four times):** `Exc` is `ℓ²`, `Λ_max` is `ℓ^∞`, and the `ℓ²→ℓ^∞` step
  costs *"exactly the one factor `log n` that is the entire residual"*.

## F2. C1's inequality and the cone measure `[EXACT]`

For `4 | m`, `m ≤ n/2`, `p` in-phase, every `z ≠ 0`:

```
Σ_{j≥1} N_{4j}(z) · C(N−j−1, K−j)  ≤  C(N,K) = Λ_0 ,     N = n/4, K = m/4
```

on **block-free** sets. Dividing by `Λ_0` gives `Σ_j N_{4j}(z)·f_j ≤ 1` with the shape factor
`f_j = (N−K)(K)_j/(N)_{j+1} ≈ (1−x)x^j` for `x = m/n`, **and `Σ_{j=1}^{K} f_j = m/n` exactly**
(verified to 10 decimals at five `(n,m)`). So `f_j/x` is a geometric **cone measure** on shells
and C1 reads `E_π[N_{4j}(z)] ≤ n/m`. The mean condition is
**`p ≳ p_min := √(C(n,m)/C(n/4,m/4))`** — free-energy positivity. At `n = 2^20, m = 8`,
`p_min = 2^{54.9}`, inside the challenge's `p < 2^256`.

## F3. What `Λ_max` would be, given a sporadic bound `[arithmetic]`

| | value | status |
|---|---|---|
| `Λ_0 = C(n/4, m/4)` | `~ n^{m/4}` | exact, char-0, `p`-independent |
| `n·N_sp ≈ C(n,m)/p²` | `≤ n^{m−4}` | annealed |

At `n = 2^20`, `log_2 Λ_0` is `18.0, 35.0, 51.4, 67.4, 83.1` at `m = 4,8,12,16,20` — but
**262,135 bits at `m = n/2`**. And the crossover explains the closed rung: at `p = 2^40`,
`log_2 Λ_0` vs `log_2(C(n,m)/p²)` is `18.0` vs `−4.6` at `m = 4` — **the annealed sporadic count
is below one configuration**, so `Λ_max = Λ_0` exactly and no counting is needed. From `m = 8`
up the sporadic term dominates.

---

## Machinery worth reusing

* **`S(·,v)` is a length-`p` DFT** of `f_v(x) = e_p(vx²)·1_{μ_n}(x)` — `p² log p` not `p² n`.
* **`Σ_z N_m(z)²` needs no enumeration:** `N̂_m(u,v)` is the elementary symmetric polynomial
  `e_m` of the phases, from `∏_x (1 + Tφ_x)`; Parseval then gives the sum.
* **Block-free = truncate each block's factor at degree 3**, since deleting the full-block term
  deletes exactly the `T⁴` coefficient. Replaces inclusion–exclusion.
* **`Q_4` is a second variable on the same product**: block factor
  `e_0 + e_1Ty³ + e_2T²y⁴ + e_3T³y³ + e_4T⁴`; the `y`-polynomial is the density of states.
* **Exact `max_z` by one inverse 2D FFT** of the `e_m` grid.
* **The `z = 0` fibre by meet-in-the-middle** on the index set — `2·2^{n/2}` evaluations.
* **Norms in `ℤ[ζ_{2^k}]` exactly**: `Φ = X^d+1` makes reduction a sign flip, so multiplication
  is a `d×d` integer matrix and the norm is its determinant (Bareiss).
* **Resultants are translation-invariant** (`N(ζ) = 1`), so no canonicalisation when censusing.
* **`λ_1` of `Λ_1` by meet-in-the-middle over `{−1,0,1}^16`**, with the box argument certifying
  globality; **`λ_1` of `Λ_2` by direct enumeration** of `{−2..2}^8`.
* **Dilation is index translation mod `n`**, so orbits and stabilisers are combinatorial.

## Open, in order of value

1. **Bound the short-vector count** — a named problem (multiplicative subgroup in short
   intervals, at the Minkowski scale), with the literature already verified in
   `lit_verify_A536_deep_research.md:232` and unconnected to this target.
2. **Do the higher-energy nuclei at `n = 64` have squared length above 8?** That confirms the
   energy ordering and tells whether they are templates of a coarser lattice — the difference
   between "the ground state is special" and "there is a ladder of templates".
3. **Resolve the tension**: the corpus places `γ = 2/n` inside a strip where
   `Λ_max ≤ poly(n)` is recorded FALSE, while direct measurement at `(n = 2^20, m = 8, w = 2)`
   gives `Λ_0 + n·N_sp = O(n^4)`, polynomial.
4. **`m`-uniformity** — the binding difficulty by the corpus's own statement, and the axis
   nothing here touches.
