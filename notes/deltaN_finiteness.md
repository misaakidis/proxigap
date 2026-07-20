# The `κ=3` vacuity is arithmetic, not a regime effect — and it is finite

*2026-07-20. Corrects my own limitation paragraph in `targetE_is_deltaN.md` §5.
I read the vacuous rows as "the regime that matters is where the measurement
empties out". **That diagnosis is wrong.** The vacuity is a sporadic arithmetic
phenomenon with a finiteness theorem behind it, and the correction sharpens what
Target E actually requires.*

---

## The data

`n = 16`, `κ = 3`, every prime `p ≡ 1 (mod 16)` up to **6000** (92 primes):

| p | off-diag pairs | off `S` | annealed expectation |
|---|---|---|---|
| 17 | 13 032 | 39 744 | 49 062 |
| 97 | 3 072 | 1 440 | 2 027 |
| **113 … 337⁻** | 2 592 | **0** | 470–1 468 |
| 337 | 2 592 | 576 | 492 |
| **353 … 5 987** | 2 592 | **0** | 27–470 |

> **Only `p ∈ {17, 97, 337}` admit any off-diagonal sign completion. All 89 other
> primes give exactly `0`**, against annealed expectations of 27–1468.

Not monotone in `p` (97 nonzero, 113 zero, 337 nonzero), so **not** a `s/√p`
threshold. My §5 reading was a mis-diagnosis.

## Why: a finiteness theorem

Write `α = ∑ε_i r_i − ∑ε'_j r'_j ∈ ℤ[ζ_n]`, the char-0 lift of the sign-matching
condition.

1. The set of such `α` — over all multiset pairs and sign patterns — is **finite
   and independent of `p`**: it depends only on `n` and `κ`.
2. `α = 0` iff the signed multiset is antipodally paired
   (`Proxigap/ConverseBase.lean`, `vanishing_iff`). Since `R` is a transversal
   containing no antipodal pair, a *cross* pairing forces `c_i = r_i² = r'^2_j`,
   i.e. equal `c`-multisets — the **diagonal**. So off-diagonal solutions have
   `α ≠ 0` (barring internal cancellation from repeats, absent here).
3. A mod-`p` accident needs `𝔭 ∣ α` for some `𝔭 ∣ p`, hence **`p ∣ N(α)`**.
4. Each nonzero `α` has finitely many rational prime divisors of its norm, and
   there are finitely many `α`. **So the set of admitting primes is finite.**

The scan is exactly this prediction: a fixed 3-element set, with nothing new
appearing over an 18× extension of the range.

## What it changes

**1. At fixed `n`, Target E is trivially true for all but finitely many `p`** —
`LO = 0` exactly, not merely small. So *all* the content lives in the
**growing-`n`** limit. Measurements at fixed small `n` and large `p` — which is
most of what is cheap — test nothing.

**2. It explains the corpus's `δ_N = −1` rows.** `fold_moment_recursion.md`
§14.5's `(16,257,3) = −1.000`, and my `(193,16)`, `(257,16)`: these are not
unlucky parameter choices, they are the generic case at fixed `n`. `δ_N = −1` is
what one should *expect* to measure, and it carries no information.

**3. It sharpens the crux.** The prize needs `n ∼ √p`. As `n` grows the `α`-set
grows, the norms grow, and the admitting-prime set grows. The real question is
therefore **not** "is `LO ≤ C/s`" but:

> **How fast does the set of admitting primes grow with `n`?** Equivalently: for
> `n ∼ √p`, what is the density of `p` for which `∑ε_i√A_i ≡ ∑δ_j√B_j (mod p)`
> has off-diagonal solutions, and how many does a typical admitting `p` have?

That is a concrete question about prime divisors of norms of bounded-height
cyclotomic integers — a well-shaped arithmetic question, and much more specific
than the LO inequality it replaces.

## Correction to `targetE_is_deltaN.md` §5

That section's limitation paragraph reads: *"the rows closest to critical are
exactly the vacuous ones … the regime that matters is the one where the
measurement empties out."* **Withdrawn.** The vacuity is not a critical-regime
effect; it is this finiteness phenomenon, which is sporadic in `p` and vanishes
once `n` grows. The 9 informative rows of §5 remain valid — they are at `n` large
enough that the `α`-set is rich — but the *reason* the other rows are empty is
arithmetic, not regime.

---

## Measured: how the admitting set grows with `n` `[MEASURED]`

`experiments/deltaN_admitting_growth.py`, `κ = 3`, all primes `p ≡ 1 (mod n)` in
range:

| `n` | scan `X` | primes tested | **admitting** | **density** | max admitting | `n²` | max/`n²` |
|---|---|---|---|---|---|---|---|
| 8 | 30 000 | 796 | 1 | **0.13 %** | 17 | 64 | 0.27 |
| 16 | 30 000 | 399 | 3 | **0.75 %** | 337 | 256 | 1.32 |
| 32 | 30 000 | 205 | 17 | **8.3 %** | 4 993 | 1 024 | 4.88 |
| 64 | 12 000 | 46 | 28 | **61 %** | 9 473 | 4 096 | 2.31 |

*(the `n = 64` row is truncated at `X = 12 000`, so its count is a lower bound)*

**The density of admitting primes rises steeply in `n`: 0.13 % → 0.75 % → 8.3 %
→ 61 %.** And from `n = 16` on, the largest admitting prime **exceeds `n²`**.

## Verdict: the finiteness does NOT rescue Target E

The prize scaling is `n ∼ √p`, i.e. `p ∼ n²`. The question was whether the
admitting set dies before that point. It does not:

- at `n = 8` accidents die below `n²` (max 17 vs 64) — the finiteness bites;
- from `n = 16` they persist past `n²`;
- by `n = 64`, **a clear majority of primes in range admit**.

So the finiteness theorem is real, but it only bites in the **fixed-`n`,
`p → ∞`** limit — precisely the limit the prize does *not* live in. At `n ∼ √p`
accidental off-diagonal completions are the **norm, not the exception**, and
`LO` is genuinely nonzero there.

**Consequence.** Target E cannot be true for trivial (finiteness) reasons at the
prize scaling. It needs the actual bound `LO ≤ C/s`. The finiteness result
retains its diagnostic value — it explains every `δ_N = −1` row in the corpus and
tells you which measurements are worthless — but it is **not** a route to a
proof.

This is a negative result, and it is worth having: it closes a hope that the
`κ = 3` vacuity might have been a theorem in disguise.
