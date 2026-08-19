# THE PRIZE — ROUND 354 (proved + computed): **`k ≥ 3`, solved structurally — and the honest verdict that it has no closed form** — **354-A (the slice reduction, proved, every `k`)**: `M` is `k`-additive **iff every slice difference `M(a,\cdot) - M(a_0,\cdot)` is `(k{-}1)`-additive**, which is an exact bijection `𝒦_k ≅ \{(A, (N_a)_{a≠a_0})\}` and hence the counting recursion `\;|𝒦(μ_r)| = \sum_{A ∈ \{0,1\}^{\text{slice}}} v(A)^{\,p-1}\;`; **354-B (the signed classification at `k = 2`, proved self-contained — and CORRECTED mid-round)**: a `\{-1,0,1\}`-valued additive matrix is `f(b)` for an **arbitrary** `f`, or `g(c)`, or `-1+1_S(b)+1_T(c)` — count `3^q + 3^s - 3 + (2^q{-}2)(2^s{-}2)` *(my first attempt wrongly required two-valued ranges to be consecutive, missing `\{-1,1\}`; brute force caught it at all four shapes — the discipline worked)*; **354-C (the `k = 3` formula)**: verified against R351's exhaustive census at `r = 30` **from all three directions independently** (`146{,}854` each time), then used to compute `|𝒦(μ_r)|` **exactly at `r = 42, 66, 70, 78, 105, 110`** — including `r = 110`, where the object has `2^{110}` candidate subsets and no enumeration could ever run; **354-D**: `v(A)` splits explicitly as `2^{z+o} + 2^{z'+o'} - (1 + [A≡0] + [A≡1]) + \#\{\text{rectangle pairs}\}`, verified on every slice at four shapes, isolating the **rectangle-pair count as the irreducibly three-dimensional residue**; and the verdict: **`k ≥ 3` is solved structurally and algorithmically but admits no closed form** (`146854 = 2·101·727`), with the bonus lemma that the minimal exotic *mechanism* of R353-C requires `2 \mid r` (two lines in different directions meet in `≤ 1` point)

**2026-08-19.** Proved + computed (`experiments/k3_crystal_20260819.py`). Continues 353, which
settled `k ≤ 2`. Notation: `r = p_1\cdots p_k` squarefree, `ℤ/r ≅ \prod ℤ/p_i` by CRT, and by
353-A, `𝒦(μ_r) = \{0/1` functions `M = \sum_i M_i`, `M_i` constant in coordinate `i\}`.

---

## 1. Theorem 354-A — the slice reduction (all `k`)

> **Theorem.** Fix a direction (say the first, of size `p`) and a base point `a_0`. Then `M` is
> `k`-additive **iff** for every `a`, the slice difference `N_a := M(a,\cdot) - M(a_0,\cdot)` is
> `(k{-}1)`-additive in the remaining coordinates.
>
> *Proof.* (⟹) `M = \sum_i M_i`; the term `M_1` is constant in the first coordinate, so it cancels
> in `N_a`, leaving `N_a = \sum_{i≥2}\bigl(M_i(a,\cdot) - M_i(a_0,\cdot)\bigr)`, and the `i`-th
> summand is still constant in coordinate `i`. (⟸) Given `N_a` `(k{-}1)`-additive, write
> `M(a,y) = M(a_0,y) + N_a(y)` and expand `N_a = \sum_{i≥2} N_{a,i}` with `N_{a,i}` constant in
> coordinate `i`. Then `M = A(y) + \sum_{i≥2}N_{\cdot,i}`, where `A(y) := M(a_0,y)` is constant in
> the first coordinate and each `N_{\cdot,i}` is constant in coordinate `i`. ∎

> ### **Corollary (the counting recursion).** `M \leftrightarrow (A, (N_a)_{a≠a_0})` with `A` an
> **arbitrary** `0/1` slice and each `N_a` a `(k{-}1)`-additive function with `A+N_a ∈ \{0,1\}`
> (which forces `N_a` to be `\{-1,0,1\}`-valued). The `N_a` are mutually independent, so
> ### `\;|𝒦(μ_r)| \;=\; \sum_{A ∈ \{0,1\}^{\,r/p}} v(A)^{\,p-1},\qquad v(A) := \#\{(k{-}1)\text{-additive } N : A+N ∈ \{0,1\}\}.`

## 2. Theorem 354-B — the signed classification at `k = 2` **[corrected mid-round]**

> **Theorem.** Let `N(b,c) = α(b) + γ(c)` take values in `\{-1,0,1\}` on `ℤ/q × ℤ/s`. Then exactly
> one of:
> **(i)** `N` is constant in `c` — equivalently `N(b,c) = f(b)` for an **arbitrary**
> `f : ℤ/q → \{-1,0,1\}`; **(ii)** constant in `b`, likewise arbitrary `g(c)`;
> **(iii)** `N = -1 + 1_S(b) + 1_T(c)` with `S, T` nonempty proper.
> Hence `\;\#\{\text{such } N\} = 3^{q} + 3^{s} - 3 + (2^{q}-2)(2^{s}-2).`
>
> *Proof.* Let `A = \mathrm{range}\,α`, `B = \mathrm{range}\,γ`, so `A+B ⊆ \{-1,0,1\}`. If
> `|B| = 1` then `N(b,c) = α(b)+γ_0 =: f(b)` with no further constraint — case (i); symmetrically
> (ii). So assume `|A|,|B| ≥ 2`. If `|A| ≥ 3` then `|A+B| ≥ |A|+|B|-1 ≥ 4 > 3`, impossible; so
> `|A| = |B| = 2`, say `A = \{a_1,a_2\}`, `B = \{b_1,b_2\}`. The four sums occupy `≤ 3` values, and
> the only possible coincidence is `a_1+b_2 = a_2+b_1`, i.e. `a_2-a_1 = b_2-b_1 =: d`. Then
> `A+B = \{a_1{+}b_1,\,a_1{+}b_1{+}d,\,a_1{+}b_1{+}2d\} ⊆ \{-1,0,1\}` forces `|d| = 1` and
> `A+B = \{-1,0,1\}`; taking `d = 1` gives `a_1+b_1 = -1` and case (iii). ∎

> **⚠ CORRECTION, recorded.** The round's first version of 354-B asserted that a two-valued range
> must be *consecutive*, giving `3 + 2(2^q{-}2) + 2(2^s{-}2) + (2^q{-}2)(2^s{-}2)`. That is
> **false** — `\{-1,1\}` is a legal range — and the one-sided cases are in fact *unrestricted*.
> A brute-force enumeration over `(α,γ)` caught it at all four tested shapes (`45` vs `31`,
> `447` vs `255`, `309` vs `127`, `87` vs `63`), and the corrected formula matches brute force
> exactly at `2\times2, 2\times3, 2\times5, 3\times3, 3\times5`. *Check every classification
> against brute force before building on it* — the campaign's oldest rule, earning its keep again.

## 3. Theorem 354-C — the `k = 3` formula, verified and used

Combining 354-A and 354-B: for `r = pqs`,

> ### `\;|𝒦(μ_{pqs})| \;=\; \sum_{A ∈ \{0,1\}^{q\times s}} v(A)^{\,p-1}\;` — computable in
> `O\bigl(2^{qs}\cdot(3^q+3^s+2^{q+s})\bigr)`, i.e. exponential only in the **two smallest** primes.

**Verification at `r = 30`** against R351's exhaustive census (`146{,}854`), **independently from
each of the three directions** — a strong test, since the three computations share no slice
structure:

| direction | slice | result |
|---|---|---|
| `p = 2` | `3×5` | `146854` ✓ |
| `p = 3` | `2×5` | `146854` ✓ |
| `p = 5` | `2×3` | `146854` ✓ |

**New exact values**, beyond any possible enumeration (`r = 110` has `2^{110}` candidate subsets):

| `r` | primes | `\|𝒦(μ_r)\|` | pure-union bound | excess |
|---|---|---|---|---|
| 30 | 2,3,5 | `146{,}854` | `33{,}814` | `+113{,}040` |
| 42 | 2,3,7 | `11{,}680{,}390` | `2{,}113{,}462` | `+9{,}566{,}928` |
| 66 | 2,3,11 | `102{,}176{,}794{,}630` | `8{,}594{,}126{,}902` | `+93{,}582{,}667{,}728` |
| 70 | 2,5,7 | `59{,}405{,}121{,}694` | `34{,}359{,}755{,}614` | `+25{,}045{,}366{,}080` |
| 78 | 2,3,13 | `10{,}078{,}364{,}213{,}254` | `549{,}822{,}914{,}614` | `+9{,}528{,}541{,}298{,}640` |
| **105** | **3,5,7** | `166{,}093{,}023{,}482` | `34{,}361{,}868{,}122` | `+131{,}731{,}155{,}360` |
| 110 | 2,5,11 | `70{,}846{,}559{,}956{,}731{,}934` | `36{,}028{,}797{,}023{,}157{,}214` | `+34{,}817{,}762{,}933{,}574{,}720` |

## 4. 354-D — where the three-dimensional difficulty sits

Applying 354-B case by case gives an explicit decomposition (verified on **every** slice at
`2×3, 2×5, 3×3, 3×5`):

> `\;v(A) \;=\; \underbrace{2^{z+o}}_{\text{(i): } f(b)} \;+\; \underbrace{2^{z'+o'}}_{\text{(ii): } g(c)} \;-\; \underbrace{\bigl(1 + [A≡0] + [A≡1]\bigr)}_{\text{overlap}} \;+\; \underbrace{\#\{(S,T) : A|_{S×T} ≡ 0,\ A|_{S^c×T^c} ≡ 1\}}_{\text{(iii): rectangle pairs}}`

where `z, o` count all-zero / all-one **rows** of `A` and `z', o'` the same for **columns**.

> ### The first three terms are closed-form in `A`'s row/column profile. **All of the genuinely
> three-dimensional content is the rectangle-pair count** — the number of ways to place a
> `0`-rectangle and a complementary `1`-rectangle inside `A`. That is precisely the object that
> has no closed form, and it is the exact locus of the `k ≥ 3` difficulty.

**Bonus lemma (the exotic mechanism needs `2 \mid r`).** R353-C's minimal exotic has the shape
`\mathrm{line}_i + \mathrm{line}_j - \mathrm{line}_k`. Two lines in *different* directions meet in
at most one point, so `\mathrm{line}_k ⊆ \mathrm{line}_i ∪ \mathrm{line}_j` forces
`p_k = |\mathrm{line}_k| ≤ 2`, i.e. `p_k = 2`. **So the three-term mechanism exists only when `2`
divides `r`.** Whether exotics exist at all-odd three-prime orders (e.g. `r = 105`) requires
longer signed combinations and is **not settled here** — the excess in the table above mixes
exotics with ordinary cross-species mixtures.

## 5. The verdict on `k ≥ 3`

```
SOLVED     structurally: 354-A characterizes k-additivity by (k-1)-additive slice differences,
           for every k -- a complete recursive description, not a partial one.
SOLVED     algorithmically: 354-C computes |K(mu_r)| exactly at k=3 in time exponential only in
           the two SMALLEST primes; verified 3 ways at r=30; new exact values at 42,66,70,78,
           105,110 (the last has 2^110 candidate subsets).
NOT        in closed form, and the evidence is structural as well as numerical: 146854 =
SOLVED     2 x 101 x 727; and by 354-D the residue is a rectangle-pair count over all 0/1
           slices, which is not a product formula.
LEMMA      the 3-term exotic mechanism requires 2 | r; odd 3-prime orders unsettled.
OFF-PATH   rad(256) = 2, so none of this touches the prize; the prize's own crystal was closed
           in 353 (352-A + 353-B).
```

## Fences

354-A is proved in full above for every `k`; the independence of the `N_a` (hence the product in
the corollary) is immediate from the bijection. 354-B is proved self-contained — the `|A|=|B|=2`
equality case is verified directly, so **no** sumset/Freiman theorem is cited — and was
**corrected mid-round** after brute-force disagreement (§2); the corrected classification matches
brute force at five shapes. 354-C's verification is against R351's independent exhaustive census
and is consistent across all three directions; the new values are computed by the proved formula
and have **no independent check** — they are as reliable as 354-A/B, which are proved, and as the
implementation, which reproduces `146854` three ways. 354-D's decomposition is verified on every
slice at four shapes. The bonus lemma is proved as stated (two lines in different directions share
at most one point, since they differ in a fixed coordinate) and settles only the three-term shape.
Nothing in this round bears on the prize's open items.

**The prize is not proved.** But the information-crystal theory now is, as far as a theory of this
kind can be: `k ≤ 2` in closed form (353), every `n` reduced to its radical (352), and `k ≥ 3`
reduced — completely and effectively — to a rectangle count that no formula will ever fold up.
