# Independent session, 2026-11-16: which zeros of `e_j(S)` at a split prime are not explained by characteristic 0

Working note from a session that was asked to look for a mechanism without reading the corpus
first. It is not a numbered round-note result and changes no scoreboard row.
**Status: the prize is not proved, and nothing here moves an open item.**
Harness: `experiments/o026zt_two_kinds_census.py` (PASS, about 90 seconds, numpy only).
Tags follow `AGENTS.md`.

Setting: `N = 2^n`, `ζ` a primitive `N`-th root of unity, `π = 1 − ζ`, `S ⊂ μ_N`,
`E_S(z) = ∏_{x∈S}(1 + xz) = Σ e_j(S) z^j`, `p ≡ 1 (mod N)` a split prime, `𝔭 | p`.
A *window* is a run of `ℓ` consecutive `j` with `1 ≤ j ≤ |S| − 1`.

## 1. What the session re-derived, and where it already lives

Each item below was reached from scratch and then found in the corpus. They are listed so the
convergence is on record and nobody banks them twice. `[D]` for all of them here; the corpus
nodes carry the proofs.

| re-derived here | corpus node |
|---|---|
| power-sum window of length `w` on a `{−1,0,1}` vector: `p^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}` | the two-place squeeze, `notes/archimedean_smart_sharpening.md` §1 |
| the squeeze is short of the pigeonhole threshold by a factor `log` of the weight | "the missing `log n`", same note §0; GapSVP in `𝔞_W`, `STATE.md` |
| `e_j(S) ≡ C(|S|, j) (mod π)` | `M.digital_theorem` |
| arcs: `e_j` is a Gaussian binomial at `ζ`, norm a power of 2 | `M.arc_records_are_gaussian_binomials`, `M.arc_minor_is_deaf` |
| structured zeros are torsion cosets (Laurent); accidents are Tate–Voloch nearness | `K.alggeom.pierced_sets_are_torsion_points_on_a_gap_variety`, `K.cyclotomic.rank_core_and_k_are_torsion_on_and_near_the_variety` |
| equidistribution by subgroup exponential sums | `L.bgk_subgroup_sums_at_the_prize` (saving negligible at `p^{0.08}`) |
| `x ↦ x²` as a Frobenius lift | valid on the group ring `Z[C_N]`, not on `Z[ζ]`: `M.frobenius_lift_on_the_ramified_ring` `[X]` stands |

## 2. The claim that was tested

**Two-kinds claim.** A window zero of `(e_j(S))` modulo `𝔭` is either a window zero in
characteristic 0, or noise occurring at density `p^{−k}`, `k` the number of window positions that
are not already zero in characteristic 0. No third kind depends on the prime.

Verdict: **true in the mixed strata, false as stated in two strata, and both failures are
characteristic-0 statements** (identities, not zeros). Details in §3–§5.

## 3. `N = 16`, exhaustive `[T]`

All 65 536 subsets, all 92 split primes below 6000 (one prime above each `p`; dilation by odd `k`
permutes subsets and primes, so one suffices).

- 458 753 pairs `(S, j)`; 4 741 are zeros in characteristic 0.
- Single zeros modulo `p` only: 35 744 against 64 558.8 at density `1/p` (ratio 0.55; 0.24 for `p > 200`).
- Windows of two: 784, **all at `p = 17`**; none for `97 ≤ p < 6000`, against 409.95 expected for `p > 200`.
- Windows of three: none.

The suppression is a size effect, not a mechanism. Over the 454 012 nonzero pairs the norm
`N(e_j(S)) = 2^v · odd` has mean `v = 1.95` bits and mean `log₂(odd) = 4.25` bits, and 155 900
of them (34.3%) have odd part 1. A prime `p ≥ 97` costs 6.6 bits, so most `e_j(S)` cannot contain
one. `v > 0` exactly when `C(|S|, j)` is even, in all 454 012 cases (the digital congruence).

## 4. The norm budget does not scale `[T]` for arcs, `[M]` for random sets

Half-density sets, `j ∈ {|S|/2, |S|/2 + 1}`, seeded samples.

| `N` | bits paid at 2 | bits left for odd primes | arcs and step-3 progressions |
|---|---|---|---|
| 16 | 2.18 | 4.8 | pure 2-power |
| 32 | 2.33 | 30.8 | pure 2-power |
| 64 | 2.83 | 132.4 | pure 2-power |

`[D]` The 2-adic place carries a near-constant two to three bits for a generic set while the odd
part grows roughly fourfold per doubling. A "paid at 2 or at ∞" dichotomy therefore cannot exclude
accidents beyond `N = 16`; this agrees with `K.lattice.norm_route_saturated`. One point moved off
an arc already restores a generic odd part (80.7 of 82.9 bits at `N = 64`, scratch run
`budget.py`, same seeds as the harness).

## 5. `N = 32`, `|S| = 16`, stratified by the number `q` of antipodal pairs `[M]`

Scratch run `strat32.py 300000 4000`: 300 000 seeded sets per stratum, the 32 split primes in
`[97, 4000)`, characteristic-0 zeros detected at two 31-bit split primes. Entries are
observed / expected, modulo-`p`-only zeros. The harness repeats this at 60 000 sets and 12 primes.

| `q` | singles | `ℓ = 1` | `ℓ = 2` | `ℓ = 3` |
|---|---|---|---|---|
| 0 | 16 | 228 760 / 189 241.7 = **1.209** | 27 254 / 745.3 = **36.6** | 614 / 5.3 = **117** |
| 2 | 12 | 189 220 / 189 239.3 = 1.000 | 828 / 749.9 = 1.10 | 9 / 5.3 |
| 4 | 8 | 189 332 / 189 239.9 = 1.000 | 761 / 748.9 = 1.02 | 3 / 5.3 |
| 6 | 4 | 188 770 / 189 218.6 = 0.998 | 809 / 791.3 = 1.02 | 8 / 5.5 |
| 7 | 2 | 104 327 / 189 032.4 = **0.552** | **0** / 1 162.0 | 0 / 20.8 |
| 8 | 0 | 38 951 / 87 632.1 = **0.444** | 77 902 / 175 264.1 = 0.444 | 38 951 / 89 078.2 |

Reading, stratum by stratum.

- **`q = 2, 4, 6`: the two-kinds claim holds** to sampling error for `ℓ = 1, 2`. `ℓ = 3` is too
  thin to call (20 observed against 16.1 over the three strata).
- **`q = 0` is a full transversal** (one point from each antipodal pair), so
  `E_S(z) E_S(−z) = ∏_{u ∈ μ_16}(1 − u z²) = 1 − z^{32}` `[P]`. Comparing coefficients:
  `e_2 = e_1²/2`, `e_4 = e_1(e_3 − e_1³/8)`, and in general every even `e_{2i}` is a polynomial in
  the odd ones. Both identities are asserted modulo `p` on the sample. So `e_1 ≡ 0` forces
  `e_2 ≡ e_4 ≡ 0`: a window of two costs `1/p`, not `1/p²`, and `e_4` vanishes on two components.
  The excess is the wrong dimension count, not a property of the prime.
- **`q = 7`** has `E_S(z) = (1 + uz)(1 + vz) G(z²)` with `G` the locator of the seven squared
  pairs at level 16, so `e_{2i+1} = (u + v) g_i` and `e_{2i} = g_i + uv·g_{i−1}`. Every window of
  two is a pair of consecutive zeros of a 7-subset of `μ_16`, and §3 found none of those for
  `p ≥ 97`. This is the level-32 analogue of section 238's two-singles reduction, seen from the prime side.
- **`q = 8`** is a set at level 16 outright and shows §3's ratio (0.44).

`[D]` **Amended claim.** A window zero modulo `𝔭` is (a) a characteristic-0 window zero, or
(b) a single accident carried across the window by a characteristic-0 *identity* among the `e_j`
on the stratum (full transversals; any stratum that descends), or (c) noise at density `p^{−k}`
at the level where the configuration lives, with the level-16 budget of §3 applying when that
level is 16. Kinds (a) and (b) are statements over `Q`. No stratum showed an excess that depends
on which split prime is used.

## 6. What this says about the shape of a proof

`[D]` The census supports splitting the problem at the same seam the corpus already uses
(rank-core over `Q`, (K) at the prime), with one sharpening: kind (b) belongs on the
characteristic-0 side. The object to classify over `Q` is not only the torsion cosets inside the
window variety but the *ideal of relations* among the window coordinates on each stratum, because
a relation such as `e_4 = e_1(e_3 − e_1³/8)` turns a codimension-`ℓ` condition into codimension 1
at every prime at once. Full transversals are the extreme case: half of the coordinates are
determined by the other half.

`[C]` For strata with no descent and no such relation (here `q = 2, 4, 6`), accidents occur at
density `p^{−k}` uniformly in the split prime. The session found no route to this that the
negative ledger has not already closed: the norm route is saturated (§4), and subgroup
exponential sums give no usable saving at the prize's subgroup size.

**Do not repeat.** Looking for a prime-uniform exclusion of accidents from the 2-adic place alone:
the bits paid at 2 do not grow with `N` for generic sets (§4).

## 7. The exact second moment of `e_j` over all `s`-subsets `[P]`, `[T]`

For any `N` and `0 ≤ j ≤ s < N`,

    Σ_{E ⊂ μ_N, |E| = s} |e_j(E)|²  =  Σ_{k=0}^{min(j, s−j)} (−1)^k · N/(N−k) · C(N−k, k) · C(N−2k, s−2k) · C(s−2k, j−k).

*Proof.* The left side is `[y^s t^j u^j] ∏_{x∈μ_N} (1 + y(1+tx)(1+u/x))`. Writing the factor as
`A + Bx + C/x` with `A = 1 + y + ytu`, `B = yt`, `C = yu` and factoring `A + Bx + C/x = (a + Bx)(1 + c/x)`,
`a + Bc = A`, `ac = C`, the product over `x^N = 1` is `a^N + (BC/a)^N − B^N − C^N`, and
`a^N + (BC/a)^N = Σ_k (−1)^k N/(N−k) C(N−k, k) (BC)^k A^{N−2k}` (the Lucas polynomial in `BC`
for the roots of `X² − AX + BC`). Extracting `y^s (tu)^j` gives the sum; `B^N`, `C^N` contribute
nothing for `s < N`. ∎

`[T]` Checked against brute force for `N = 6, 8, 9, 12`, all `(s, j)` (harness part D). The `k = 0`
term is `C(N, s) C(s, j)`, the value for independent phases; the alternating corrections are what
the full group of roots removes. At `N = 256`, `s = 126`, `j = 63` the mean of `|e_j|²` is
`2^{91.88}` against `C(126, 63) = 2^{122.18}`; at `N = 16, 32, 64` (half density, middle `j`) the
ratio to the binomial is `2^{−2.05}, 2^{−4.01}, 2^{−7.93}`.

`[D]` By Jensen and Galois invariance of the family of subsets,
`mean_E log₂|N(e_j(E))| ≤ (N/4)·log₂(mean |e_j|²)`, so this is the exact averaged form of the
Parseval ceiling in any prime-averaged budget (`M.prime_averaged_accident_budget`). It tightens
that budget by a constant factor (0.75 at the parameters above) and changes nothing about a
named prime.

## 8. The smooth domain against two controls `[M]`

Harness `experiments/o026zy_orbit_poisson.py` (PASS, about 1 minute, each range seeded). For 400
primes `p ≡ 1 (mod 32)` in each of two ranges, the number of nonzero `c ∈ {−1,0,1}^{16}` with
`Σ c_b v_b ≡ 0 (mod p)`, for three choices of `v`: the smooth domain (`v_b = ω^b`, `ω` of order
32), sixteen random residues, and a geometric progression with a random ratio.

| range (expected per prime) | | smooth | random | geometric |
|---|---|---|---|---|
| from 400 033 (97.7) | total / 39 099.9 expected | 40 640 | 38 990 | 38 372 |
| | primes with no relation | 13 | 0 | 0 |
| from 20 000 033 (2.1) | total / 858.6 expected | 672 | 818 | 892 |
| | primes with no relation | 379 | 141 | 198 |

`[D]` In the mean the smooth domain is ordinary (ratio 1.04 in the dense range, 0.78 in the
sparse one). Its fluctuations are not: a relation of the smooth domain comes with its 32
rotations, so relations arrive in bundles of 32 where a random set has bundles of 2 (`c`, `−c`).
The fraction of primes with no relation is then `exp(−E/32)` rather than `exp(−E/2)`: 379 of 400
observed against 375 predicted, and 141 against 140 for the random set. At equal expected count
the smooth domain is free of accidents far more often than a generic point set, and when it is
not, it has at least a full rotation orbit of them.
