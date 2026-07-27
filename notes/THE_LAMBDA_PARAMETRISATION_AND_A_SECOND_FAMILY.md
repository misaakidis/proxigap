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

## 5. Coverage `[MEASURED — full windows]`

| `n` | primes | collisions | swap | ratio | **union** | ratio-only |
|---|---|---|---|---|---|---|
| 64 | 49 | 2496 | 1280 (51.3 %) | 1088 | **1664 (66.7 %)** | 384 |
| 128 | 68 | 8320 | 2944 (35.4 %) | 4608 | **4608 (55.4 %)** | 1664 |

The second family **adds real coverage** — `51.3 % → 66.7 %` at `n = 64` and `35.4 % → 55.4 %` at
`n = 128`. At `n = 128` the ratio family is the larger of the two and contains the swap family; at
`n = 64` it does not. `[n = 256 running.]`

**But the union share is still decaying** (`66.7 % → 55.4 %`), so two families do not suffice
asymptotically any more than one did. What has improved is the *structure* of the search: it is now a
classification with a finite answer at each exponent level, not a fishing expedition.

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
