# THE PRIZE — ROUND 362 (long computational run): **the antipodal pencil is NOT T4's extremal, and T4's true margin may be ~0.4 bits rather than 2.85** — a search over pencils at rung 2 (`n = 14,16,18,20`, exact, `p > 10^6`) finds monomial pencils beating the antipodal one at **every** order, by `1.65`–`5.46` bits; the winners decode uniformly: `(x^{s_0+j-1},\,x^{k})` with `j = m/2` — **they read the *middle* elementary symmetric function of the complement** (`h_j(S) = (-1)^je_j(S^c)`, R320), a family the campaign has never studied, versus the crystal's `j = 1`; **`\mathrm{argmax}_j` is the middle in 5 of 5 smooth orders** (`n = 12,16,20,24,28 \Rightarrow j = 3,4,5,6,7`), with family/crystal ratios `3.8, 10.4, 13.2, 16.5` growing in `n`; **random pencils give at most `1` bad `γ`** — all structure is in sparse pencils, as the campaign always claimed; the mitigating discovery is that **collisions collapse the family unpredictably** (`84.6\%` of the family becomes distinct `γ` at `n=16`, `24.5\%` at `n=20`, and **`0.1\%` at `n=18`**), so family size is a very loose bound; but the *gap* between extremal and antipodal bad-`γ` counts is **stable at `2.46` and `2.43` bits** (`n=16, 20`), and extrapolating it to the prize gives `2^{126.6}` against an allowance of `2^{127}` — **a margin of `≈0.4` bits where R331 assumed `2.85`**; consequently **R331's nomination of the antipodal pencil as T4's extremal candidate is retracted**, and R361's obligation T4-b is generalized from `j = 2` to **all `j`, plus the distinct-value image**

> **CORRECTED IN ROUND 364 (2026-08-19).** The pencil landscape measured here fixes `m = n/2`,
> i.e. `s_0 = n/2`, `k = n/2-2` — rate `1/2 - 2/n`, **not** the prize's rate `1/2`. R364-C shows
> the `γ`-image is quantised to a grain `n/\gcd(j+1,n)`, which at the middle index is `n` for
> that shape but **exactly `4`** at the prize's shape (`m = n/2-2`). The "middle pencil beats
> the antipodal at 4/4 orders" finding is therefore *shape-specific*: re-measured at rate `1/2`
> the antipodal pencil **wins** at `n = 12, 16` and the gap does not grow.
**2026-08-19.** Long computational round, at the user's invitation to run hypothesis tests.
Scripts: `experiments/t4_extremal_search_20260819.py`, `ej_families_20260819.py`,
`ej_big_20260819.py`. All arithmetic exact over `𝔽_p`, `p ≡ 1 \bmod n`, `p > 10^6` (chosen to
kill the small-`p` background R142 warned of, and verified `p`-independent in R361).

---

## 1. The search (A): pencils at rung 2

Using 361-D's exact criterion — solvability iff the `2\times2` determinant of the two interpolant
coefficients vanishes, `γ` then determined — the bad-`γ` count was computed for **every** monomial
pencil `(x^{d_1},x^{d_2})`, `d_i ∈ [k,n)`, plus `1500` sparse two-term pencils and `200` fully
random ones, at each order.

| `n` | `s_0` | `k` | antipodal `(x^{s_0},x^{s_0-2})` | **best found** | winner | gap |
|---|---|---|---|---|---|---|
| 14 | 7 | 5 | **1** | **44** | 2-term | `5.46` bits |
| 16 | 8 | 6 | **41** | **225** | `(x^{11}, x^{6})` | **`2.46`** |
| 18 | 9 | 7 | **55** | **173** | 2-term | `1.65` |
| 20 | 10 | 8 | **121** | **651** | `(x^{14}, x^{8})` | **`2.43`** |

**Random pencils: at most `1`** — the determinant is one equation in `𝔽_p`, so a generic pencil
has `\binom{n}{s_0}/p ≈ 0` witnesses. *All* of T4's content lives in sparse pencils, which is the
campaign's oldest empirical law, now measured on the pencil side.

**The winners decode uniformly.** Since `x^{m}\bmod V_S` has leading coefficient
`h_{m-s_0+1}(S)`, the pencil `(x^{s_0+j-1}, x^{k})` has family `\{S : h_j(S) = 0\}`, and by
R320's complement identity `h_j(S) = (-1)^je_j(S^c)`. At `n=16`: `j = 4`, `|S^c| = 8`; at `n=20`:
`j = 5`, `|S^c| = 10` — in both cases

> ### `j = m/2`: **the extremal pencil reads the *middle* elementary symmetric function of the complement.** The crystal is `j = 1`. The campaign has studied `j=1` (and its parity refinement) for 250 rounds and has never looked at the middle.

## 2. The families (B): `\#\{T : |T| = m,\ e_j(T) = 0\}`, all `j`, `m = n/2`

| `n` | crystal `j{=}1` | `\max_j` | `\arg\max j` | ratio | family rate | crystal rate |
|---|---|---|---|---|---|---|
| 12 | 24 | 116 | **3** | 4.83 | 0.5715 | 0.3821 |
| 14 | 2 | 2 | 1 | 1.00 | 0.0714 | 0.0714 |
| 16 | 70 | 266 | **4** | 3.80 | 0.5035 | 0.3831 |
| 18 | 128 | 668 | 4 | 5.22 | 0.5213 | 0.3889 |
| 20 | 256 | 2652 | **5** | 10.36 | 0.5686 | 0.4000 |
| 22 | 2 | 112 | 3 | 56.00 | 0.3094 | 0.0455 |
| 24 | 1420 | 18748 | **6** | 13.20 | 0.5914 | 0.4363 |
| 26 | 2 | 28 | 3 | 14.00 | 0.1849 | 0.0385 |
| 28 | 3436 | 56632 | **7** | 16.48 | 0.5639 | 0.4195 |

`\arg\max_j = m/2` **exactly** at all five smooth even orders (`12,16,20,24,28`). Orders `n = 2q`
with `q` prime (`14, 22, 26`) are degenerate — their crystals are a single scaling orbit.
Family/crystal ratios **grow**: `3.8 \to 10.4 \to 13.2 \to 16.5`.

## 3. The mitigation (C): collisions

T4 bounds **distinct `γ`**, not the family. Measured for the middle monomial pencil:

| `n` | family `\{e_{m/2} = 0\}` | bad `γ` | distinct |
|---|---|---|---|
| 16 | 266 | 225 | **84.6 %** |
| 18 | 668 | **1** | **0.1 %** |
| 20 | 2652 | 651 | **24.5 %** |

> ### The family size is a **very** loose upper bound: at `n = 18` a family of `668` collapses to a
> **single** bad challenge. Collisions in `T \mapsto γ(T)` are doing real work, and they are
> erratic — which is why the family rates (`0.50`–`0.59`, several **above** the crystal's
> asymptotic `1/2`) do **not** directly imply T4's failure.

## 4. What this does to T4

The honest extrapolation uses the quantity T4 bounds, on the two orders where the middle pencil is
non-degenerate:

> gap `= \log_2(\text{extremal}/\text{antipodal}) = 2.46` bits at `n=16` and `2.43` at `n=20` — **stable**.
>
> ### At the prize: antipodal `= \binom{128}{65} = 2^{124.149}`; extremal `≈ 2^{126.6}`; allowance `= 2^{127}`.
> ### **Margin `≈ 0.4` bits, where R331 recorded `2.85`.**

Consequences, stated plainly:

1. **R331's nomination of the antipodal pencil as T4's extremal candidate is retracted.** It is not
   extremal at any order tested.
2. **R361's obligation T4-b is generalized**: bound
   `\max_j \#\{T ⊂ μ_{256} : |T| = 126,\ e_j(T) = 0\}` — *and* the size of the distinct-`γ` image
   on it, since §3 shows the two can differ by three orders of magnitude.
3. **T4 is not obviously false** — the extrapolated `2^{126.6}` is still under the allowance — but
   the margin the campaign has quoted for 250 rounds belongs to the *wrong pencil*.
4. The prize's "one loop" character survives and sharpens: the true extremal appears to eat
   **most** of the loop rather than none of it.

## 5. Also settled this round

- **R360-C's conjecture holds `17/17`**: at every tested `(n,s_0)` — including `n = 21, 26, 27` —
  every `S` with `e_1 = e_2 = 0` is a union of `μ_d`-cosets with `d ≥ 3`. Still unproved.
- **The T4-b family `\{e_2 = 0\}` is erratic by factorization**: `18, 2, 70, 128, 46, 2, 1384, 2`
  at `n = 12 \dots 26` — a single scaling orbit (size 2) whenever `n = 2q` with `q` prime,
  substantial when `n` is smooth. Orbit structure recorded (sizes `2,4,6,8,n`).
- `n = 32`, the only other two-power order in reach (`\binom{32}{16} = 601`M), was still running at
  write-up; `n = 26, 28` are in §2.

## 6. Status

```
FOUND    the antipodal pencil is NOT T4's extremal: beaten at 4/4 orders by 1.65-5.46 bits.
         The winners read the MIDDLE elementary symmetric function of the complement (j = m/2),
         confirmed as argmax at 5/5 smooth orders.  Random pencils give <= 1: all structure is
         sparse.
MEASURED family/crystal ratios 3.8 -> 16.5 growing; family rates 0.50-0.59; but collisions
         collapse family -> bad gamma erratically (84.6%, 24.5%, 0.1%).
IMPLIED  gap extremal/antipodal = 2.46, 2.43 bits (stable) => at n = 256, ~2^126.6 against
         2^127: MARGIN ~0.4 BITS, not 2.85.  R331's extremal nomination RETRACTED.
         T4-b generalized to all j, plus the distinct-value image.
HELD     R360-C's conjecture, 17/17.
OPEN     T4 itself (now with a much thinner apparent margin); (H)/287-B; T3; T5;
         PrizeFieldInhabited.
```

## Fences

All counts are exact (integer arithmetic mod `p`, exhaustive over subsets); the pencil criterion is
361-D, proved. **The extrapolation in §4 is not a bound**: it rests on the gap being stable, which
is two clean data points (`n = 16, 20`) — `n = 14, 18, 22, 26` are degenerate or collision-collapsed,
and no theory predicts stability. Small-`n` rates systematically understate their asymptotes (the
crystal's own rate reads `0.383` at `n=16` against an asymptotic `0.5`), so the true gap at
`n = 256` could be larger **or** smaller. The search covered all monomial pencils and `1500` sparse
two-term pencils per order — it is **not** exhaustive over pencils, so `2.46` bits is a lower bound
on the true gap at `n = 16`. Family sizes are upper bounds on bad-`γ` counts and §3 shows the gap
can be three orders of magnitude. `n = 32` is unfinished. Nothing here proves or disproves T4; what
it does establish is that the object R331 nominated is not the maximiser.

**The prize is not proved.** And the safety margin it has been quoted at since round 111 — one
Gaussian loop, `2.85` bits — has now been measured against the wrong pencil. The right one, at
every order we can compute, is about `2.4` bits closer to the line.
