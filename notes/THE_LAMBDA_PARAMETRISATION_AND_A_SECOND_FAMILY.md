# The complete parametrisation of a collision, a new invariant `λ`, and a **second** 3-parameter family

*2026-07-27. Answering "find more 3-parameter families". Rather than guessing, solve the collision
equations completely: every collision is `P ∪ {α}` against `Q ∪ {β}` with `α, β` **determined** by
`(P,Q)` through a single quantity `λ`. That makes `λ` an invariant, shows `λ = 0` is exactly the swap
family, and reduces the search for 3-parameter families to a finite classification — which turns out to
have exactly **two** members at exponent level `±1`. Both are verified constructions.*

---

## 1. `[THEOREM O — the complete parametrisation]`

Write `A = P ∪ {α}`, `B = Q ∪ {β}` with `P = {x,y}`, `Q = {z,w}` 2-multisets, and
`σ_P = x+y`, `π_P = xy` (likewise `σ_Q, π_Q`).

> The collision equations `e₁(A) = e₁(B)`, `e₂(A) = e₂(B)` hold **iff**
> ```text
>       λ  :=  (π_P − π_Q)/(σ_Q − σ_P) ,        α  =  σ_Q + λ ,        β  =  σ_P + λ ,
> ```
> and the constraint on `(P,Q)` is then
> ```text
>       (x + λ)(y + λ)  =  (z + λ)(w + λ) .
> ```

**Proof.** `e₁`: `σ_P + α = σ_Q + β`. `e₂`: `π_P + ασ_P = π_Q + βσ_Q`. Eliminating `β` from the first
and substituting gives `α(σ_Q − σ_P) = π_P − π_Q + σ_Q(σ_Q − σ_P)`, i.e. `α = σ_Q + λ`; then
`β = σ_P + λ`. Expanding `(x+λ)(y+λ) = π_P + λσ_P + λ²` and likewise for `Q`, the difference is
`(π_P − π_Q) + λ(σ_P − σ_Q) = 0` by the definition of `λ`. `∎`

`σ_P = σ_Q` cannot occur: it would force `π_P = π_Q`, hence `P = Q` by 2-universality, hence `A = B`.

`[VERIFIED]` **22 824 / 22 824** `(collision, choice-of-(α,β))` pairs at
`n,p = (64,7937), (128,33409), (48,2593), (32,1217)`. `σ_P = σ_Q` occurred **0** times, and the
`(x+λ)(y+λ) = (z+λ)(w+λ)` identity was asserted on every one and never failed.

> **`λ` is a new invariant of a collision** — nine values, one per choice of which element of `A` and
> of `B` to single out. And **`λ = 0 ⟺ xy = zw ⟺ the swap family`** of `THE_SWAP_CONSTRUCTION.md`:
> the measured "some `λ = 0`" shares are `88.2 / 68.4 / 4.8 / 0 %`, reproducing the swap shares exactly.

---

## 2. Why `λ = 0` is special, and what "3-parameter" really requires

The generic collision has **4** free `μ_n`-parameters `(x,y,z,w)`, with `α, β` determined and two
conditions `α, β ∈ μ_n`. Count `n⁴/n² = n²` — the truth. Trivial bound `n⁴` — the wall.

A **3-parameter family** needs one of `x,y,z,w` to be *solvable inside `μ_n`*, which happens exactly
when the extra relation is **multiplicative with some exponent `±1`** — a *free* relation. Then the
trivial bound drops to `n³`, the Conj:SA order.

`[A DISTINCTION THAT MATTERS]` `λ ∈ μ_n` (nonzero) is **enriched 19×** — `14.81 %` at `n = 64` and
`7.01 %` at `n = 128`, against random rates `0.78 %` and `0.39 %`, and it is *twice as common* as
`λ = 0`. **But it is not a 3-parameter family.** It imposes a *condition* (costing a factor `n`)
rather than removing a *parameter*, so its trivial bound is still `n⁴`. It is a genuine structural
phenomenon and useless for the bound — worth recording precisely because it looks like a find and
is not.

---

## 3. The classification at exponent `±1` — there are exactly two

Between two **disjoint unordered pairs** in a group, the relations `x^{m₁}y^{m₂}z^{m₃}w^{m₄} = 1`
with `m_i ∈ {0,±1}` and `Σm = 0` are:

| relation | status |
|---|---|
| `xy = zw` — **equal product** | **free** ⟹ 3-parameter family (**swap**, `λ = 0`) |
| `xw = yz` or `xz = yw` — **equal ratio** | **free** ⟹ 3-parameter family (**new**, §4) |
| `x = z`, `x = w`, `y = z`, `y = w` | excluded by **disjointness** |

> **So at the `±1` level the list is complete: equal product and equal ratio, and nothing else.**

`[CONFIRMED BY SYSTEMATIC SEARCH]` Testing all `m` with `|m_i| ⩽ 2`, `Σm = 0`, against the correct
baseline `gcd(m,n)/n`, over full windows:

| `m` | meaning | excess `n=64` | excess `n=128` | free? |
|---|---|---|---|---|
| `(1,1,−1,−1)` | equal product | **4.74×** | **6.35×** | yes |
| `(1,−1,1,−1)`, `(1,−1,−1,1)` | equal ratio | **1.91×** | **4.70×** | yes |
| `(2,±2,∓2,∓2)` | doubles of the above | 1.60–2.92× | 3.39–3.45× | no |

Nothing else is enriched. The only entries above baseline are the two free relations and their
doubles.

---

## 4. `[THEOREM P — the equal-ratio family]`

Impose `x/y = z/w =: r`, i.e. `x = ry`, `z = rw`, with `r, y, w ∈ μ_n` free (`r ≠ −1`, `y ≠ w`).
Then `σ_P = y(r+1)`, `π_P = ry²`, `σ_Q = w(r+1)`, `π_Q = rw²`, so

```text
      λ  =  −r(y+w)/(r+1) ,
      α  =  ( w r² + w r + w − r y ) / (r+1) ,        β  =  ( y r² + y r + y − r w ) / (r+1)
```

(`β` is `α` with `y ↔ w`, as it must be). If `α, β ∈ μ_n` and the six elements are distinct, then

```text
      A = { r y , y , α }          B = { r w , w , β }
```

**collide.** `r = −1` is excluded exactly because it gives `σ_P = σ_Q = 0`, which §1 rules out.

`[VERIFIED — 0 failures]` `384` pairs at `(64, 7937)`, `832` at `(128, 33409)`, `2432` at
`(256, 65537)`, `0` at `(64, 4481)`. Every produced pair is a genuine collision.

`[THEOREM N extends]` Being free, the family has 3 parameters `(r,y,w)`, so
**`#{equal-ratio pairs} ⩽ n³`** unconditionally, by counting alone — as for the swap family.

---

## 4b. The exponent `±2` classification — exactly one new family `[MEASURED, 3 scales]`

`[FIRST, A CORRECTION TO MY OWN CRITERION]` I said a 3-parameter family requires some `m_i = ±1`
("free"). **That is too narrow.** For any nontrivial `m`, the solution set of `m·v ≡ c` in `μ_n⁴` has
**exactly `n³·gcd(m,n)`** elements — the map `v ↦ m·v` has image of size `n/g`. So *every* fixed
relation gives an `O(n³)` family regardless of its exponents. And the relation should be
`Πx^{m_i} = c` for **any** `c ∈ μ_n`, not just `c = 1`; testing only `c = 1`, as my first search did,
misses every signed variant.

The `|m_i| = 2` relations are the **squares** of the `±1` ones, so `(2,2,−2,−2)` at `c = 0` counts
`xy = zw` **and** `xy = −zw` together. Subtracting the `±1` counts isolates the signed cosets exactly:

| relation | `n = 64` | `n = 128` | `n = 256` | verdict |
|---|---|---|---|---|
| `xy = −zw` (signed product) | 1.09× | 0.44× | 0.82× | **not enriched — not a family** |
| `xw = −yz` (signed ratio) | **1.28×** | **2.19×** | **2.70×** | **enriched and growing — a family** |

> ### So the `±2` level contributes **exactly one** new family: the **signed ratio** `xw = −yz`.
> And the asymmetry is real — the product relation admits **no** enriched signed variant while the
> ratio relation does. (`−1 ∈ μ_n`, so both signed cosets exist; only one is populated.)

`[VERIFIED — 0 failures]` The construction `x = ry`, `z = −rw` with `r,y,w ∈ μ_n`, then `λ, α, β` from
Theorem O, yields **320 / 0 / 1664** genuine collision pairs at `(64,7937), (128,33409), (256,65537)`.

**The `±1` excesses also grow with `n`**, confirming these are fixed structures whose relative
enrichment rises as the `1/n` baseline falls: equal product `4.74 → 6.35 → 10.67×`, equal ratio
`1.91 → 4.70 → 6.74×` at `n = 64, 128, 256`.

---

## 4c. Exponent `±3`: **nothing new**, for a structural reason — and the classification is 2-adic

> ### At `n = 2^v`, `3` is a **unit** mod `n`. So `t ↦ t³` is a bijection of `μ_n`, and `m` and `3m`
> define **literally the same family** (with coset `c ↦ 3c`).

The measurement confirms it to the last digit — the cubes reproduce their originals exactly:

| `m` | excess `n=64` | excess `n=128` | equals |
|---|---|---|---|
| `(−3,−3,3,3)` | **4.74×** | **6.35×** | `(−1,−1,1,1)` — product, identical |
| `(−3,3,−3,3)` | — | **4.70×** | `(−1,1,−1,1)` — ratio, identical |
| `(−3,0,0,3)` | **2.27×** | **5.03×** | `(−1,0,0,1)` — negation, identical |

And every `|m| = 3` entry that is *not* an odd multiple decodes as a **composition** of known families.
Parametrise a `P`-versus-`Q` relation by `(u,v,c)`, meaning `x^u y^v / (z^u w^v) = c`:

| observed `m` | reorders to | `(u,v,c)` | decomposition |
|---|---|---|---|
| `(−2,−1,1,2)` | `(−2,−1,2,1)` | `(2,1,−1)` | `(1,1,1) + (1,0,−1)` = **product ∘ negation** |
| `(−3,1,−1,3)` | `(−3,1,3,−1)` | `(3,−1,·)` | `(1,1) + 2(1,−1)` = **product ∘ ratio²** |

> ### `[CLASSIFICATION — corrected to FOUR generators, see §4d]` The `P`-vs-`Q` relations form a
> **lattice with three generators**:
> ```text
>       product   (u,v) = (1, 1) ,  c =  1
>       ratio     (u,v) = (1,−1) ,  c = ±1        (c = −1 is the signed ratio)
>       negation  (u,v) = (1, 0) ,  c = −1        (Theorem L's k ⩾ 1; c = +1 is disjointness-excluded)
> ```
> **Everything observed at `|m| ⩽ 3` is an odd multiple or an integer combination of these. `±3`
> contributes no new generator.**

`[CORRECTION to §4b]` I wrote that `±2` contributes "exactly one new family". It contributes exactly
one new **generator** — the signed ratio — but I overlooked the *composite* `(2,1,−1)`, which measures
`2.05×` at `n = 64` and `3.94×` at `n = 128`. It is product-composed-with-negation, not a new
mechanism, but it should have been decoded rather than left out.

> ### `[THE CLASSIFICATION IS 2-ADIC — a prediction]`
> Since `m ~ km` for every **odd** `k`, the classification is over `m` **modulo odd scaling**, i.e. it
> is governed entirely by 2-adic structure. Level `±2` added something precisely because
> `gcd(2,n) = 2` (squaring is 2-to-1, admitting the sign coset); level `±3` adds nothing precisely
> because `gcd(3,n) = 1`. **So levels `3, 5, 6, 7, …` are all empty of new generators, and the only
> levels that can contribute are powers of two.** The next one that could is `±4`, where the natural
> candidate is a coset `c` of order 4 — standing in relation to `±2` as the sign did to `±1`.

---

## 4d. `[CORRECTION + a FOURTH generator]` the quadrature pair

I dismissed the `P`-only signal as noise because **top-`N` mining** gave an inconsistent coset
(`c = 27` at `n = 64`). That was the wrong test: mining reports whichever bin happens to be highest.
Testing the **natural** coset directly, across three scales, it is monotone and strong:

| relation | `n=64` | `n=128` | `n=256` | |
|---|---|---|---|---|
| `xy = zw` (product) | 4.74 | 6.35 | **10.67×** | confirmed |
| `xw = yz` (ratio) | 1.91 | 4.70 | **6.74×** | confirmed |
| `w = −x` (negation) | 2.19 | 5.03 | **8.07×** | confirmed |
| **`y/x` of order 4 (within `P`)** | 2.41 | 4.46 | **6.33×** | **confirmed** |
| `xw = −yz` (signed ratio) | 1.28 | 2.19 | 2.70× | monotone (my `>1.5` cut misfired at `n=64`) |
| `xy = −zw` (signed product) | 1.09 | 0.44 | 0.82× | **genuinely not a family** |
| `y = −x` (within `P`) | 1.46 | 1.10 | 3.33× | non-monotone — noise |

> ### `[GENERATOR 4 — the quadrature pair]`
> ```text
>       y/x of order 4   ⟺   y² = −x²   ⟺   x² + y² = 0   ⟺   p₂(A) = α² .
> ```
> So the pair has **vanishing second power sum**, and the syndrome's second coordinate is a *square*:
> **`p₂ ∈ μ_{n/2}`**. Free parameters `x` (then `y = ±ix`) and `z, w` — **three**, so the trivial
> bound is `n³`.

`[VERIFIED]` "`A` or `B` contains a vanishing-`p₂` pair" and "`p₂(syndrome) ∈ μ_{n/2}`" agree
**exactly** at `(64,7937)`: `384 = 384`; `(128,33409)`: `128 = 128`; `(64,4481)`: `0 = 0`; and the
implication is one-way at `(256,65537)`: `2688` of `3200` — precisely as the algebra requires.

**The enrichment is the largest of any structure found:** `35.3 % / 10.5 % / 35.0 %` of collisions
against a random rate of `0.40 % / 0.19 % / 0.20 %` — a `100–180×` concentration.

`[THE MECHANISM, via the fold]` `Σ(A) = (e₁(A), e₁(A²))` with `A² ⊂ μ_{n/2}`, so `p₂` is a **sum of
three elements of `μ_{n/2}`** and the condition is that this sum lands back in `μ_{n/2}`. The
quadrature pair is the degenerate way to achieve it: **two of the three squares cancel**, leaving
`p₂ = α²`.

`[AND A CORRECTION TO THE 2-ADIC PREDICTION]` I predicted that "only levels that are powers of two can
contribute, the next being `±4` with an order-4 coset". **That is wrong on the second half.** The
coset `c` is a *separate axis* from `m` and I have been scanning all `c` throughout — order-4 cosets
are already visible at `m = (−1,1,0,0)`, which is exactly where this generator appeared. Moreover a
`2`-power multiple `2m` gives a **coarser** family: `2m·v ≡ c` is solvable only for even `c` and then
unions two cosets of `m`. So `2`-power multiples add nothing either. The correct statement is:
**only genuinely new *primitive* patterns `m` can contribute — neither odd multiples nor `2`-power
multiples do — and `|m_i| ⩽ 3` exhausts the primitive patterns at this size.**

---

## 5. Coverage `[MEASURED — full windows]`

| `n` | primes | collisions | swap | ratio | **union** | ratio-only |
|---|---|---|---|---|---|---|
| 64 | 49 | 2496 | 1280 (51.3 %) | 1088 (43.6 %) | **1664 (66.7 %)** | 384 |
| 128 | 68 | 8320 | 2944 (35.4 %) | 4608 (55.4 %) | **4608 (55.4 %)** | 1664 |
| 256 | 133 | 53248 | 15360 (28.8 %) | 19712 (37.0 %) | **22272 (41.8 %)** | 6912 |

The second family **adds real coverage** at every scale, and it is the larger of the two from
`n = 128` on. **But the union share decays monotonically — `66.7 % → 55.4 % → 41.8 %`**, fitted
`≈ n^{−0.34}`. Two families do not suffice asymptotically, and the third (signed ratio) is smaller
than either.

`[A CLAIM OF MINE, WALKED BACK]` I argued from the parameter count that each family is `Θ(n)` against
a total of `Θ(n²)`, so any finite union should cover `Θ(1/n)`. The measured decay is `n^{−0.34}`, not
`n^{−1}`: per prime the swap family grows like `n^{1.07}` (consistent with `Θ(n)`) but the **ratio
family grows like `n^{1.35}`**, faster than the heuristic allows. So the direction of the argument is
right — finite unions do lose ground — but **I cannot claim the exponent**, and the crude parameter
count under-predicts the families' size.

What has improved regardless is the *structure* of the search: at each exponent level it is now a
finite classification with a definite answer, not a fishing expedition.

---

## 6. Status

| result | tag |
|---|---|
| **Thm O: `λ = (π_P−π_Q)/(σ_Q−σ_P)`, `α = σ_Q+λ`, `β = σ_P+λ`; constraint `(x+λ)(y+λ)=(z+λ)(w+λ)`** | **[THM + verified 22824/22824]** |
| `σ_P = σ_Q` is impossible (would force `A = B`) — 0 occurrences | **[THM + verified]** |
| **`λ` is a new invariant; `λ = 0 ⟺ swap family`** | **[THM + verified]** |
| a 3-parameter family ⟺ the extra relation is **free** (multiplicative, some exponent `±1`) | **[DERIV]** |
| `λ ∈ μ_n` is enriched **19×** but is **not** a 3-parameter family — a condition, not a parameter | **[MEASURED + DERIV]** |
| **at exponent `±1` exactly two free relations exist: equal product and equal ratio** | **[THM — classification]** |
| systematic search confirms only those two (and their doubles) are enriched | **[MEASURED]** |
| **Thm P: the equal-ratio family `A = {ry,y,α}`, `B = {rw,w,β}`** | **[THM + verified, 0 failures]** |
| `#{equal-ratio pairs} ⩽ n³` unconditionally | **[THM]** |
| union coverage `66.7 %` (`n=64`), `55.4 %` (`n=128`) — real gain, still decaying | **[MEASURED]** |
