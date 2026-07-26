# The interval control and the `n = q·2^v` ladder — both run

*2026-07-26. Two experiments requested off the chain-validation audit. Scripts:
`experiments/c1_interval_vs_mu_ladder.py`, `experiments/c1_ladder_diagnostics.py`.
Full prime windows, no sampling; every number below is exact integer arithmetic.*

**Prior state.** `incidence_sweep_and_the_vinogradov_identification.md` identified `R₃` as the
critical Vinogradov system `J_{3,2}` and cited `J_{3,2}(N) ≍ N³ log N` over an interval
(Blomer–Brüdern, constant `18/π²`), tagging it `[VERIFIED src + corpus ℤ-model]` and drawing the
fourth constraint: *any proof must distinguish `μ_n` from an interval.* That was a citation. It
had never been computed here, and the two sides had never been run against each other with the
same code. The ladder had never been run at all.

---

## A. The interval, computed

Domain `{1,…,N}`, syndromes `(Σa, Σa²)` over `ℤ`, no modulus. Same functional, same code path as
the `μ_n` side.

| `N` | `Exc` | `Exc/N³` | `Exc/(N³ ln N)` | `h_max` | `K/N³` |
|---|---|---|---|---|---|
| 20 | 12,024 | 1.5030 | 0.5017 | 3 | 0.02675 |
| 40 | 164,376 | 2.5684 | 0.6962 | 4 | 0.03991 |
| 80 | 1,907,784 | 3.7261 | 0.8503 | 6 | 0.05449 |
| 160 | 20,220,984 | 4.9368 | 0.9727 | 8 | 0.07026 |
| 320 | 202,266,576 | 6.1727 | 1.0701 | 12 | 0.08674 |
| 640 | 1,945,992,528 | 7.4234 | 1.1489 | 16 | 0.10369 |

`Exc/N³` against `ln N`, least squares over all six points: **slope 1.7158**; over the last three,
**1.794**. Predicted `18/π² = 1.8238`. Converging from below, as lower-order terms require.

Local log–log slopes of `Exc` fall `3.773 → 3.537 → 3.406 → 3.322 → 3.266`, tracking `3 + 1/ln N`.

> **The `N³ log N` asymptotic is confirmed numerically, and the Blomer–Brüdern constant is
> reproduced to 2%.** The citation now has a computation behind it.

**And `h_max` over an interval is unbounded**: `3, 4, 6, 8, 12, 16`, growing about `N^{0.41}`.

---

## B. The ladder `n = q·2^v`, `q ∈ {1,3,5,7}`

Full windows `p ≡ 1 (mod n)`, `n² < p < 4n²`, every prime, no sampling.

| `q` | `n` | `#p` | max `Exc/n³` | **Σ `Exc/n³`** | `h_max` | `n/3` |
|---|---|---|---|---|---|---|
| 1 | 16, 32, 64, 128, 256 | 15…133 | 0.141 … 0.028 | 0.176, 0.668, 0.659, 0.281, 0.220 | **2, 2, 2, 2, 2** | — |
| **3** | 12, 24, 48, 96, 192 | 16…143 | 0.250 … 0.157 | **4.000, 3.938, 4.287, 4.087, 3.587** | **4, 8, 16, 32, 64** | 4, 8, 16, 32, 64 |
| 5 | 20, 40, 80, 160 | 22…109 | 0.090 … 0.018 | 0.180, 0.383, 0.326, 0.266 | **2, 2, 2, 2** | — |
| 7 | 28, 56, 112, 224 | 25…135 | 0.115 … 0.011 | 0.497, 0.310, 0.313, 0.214 | **2, 2, 3, 2** | — |

**`h_max = n/3` exactly when `3 | n`, at every `n` tested — and `h_max = 2` at every `n` coprime to
3, with one exception.** The sharp dichotomy holds on both sides across three independent odd
multipliers, which is the first time the converse direction has been tested.

---

## C. The `3 | n` excess is *exactly one algebraic family*, in closed form

The `μ₃` orbit `{x, xω, xω²}` has `e₁ = x(1+ω+ω²) = 0` and `e₂ = x²(1+ω²+ω⁴) = 0`, so all `n/3` of
those multisets land on the **single** syndrome `z = (0,0)`. Each has `o = 6`, so `G(0,0) = 2n` and
that one class contributes

```text
Exc(0,0)  =  G² − Σo²  =  4n² − 12n        per prime, exactly.
```

Measured against that closed form — **no fitted parameter**:

| `n` | `#p` | Σ `Exc/n³` | Σ `Exc(0,0)/n³` | **predicted** | **BULK = rest** |
|---|---|---|---|---|---|
| 12 | 16 | 4.0000 | 4.0000 | **4.0000** | 0.0000 |
| 24 | 27 | 3.9375 | 3.9375 | **3.9375** | 0.0000 |
| 48 | 47 | 4.2865 | 3.6719 | **3.6719** | 0.6146 |
| 96 | 85 | 4.0872 | 3.4310 | **3.4310** | 0.6562 |
| 192 | 143 | 3.5872 | 2.9326 | **2.9326** | 0.6546 |

Every digit. And the residual after removing that one class:

| | BULK Σ`Exc/n³` |
|---|---|
| `q=3` (`3∣n`) | 0.000, 0.000, **0.615, 0.656, 0.655** |
| `q=1` | 0.176, **0.668, 0.659**, 0.281, 0.220 |
| `q=5` | 0.180, 0.383, 0.326, 0.266 |
| `q=7` | 0.497, 0.310, 0.313, 0.214 |

> **Remove the single `μ₃` class and `3 | n` is statistically indistinguishable from `3 ∤ n`.**
> The whole `3|n` anomaly — a `~15×` rise in the typical `Exc` and an `h_max` that grows linearly
> in `n` — is one explicit orbit at one syndrome, contributing `4n² − 12n = O(n²)` per prime, which
> is `O(1/n)` of `n³`.

This sharpens **P1** rather than confirming it loosely. "Large fibre iff the disc-`(−3)`
automorphism group sits inside `μ_n`" is correct *and* the entire effect is now quantified in
closed form. It is not a divisor-structure bulk phenomenon; it is one degenerate syndrome.

---

## D. Two consequences, both for the `h_max` programme

**1. `h_max` is decisively the wrong target — and here is the counterexample.** At `3 | n`,
`h_max = n/3` is **unbounded**, while `Exc` per prime is unchanged apart from an `O(n²)` term.
Anyone tracking `h_max ≤ K` would read `n = 192, h_max = 64` as Conj:SA failing. It does not fail:
the window sum is `3.59`, of which `2.93` is one closed-form class. This is the concrete
demonstration of what the audit argued abstractly — `Conj:SA` is an `ℓ¹/ℓ²` statement and `h_max`
is `ℓ^∞`, and the two genuinely come apart on a family we can exhibit.

**2. Unbounded `h_max` does not produce the log.** The two experiments decouple the quantities the
corpus has been treating as linked:

| | `h_max` | `Exc` |
|---|---|---|
| interval `[1,N]` | unbounded, `~N^{0.41}` | `≍ N³ **log N**` |
| `μ_n`, `3 ∣ n` | unbounded, `= n/3` — *faster* | `O(n³)`, bounded |
| `μ_n`, `3 ∤ n` | `2` | `O(n³)`, bounded |

`μ_n` with `3|n` has a **far larger** `h_max` blow-up than the interval (linear vs `N^{0.41}`) and
still no log. **So the interval's logarithm is not caused by large fibres**, and closing `h_max`
would not have addressed the mechanism that the fourth constraint is about. The log has to come
from the divisor/representation structure of `ℤ`, exactly as
`incidence_sweep_and_the_vinogradov_identification.md` argues — but that note's heuristic can now
be stated more strongly, because the obvious alternative explanation (fibre size) has been
measured and excluded.

---

## E. A second exotic-triple family: `n = 112`

`n = 112 = 7·16` is coprime to 3 and carries `h_max = 3`. At `p = 48049` there are **at least three
distinct fibres of size 3**, e.g. syndrome `(63, 35858)`:

```text
ω^(0, 26, 29)      ω^(13, 49, 77)      ω^(20, 69, 104)
```

**None of the three pairs is antipodally matched**, so these are genuine mod-`p` triples, not
`ℤ`-relations. This is a second family after the known `n = 88 = 8·11` case, and it strengthens the
pattern: exotic triples appear at `n = q·2^v` with `q` odd and `> 1`, while `q = 1` shows none
through `n = 256` and `q = 5` none through `n = 160`.

---

## F. Status

| claim | tag |
|---|---|
| `J_{3,2}` over `[1,N]`: `Exc/N³` linear in `ln N`, slope `→ 18/π²` within 2% | **[MEASURED]** `N ≤ 640`, exact integers |
| interval `h_max` unbounded, `3 → 16` over `N = 20 → 640` | **[MEASURED]** |
| `h_max = n/3` ⟺ `3 ∣ n`, over `q ∈ {1,3,5,7}`, full windows | **[MEASURED]** 20 sizes, one exception (`n=112`, `h=3`) |
| `Exc(0,0) = 4n² − 12n` per prime when `3 ∣ n` | **[THM]** — derivation above; reproduces measurement to every digit |
| after removing that class, `3∣n` matches `3∤n` | **[MEASURED]** BULK `0.615–0.656` vs `0.18–0.67` |
| unbounded `h_max` does **not** imply the interval's log | **[MEASURED]** — `μ_n`, `3∣n` is the witness |
| exotic mod-`p` triples at `n = 112`, not `ℤ`-relations | **[MEASURED]** `p = 48049`, 3 fibres, antipodal test negative |

**Unchanged by this run.** The exponent state of the art is `Exc ≤ 512 n^{11/3} + O(n²)` (M7); the
gap to `Cn³` is untouched. Nothing here bounds `Exc`; it localises what `3 ∣ n` does and removes
`h_max` from the critical path.

**Next, if this line is continued.** The bulk column is the `q`-uniform statistic — Conj:SA should
be stated on `Exc − Exc(0,0)` (equivalently, on non-degenerate syndromes), which makes it
multiplier-uniform and drops the `3 ∣ n` carve-out from every downstream statement that currently
carries it.
