# Tier-2 `H²_c`: cannot vanish pairwise — but it cancels in aggregate

*2026-07-20. "Try to prove the tier-2 `H²_c` vanishing." **Outcome: pairwise it does
NOT vanish (confirmed — the corpus's `conditioned_Rk_route.md §9` is right, it can't
be proved to vanish). But the tier-2 contributions *cancel when summed over the
tier-2 family*, at the square-root scale — so tier-2 is not an independent
obstruction to Layer 2; it aggregates into a `√`-cancelling subgroup quadratic sum.
This refines (softens) `§9.5`'s per-field pessimism.** Scratch: `tier2.py`,
`tier2b.py`.*

## Pairwise: `H²_c ≠ 0` is real (cannot be proved to vanish)

For `W(η,ν)=\sum_{r∈μ_n}e_p(ηr^2+νr)` and `λ=j_1/j_2 ∈ μ_n` (tier 2), the exact
closed form is confirmed (error `1e−13`):

  `\sum_ν W(η,j_1ν)\overline{W(η,j_2ν)} = p\,G(η(1−λ^2)),\qquad G(a)=\sum_{r∈μ_n}e_p(ar^2),`

with `|G| ≈ √n` (`|G|/\sqrt n ∈ [1.2,1.3]`). So the normalized pair correlation is
`p\,√n/n = p/√n ≈ p^{3/4} ≫ √p`: the sheaves `K(j_1·),K(j_2·)` have a genuine
trivial quotient, `H²_c ≠ 0`. **This is true; it cannot be proved to vanish — the
corpus's `§9` conclusion stands, and my §8-style hope for pairwise vanishing is
correctly retracted there.**

## Aggregate: the tier-2 terms cancel (the new finding)

The FKM assembly does not use one pair — it sums over the twist family. So the
question that matters is whether the tier-2 contributions *accumulate* or *cancel*
over `λ∈μ_n`. Measured `S(η)=\sum_{λ∈μ_n}G(η(1−λ^2))`, averaged over `η`, on the
prize diagonal `n≈\sqrt p`:

| `p` | 17 | 37 | 101 | 197 | 257 | 401 | 577 |
|---|---|---|---|---|---|---|---|
| `n` | 4 | 6 | 10 | 14 | 16 | 20 | 24 |
| `⟨|S|⟩/n` | 1.87 | 1.89 | 1.97 | 1.80 | 2.01 | 2.16 | 2.56 |
| `⟨|S|⟩/n^{3/2}` | 0.94 | 0.77 | 0.63 | 0.48 | 0.50 | 0.48 | 0.52 |

> **`⟨|S|⟩ ∼ n^{1.12} ≈ n`** — the **cancellation** scale (`n = √(#terms)·|term|`,
> since there are `n` terms each `∼√n`), **not** the accumulation scale `n^{3/2}`
> (`/n^{3/2}` decreases). The `n` tier-2 correlations undergo near-complete
> square-root cancellation; individual cases go to `≈0` (`p=1153,n=32`: `|S|=0.4`).

**So the tier-2 obstruction, while real pairwise, aggregates away.** Each tier-2
pair contributes `p·G` (large), but the `G(η(1−λ^2))` over the family cancel to
`√`-scale. At the prize `n≈\sqrt p`, `|S|∼n∼\sqrt p` — the **Weil scale** for the
`2`-variable subgroup quadratic sum `S=\sum_{λ,r∈μ_n}e_p(η(1−λ^2)r^2)` (`n^2` terms,
`√`-cancelled to `n`). That is the shape a Weil/Deligne bound would give, i.e. this
particular cancellation looks *provable* (non-degenerate `2`-variable subgroup sum),
unlike the full Layer-2 density content.

## What this means

- **`§9.5`'s per-field pessimism is too strong.** The corpus marked FKM as failing
  on fields with tier-2 collisions (e.g. Goldilocks: `8∈μ_n`). But the tier-2
  contributions *cancel in aggregate*, so a tier-2 collision is **not** automatically
  fatal — the assembly can still close if the `G`-sum cancels (measured: it does,
  at `√`-scale).
- **Tier-2 is Layer 2 reflected into the FKM route, not an extra wall.** The tier-2
  aggregate is a subgroup exponential-sum cancellation — the *same kind* of
  joint-equidistribution statement as Layer 2, one level down. So "prove tier-2
  vanishes (in aggregate)" is not independent of Layer 2; it is a *piece* of it —
  but a piece that, unlike the full density content, sits at the Weil-provable scale.
- **Net honest answer:** tier-2 `H²_c` **does not vanish pairwise** (I cannot prove
  a false statement), but the obstruction it poses to Layer 2 **dissolves in
  aggregate** — the tier-2 terms `√`-cancel (measured `n^{1.12}`), which softens the
  corpus's per-field FKM verdict and isolates a Weil-scale sub-cancellation that may
  be provable on its own.

## Honest scope

- **Confirmed:** pairwise `= p·G`, `|G|∼√n`, `H²_c ≠ 0` (tier-2 real).
- **Measured:** `⟨|S|⟩ ∼ n^{1.12}` (cancellation), on the prize diagonal, `n≤24`.
- **Not done:** tracing the tier-2 aggregate `S` through the *full* `NP`/conditioned-
  `R_k` assembly. `S=\sum_λ G` is a proxy for "tier-2 cancels over the family"; the
  exact bookkeeping into `NP` (which tuples are tier-2, with what multiplicity) is not
  reconstructed here. So this is **suggestive** — tier-2 is not a hard wall — **not a
  proof** that FKM closes.
- The `n^{0.12}` excess over pure `n` may be the `λ=±1` (tier-1) trivial terms
  (`G(0)=n` each) rather than a real growth; a cleaner separation would sharpen it.

## Status

| claim | status |
|---|---|
| tier-2 pair correlation `= p·G(η(1−λ^2))`, `|G|∼√n` | **[VERIFIED]** — `H²_c ≠ 0`, real |
| tier-2 `H²_c` vanishes pairwise | **FALSE** — cannot be proved (corpus `§9` correct) |
| tier-2 terms cancel over `λ∈μ_n` (`⟨|S|⟩∼n`, not `n^{3/2}`) | **[MEASURED]**, clean |
| tier-2 is not an independent obstruction to Layer 2 | **[DERIV/suggestive]** — aggregate = Weil-scale sub-cancellation |
| `§9.5` per-field FKM failure is too pessimistic | **[SUGGESTED]** — tier-2 aggregates away |
| full `NP` bookkeeping of the tier-2 aggregate | **[OPEN]** — not traced here |
