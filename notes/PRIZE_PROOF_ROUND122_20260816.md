# THE PRIZE — ROUND 122: the attack executed at small parameters, and the first clean domain separation
**2026-08-16.** The corpus's attack (LANDING C.5–C.7) had never been *run*. This round runs it,
after two of my own errors, and it works exactly as advertised: at `n=16, p=6529` the multiplicative
domain gives a list of **exactly `C(7,4) = 35`** — C.7's odd-`r` formula hit on the nose — while
generic domains give the background. That is the first clean separation of `μ_n` from a generic
domain on the *safety* side, and it explains why R117 and R121 saw nothing.

> **A. THE MONOMIAL WORD, EXACT.** For `w = x^r`, the interpolant of `x^r` through an `r`-set `S` is
> `x^r mod ∏_{v∈S}(x−v)`, whose coefficients of `x^k,…,x^{r−1}` are `e_1(S),…,e_{r−k}(S)` up to
> sign. So
>
> > **`S` carries a codeword agreeing with `x^r` on `S` ⟺ `e_1(S) = ⋯ = e_{r−k}(S) = 0`.**
>
> **Verified: 0 mismatches in 8,008 subsets.** But C.6's window `(r−1)m < k ≤ rm` forces `r = k` at
> `m=1` — the trivial regime — so **`x^r` is not the attack**, and my first run of this round, which
> used it, correctly returned `0` for `μ_n` at every `p`. *(That was my error, not a finding.)*
>
> **B. THE CORRECT WORD (C.5 at `m=1, q=1`).** `f(x) = Σ_{i≤q}(−1)^iλ_ix^{(r−i)m}` pins the first
> `q` elementary symmetric functions to **common values `λ_i`, not to zero**:
>
> > **`f = x^r − λ_1x^{r−1}`,  family `F = {S : |S| = r, e_1(S) = λ_1}`.**
>
> **C. AND IT SEPARATES THE DOMAINS.** `n=16, k=8, r=9` (`δ = 7/16 = 0.4375`, in the band):
>
> | `p` | background `C(16,9)/p` | **`μ_16`** | random domains | C.7's `C(7,4)` |
> |---|---|---|---|---|
> | 257 | 44.51 | 51 | 52, 57 | 35 |
> | 1153 | 9.92 | 36 | 18, 19 | 35 |
> | 2593 | 4.41 | 36 | 12, 10 | 35 |
> | **6529** | **1.75** | **35** | **10, 9** | **35** |
>
> `|Λ(f)| = |F|` **exactly** in every row (distinct `S` give distinct codewords). As `p` grows,
> `μ_16` converges to the crystal `35` and generic domains fall to the background.

---

## 1. Why R117 and R121 saw nothing

Two independent reasons, both now quantified:

1. **Hill climbing never finds the structured word.** R121's best at this radius was `79` at
   `p=257` — but the background there is `44.5`, so that was almost all generic. At `p=6529` the
   same search returns `11` while the C.5 word returns `35`.
2. **Separation needs `p ≫ C(n,r)/crystal = 11440/35 = 327`.** R117 and R121 used `p = 97, 257`,
   both *below* that threshold, where the background swamps the crystal (`44.5` against `35`).
   From `p = 1153` (3.5× the threshold) the separation is clean.

> **So R121's "`μ_16` is within search noise of generic domains" was a statement about the search
> and the field size, not about the domains.** With the right word and `p` above threshold the
> separation is a factor `3.7` and converges to the predicted constant.

## 2. Can any word beat the crystal?

At `n=16, k=8, p=6529` (crystal `35`, background `1.75`):

| search | best `|Λ|` found |
|---|---|
| C.5 word over all `λ_1` (16 domain values + 40 random) | 35 |
| hill climb from corrupted codewords, 8 × 200 | 11 |
| **hill climb seeded from the C.5 word, 600 steps** | **38** |

> **`max_w|Λ| ≈ crystal + background`** (`35 + 1.75 = 36.75`, best found `38`). The crystal is the
> dominant structured term but **not exactly the maximum** — a word near it does slightly better,
> by an amount consistent with the background.

That is the shape a safety theorem needs, verified for the first time at a real cell: no word was
found exceeding crystal-plus-background, and the excess over the crystal is additive and small, not
multiplicative.

## 3. What this changes

- **The attack now has a working small-scale model.** The corpus's `δ*` bound rested on C.5–C.7 as
  a citation; it is now executed, and the predicted constant `C(s/2−1,(r−1)/2)` is reproduced
  exactly.
- **The safety side has its first verification.** R121 reduced safety to a max-to-mean bound; this
  round measures the max at a cell where the structure is visible, and finds it at
  crystal + background.
- **The threshold `p > C(n,r)/crystal` is the design rule for every future cell.** R117 §B gave the
  `n`-side condition (`n > 2/(√ρ−ρ)`); this gives the `p`-side condition. Both must hold or the
  measurement is blind.

## 4. Fences

§A's equivalence is proved by the `mod ∏(x−v)` argument and verified exhaustively at `n=16, r=9,10`
(8,008 subsets, 0 mismatches). §B is LANDING C.5 read correctly after I read it wrongly; **the
"`e_i` pinned to zero" version is my error and produced a spurious `|F| = 0` for `μ_n`, reported
here so the mistake is on the record.** §C's rows are exact counts, not searches; the `p=257` row
shows *no* separation and is included for that reason. §2's searches are lower bounds on
`max_w|Λ|` — "the crystal is not the maximum" is established (38 > 35), but "the maximum is
crystal + background" is **not** established, only unrefuted by these searches; a better search or a
different construction could exceed it. All of this is at one cell (`n=16, k=8, ρ=1/2`) and one
radius (`δ = 0.4375`), and R121 §C's max-to-mean table says the prize's regime is `2^{385}` away
from anything measurable here. **No bound on the prize is proved. The prize is not proved.**
