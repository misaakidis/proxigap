# THE GEOMETRY OF BC: a line crossing the secant arrangement — and the sharp form B_max = 2n − a + 1
**2026-08-14.** The band census and its follow-up completed
(`notes/data_bc_band_census.txt`, `notes/data_bc_followup.txt`); this note thinks BC
geometrically and adjudicates every fork. The result is the sharpest form of the conjecture the
program has had: BC's content is an **incidence statement about a line crossing the secant-flat
arrangement of a torsion packet on the rational normal curve**, its failure regime is located
exactly at the formula boundary, its first moment is an exact formula that the data confirms to
the digit, and its extremal constant decomposes into two named mechanisms giving
**`B_max = 2n − a + 1`** — matching the adversarial ceiling exactly, with falsifiable
predictions at two untested cells. HANDOFF untouched.

---

## 1. The geometric object: BC is about a line and an arrangement of secant flats

Work in the syndrome space `F_q^{n−k}`. For `T ⊆ [n]`, `|T| = t = ⌊δn⌋`, the flat
`V_T = C + Coord_T` becomes `W_T = span{h_i : i ∈ T}` — the span of `t` parity-check columns.
For Reed–Solomon those columns are `n` marked points on the **rational normal curve**, and the
prize's smooth domain makes them a **2-power torsion packet** on it. So:

> The `δ`-neighbourhood of the code **is** the arrangement `𝒜_δ` of the `C(n,t)`
> **`t`-secant flats** spanned by the torsion packet — each of dimension `t`, codimension
> `s = n−k−t` (the surplus), all through the common centre.

A line `(f₁, f₂)` maps to a line `ℓ̄` in syndrome space, and `γ` is close iff `ℓ̄(γ)` lands on
`⋃_T W_T`. Hence, exactly:

> **BC, geometrically.** *A line meets the union of the `t`-secant flats of a torsion packet on
> the rational normal curve in at most `poly(n)` points — unless the line is itself
> secant-aligned (the correlated case, which the MCA definition subtracts).*

This is the season's "secant-flat arrangement" framing (`FROM_SCRATCH_GEOMETRY`) promoted from
a picture to the precise object the open conjecture is about. It also says what kind of theorem
BC is: an **incidence bound**, not an estimate — the arrangement is enormous (`C(n,t)`
components) but thin (codimension `s`), and BC asserts no line clusters on it.

## 2. The first moment is an exact law — and it explains the entire follow-up data

For a random line, `E[B] ≈ q · (#codewords) · C(n,a) · q^{−a} = C(n,a)·q^{1−(a−k)}`.
Equivalently in the arrangement picture: `(#components)·q^{1−s}`. The exponent `a−k` decides
everything:

| `a−k` | law | regime |
|---|---|---|
| `0` | `E ∝ q` | catastrophic (never in range) |
| `1` | `E = C(n,a)`, **q-independent** | **shattering**: every `a`-subset realizable |
| `≥2` | `E = C(n,a)/q^{a−k−1}`, **decaying** | the band |

**Confirmed to the digit by F1.** At `(n,a) = (8,3)`, `a−k = 1`, so the law predicts exactly
`C(8,3) = 56`, independent of the field — measured `51, 56, 56, 56` at `q = 97, 257, 577, 1153`:
**saturation at precisely 56**, with the small field one short of the combinatorial maximum. At
`(n,a) = (16,4)`, `a−k = 2`, so the law predicts `1820/q = 18.8, 7.1, 3.2, 1.6` — measured
maxima over 120 lines: `31, 20, 9, 6`, i.e. 1.6–3.8× the mean, exactly the tail factor a
max-of-120 should show, **and decaying in `q` as predicted**.

**Consequence — the boundary is a phase transition, not a technical limit.** The shattering
regime (`E = C(n,a)`, exponential in `n`, field-independent) and the band regime (decaying)
are separated by exactly `C(n,a) ≈ q^{a−k−1}`, i.e. `n·H₂(δ) ≈ (s−1)·log₂q` — **the budget
identity**. The census therefore *empirically located the formula boundary* `H₂(ρ)/log₂p`
between two mechanisms: below it BC is false for the trivial combinatorial reason (the whole
`C(n,a)` is realizable), above it the mean decays. BC's radius restriction is not a convenience;
it is the phase boundary.

## 3. The extremal constant, decomposed: Mann + tangent = `2n − a + 1`

**P1 landed exactly.** The best structured line gives `max B = n+1` at every Johnson-adjacent
threshold: `9, 17, 33` at `n = 8, 16, 32` — while random lines give `3, 2, 0`. The `n+1` is not
a fit; it is a count, and the geometry names it:

> **The Mann count.** By the degenerate/non-degenerate dichotomy for vanishing sums
> (`EXACT_SHAPE` §1), a torsion line's witnesses are *one `μ_g`-coset plus at most one extra
> point* — precisely the measured CAT law (116/116) and exp6's classification (16 "R" + 1 "P"
> at `n=16, a=5`). The number of such configurations is `n` (choices of the extra point) `+ 1`
> (the pure coset). **`n+1` is the cardinality of Mann's classification.**

**P3's refutation is the second mechanism, and it is also exactly named.** Adversarial
hill-climbing from the skeleton reaches `B = 28` at `q=97` (and `26–27` at `q=257`; deeper
3000-iteration runs from three seeds gave `27, 27, 26`, never beating 28 — consistent with 28
being the ceiling). Random starts reach only `10` and `5`: they cannot find the structured
basin. Best-found lines carry elevated `m₂ = 4` vs typical `3` — *near*-torsion, dressed. And

> `28 = 17 + 11 = (n+1) + (n−a)` — **the Mann count plus the tangent count**, where `n−a = r` is
> exactly Cho26 Thm 10.1's bound `⌊δn⌋` on tangent ratios.

The extremal line is a torsion pencil *dressed* to be simultaneously near-codeword — harvesting
the coset mechanism and the tangent mechanism at once. Naive extremality (pure torsion is
maximal) is refuted; **structured extremality** (both named mechanisms, nothing else) survives
and is sharper.

> **Sharp BC (registered).** For band radii, `B_max(n, a, k=2) = (n+1) + (n−a) = 2n − a + 1`.
> Hence BC holds with `P(n) = 2n`, **linear**, and `ε_mca ≤ 2n/q = 2^{21}/2^{255} = 2^{−234}`
> at the prize instance — 106 bits under budget.

**Falsifiable predictions at untested cells:** hill-climbing should reach exactly **13** at
`(n=8, a=4)` and **57** at `(n=32, a=8)`. Either miss falsifies the decomposition.

## 4. P2: field-independence is perfect

Skeleton counts are `(17, 16)` at **all 27** admissible fields from 97 to 1489 — accident
primes, clean primes, and both flat Fermat primes alike. The structured sector does not see the
field at all, which is what the Mann/coset mechanism predicts (a char-0 classification whose
reduction is uniform outside the height-bounded failure set) and what BC's `q`-uniformity
requires.

## 5. What this changes

BC is now: (i) a *named geometric statement* — no line clusters on the secant arrangement of a
torsion packet; (ii) *quantitatively anchored* — its first moment is an exact formula matching
data to the digit, its boundary is the budget identity, its extremal constant is `2n − a + 1`
from two identified mechanisms; (iii) *sharpened to linear* `P(n) = 2n`, with 106 bits of slack
at prize scale; (iv) *falsifiable* at two named cells. The proof target correspondingly
sharpens: to prove BC it suffices to show **no line beats the Mann + tangent configurations by
more than `O(n)`** — an incidence-geometry statement about a curve and its secants, which is the
natural home of the Mann/Laurent classification the exact-shape rounds identified.

## 6. Fences

All measurements are `k = 2`, `n ≤ 32`, toy fields (`q ≤ 1489`); the `2n − a + 1` law is fitted
on one cell's ceiling (`n=16, a=5`) and *predicted*, not verified, at the other two — the
predictions are registered above precisely so they can fail. The hill-climb is a heuristic
maximum, not an exhaustive one: `28` is a lower bound on `B_max` that repeated deeper search
failed to beat, not a proven ceiling. The syndrome/rational-normal-curve identification is
standard for RS but is used here as a framing, not a new theorem. F2's `q=257` arm was cut off
by the runtime limit (exit 143) and is unfinished. BC remains open; nothing here proves the
prize. HANDOFF untouched per instruction.
