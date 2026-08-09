# The bit budget: 138.3 bits for the whole proof, and what shape of argument fits in it

*My own derivation, from the prize statement and Stirling only. Script:
`experiments/orch_bit_budget.py`. Nothing carried; every number re-derived.*

## 1. The four numbers

At the prize parameters — `n = 2^20`, `q = 4096`, `|F| < 2^256`, `ε* = 2^-128`:

| quantity | log₂ |
|---|---|
| configurations, at the biggest layer `C(n, n/2)` | 1,048,565.7 |
| checksum tuples, `q · log₂|F|` | **1,048,576.0** |
| average configurations per tuple (annealed) | **−10.3** |
| what the prize permits, `ε*·|F|` | **128.0** |

The first two are equal to within the Stirling term — that is not a coincidence, it is the
definition of `q`. **The knife edge is the statement that there are exactly as many configurations
as there are checksum values.**

> **TOTAL BUDGET = 128.0 − (−10.3) = 138.3 bits.**

That is everything. A complete proof of the prize is allowed to be sloppier than the truth by
138.3 bits, and not one bit more.

## 2. What that budget forbids

Spread over `n = 2^20` coordinates, 138.3 bits is

  **1.32 × 10⁻⁴ bits per coordinate — an allowed inflation of 1.0000914× per coordinate.**

> **There is no per-coordinate slack.** Any technique that enlarges the search space by a constant
> factor per coordinate — even a factor as small as 1.001 — is dead before it starts.

This retro-explains every closure in this program at once:

| route | per-coordinate cost | total | over budget |
|---|---|---|---|
| difference collapse (0/1 → ternary) | `3/2` | 613,377.6 bits | **4,434×** |
| trivial volume count `3^n` | `3` | 1,661,953.6 bits | 12,017× |
| successive minima, measured `λ_i = 1` | `3` | 1,661,953.6 bits | 12,017× |

The difference trick is the instructive one. It **extracts all 4,096 conditions in full** —
`log₂(3^n) − log₂(p^q) = 1,661,953.6 − 1,048,576 = 613,377.6` — and still loses by 613,250 bits,
because it paid `3/2` per coordinate *up front* to convert a max over fibres into a single count.
**The loss is not a failure to use the conditions. It is the price of eliminating the max.**

## 3. What the budget permits — and this is the whole target

`log₂ n = 20`. So:

| candidate bound | cost | fits in 138.3? |
|---|---|---|
| `Λ_max ≤ n · average` | 20 bits | **yes** |
| `Λ_max ≤ n² · average` | 40 bits | **yes** |
| `Λ_max ≤ n⁶ · average` | 120 bits | **yes** |
| `Λ_max ≤ (3/2)^n · average` | 613,377.6 bits | no |

> **THE PRIZE IS EXACTLY THIS: prove `Λ_max ≤ poly(n) × annealed`, with the polynomial of degree
> up to 6.** Anything polynomial fits comfortably; anything exponential in `n` misses by five
> orders of magnitude. There is no middle ground, because there is nothing between `n^6` and
> `(3/2)^n` that any of these routes produces.

That is a sharper target than "bound `Λ_max`", and it is a **max-to-average comparison** — the
loss must be paid in `log n`, never in `n`.

## 4. What this says about the program's closures

Every route closed here failed in the same currency, and the budget names it:

- **fold dévissage** (`ORCH_bourbaki_reformulation.md`, Theorem C): the box is a fixed point, so
  each level re-incurs a per-coordinate cost. Exponential.
- **difference collapse** (`ORCH_escaping_the_fixed_point.md`): `3/2` per coordinate. Exponential.
- **successive minima** (`ORCH_minima_profile_result.md`): all `λ_i = 1`, so the bound degenerates
  to the volume count. Exponential.
- **norm ledgers / ideal norms** (`ORCH_ideal_norm_ledger.md`): decides emptiness, not size, and at
  the prize every admissible prime divides something. Vacuous, not merely lossy.
- **anticoncentration** (`ORCH_anticoncentration_adjudication.md`): bounds one form; the joint over
  4,096 forms is the entire difficulty.

None of them is a near miss. **They are all off by roughly the same 10⁵ factor**, because they all
pay per coordinate and the budget is per proof.

## 5. My position, stated honestly

I do not have a route. What this note establishes is a **filter**, not a lead: any candidate
argument can now be priced in one line before it is developed, by asking what it costs per
coordinate. If the answer is anything but `1 + O(log n / n)`, it cannot close the prize regardless
of how elegant it is.

The one shape that fits the budget and has not been closed is **Proposition A** of
`ORCH_bourbaki_reformulation.md`: `Λ_max = μ_S(R)`, the minimal number of generators of the box
algebra over the band subalgebra. That is an **equality**, so it costs nothing, and a generating
set of size `poly(n)` would be exactly a `poly(n)` bound. Its difficulty is constructive rather
than analytic, and it is unpriced.

**BIT-GAIN 0.0000.** This is arithmetic on the prize statement, not a bound. It proves nothing
about `Λ_max` and moves `δ*` not at all.
