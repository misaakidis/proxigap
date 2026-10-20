# Plots of the margin-2 window minor at random error sets (lane L, 2026-10-20)

**Object.** Rate ½, margin 2, `t = N/2 − 2`, `D(T) = D_{j,j'}(T) = e_j e_{j'} − e_{j−1}e_{j'+1} ∈ Z[ζ_N]`, **`(j, j') = (N/4 − 3, N/4)`** — the
framework's horizon minor `D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}` with `n = N/8` (at `N = 16`, `e_1e_4 − e_5`, identical on all 8008 sets to
`conjB_plots_20261020/plots_B.py`; 296 exact zeros). Exact big-integer arithmetic in the power basis of `Z[x]/(x^{N/2} + 1)`; norm by the tower
`α(x)α(−x) = β(x²)`; embeddings by FFT, refined with mpmath when `2Σ log|σ_k|` misses the exact `log|N|` by `> 10^{−6}`. Samples (seeded):
`N = 16` all, 32 and 64: 2000, 128: 1000, 256: 500. Scripts: `minor_core.py`, `T12_sample.py`, `T3_arakelov.py`, `T3_inspect.py`, `T4_primes.py`,
`make_plots.py`; numbers in `T12_numbers.out`, `T3.out`, `T4.out`. Tags as in `AGENTS.md`. **The prize is not proved.**

| plot | one line of reading |
|---|---|
| `T1_height_hist.png` | The height per degree `(1/n)log₂|N(D)|` has mean 1.13, 3.23, 7.17, 13.60, 23.81 bits (`≈ 2.0√N − 8.6` for `N ≥ 32`) and absolute sd 0.49, 0.74, 0.82, 0.85, 0.93 (nearly flat, `∝ N^{0.11}`); `N = 16` is discrete because of the norm wall `[T]`. |
| `T1_concentration.png` | It concentrates in relative terms at rate **`sd/mean ∝ N^{−0.85}`**, and **better than independent embeddings**: `Var(one embedding)/Var(Galois average) = 1.78, 1.82, 1.84, 1.59 × n/2` at `N = 32…256`, so the `n/2` embeddings are negatively correlated; the Galois average equals the configuration average in expectation exactly (`|σ_s D(T)| = |D(T^s)|`, `T ↦ T^s` a bijection of `X`) `[P]`, sample means agree within sampling error `[T]`. |
| `T1_embeddings.png` | Within one error set the `n/2` values `log₂|σ_k D(T)|` scatter with sd `≈` the configuration sd of one embedding (1.4, 2.7, 4.2, 6.5, 9.7 bits): the Galois orbit of one `D(T)` samples the configuration distribution, with no visible dependence on `k` `[T]`. |
| `T2_protection.png` | Per-set RMS coefficient (median) `2^{0.85}, 2^{4.36}, 2^{11.7}, 2^{24.6}, 2^{45.0}`; pooled `σ_N` is tail-dominated (`2^{72.4}` at 256). Against `p^{1/n}` at `p = |X_N|` (`2^{1.6}`–`2^{2.0}`) the crossover `σ ≫ p^{1/n}` falls **between `N = 16` and 32**, as predicted; at `p = 2^{255}` between 32 and 64 `[T]`. `Cov(c(T)) = σ_N² I` exactly with `σ_N² = E|D(T)|²/n` (rotation invariance, `|λ|` odd, Galois invariance) `[P]`. |
| `T3_arakelov.png` | `Log D(T)` (`(1−ζ)`-part removed) modulo the cyclotomic-unit lattice: at `N = 16` the 7712 sets sit on 50 points (norm wall; 26 verified associate classes, 4 Log-only coincidences that are not associates). At `N = 32`, 7732 sets sit on 4081 points and 93 carry `≥ 2` dihedral orbits, all verified associates. These are: one class of odd norm 1 (437 orbits; minors are a unit times `(1−ζ)^v`); 9 shared antipodal bulks; 4 shared **`μ_4`-periodic** bulks (B2 sets with different antipodal bulks); 79 involving reflection-symmetric sets (minors real up to a root of unity, odd norms `2^{10}`–`2^{34}`, few conjugation-stable ideals per norm). **No coincidence among the 3000 generic sets outside the odd-norm-1 class** `[T]`. |
| `T4_primes.png` | Degree-one prime ideals of norm `≤ 2^{20}` containing `D(T)`: at `N = 32` mean 1.175, variance 1.166 against the Mertens mean `μ = 1.188`, every class within sampling error of Poisson (0: 622/610, 1: 721/724, 2: 416/430, 3: 177/170, 4: 55/51) — dispersion one. At `N = 16` it is not Poisson (mean 0.60 vs 1.60): odd parts of the norms are `≤ 2^{13}` (the norm wall). 2-adic part: `v_{(1−ζ)}(D) ≥ 3` on every set at both conductors, median 4 `[T]`. |

**Readings for the strategy note.** (T1) "Galois average = configuration average" is exact in expectation `[P]`; the concentration is better
than independent (`n_eff ≈ 1.6`–`1.8·n/2`), i.e. the orbit is mildly hyperuniform; the absolute spread of the height per degree stays near one bit
up to 256 `[T]`. (T2) The protection inequality holds from `N = 32` at `p ≈ |X|` and from 64 at `2^{255}`; at the instance level the typical
coefficient is `2^{45}` (the note's `2^{40}` is the right order), the RMS is `2^{72}` because the coefficient law is log-normal-like (sd of
`log₂|σ_1|` = 9.4 bits). (T3) **G4 is confirmed for generic and bulk-plus-defect sets and needs one amendment:** structural common ideals come
from shared `μ_M`-periodic bulks for `M = 2` **and** `M = 4` (the tower one level further, as G3 predicts) and from the `(1−ζ)`-unit class, but
reflection-symmetric sets also share ideals across dihedral orbits. Their minors are conjugation-stable up to roots of unity, so they live
among the conjugation-stable ideals, and at the observed norms these are few (e.g. 25 sets on 7–8 ideals at 14 bits). This is consistent with
pigeonhole in the real subfield, but that is not proved `[D]`. Either G4 states reflection pairs as a third structural source, or it is
restricted to non-symmetric pairs; by G1 such pairs reach a split prime only with `p² | N`, so they are harmless for B. (T4) Poisson with the
Mertens mean holds at `N = 32` once the norms clear the wall `[T]`; `v_{(1−ζ)} ≥ 3` agrees with the difference lattice `Λ_C = (1−ζ)³` found at 16.
