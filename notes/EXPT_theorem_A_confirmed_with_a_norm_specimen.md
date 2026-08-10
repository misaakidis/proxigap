# **THEOREM A CONFIRMED — and with the trophy.** The 1-sparse count at `u=16, k=8, d=7` dies as
# predicted (`672 → 32 → 16 → 0` at `p = 17, 257, 769, 2081`), but **it is not yet `0` at
# `p = 769`**. Per the stated caveat I extracted the witness and evaluated in char `0`:
# **`B = \{0,1,2,4,7,8,11\}`, `σ_3(B) = 1 − 2ζ^2 + 2ζ^3 − ζ^4 − ζ^5 ∈ ℤ[ζ_{16}]` — NONZERO, so
# Theorem A is NOT refuted — and `\mathrm{Norm}(σ_3(B)) = 769` EXACTLY, a prime, multiplicity `1`.**
# **`p = 769` is a norm divisor, and it is the norm.** The norm-ledger mechanism is confirmed with
# a live specimen. At `p = 2081` the count is `0` at every one of the `16 640` (position, scalar)
# pairs — the clean kill.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic; the char-`0` step is
integer arithmetic in `ℤ[ζ_{16}]` and an exact resultant against `Φ_{16}(x) = x^8+1`.*

## 1. The kill-test

All `8` window positions × all `p−1` scalars, `u = 16, k = 8, d = 7`. (`1`-sparse in
`a`-coordinates is `1`-sparse in `M`-coordinates: `a`-position `t_a` ↔ `M`-index `8−t_a`, so the
level-1 condition is exactly `σ_{t_a}(B) = 0`.)

| `p` | words tested | max `B_7` per `a`-position `0..7` | # nonzero classes | **global max** |
|---|---|---|---|---|
| `17` | `128` | `0, 672, 352, 464, 464, 352, 672, 0` | `96` | `672 = 16·42` |
| `257` | `2048` | `0, 0, 32, 32, 32, 32, 0, 0` | `1024` | `32` |
| `769` | `6144` | `0, 0, 0, **16**, **16**, 0, 0, 0` | `1536` | **`16`** |
| `2081` | `16 640` | `0, 0, 0, 0, 0, 0, 0, 0` | **`0`** | **`0`** ✔ |

Independent cross-check by direct subset enumeration (`σ_3(B) = 0` over all `C(16,7) = 11440`
`7`-subsets): `32` subsets at `p=257` (`2` orbits), `16` at `p=769` (**`1` orbit**), **`0` at
`p=2081`** — matching the word counts exactly.

> **The predicted collapse is real and monotone (`672 → 32 → 16 → 0`), and complete by `p = 2081`.
> The `a`-positions `0` and `7` are `0` at every prime, including `p=17` — `σ_0 = 1` and
> `σ_7 = \prod B ≠ 0` can never vanish, in any characteristic.**

## 2. The witness at `p = 769` — Theorem A holds, and the norm is the prime itself

`B = \{0,1,2,4,7,8,11\}` (exponents; `β_i = ζ_{16}^{\,i}`), from the `a`-position-`3` row.

> **`σ_3(B) = 1 − 2ζ^2 + 2ζ^3 − ζ^4 − ζ^5`** — coefficient vector `(1,0,−2,2,−1,−1,0,0)` on the
> `ℤ`-basis `1,ζ,…,ζ^7` (using `ζ^8 = −1`). **NONZERO.**
>
> **`\mathrm{Norm}_{ℚ(ζ_{16})/ℚ}(σ_3(B)) = \mathrm{Res}(σ_3, x^8+1) = 769`**, and
> `769 = 769^1` is prime. **So `769 \mid \mathrm{Norm}` with multiplicity `1`.**

- **Theorem A is NOT refuted**: the vanishing at `p = 769` is a reduction accident, not a char-`0`
  vanishing. The parity argument (`b = 7` all-ones, `\binom{7}{j}` odd, no vanishing sum of an odd
  number of `2`-power roots of unity) stands on this specimen.
- **The norm-ledger mechanism is confirmed with a live specimen**, and in the sharpest possible
  form: `p` is not merely *a* divisor of the norm, it **is** the norm. `769` is exactly the kind of
  prime the finite norm-divisor list is there to hold.

**Method note.** The char-`0` evaluation is pure integer arithmetic: accumulate `ζ^{i+j+k}` over the
`\binom{7}{3} = 35` triples with exponents reduced mod `16` and the sign flip `ζ^{m+8} = −ζ^m`,
then take an exact `sympy` resultant against `Φ_{16}`. No floating point, no field tables.

## 3. Standing

**BIT-GAIN 0.0000.** One theorem confirmed against its sharpest available test, one mechanism
given a specimen.

Owned: the **Theorem-A kill-test** at `u=16` over `p = 17, 257, 769, 2081` and all
`8 × (p−1)` `1`-sparse classes — count `672 → 32 → 16 → 0`, clean kill at `p=2081`, with the
`a`-position `0`/`7` rows identically zero at every prime; and the **char-`0` witness**
`σ_3(\{0,1,2,4,7,8,11\}) = 1 − 2ζ^2 + 2ζ^3 − ζ^4 − ζ^5 ≠ 0` with
**`\mathrm{Norm} = 769` exactly**.

**Not claimed:** that `2081` is above the last norm divisor (the ledger is finite but I have not
enumerated it); anything at `u ≠ 16`. The `p = 257` row has `2` orbits and would yield a second
specimen at negligible cost if one is wanted.
