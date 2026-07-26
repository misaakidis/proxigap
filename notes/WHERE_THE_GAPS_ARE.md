# Where the gaps are — and why "reaching capacity" was never the target

*2026-07-26. Written to answer "I thought we can pretty much reach capacity". Sources:
`THE_RESIDUE.md` §0–§1 (Corrections 17 and 18), `degree_capacity_dichotomy.md`,
`audit_TR25-169.md`. Everything here is quoted or derived from the corpus; nothing is new.*

---

## The one coordinate that makes it clear

Put `m = (1−δ)n` (agreement), `k = ρn` (dimension), and

```text
        w = m − k = (1−δ−ρ)n ,        γ := w/n = 1−δ−ρ .
```

`γ` is the **gap to capacity**. It runs from `√ρ − ρ` at the Johnson radius down to `0` at
capacity. Everything in the campaign is a statement about a range of `γ`.

| `γ` (at `ρ = 1/2`) | region | status |
|---|---|---|
| `> 0.207 = √ρ − ρ` | inside Johnson | **PROVED** — classical, and still *the true unconditional frontier* |
| `0.032 … 0.207` | **the open window — this is the whole problem** | **OPEN** |
| `< ~0.032`, i.e. `γ = o(1/log n)` | within `Θ(1/log n)` of capacity | **FALSE** |
| `γ → 0` | capacity itself | **FALSE** |

---

## 1. Capacity is not a gap. It is disproved.

> `Λ_max ≤ poly(n)` is **FALSE** for `γ = o(1/log n)` — KKH, and the corpus **re-derives it from
> its own classification**: `Λ₀ = 2^{(H(ρ)/2)(1/γ)}`.

That formula is the point. `Λ₀` is the *condensate* — the `μ_{d₀}`-coset exchanges, which are
collisions in characteristic zero and survive every reduction. As `γ → 0` it blows up
exponentially. There is no conjecture to prove at capacity; the list is provably exponential there,
and our own machine-checked char-0 classification is what says so.

So the answer to "can we reach capacity" is **no, and nobody can** — the target was never capacity.
It is the band between the Johnson radius and the point where the condensate takes over.

**Related but separate:** Diamond–Gruen (ePrint 2025/2010) disproved the *unrestricted* BCIKS
capacity conjecture outright. Their counterexamples sit at `ρ → 0, δ → 1`, and they explicitly
propose restricting to constant rate — which is our regime. So that refutation does not touch us,
but it is a second, independent reason "capacity" is the wrong word for the goal.

---

## 2. The unconditional frontier is *still Johnson*

This is the correction most likely to be the source of the confusion, and it is in the corpus as
**Correction 18** (`window_both_ends.md`):

> The `γ ≳ 1/8` row — "one octave past Johnson, covered by the Delsarte LP" — is **VACUOUS. Do not
> count as coverage.** `ε = poly(n)` was proved *equivalent to the residue itself*
> (`eps_polynomial_attack.md`), so that row is conditional on the goal.

Together with **Correction 17** (the low end is `max(H/log₂p, H/(2log₂n))`, not `1/log n`):

> The honest open window at deployed parameters is `γ ∈ (0.032, 0.207)` — **width factor ≈ 6–8×,
> against the 2.5× the corpus had been claiming. The open problem is roughly three times wider
> than stated, wrong in both directions.**

And the near-term milestone that follows: *an unconditional bound at **any** `γ` below `√ρ − ρ`
would be the first crack in the Johnson threshold.* That is the real state of play — not "almost at
capacity", but "not yet one step past Johnson, unconditionally".

**What I said earlier needs this caveat.** I described the frozen strip as "a proved third radius
between Johnson and capacity". That is right for what it claims — but it is *fixed-word*,
*`p`-dependent* (`γ* = (1+log₂K)/(2log₂p)`, so the strip narrows as `p` shrinks and at Goldilocks
`n=2^24` the margin is 0.6 bits), and *in-box*. It is not an unconditional bound on `(R)` in the
window. Both statements are true; only the second answers "how far past Johnson can we prove
things in general", and the answer there is: not yet at all.

---

## 3. Where Conj:SA actually sits — and why it cannot close the window

`Conj:SA` is the `w = 2` face. So its `γ = 2/n → 0`: it lives at

```text
        δ  =  capacity − 2/n ,
```

which is **deep inside the region where `(R)` is FALSE** — `capacity − O(1/n)` is far closer to
capacity than the `capacity − Θ(1/log n)` where KKH's refutation already bites.

That is not a contradiction, and it is worth stating carefully because it is easy to misread:

- **`(R)` is false at `γ = 2/n`.** `Λ_max` there is exponential — `Λ₀ = C(n/4, m/4)` alone is.
- **`Conj:SA` is a different statement about that regime**: it bounds `Exc`, the *off-diagonal
  excess* of the third signed energy, an `ℓ²` quantity. It is measured true and may well be true.
- Both hold at once. Bounding the excess over an exponentially large diagonal says nothing about
  the diagonal.

This is the **degree–capacity dichotomy** (`degree_capacity_dichotomy.md`, verified 5/5), and it is
the sharpest gap statement in the corpus:

> **The domain where subgroup-exponential-sum technology can say anything (`w = O(1)`, i.e.
> `δ = capacity − O(1/n)`) and the domain where the list statement is open and true
> (`γ ∈ (0.032, 0.207)`) are DISJOINT — and the former lies strictly inside the refuted strip.**

So the earlier finding "Conj:SA does not deliver C1" is stronger than a method gap. It is a
**regime mismatch**: Conj:SA is not a weak version of the target, it is a statement about a
different part of the axis, on the wrong side of a boundary where the target is false.

---

## 4. The gaps, listed

**Gap 0 — the window is untouched.** No unconditional bound at any `γ < √ρ − ρ`. Johnson is the
frontier. Everything past it is conditional, fixed-word, `p`-dependent, or restricted to a sector.

**Gap 1 — the regime mismatch.** The fixed-`w` line (`R_3`, Conj:SA, the Halász closure) sits at
`γ = O(1/n)`, disjoint from the window. Improving subgroup exponential sums — even proving full
square-root cancellation at `w = 1,2` — does not reach it. `[THM-grade, verified]`

**Gap 2 — the moment barrier.** Within the window, no bounded-order moment controls worst-case
`|Γ|`: the loss `q^{(n−a+1)/r}` is exponential unless `r = Ω(n)`. Rules out the second-moment
family in principle. `[THM, elementary]`

**Gap 3 — the identification.** `|Γ| ≡ N_{4j}(z)` is `[DERIV/CONJECTURE]`, "not proved".

**Gap 4 — `m`-uniformity.** No transport theorem in `m` exists; `THE_RESIDUE.md:116` calls it
"the binding difficulty". Monotonicity moves `w`, complement duality swaps `m ↔ n−m`; neither
raises `m`.

**Gap 5 — the middle band on the `e₂` axis.** Past unique decoding there is a sector
`δ₂ ∈ (γ_c, δ]` of width `2δ−(1−ρ)` where neither THM sector applies (`STATUS_high_degree` T5).

---

## 5. So what is the honest headline?

Not "we nearly reach capacity". Capacity is false. The honest headline is:

> **The unconditional frontier is still Johnson. The prize is the band `γ ∈ (0.032, 0.207)`, about
> 6–8× wide. We have an exact computation of the list size in a `p`-dependent box past Johnson, a
> theorem saying the whole second-moment family cannot reach the band, and a theorem saying the
> exponential-sum programme is aimed at the wrong side of the axis. The band itself is open at
> every point.**

That is a defensible and interesting paper. "Approaching capacity" is not available and would not
survive a referee who knows the KKH strip.
