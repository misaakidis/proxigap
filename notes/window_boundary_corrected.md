# Correction 17: the window's lower boundary is set by the FIELD, not the domain — when `p < n²`

*2026-07-21. Prompted by the prime-gaps pointer. Prime **gaps** do not connect (see §4), but
chasing where prime **size** enters found a genuine error in a statement the corpus has been
quoting all along. The open window's lower boundary is `max(H/log₂p, H/(2log₂n))`, and **which
term binds depends on `p` vs `n²`** — putting the two families of deployed fields on opposite
sides of a real boundary.*

---

## 1. Two lower boundaries, not one

Below either of these, `Λ_max` is large and the challenge fails:

| boundary | condition | set by |
|---|---|---|
| **saturation** | `A = C(n,m)/p^w ≤ 1` ⟺ `γ ≥ H(μ)/log₂p` | **the field size** |
| **condensate** | `log₂Λ₀ ≤ log₂n` ⟺ `γ ≥ H(μ)/(2log₂n)` | **the domain size** |

The active boundary is the **larger**. Saturation binds ⟺ `log₂p < 2log₂n` ⟺ **`p < n²`**.

The corpus has been quoting the window as `(1/log n, 1/8)` throughout. **That is only correct when
`p > n².`**

## 2. Deployed fields sit on opposite sides

**[VERIFIED]** with `μ = 1/2` (`H = 1`):

| field | `n` | `γ_sat = 1/log₂p` | `γ_cond = 1/(2log₂n)` | binds |
|---|---|---|---|---|
| **BabyBear / M31** (`2^31`) | `2^16` | **0.0323** | 0.0312 | **saturation** |
| **BabyBear / M31** (`2^31`) | `2^20` | **0.0323** | 0.0250 | **saturation** |
| **BabyBear / M31** (`2^31`) | `2^24` | **0.0323** | 0.0208 | **saturation** |
| **Goldilocks** (`2^64`) | `2^16` | 0.0156 | **0.0312** | **condensate** |
| **Goldilocks** (`2^64`) | `2^20` | 0.0156 | **0.0250** | **condensate** |
| **Goldilocks** (`2^64`) | `2^24` | 0.0156 | **0.0208** | **condensate** |

> **The 32-bit fields (BabyBear, KoalaBear, Mersenne31) are saturation-limited; the 64-bit field
> (Goldilocks) is condensate-limited.** They are on opposite sides of `p = n²`, and the mechanism
> that bounds them is different.

At deployed `p = 2^31, n = 2^20` the window's low end is `1/31 = 0.0323`, **not** `1/20 = 0.05`.

## 3. What changes, and what does not

**Changes.** The correct statement of the open window is

```
    γ ∈ ( max( H(μ)/log₂p ,  H(μ)/(2log₂n) ) ,  1/8 )
```

and the two regimes have different *characters*: the saturation boundary is a **density** effect
(below it, `A > 1` and the counting heuristic itself predicts a large `Λ_max` — the failure is
soft and expected), while the condensate boundary is an **arithmetic** one (KKH; the failure is
structural). So in the 32-bit regime the binding obstruction is not the condensate at all.

**Does not change.** The pincer (`global_fourier_pincer.md`) survives with adjusted constants:
block-local arguments still save `Θ(γn)`, which still vanishes at the low end; the global route
still needs `γ < 1/√p`, still impossible since `p > n`. And the residue is unaffected in
substance — only the numerical location of its hard endpoint moves.

**A design consequence worth stating.** Since the boundary is `max(·,·)`, it is *minimised* — the
open window is *widest*, i.e. the most territory is available — when the two terms are equal, at
`p = n²`. For `n = 2^20` that is `p ≈ 2^40`. Both deployed families are off that optimum in
opposite directions: BabyBear/M31 are field-limited, Goldilocks is domain-limited.

## 4. Prime gaps specifically: no connection found

I looked for one. Upper bounds on prime gaps (Bertrand; Hoheisel; Ingham; Baker–Harman–Pintz
`p^{0.525}`; `√p log p` under RH; Cramér `(log p)²`) would matter if we needed a prime with
prescribed properties in a short interval. We do not:

- **Existence of an admissible prime** is Linnik (`p_min(n) < n^L`), not a gap question, and is
  already used (Kambiré constructs bad primes that way).
- **Worst-case over `p`** is the challenge's quantifier, so density or gap statements about *good*
  primes cannot help — they would prove an average-case result, and averaging over `p` is
  Fubini-circular (recorded).
- **The `(R6)` mechanism** — each fixed configuration is bad for only the finitely many primes
  dividing its syndrome norm — is the closest thing, and it fails on volume: there are `≈ 4^n`
  configurations against `≈ X/(φ(n)log X)` primes, so the averaging needs `X ≳ 4^n`.

**Where primes do enter is size, not spacing:** `log₂p` is the field's information capacity per
constraint, and §1 shows it sets the window boundary whenever `p < n²`.

## 5. Net

- **[VERIFIED] Correction 17:** the window's low end is `max(H/log₂p, H/(2log₂n))`; the corpus's
  `1/log n` is right only for `p > n²`.
- **32-bit deployed fields are saturation-limited, Goldilocks is condensate-limited** — different
  binding mechanisms, a real and previously unstated design distinction.
- The window is widest at `p ≈ n²`; both deployed families miss it, in opposite directions.
- Prime **gaps** do not bear on the problem; prime **size** does, and that is where the correction
  came from.
