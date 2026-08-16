# THE PRIZE — ROUND 118: the derandomisation gap gets a dial, an exact law, and a correction
**2026-08-16.** R117 showed the top rung is bought by the involution, not by the subgroup chain. Put
a dial on it — let the evaluation domain contain exactly `m` antipodal pairs — and the family size
becomes an exact combinatorial law. The law reproduces every measurement at the top of the range,
**corrects R94 §B's derandomisation number**, and says in one line what [GGSW26] Theorem 1.2's
hypothesis is actually buying.

> **A. THE LAW.** For a domain with `m` antipodal pairs and `n−2m` unpaired elements, an `s`-subset
> splits as `j` **full** pairs (sum `0`, free) plus `s−2j` elements from the rest (which fix the
> class). Every admissible `j` puts `C(m,j)` subsets in one class, and `s−2j ≤ n−2m` bounds `j`
> below. So
>
> > **`maxclass(m) = max{ C(m,j) : max(0, ⌈(s−n+2m)/2⌉) ≤ j ≤ min(m, s/2) } + O(background)`.**
>
> **At `m = n/2` the range collapses to `j = s/2` and the law returns the crystal `C(n/2, s/2)`.**
>
> **Verified exactly** wherever the background is small — `n=16, p=199921`: `m = 6,7,8` give
> `20, 35, 70` predicted and measured; `n=20, p=97001`: `m = 7..10` give `35, 70, 126, 252`
> predicted and measured. (36 of 42 cells exact-or-within-background; all six misses are small-`m`
> cells where the background dominates.)
>
> **B. AND IT CORRECTS R94 §B.** R94 counted only the whole-pair term `C(m, s/2)`, which reaches `1`
> at `m = s/2 = 65` — hence its "63 of 128 pairs must be de-symmetrised". The mixed subsets keep
> the family far higher:
>
> | pairs broken `t` | 0 | 1 | 32 | **63** | 64 | 96 | 120 | 126 | **127** |
> |---|---|---|---|---|---|---|---|---|---|
> | `m = 128−t` | 128 | 127 | 96 | **65** | 64 | 32 | 8 | 2 | **1** |
> | `log₂ maxclass` | **124.15** | 123.17 | 92.38 | **61.65** | 60.67 | 29.16 | 6.13 | 1.00 | **0** |
>
> > **Breaking 63 pairs leaves `2^{61.65}`, not the random baseline. Reaching the baseline takes
> > `127` of the `128` pairs.** Derandomisation is *harder* than R94 stated, by 61 bits.
>
> **C. WHAT [GGSW26] Thm 1.2's HYPOTHESIS BUYS.** For a uniformly random `n`-subset of `𝔽_p^*`,
> `E[#antipodal pairs] = n²/(4(p−1)) = 2^{−241}` at the prize's parameters, so `m = 0` with
> probability `1 − 2^{−241}`.
>
> > **"RS codes with random evaluation points" is a hypothesis that excludes every FRI domain, and
> > the exclusion is one structural feature: `−1 ∈ ℒ`.** §A now interpolates exactly between the
> > two worlds, so the gap is no longer a qualitative "random vs structured" — it is the integer `m`.

---

## 1. Why the law has the shape it has

The lower limit `j ≥ (s−n+2m)/2` is a *pigeonhole*: the `s−2j` non-full-pair slots must be filled
from the `n−2m` unpaired elements together with the broken halves. At `m = n/2` there are no unpaired
elements at all, so `s−2j ≤ 0` and `j = s/2` is forced — **the fully symmetric domain is the one
where the family has no freedom in `j`, and that is exactly why its count is a single binomial.**

As `m` drops, the range widens and the maximum slides toward the central binomial `C(m,⌊m/2⌋) ≈ 2^m`.
So:

> **`maxclass(m) ≈ 2^m` for `m ≲ n/2 − (n−s)/2`, and `C(n/2, s/2) ≈ 2^{n/2}/√(πn/4)` at the top.**

The prize needs `maxclass ≥ 2^{127}`, and the maximum over all `m` is `2^{124.17}` at `m = 128`.
**No amount of tuning `m` helps the adversary — the fully symmetric domain is already the best, and
it is short by 2.83 bits.** That is the same `√(πn/4)` READING_THE_BAND §C isolated, now seen as the
price of the collapsed `j`-range.

## 2. Li–Wan, recorded so the route is not re-run

The published machinery for exactly this counting problem is **Li–Wan's distinct-coordinate sieve**
for the subset-sum problem over finite fields. Their `N(k,b,D)` is computed as

`N(k,b,D) = (1/q)Σ_{a} e_q(−ab)·e_k( (e_q(a d))_{d ∈ D} )`,

which is **literally this programme's `E(w) = e_s(z(w))`**, in use since R88. Their estimates then
bound `e_k` through the power sums (Newton) and character-sum bounds — which is R103's route, and
R108 closed it with a reason: coefficientwise domination discards the phases and is `46` bits lossy
at the prize (`2^{170}` against the crystal's `2^{124.15}`). **So the standard subset-sum literature
applied to `D = μ_n` reproduces R103/R108 and stops where they stop.** The gap is not a missing
tool; it is that all these tools bound `|e_k|` and the truth needs the cancellation.

## 3. Where this leaves the two sides

- **Attack side.** Unchanged: `δ* ≤ 1−ρ−2/n = 0.4921875`, with the next rung short by 2.83 bits, and
  the residual is Open 111-A. §1 adds that the deficit is structural — the fully symmetric domain
  maximises the family, and it still falls short.
- **Safety side.** Still no theorem above `1−√ρ`. But §A/§C say precisely what a derandomisation of
  [GG25]/[GGSW26] must achieve: **carry the argument from `m = 0` to `m = n/2`**, and §B says it
  cannot be done by breaking a constant fraction of pairs — the family only collapses once `m` is
  `O(1)`. That is a sharper obstruction than "the derandomisation gap is the crystal".

## 4. Fences

§A's law is derived by the pigeonhole above and is a **lower bound plus background**, not an
identity; it is verified exactly at `m ≥ n/2 − 2` in cells where `C(n,s)/p < 1`, and the six
disagreements are all small-`m` cells where the background max exceeds the structured term, exactly
as expected. Four `(n,s,p)` cells, four random domains each — the "measured" columns are ranges over
few draws, not tail estimates, and the constructed domains are random subject to the pair count.
§B's prize table is the law evaluated at `n=256, s=130`; it is a statement about the *structured*
family only, so it is a lower bound on what derandomisation must beat, which is the direction that
matters. §C's `2^{−241}` is an expectation, and "excludes every FRI domain" is exact only in the
sense that every even-order multiplicative subgroup contains `−1`. §2's identification of Li–Wan's
sieve with `e_s(z(w))` is read off the standard formula, not from the papers' own statements — I
have not read [Li–Wan] in full, and their sharper results for structured `D` (if any) are not ruled
out by this note. **No bound on the prize is proved; one exact law, one correction to R94, and one
identification of what a published hypothesis excludes. The prize is not proved.**
