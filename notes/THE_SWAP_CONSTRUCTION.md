# An **explicit construction** of collisions, and an unconditional `O(n³)` bound on the family it generates

*2026-07-27. Came out of asking whether the collision variety `W` has anomalous subvarieties beyond
the known ones. The search found an excess at the relation `a_ia_j = b_kb_l`; decoding it produced not
an anomalous family but a **construction**. Verified with zero failures, and provably `O(n³)` for an
elementary reason — it has one free parameter fewer than a general collision, and that one parameter is
the whole factor `n`. My first claim that it is the dominant family came from three hot primes and is
**corrected in §2**: over full windows it is about half at `n = 64` and a third at `n = 128`.*

---

## 1. `[THEOREM M — the swap construction]`

> Let `c ∈ μ_n` and `x, y ∈ μ_n`. Put
> ```text
>       σ = x + c/x ,      τ = y + c/y .
> ```
> If `σ, τ ∈ μ_n` and `σ ≠ τ`, then
> ```text
>       A = { x , c/x , τ }          B = { y , c/y , σ }
> ```
> are 3-multisets in `μ_n` with
> ```text
>       e₁(A) = σ + τ = e₁(B) ,     e₂(A) = c + στ = e₂(B) ,     e₃(A) = cτ ≠ cσ = e₃(B) .
> ```
> **So `A` and `B` collide.**

**Proof.** `e₁(A) = x + c/x + τ = σ + τ`, and `e₁(B) = y + c/y + σ = τ + σ`. `e₂(A) = x·(c/x) +
(x + c/x)τ = c + στ`, and `e₂(B) = y·(c/y) + (y + c/y)σ = c + τσ`. Both are **symmetric in `σ, τ`**,
so they agree; `e₃(A) = x·(c/x)·τ = cτ` and `e₃(B) = cσ` differ since `σ ≠ τ`. `∎`

The shape is worth saying in words: **take the two conjugate pairs with product `c`, and give each
triple the other pair's sum as its third element.** The two symmetric functions that must agree are
symmetric in the two sums, and the one that must differ is not.

`[VERIFIED]` At `n, p = (64, 7937), (128, 33409), (256, 65537), (48, 2593)`: **every constructed pair
is a genuine collision — 0 failures — and every one appears in the independent census.**

---

## 2. How large is it? `[CORRECTED — I first measured only hot primes]`

At the three **hot** primes I first tried, the family looked dominant:

| `n, p` | constructed | total | share |
|---|---|---|---|
| 64, 7937 | 960 | 1088 | 88.2 % |
| 128, 33409 | 832 | 1216 | 68.4 % |
| 256, 65537 | 5376 | 7680 | 70.0 % |
| 48, 2593 (`3∣n`) | 8 | 168 | 4.8 % |

**Those primes are not representative, and over full windows the share is much smaller — and
shrinking:**

| `n` | primes | total collisions | swap-family | **non-swap** |
|---|---|---|---|---|
| 64 | 49 | 2496 | 1280 (**51.3 %**) | 1216 (48.7 %) |
| 128 | 68 | 8320 | 2944 (**35.4 %**) | 5376 (64.6 %) |
| 256 | 133 | 53248 | 15360 (**28.8 %**) | 37888 (71.2 %) |

So the swap family is **half, then a third, then under 30 %** — and the share is decaying, fitted
`≈ n^{−0.42}`. Per prime the family grows like `n^{1.13}` while the total grows like `n^{1.55}`.
Worse for the headline: there are primes where the family is **empty and every collision is non-swap**
— `p = 5441` at `n = 64` (all 128), `p = 17921` at `n = 128` (all 384). And the hot prime `65537` is
70 % swap, which is exactly why my hand-picked sample misled me.

> **I titled this note "the dominant family" on three hot primes. It is not dominant, it is a
> shrinking minority, and on this trend Theorem N asymptotically disposes of a vanishing fraction of
> the collision set.**

At `3∣n` the family is small (4.8 %) because there the count is dominated by Theorem D's torsion
coset — a different mechanism, as expected.

`[RELATION TO THE STRATIFICATION]` Type-I collisions (`B = −A`, `e₁ = 0`) are **contained** in the
swap family: `b_i = −a_i` gives `b₁b₂ = a₁a₂ = c`, and `e₁ = 0` says exactly `a₃ = −a₁−a₂ = b₁+b₂`,
which is the swap condition. So Theorem K's `O(n²)` refines Theorem N below on that sub-stratum.

---

## 3. `[THEOREM N — the swap family satisfies Conj:SA, unconditionally]`

Write `m_c = #{x ∈ μ_n : x + c/x ∈ μ_n}`. The construction is parametrised by `c` and an unordered
pair of `x`-classes, so

```text
      #{swap pairs}  ⩽  ½ Σ_{c ∈ μ_n} m_c²
                     =  ½ #{ (c,x,y) ∈ μ_n³ : x + c/x ∈ μ_n  and  y + c/y ∈ μ_n }
                     ⩽  ½ n³ .
```

> ### **`#{swap collisions} ⩽ n³/2`, unconditionally and by counting alone.**

**Why this works, and what it says about the whole problem.** The bound is trivial *because the family
has only three free `μ_n`-parameters* `(c, x, y)`. A general collision has **four**: choose
`a₁, a₂, a₃, b₁` freely and then `b₂, b₃` are forced by the two conditions (2-universality,
`det = xy(y−x) ≠ 0`), giving the trivial `n⁴` — which is exactly the `Σ_z C(h,2) ⩽ n⁴/36` we have been
stuck behind all along.

> **The swap family is one parameter cheaper than a general collision, and that one parameter is
> precisely the factor `n` separating the trivial bound from Conj:SA.**

`[COROLLARY]` **Conj:SA `⟺` `#{non-swap collisions} = O(n³)`.**

---

## 4. What this does and does not do

**Does.** It is the second stratum bounded unconditionally, after Theorem K's type-I. It also explains, in one line, why the trivial
bound is `n⁴` and the truth is not: the parameter count. And it gives the corpus its **first explicit
construction of collisions** at `n = 2^v`; everything previously banked was either a classification
(Theorem D) or an involution (Lemma 5), both of which are special cases or neighbours of this one.

**Does not.** The residue is not merely a positive proportion, it is a **growing** one — 71 % at
`n = 256` and rising. So Conj:SA is untouched in the limit: we have disposed of a stratum that is
itself vanishing. The honest accounting is that Theorems K and N together handle the families with
`⩽ 3` free parameters, and the whole conjecture lives in the 4-parameter generic stratum, whose
trivial bound is `n⁴` and whose truth is `n²`.

**The transferable part is the parameter count, not the family.** `3` parameters gives `n³` for free;
`4` gives the `n⁴` wall. That is the cleanest statement of what the factor `n` *is*, and it converts
the search into a concrete one: **find further sub-families with at most three free parameters, or
show the generic stratum secretly has three.** Theorem M is one such family; type I is inside it.

`[WHERE IT CAME FROM — a note on method]` The relation search that produced this was **twice
underpowered before it worked**: first the 72-orderings-per-collision inflation made every relation
look satisfied (at `n = 64`, expected hits per collision `72/n > 1`); then the single-prime samples
turned out to be 1–18 rotation orbits, so every "concentration" was a sample of size one. Only after
pooling 201 orbits across a full `n = 256` window, and correcting the per-relation baseline from
`1/n` to `gcd(m,n)/n`, did a real signal (12.45×) appear — and it decoded to a construction rather
than to the anomalous subtorus family I was looking for.

---

## 5. Status

| result | tag |
|---|---|
| **Thm M: `A = {x, c/x, τ}`, `B = {y, c/y, σ}` collide, `σ = x+c/x`, `τ = y+c/y`** | **[THM + verified, 0 failures]** |
| every constructed pair appears in the independent census | **[MEASURED]** |
| `[CORRECTED]` full windows: **51.3 / 35.4 / 28.8 %** at `n = 64/128/256`, decaying `≈ n^{−0.42}` | **[MEASURED — full windows]** |
| some primes have **no** swap collisions at all (`p=5441`, `p=17921`) | **[MEASURED]** |
| type-I (`B = −A`) is **contained** in the swap family | **[THM]** |
| **Thm N: `#{swap pairs} ⩽ n³/2` unconditionally — Conj:SA order, by counting alone** | **[THM]** |
| the reason: 3 free parameters vs 4 for a general collision | **[THM — explains the `n⁴` wall]** |
| **Conj:SA `⟺` `#{non-swap collisions} = O(n³)`** | **[THM — the new target]** |
