# PRIZE ROUND 429 — the crystal is the cell-closed stratum

**One line.** Pinning the dictionary shows the census is **tight, not an over-estimate**: the crystal
`C(128,65)` counts configurations that de-cohere *exactly and automatically*, so no argument can
reduce it — and the `2.85`-bit margin is a **multiplicative allowance over that stratum**, numerically
identical to `THE_REDUCTION`'s `ρ_σ(𝔭∖0) ≤ 6.2147`.

Continues R428. Analytic/symbolic only — no experiments were run for this round.

---

## Part 1 — the layer structure (holds regardless of the dictionary)

### 429-A — the expansion is dyadically layered, exactly

At the crystal pencil the mask is all-ones: `m − j = 2^ℓ − 1`, `j = 2^ℓ − 1`. Kummer counts carries in
`(j−ν) + (m−j)`. With `u = j − ν` and `t = v₂(u)`, adding `2^ℓ − 1` to `u` carries at positions
`t … ℓ−1` and nowhere else (`u < 2^ℓ`, so nothing propagates above). Hence

    v₂( C(m−ν, j−ν) )  =  ℓ − v₂(j − ν)

The terms sort into `ℓ+1` **layers** by coefficient valuation: `2^{r−1}` terms in layer `r ≥ 1`, one
each at `r = 0` and `r = ℓ`, totalling `2^ℓ = j+1` ✓. Layer 0 is `ν = j` alone — 426-Q's "one
surviving term" is merely the **top layer of a full dyadic stack**. Layer 1 is also a single term,
`u = 2^{ℓ−1}`, since `v₂(u) = ℓ−1` with `u < 2^ℓ` forces it.

### 429-B — layer `r` is the crystal pencil `r` folds down

The smallest index in layer `r` is `u = 2^ℓ − 2^{ℓ−r}`, so

    ν_min(r)  =  j − u  =  2^{ℓ−r} − 1

— the crystal pencil of the `r`-times-folded problem. **The layer stack is the fold tower**, and
427-D's recursion `e_{2J}(T) ≡ e_J(T̄)` is the statement that layer `r+1` sits one fold below layer
`r`, one factor of 2 deeper.

### 429-C — de-cohering is a Newton-polygon condition

With `Λ_T(ν)` the greedy valuation floor (428-C), set

    f(r)  :=  r·v_λ(2)  +  Λ_T( 2^{ℓ−r} − 1 )

`r·v(2)` climbs and `Λ_T` falls, so `f` is a **valley**, and

> `e_j(T) ≠ 0` whenever `f` attains a **strict** minimum at some `r*` and layer `r*`'s leading
> coefficient is nonzero. De-cohering requires the minimum to be attained at least twice — a repeated
> low point on the Newton polygon of the layer expansion.

Sharper than any rung condition: rung `a` demands `v ≥ 2^{a−1} ≤ v(2)`, reaching layer 0 and part of
layer 1 only; the exact condition sees all `ℓ+1` layers, a demand of order `ℓ·v(2)`.

---

## Part 2 — the dictionary, pinned

### 429-D — what the objects actually are

From `LANDING_DIGITAL.md` §7 and `THE_REDUCTION.md` §3, not reconstructed:

| symbol | meaning | value at the prize |
|---|---|---|
| `T` | **error support** of a bad configuration, a subset of `μ_n` | `\|T\| = m = n − s` |
| `m` | `n − s` | `256 − 130 = 126` |
| `s` | agreement threshold | `130` |
| ambient ring | `ℤ[ζ_n]`, `n = 256` | `v_λ(2) = n/2 = 128` |
| `h` | cells `= n/2` | `128` |
| `W(k)` | `C(h−k, (s−k)/2)` | `W(0) = C(128,65)` |

So the elements of `T` are **domain points**, not cells, and the ambient valuation of 2 is `128`.
(An earlier draft of 429-C tabulated `f(r)` with `v(2) = 64` and a `Λ_T` computed from a 65-element
`T`. Both were wrong — that table is **withdrawn**; the structure in 429-A/B/C is unaffected.)

### 429-E — the crystal IS the cell-closed stratum, exactly

Let `T` be a union of complete cells, `A ⊆ ℤ/128` the chosen cells, `|A| = 63`. Since
`ζ^{a+128} = −ζ^a`:

    E_T(z)  =  ∏_{a∈A} (1 + ζ^a z)(1 − ζ^a z)  =  ∏_{a∈A} (1 − ζ^{2a} z²)

**Even in `z`.** Therefore

> ### `e_j(T) = 0` for **every odd `j`** — exactly, automatically, not merely mod 2.

And 416-A already gives `ℱ_j = ∅` for every even `j`. So a cell-closed `T` de-coheres at **every
surviving pencil simultaneously**, and the count of such `T` is

    C(128, 63) = C(128, 65) = 2^124.1491 = the crystal.

This is the same object `THE_REDUCTION` Theorem A isolates as the `u = 0` term: `u_i(S) = 0` for all
`i` means every cell is wholly in or wholly out, weight `k = 0`, contributing `W(0) = C(h, s/2)`.

> **The digital picture and the lattice picture name the same stratum.** Cell-closed = zero ternary
> vector = the crystal.

### 429-F — the census is TIGHT, and the margin is multiplicative

Consequence, and it retires a whole line of attack:

> **No argument can reduce the census below `2^124.15`, because that many configurations genuinely
> de-cohere.** The crystal is not a bound to be improved; it is an exactly realised count.

Hence the only question is the **excess**, and the budget is a ratio:

    N(λ) = W(0) · ( 1 + Σ_{u ≠ 0} W(k(u))/W(0) )   ≤   2^127
    ⟹   1 + ρ_σ(𝔭∖0)  ≤  2^{127 − 124.1491}  =  2^2.851  =  7.2147

which is `THE_REDUCTION` §5's requirement `ρ_σ(𝔭∖0) ≤ 6.2147` **to four decimal places**. The
2.85 bits were never slack in a counting argument; they are a multiplicative allowance over the
trivial stratum, and the Banaszczyk factor is exactly the excess-over-cell-closed factor.

### 429-G — the excess is the unpaired part

Split `T` into fully-paired cells `P` and unpaired points `U`, `|T| = 2|P| + |U|`:

    E_T(z)  =  ∏_{a∈P}(1 − ζ^{2a} z²) · ∏_{u∈U}(1 + ζ^u z)

**a folded part times a square-free part** — 427-A's carry decomposition, here exact rather than mod
2, with `U` the carry word. `U = ∅` is the crystal (427-C); `U ≠ 0` is the excess, and `U` is
precisely the support of the ternary vector `u(S)` of Theorem A.

> **TIV, 427-A's carry word, and Theorem A's ternary vector are one object.** The Keystone asks
> whether the square-free factor can ever conspire with the folded factor to cancel — and the
> Newton-polygon criterion 429-C is the test for exactly that.

### 429-H — the Northcott ceiling

For nonzero `α ∈ ℤ[ζ]`, `2^{v_λ(α)} ≤ |N(α)| ≤ ‖α‖_∞^{[K:ℚ]}`, so

    v_λ(α)  ≤  [K:ℚ] · log₂ ‖α‖_∞ .

With `‖e_j‖_∞ ≤ C(m,j) ≈ 2^{n/2}` this caps achievable valuation at `≈ n²/8`, against a demand of
`≈ (n/4)log₂ n`. Demand is a `~2log₂n/n` fraction of the ceiling — Northcott does **not** close the
argument, and the linear-resource / quadratic-allowance shape is the same one R409 and 426-A found.

---

## What is proved here

* **429-A** dyadic layering `v₂(c_ν) = ℓ − v₂(j−ν)` — proved (Kummer).
* **429-B** layer `r` ↔ crystal pencil `r` folds down — proved.
* **429-C** Newton-valley criterion — proved as stated (structure; leading-coefficient caveat named).
* **429-D** the dictionary — read from `LANDING_DIGITAL.md` §7 and `THE_REDUCTION.md` §3.
* **429-E** cell-closed ⟹ `e_j = 0` for all odd `j`, exactly; count = crystal — proved, two lines.
* **429-F** the identification `2^{127−124.1491} = 7.2147 = 1 + 6.2147` — arithmetic, exact.
* **429-G** the `P`/`U` factorisation — proved; identifies TIV with the carry word.
* **429-H** Northcott ceiling — proved, does not bind.

## What is withdrawn

* The `f(r)` table in the first draft of 429-C (wrong `v(2)` and wrong `Λ_T`, both from an
  unpinned dictionary). The criterion itself stands; only the numbers were wrong.

## What this means for the programme

The digital arc R426–429 cannot and should not try to shrink the census. Its contribution is
structural: it identifies the trivial stratum exactly (429-E), shows the excess is carried by the
unpaired part (429-G), and supplies a per-configuration **non-de-cohering certificate** — the strict
Newton minimum of 429-C. The remaining question is unchanged in substance but sharper in form:

> **Does any `T` with `U ≠ ∅` de-cohere, and if so, by a factor under `7.2147`?**
