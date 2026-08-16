# THE PRIZE — ROUND 103: generating functions — the power sums *are* the Gauss periods, and the criterion reduces to one explicit exponential-sum bound
**2026-08-16.** Executing R102's U3. It works better than U1, it **subsumes the ternary criterion
entirely** rather than supplementing it, and it caught an error in R102 that I record first.

> **THE IDENTITY (exact).** `G_w(T) := ∏_{j<n}(1+T z_j(w))`, `z_j(w) = χ(wα^j)`. Then
> `p_m(z) = Σ_j z_j^m = Σ_{v∈μ_n} χ(mwv) = K(mw)`, so
>
> > **`log G_w(T) = Σ_{m≥1} (−1)^{m+1} (T^m/m)·K(mw)`** — **the power sums of `z` are exactly the
> > Gauss periods.**
>
> Hence `e_s(z(w))` is a universal (Newton) function of just `K(w), K(2w), …, K(sw)` — a sum of
> `C(n,s)` terms determined by `s` exponential sums.
>
> **THE BOUND.** Coefficientwise domination in the exponential formula (only `m ≤ s` enter, so
> `mw ≠ 0`):
>
> > **`|e_s(z(w))| ≤ [T^s](1−T)^{−B} = C(B+s−1, s)`, `B := max_{1≤m≤s}|K(mw)|`.**
>
> **THE ASSEMBLY.** `p·N(λ) = C(n,s) + Σ_{w∈𝔽_p^*/μ_n} e_s(z(w))·K(−wλ)`, giving
> **`N(λ) ≤ C(n,s)/p + C(B+s−1,s)·κ`** with `κ = 1/√n` for `λ ≠ 0` and `κ = 1` for `λ = 0`.
>
> **THE TARGET, fully explicit.** The binding case is `λ = 0` — the crystal class, where the
> ternary criterion lives. It needs `C(B+129,130) ≤ 2^{127}`, i.e.
>
> > **`max_{1≤m≤130} |Σ_{v∈μ_{256}} e_p(mwv)| ≤ 39 = n^{0.6607}` for every `w`.**
>
> **That single bound would close the ternary criterion outright** — including `λ=0` — and pin
> `δ* ≤ 0.4921875` unconditionally against all coset-structured attacks. **`n^{2/3} = 40.32` just
> misses, by a factor 1.034.**

---

## 1. The correction to R102 (U1 is `λ ≠ 0` only)

U1's `√n` gain came from `Σ_{cosets w}|K(−wλ)|² = p − n`, which uses that `w ↦ −wλ` permutes the
cosets. **At `λ = 0` that fails**: `K(−w·0) = K(0) = n` for *every* coset, so
`Σ_w |K| = p−1`, not `p/√n`, and **the gain vanishes.**

> **And `λ = 0` is the crystal class** — the one the whole criterion is about.

R102's verification passed at `(8,41,4)` only by luck: the bound read `6.01` against a truth of `6`.
Re-derived and re-verified with the exception split out, **both bounds now hold at all six cells**:

| `(n,p,s)` | `N(0)` | `max_{λ≠0} N` | bound `λ≠0` | ok | bound `λ=0` | ok |
|---|---|---|---|---|---|---|
| (8,17,4) | 6 | 5 | 6.3 | ✓ | 10.2 | ✓ |
| (8,41,4) | 6 | 2 | 5.1 | ✓ | 11.4 | ✓ |
| (8,73,4) | 6 | 2 | 8.2 | ✓ | 21.5 | ✓ |
| (16,97,6) | 136 | 92 | 154.6 | ✓ | 370.8 | ✓ |
| (16,97,8) | 198 | 146 | 226.4 | ✓ | 507.7 | ✓ |
| (16,113,6) | 72 | 71 | 73.0 | ✓ | 79.3 | ✓ |

The `√n` gain is real and survives — but only off the crystal class, which is why the crossover
below is computed at `λ = 0`.

## 2. Why this route is different from everything before it

Every previous formulation *reduced to* the ternary criterion (R88, R89, R91) or *assumed* it (R87,
R94). This one **bounds `N(0)` directly**, and `N(0) = crystal + extras` where the extras *are* the
ternary criterion. So:

> **A sufficient Gauss-period bound replaces the ternary criterion rather than supplementing it.**
> No lattice statement, no exceptional primes, no Dvornicich–Zannier — one exponential-sum
> estimate.

That is the first time the programme has had a single, standard, citable analytic statement whose
proof would close the attack side outright.

## 3. The crossover, and the recurring exponent

| `B = max\|K\|` | `\|e_s\| ≤ C(B+129,130)` | vs `2^{127}` |
|---|---|---|
| 16 (`= √n`, the typical size) | `2^{66.4}` | **60 bits of room** |
| 32 | `2^{110.1}` | 17 bits of room |
| **39** | `≈2^{127}` | **the crossover** |
| 40.3 (`= n^{2/3}`) | just over | **misses by 1.034×** |
| 64 | `2^{171.8}` | fails by 45 bits |
| 256 (trivial) | `2^{350.6}` | fails by 224 bits |

> **`n^{2/3}` is exactly the exponent of Garcia–Voloch / Heath-Brown–Konyagin** for
> `|H ∩ (H+μ)|` (R92, and the literature search) — and here it lands one unit short. The session's
> razor-thin pattern again, now at a factor of 1.034.

**Feasibility, honestly.** Bounding `max_{x≠0}|Σ_{v∈H}e_p(xv)| ≤ |H|^{0.66}` for
`|H| = 256 = p^{0.0314}` is a Bourgain–Konyagin-type statement with savings `δ ≈ 0.34`, and
`δ(ε)` degrades badly as `ε → 0`. **This is very likely beyond current technology.** What has
changed is not the difficulty but the *statement*: it is now one line, standard, and in a subject
with an active literature — where the criterion, in its lattice or exceptional-prime forms, was not.

## 4. Fences

The identity in §0 and the domination bound are proved and verified (all six cells, both cases). The
assembly's `λ≠0` constant `1/√n` is Cauchy–Schwarz and is lossy — it discards all correlation
between `e_s(z(·))` and `K`. The crossover `B ≤ 39` is exact arithmetic given `s = 130`, which
carries R83 §4's one-index ambiguity (at `s = 129` it shifts by well under a unit). **`B` is a
maximum over `w` and over `m ≤ s`**; a bound holding for *typical* `w` would not suffice, since the
adversary chooses the configuration — though `N(0)` does not depend on `w`, so an averaged bound
over `w` may in fact be enough, and I have **not** worked that out. §3's feasibility judgement is
mine and not a theorem. **The prize is not proved.**
