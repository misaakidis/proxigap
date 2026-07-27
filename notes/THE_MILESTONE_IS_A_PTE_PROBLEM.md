# The milestone is a Prouhet–Tarry–Escott problem on `μ_n` — and the blocks are its trivial solutions

*2026-07-27, continuing `MILESTONE_B4_FIRST_MEASUREMENT.md`. The measurement said
`Λ_max = Λ₀^gen` throughout the `B = 4` strip. This note says what that means: the gas is
exactly the set of **non-block PTE pairs**. They are not absent — they exist, but only above the
block size, and they never accumulate. Script: `experiments/pte_on_mu_n.py`.*

---

## 1. `[THM]` The reduction

Two distinct `m`-subsets `M ≠ M'` lie in the same `E_w`-fibre iff, with `A = M ∖ M'` and
`B = M' ∖ M` (disjoint, `|A| = |B| =: a`),

```text
        p_r(A) = p_r(B)      for  r = 1, ..., w .                                    (PTE)
```

That is a **Prouhet–Tarry–Escott pair of degree `w`**, with both sides constrained to lie in
the multiplicative subgroup `μ_n` and to be *disjoint sets*, not multisets.

> **The floor.** `a ≥ w + 1`. If `a ≤ w` then `p_1…p_a` determine `e_1…e_a`, hence `σ_A`, hence
> `A = B` — impossible for disjoint nonempty sets. ∎

> **The trivial solutions are the blocks.** `p_r(g^j μ_{d₀}) = g^{jr} Σ_{y∈μ_{d₀}} y^r = 0` for
> every `r` not divisible by `d₀`, and `w < d₀`. So **any two distinct full blocks form a PTE
> pair with `a = d₀`** — and `d₀ ≤ 2w`, so the blocks sit just above the floor. ∎

> ### `[REFORMULATION]` `Λ_max` is the maximum, over syndromes, of the number of `m`-subsets
> pairwise related by PTE pairs. The condensate contributes the block-generated ones. So the
> milestone at `B = 4` is not "do non-block PTE pairs exist" — they do (§3) — but **do they ever
> accumulate `Λ₀^gen + 1` members at one syndrome?**

## 2. `[THM]` The Fourier form: a `{−1,0,1}` codeword of a cyclic MDS code

Identify `μ_n ≅ Z/n` by `g^i ↦ i`, and let `φ = 1_A − 1_B : Z/n → {−1,0,1}` (well defined since
`A ∩ B = ∅`). With `h` a primitive `n`-th root of unity in `F_p`, `p_r(A) = \hat A(r)`, so (PTE)
plus `|A| = |B|` says exactly

```text
        phî(r) = 0     for   r = 0, 1, ..., w .
```

Equivalently, `Φ(X) = Σ_{i∈A} X^i − Σ_{i∈B} X^i ∈ {−1,0,1}[X]/(X^n − 1)` satisfies
`Φ(h^r) = 0` for `r = 0…w`: **`Φ` is a codeword of the cyclic code with the `w+1` consecutive
roots `h^0, …, h^w`.** That code is MDS (Reed–Solomon, all roots in `F_p`, consecutive) with
minimum distance exactly `w + 2`.

> ### `[FINDING]` The balanced `{−1,0,1}` constraint **doubles the BCH bound**.
> `wt(Φ) = 2a`, so BCH gives only `2a ≥ w+2`. The set/Newton argument above gives `2a ≥ 2w+2`.
> The arithmetic constraint — coefficients in `{−1,0,1}` with the `+1`s and `−1`s equinumerous —
> is worth a factor two over the coding bound, and it is the only place the group structure of
> `μ_n` enters.

So the milestone reads: **the lightest balanced `{−1,0,1}` codewords of this RS code are the
block differences**, of weight `2d₀`. The code *does* have codewords of weight `w+2 < 2d₀` — it
is MDS — but none of them is balanced `{−1,0,1}`.

### The block-difference codeword, explicitly

```text
        Phi_{j,j'}(X)  =  ( X^j - X^{j'} ) * ( 1 + X^B + X^{2B} + ... + X^{(d_0-1)B} ) ,
```
weight `2d₀`. Its transform is supported on `r ≡ 0 (mod d₀)`, which is why it vanishes on the
whole window `r ≤ w < d₀`.

## 3. `[MEASURED]` The census

All disjoint PTE pairs, by size, computed exactly (two-word exact packing, `lexsort`, no
hashing).

### `n = 16`, `p = 257`

| `w` | `d₀` | floor `w+1` | `a` | disjoint PTE pairs | block-generated | **non-block** |
|---|---|---|---|---|---|---|
| 2 | 4 | 3 | 3 | 0 | 0 | 0 |
| 2 | 4 | 3 | **4** | 22 | 6 | **16** |
| 2 | 4 | 3 | 5 | 0 | 0 | 0 |
| 2 | 4 | 3 | **6** | 48 | 0 | **48** |
| **3** | 4 | 4 | **4** | **6** | **6** | **0** |
| 3 | 4 | 4 | 5 | 0 | 0 | 0 |
| 3 | 4 | 4 | 6 | 0 | 0 | 0 |

At `w = 3` the six pairs are precisely the `C(4,2) = 6` pairs of distinct blocks — in exponent
coordinates `{0,4,8,12}, {1,5,9,13}, {2,6,10,14}, {3,7,11,15}`. **Nothing else exists.**

At `w = 2` there are 16 non-block pairs, e.g. exponents `{0,1,4,13}` vs `{3,5,7,9}` — and this
is *exactly* the `+1` gas the `Λ_max` sweep found at `w = 2` and nowhere else. The two
measurements agree on which parameter is anomalous.

### `n = 32`, `p = 1153`

| `w` | `d₀` | `a` | disjoint PTE pairs | block-generated | **non-block** |
|---|---|---|---|---|---|
| 4 | 8 | 5, 6, 7 | 0 | 0 | **0** |
| 4 | 8 | **8** | **6** | **6** | **0** |
| 4 | 8 | 9 | 0 | 0 | **0** |
| 4 | 8 | **10** | 32 | 0 | **32** |

> ### `[CORRECTION]` Non-block PTE pairs **do** exist at `n = 32` — 32 of them at `a = 10`.
> The census is not "only blocks"; it is **"only blocks up to size `d₀ + 1`"**. The first
> non-block solution appears two above the block size.

That distinction is exactly what reconciles this with the `Λ_max` sweep, and it sharpens the
statement of what the milestone needs:

> ### `[FINDING]` A non-block PTE pair does not by itself raise `Λ_max`.
> A single pair gives a fibre of size `2`, and `Λ₀^gen` is already `3`, `4` or `6`. To beat the
> condensate the gas must **accumulate** — four or more gas members at one syndrome, or a gas
> member landing on a condensate syndrome. Existence of gas collisions and `Λ_max > Λ₀^gen` are
> different statements, and only the second is the milestone.

So the honest ordering at these sizes is: **minimal non-block PTE size `> d₀`**, which is what
keeps the gas below the condensate.

| `n, w` | `d₀` | minimal non-block PTE size | gas visible in `Λ_max`? |
|---|---|---|---|
| 16, 2 | 4 | **`4` = `d₀`** | **yes** — the `+1` at `p = 257` |
| 16, 3 | 4 | `> 6` (none found) | no |
| 32, 4 | 8 | **`10` = `d₀ + 2`** | no |

### `[THM]` The census is internally rigid: colliding pairs are determined by disjoint ones

> **Lemma.** Every colliding pair of `a`-subsets `(A', B')` decomposes **uniquely** as a
> *disjoint* PTE pair `(A, B)` of size `a' = a − |A' ∩ B'|` together with the common set
> `A' ∩ B'` of size `a − a'`, which is disjoint from both. Hence
> ```text
>     #colliding(a)  =  Sum_{a' <= a}  #disjointPTE(a') * C(n - 2a', a - a') .
> ```
> *Proof.* `p_r(A') = p_r(B')` iff `p_r(A' ∖ B') = p_r(B' ∖ A')`, and the common part is
> arbitrary among the `n − 2a'` untouched points. ∎

Verified at **all 13 census rows**, exactly. Two consequences worth having:

* The `#colliding` column carries no information the `#disjointPTE` column does not — a strong
  internal check on the enumeration code, since the two are computed by different code paths.
* At `n = 16, w = 3` and at `n = 32, w = 4` up to `a = 9`, **every** collision at every size is
  generated by the six block pairs: `6·C(8,1) = 48`, `6·C(8,2) = 168` at `n = 16`, and
  `6·C(16,1) = 96`, `6·C(16,2) = 720` at `n = 32`. The `752` at `n = 32, a = 10` is
  `720 + 32`, the `32` being the genuinely new solutions.

### The heuristic predicts the census

Expected number of disjoint PTE pairs at size `a`, if the syndrome were structureless:

```text
        E  ~  C(n,a) C(n-a,a) / 2 / p^w .
```

| `n, w, a` | `E` | observed non-block |
|---|---|---|
| 16, 2, 4 | 6.8 | 16 |
| 16, 3, 4 | 0.027 | 0 |
| 32, 4, 8 | 2.2 | 0 |
| 32, 4, 9 | 6.5 | 0 |
| 32, 4, 10 | 11.8 | 32 |

The heuristic gets the *pattern* right — order-one at `n=16, w=2`, negligible at `n=16, w=3`,
growing with `a` at `n=32, w=4` — which is why `w = 2` was the anomaly and why the first
non-block solution at `n=32` shows up at `a = 10`. It is not accurate row by row (`a = 9`
predicts `6.5` and observes `0`), so it is a guide to the regime, not a model of the counts. And at deployed parameters the same heuristic is not merely
small but **superexponentially** small: `C(n,a)² / p^w ≤ 4^n / n^{2γn}`. The gas should be empty
by an enormous margin, not just `poly(n)`.

## 4. `[STRUCTURE]` A fold descent exists

For even `r = 2s`, `h^{ri} = (h²)^{si}` with `h²` a primitive `n/2`-th root of unity. So the
even half of the (PTE) conditions says exactly

> the folded **multisets** `A mod n/2` and `B mod n/2` form a PTE pair of degree `⌊w/2⌋` on
> `μ_{n/2}`,

and `d₀' = d₀/2`, so blocks at level `n/2` are exactly the images of blocks at level `n`. The
descent is consistent — but it produces *multisets*, and the floor `a ≥ w+1` used the set
property, so the induction does not close as stated. Recorded, not pursued further.

## 5. Status

| claim | tag |
|---|---|
| the fibre-collision condition **is** a PTE pair on `μ_n` | **[THM]** |
| floor `a ≥ w+1`; blocks are PTE pairs of size `d₀ ≤ 2w` | **[THM]** |
| Fourier form: balanced `{−1,0,1}` codeword of a cyclic MDS code with `w+1` consecutive roots | **[THM]** |
| the balanced-`{−1,0,1}` constraint doubles the BCH bound `w+2` to `2w+2` | **[THM]** |
| only block pairs up to `a = d₀+1`; first non-block at `a = d₀+2` (`n=32, w=4`) | **[MEASURED]** exact census |
| a non-block PTE pair alone does **not** raise `Λ_max`; the gas must accumulate | **[THM]** `Λ₀^gen ≥ 3` |
| the 16 non-block pairs at `n=16, w=2` are exactly the measured `+1` gas | **[MEASURED]** two independent runs agree |
| heuristic count `C(n,a)²/p^w` reproduces which parameter is anomalous | **[EMP]** |
| **the gas never accumulates past `Λ₀^gen` at deployed parameters** | **[OPEN]** — this *is* the milestone |
| "there are no non-block PTE pairs" | **[FALSE]** — 32 of them at `n=32, w=4, a=10`; the correct statement is about accumulation, not existence |
| the fold descent closes the induction | **[NO]** — it produces multisets; the floor needs sets |
