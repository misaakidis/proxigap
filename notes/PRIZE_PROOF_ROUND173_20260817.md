# THE PRIZE — ROUND 173: **Theorem 173-A** — the proved fiber-1 range goes from `m ≤ 3` to `m ≤ 40` for almost all admissible fields (union bound over ℓ¹-patterns × the resultant, with a free Galois factor)

**2026-08-17.** R172 §5 proposed this; here it is proved, with two improvements over the sketch
(work with the ℓ¹/μ functional rather than support, and bound the resultant by AM–GM rather than
by `‖d‖₁`), and validated against the `h = 16` measurements.

## Theorem 173-A

Let `n = 256`, `k = h = 128`, and call `p` **admissible** if `p` is prime, `p ∈ [2^254, 2^256]`,
`p ≡ 1 (mod 256)`; write `Π` for their number. For `M ≥ 1` set

`P(M) = #{d ∈ {−2,…,2}^128 ∖ 0 : μ(d) ≤ M, #{i : |d_i| = 1} even}`,  `μ(d) = ‖d‖₁/2`.

> ### The number of admissible `p` for which some such `d` lies in some prime above `p` is at most `P(M)/256`. Hence for all but a density `P(M)/(256·Π)` of admissible primes, `max_λ N_m(λ) = 1` for every `m ≤ M`.

**Proof.**
1. *(169-A)* If `N_m(λ) ≥ 2` there are distinct weight-`m` ternary `u ≠ u'` with
   `Σ(u_i−u'_i)αⁱ ≡ 0`; `d = u−u'` lies in `𝔭`, has entries in `{−2..2}`, an **even** number of
   odd coordinates, and `μ(d) = ‖d‖₁/2 ≤ m`. So it suffices to exclude all such `d` with
   `μ(d) ≤ M`.
2. *(nonvanishing)* `deg D < 128 = deg Φ_256` and `D ≠ 0` give `D(ζ) ≠ 0`, so
   `R(d) := Res(D, Φ_256) = ∏_{j ∈ (ℤ/256)^*} D(ζ^j)` is a **nonzero** integer.
3. *(divisibility)* `Φ_256` is monic, so resultants commute with reduction; `p ≡ 1 (256)` splits
   it, and `D(α) ≡ 0` forces `p | R(d)`.
4. *(size)* Parseval gives `(1/128)Σ_j|D(ζ^j)|² = ‖d‖₂²`, so AM–GM gives `|R(d)| ≤ ‖d‖₂^{128}`.
   With `c = #{|d_i|=2}`, `o = #{|d_i|=1}`: `‖d‖₂² = 4c+o ≤ 2(2c+o) = 4μ(d) ≤ 4M`. Hence
   `log₂|R(d)| ≤ 64·log₂(4M)`.
5. *(few large prime divisors)* `k` distinct primes `> 2^254` dividing `R(d)` force
   `|R(d)| ≥ 2^{254k}`, so `k ≤ 64·log₂(4M)/254 < 2` for every `M ≤ 60`: **at most one**
   admissible prime is killed per pattern.
6. *(Galois is free)* Multiplication by `ζ` preserves `𝔭` and acts on coefficient vectors by the
   negacyclic shift, preserving `c, o, μ` and `|R|` (as `N(ζ)=1`). The action is **free on
   nonzero `d`**: `σ^t(d) = d` means `(X^t−1)D ≡ 0` in `ℚ[X]/(Φ_256)`, a *field*, and `ζ^t ≠ 1`
   for `0 < t < 256`, so `D = 0`. Every orbit therefore has size exactly 256, `R` is constant on
   orbits, and the union bound counts orbits: `#bad ≤ P(M)/256`. ∎

## The numbers

`Π ≈ 2^{241.11}` (PNT/Dirichlet). `P(M)` computed exactly
(`experiments/prize_round173_unionbound_20260817.py`):

| `M` | `P(M)` | orbits `P/256` | bad-prime density | conclusion |
|---|---|---|---|---|
| 25 | `2^{184.4}` | `2^{176.4}` | `2^{−64.7}` | fibers ≡ 1 for `m ≤ 25` |
| 30 | `2^{205.6}` | `2^{197.6}` | `2^{−43.6}` | `m ≤ 30` |
| 35 | `2^{223.9}` | `2^{215.9}` | `2^{−25.2}` | `m ≤ 35` |
| **40** | `2^{239.9}` | `2^{231.9}` | **`2^{−9.3}`** | **`m ≤ 40`** |
| 43 | `2^{248.3}` | `2^{240.3}` | `2^{−0.8}` | `m ≤ 43` (last nonvacuous) |

**Validation.** The same first-moment count at `h = 16` predicts `min μ ≈ 5, 6, 7, 9` at
`p ≈ 10⁶,10⁷,10⁸,10⁹`; R169b **measured** `4, 5, 7, 8` — tracking within 1 everywhere.
*(R173b: the systematic `−1` is a ceiling-vs-median convention — the median of `min μ` sits where
`λ = ln 2`, not `λ = 1`; recalibrated the predictor gives `4, 5, 7, 9`, exact on three of four.
R173b also measures that the exceptional set is **real and the union bound tight to ~12 %**, so
the densities above are approximately the true bad-prime densities.)*

## Where this leaves the tower

| | fiber-1 range |
|---|---|
| unconditional ℓ² certificate (R166) | `m ≤ 3` |
| **173-A, outside density `2^{−9.3}`** | **`m ≤ 40`** |
| 173-A, outside density `2^{−43.6}` | `m ≤ 30` |
| R169 first-moment ceiling (heuristic) | `m* = 50` |
| **binding weights for rung 4** | **`m ≈ 60–92`** |

So this closes **~80 % of the gap between the certificate and the heuristic ceiling** — the base
of the fiber tower is now solid to `m ≤ 40` rather than `m ≤ 3` — but it does **not** reach the
binding weights, so **rung 4 remains open**. The obstruction is now precisely visible and is not
a weakness of the argument: at `M ≈ 43` the pattern count `P(M)/256` overtakes the number of
available primes `Π`, so *no* union bound over patterns can go further. Past `m ≈ 43` the
relations genuinely exist for typical `p`, and the question stops being "are there any" and
becomes "can they align" — R168's clique problem, exactly.

**Quantifier note.** This lives in the almost-all-fields regime, like 143-A. Combining with
143-A's `2^{−101.7}` exceptional set costs the max of the two densities, so the useful
combination is `m ≤ 30` at `2^{−43.6}` or `m ≤ 35` at `2^{−25.2}` if one wants the density to stay
small.

## Fences

Steps 1–6 are proved; step 6's freeness is a two-line argument (irreducibility of `Φ_256`) and
supplies a genuine factor of 256. `P(M)` is an exact integer computation. `Π` uses PNT/Dirichlet
in the standard (non-effective-constant) form, as 143-A does — an effective version is routine
but not written out here. The `h = 16` validation checks the *counting*, not the theorem. The
result is a statement about **fibers `N_m`**, i.e. the base of the tower; it moves no prize
bound, and **the prize is not proved.**
