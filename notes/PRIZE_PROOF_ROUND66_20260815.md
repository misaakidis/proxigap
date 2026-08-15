# THE PRIZE, RIGOROUSLY — ROUND 66: brainstorm — what the band fundamentally is
**2026-08-15.** Twelve elementary readings of the band, checked against the corpus, with the two new
ones tested. They collapse to a single sentence, and that sentence says exactly which part of the
problem is open.

> **THE BAND HAS EXACTLY TWO INGREDIENTS, AND THE SEASON HAS BEEN TREATING THEM AS ONE.**
>
> **(i) Analytic, classical, char 0: the band is a quadrature-exactness condition.** `p_r(S) = 0` for
> `r = 1..w` says precisely that the **equal-weight rule on the nodes `S` integrates every
> trigonometric polynomial of degree `≤ w` exactly**. The minimal such rule has `w+1` nodes and is
> uniquely the roots of unity — **the crystal is the classical Chebyshev rule** (verified: `μ_d` is
> exact to degree `d−1`, `d = 2..16`), and **Theorem R-C′ is its uniqueness theorem.**
>
> **(ii) Arithmetic: the node count must DIVIDE `n`.** So the classical `w+1` **rounds up** to
> `d₀ = ` the least divisor of `n` exceeding `w`. **That rounding is the only place the 2-power
> domain enters.**
>
> **AND THE OPEN RESIDUE IS EXACTLY THE ROUNDING GAP.** R-C′ proves the classical part (`s ≤ w+1`);
> the open interval is `w+2 ≤ s ≤ d₀−1` — **precisely the values between the classical bound and its
> rounding.** It is empty exactly when `w+1` is already a power of two, and R47's own statement of
> what it closes — *"every `w ∈ {2^j−1} ∪ {2^j−2}`"* — is exactly the list of `w` for which the gap
> is empty. **The entire open problem lives between a classical bound and a divisibility rounding.**

---

## 1. The brainstorm — twelve readings

| # | the band is… | in one line | status |
|---|---|---|---|
| 1 | **a degree bound** | a nonzero polynomial of degree `< k` has `< k` roots; all the classical theory is bookkeeping on that | the whole classical content — and **its ceiling is measured**: `δ = O(1/n)` (R61 §2) |
| 2 | **an interval** | contiguity ⟹ Vandermonde minors ⟹ MDS ⟹ `k`-wise independence ⟹ "Gaussian energies" | **new framing, verified** (§2) |
| 3 | **a zero budget** | width `k` buys `k−1` zeros; the list is the ways to spend them | restatement of 1 |
| 4 | **a quadrature rule** | `p_r(S)=0`, `r ≤ w` ⟺ the equal-weight rule on `S` is exact to degree `w` | **new, verified** (§3); not found in the corpus |
| 5 | **a vanishing sum of roots of unity** | Lam–Leung: over `ℤ/2^m` every vanishing sum with non-negative coefficients is built from antipodal pairs | banked (the corpus cites Lam–Leung for C.7) — but it is *the* char-0 root, and **its failure mod `p` is the sporadics** |
| 6 | **the equality case of the uncertainty principle** | `\|supp f\|·\|supp f̂\| ≥ n`, equality iff a coset of a subgroup (Smith 1990) | **banked and machine-checked**, with the corpus's own correction: blocks are the minimum-uncertainty states, the crystal is their unions |
| 7 | **a bandgap** | the structure factor vanishes in a window — stealthy hyperuniformity | banked (R34/R35) |
| 8 | **a low-pass filter; the fold is decimation** | FRI is a multiresolution analysis | partly banked |
| 9 | **the configuration space** | in-band coordinates free, out-of-band = quenched disorder | R59 §1 |
| 10 | **a resolution shell (beamstop)** | not systematic absences — a corrected identification | R44/R55 |
| 11 | **a moment window** | the counting measure is orthogonal to the first `w` harmonics | = 4 |
| 12 | **Rule 60's filtration depth** | `1_{μ_d} = (1+x)^{n−n/d}`, a row of Pascal mod 2 | R63 |

Eight of the twelve are banked or restatements. Two are new; one (5) is banked but under-weighted.

## 2. Reading 2 — contiguity *is* the MDS hypothesis

For a **contiguous** frequency set `[0,k)` every `k×k` evaluation minor is a Vandermonde determinant
`∏_{i<j}(x_i − x_j)`, nonzero for distinct points, **over any field**. For a non-contiguous set the
minor is a **Schur-weighted** Vandermonde `s_λ(x)·∏(x_i−x_j)`, and `s_λ` can vanish mod `p`.
Verified:

| `p` | frequency set | contiguous? | MDS? | vanishing minor |
|---|---|---|---|---|
| 97 | `(0,1,2)`, `(1,2,3)`, `(2,3,4)`, `(3,4,5)`, `(4,5,6)` | yes | **yes** | — |
| 97 | `(0,1,4)` | no | **no** | at `(1, 22, 96)` |
| 97 | `(0,1,5)` | no | **no** | at `(1, 22, 96)` |

> **So: interval ⟹ MDS ⟹ `k`-wise independence ⟹ Gaussian energies (R61 §1).** The band's
> *contiguity* is the single source of every random-like property the code has — and R61 §2 measured
> that this source is worth a radius of `O(1/n)`. It also explains R45's finding that `[1,w]` is
> extremal among frequency sets: an interval is the unique shape that never loses a minor.

## 3. Reading 4 — the band is a quadrature condition, and the crystal is the classical rule

`p_r(S) = 0` for `r = 1..w` says `(1/s)Σ_{x∈S} x^r = 0` for `r ≤ w` — i.e. the equal-weight rule on
`S` reproduces the circle's mean for every character of degree `≤ w`, hence for every trigonometric
polynomial of degree `≤ w`:

> **the equal-weight quadrature rule with nodes `S` is exact to degree `w`.**

Verified: `μ_d` is exact to degree exactly `d−1` for `d = 2,3,4,5,8,16` — **the classical
equal-weight (Chebyshev) rule on the circle.** So

- **the crystal is the classical quadrature rule**;
- **`d₀` is the classical minimal node count, rounded up to a divisor of `n`**;
- **Theorem R-C′ (`s ≤ w+1` ⟹ `S` is a coset) is the classical uniqueness theorem** for minimal
  equal-weight quadrature.

## 4. The synthesis — and where it puts the open problem

Putting §3 together with the divisibility constraint:

> **`d₀ = (w+1)` rounded up to a divisor of `n`.**

Two ingredients, cleanly separated for the first time: a **classical analytic bound** (`w+1` nodes)
and an **arithmetic rounding** (must divide `n`). And then:

| range of `s` | status | what governs it |
|---|---|---|
| `s ≤ w` | impossible | the classical quadrature lower bound |
| `s = w+1` | forced to be the roots of unity | **classical uniqueness** = R-C′ |
| **`w+2 ≤ s ≤ d₀−1`** | **OPEN** | **the rounding gap, and nothing else** |
| `s = d₀` | the crystal exists | the divisor condition is met |

> **The entire open residue is the interval between the classical bound and its rounding.**

Three checks that this is the right decomposition:

1. **The gap is empty iff `w+1` is a power of two.** R47's statement of what R-C′ closes —
   *"every `w ∈ {2^j−1} ∪ {2^j−2}`"* — is exactly the set of `w` with an empty gap
   (`w = 2^j−1` ⟹ `d₀ = w+1`; `w = 2^j−2` ⟹ `d₀ = w+2`, leaving `[w+2, w+1] = ∅`).
2. **The gap is small.** Its size is `d₀ − w − 2 ≤ w − 2`, so for each `w` there are at most `w−2`
   sizes to settle, and R48 already reduced the first of them (`s = w+2`) to trinomials.
3. **It explains the char-0 / mod-`p` split.** Reading 5: over `ℤ` the only vanishing sums of
   `2^m`-th roots of unity are built from antipodal pairs (Lam–Leung), which is *why* the classical
   bound and its rounding agree in characteristic zero. **Mod `p` there are extra relations, the
   rounding is no longer forced, and R50/R51's sporadics live exactly there** — at `s = 6`,
   `w = 4`, i.e. `s = w+2`, inside the gap `[6,7]`.

## 5. What this suggests to do

1. **Attack the gap as a quadrature question, not a coding one.** *"Which equal-weight quadrature
   rules on `μ_n ⊂ 𝔽_p` are exact to degree `w` with `w+1 < s < d₀` nodes?"* is a classical-sounding
   question with a finite, small answer set per `w`, and it is the whole open residue. The classical
   literature (Chebyshev quadrature, Bernstein's non-existence results, cubature lower bounds of
   Möller/Stroud type) is aimed at exactly this shape and has not been consulted here.
2. **Stop looking for structure in the band and start looking at the rounding.** §4 says the band's
   own content is classical and finished; every open question is about divisibility. That is a
   redirection, not a technique.
3. **Do not spend more on readings 1, 3, 6, 7, 9, 10, 12** — banked or restatements; and reading 2's
   ceiling is measured.

## 6. Fences

The twelve-item table is a classification of *readings*, not results; the "status" column reflects
corpus searches by keyword, which can miss claims phrased differently — reading 4 in particular is
recorded as absent from the corpus on the strength of a keyword search only. §2's minors are
computed exactly over `𝔽_p` at three small cells; "interval ⟹ MDS" is classical (the Vandermonde
determinant) and the non-interval failures are explicit witnesses, but "non-interval ⟹ not MDS" is
**not** claimed in general — only that it can fail. §3's exactness degrees are exact and elementary.
**§4 is the round's real content and is a re-description, not a theorem**: it re-partitions results
already proved (R-C′, R47's coverage, R48's trinomial reduction, R50/R51's witnesses) and asserts
that the open residue coincides with the rounding gap — which follows from R-C′'s statement, not
from any new argument. The Lam–Leung attribution in reading 5 is from the corpus's own citation and
was not checked at source. §5.1 names a literature I have **not** read. **The prize is not proved.**
