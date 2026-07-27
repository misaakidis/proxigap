# The cap mechanism **does** transport in `m` — degree 2, uniformly in `m`, on the block-free stratum — but it transports as a **reformulation**, not an inequality

*2026-07-27. The experiment flagged as highest-value in `SESSION_2026-07-27_REVIEW_AND_ROUTE.md` §4(2).
The answer is a genuine positive with a decisive limitation, and a third finding I did not expect: the
degeneracy locus of the transported cap is **exactly the block locus**, which independently validates
the corpus's block decomposition as the right one for this mechanism.*

---

## 1. `[THM — the m-uniform shape cap]`

Work at `w = 2`, syndrome `(e₁, p₂)`. Fix a **shape** `(r₂, …, r_{m−1}) ∈ μ_n^{m−2}` and consider

```text
      S  =  { x , r₂x , … , r_{m−1}x , y }  ⊆  μ_n ,
      R  =  1 + Σ_{j⩾2} r_j ,        Q  =  1 + Σ_{j⩾2} r_j² .
```

Then `e₁ = xR + y` and `p₂ = x²Q + y²`. Eliminating `y = e₁ − xR`:

```text
      ┌──────────────────────────────────────────────────────────────┐
      │      x²(Q + R²)  −  2 e₁ R x  +  (e₁² − p₂)  =  0            │
      └──────────────────────────────────────────────────────────────┘
```

**A quadratic in `x` whose degree is 2 for every `m`.**

> ### For each shape and each syndrome there are **at most 2** such subsets — for every `m`,
> provided `Q + R² ≠ 0`.

`[VERIFIED]` max per `(shape, z)` `= 2` at `m = 3, 4, 5, 6, 7`, for `n = 32` and `n = 64`, ~300 random
shapes at each `(n, m)`. The `m = 3` fibre cap of `the_fibre_cap_theorem.md` is the case `m − 2 = 1`.

---

## 2. `[THE UNEXPECTED PART]` the degeneracy locus **is** the block locus

The quadratic degenerates iff `Q + R² = 0`. Measured at every `m` tested:

> ### every over-count at `Q + R² = 0` consists **entirely of block-containing subsets**.

At `m = 4`, `n = 32`, `p = 1153` the degenerate shape is `(r₂, r₃) = (i, −i)`: then `R = 1`,
`Q = −1`, `Q + R² = 0`, and the quadratic collapses to `0 = 0` at `z = (0,0)`. Its solutions are
**exactly the `8 = n/4` full `μ_4`-cosets**

```text
      {1, i, −i, −1},  {67, 67i, −67i, −67},  …        all with  (e₁, p₂) = (0, 0) .
```

`Q + R² = 0` with `R = 1` forces `r₃ = −r₂` and `1 + 2r₂² = −1`, i.e. `r₂ = ±i` — the shape *is* three
quarters of a `μ_4`-block.

> ### **On the block-free stratum the cap is 2, uniformly in `m`.**
> And the mechanism breaks *precisely* on the blocks — the same objects the corpus removes for
> core-invisibility. That is independent structural confirmation that the block decomposition is the
> right one, arrived at from the cap side rather than from the syndrome side.

`[THE PATTERN REPEATS]` At `m = 3` the cap's degeneracy was `1 + r + r² = 0` (`r` of order 3, needing
`3 ∣ n`, killed by `(C3)`). At `m ⩾ 4` it is `Q + R² = 0`, realized by `μ_4`-partial-blocks — **not**
killed by `(C3)`, and killed instead by block-freeness. Two hypotheses, two degeneracies, same shape
of argument.

---

## 3. `[THE LIMITATION — and it is decisive]` this is reformulation number ten, not inequality number one

The statement is **per shape**, and shapes range over `μ_n^{m−2}` — `n^{m−2}` strata. Union-bounding:

```text
      Ψ_m  ⩽  2 · n^{m−2}          — worse than the trivial C(n,m)/p² .
```

Worse, the reduction is *reversible*: each `S` of size `m` yields `m(m−1)` shapes (choose `y`, then
the base `x`), so

```text
      #{realized shapes at z}   is equivalent to   Ψ_m   up to a factor  m(m−1) .
```

> ### So the cap moves the problem from "bound `Ψ_m`" to "bound the number of realized shapes per
> syndrome", and those are the same problem up to `m²`. **It is a bijective reformulation with an
> `m`-uniform degree bound — not an inequality.**

`HANDOFF_2026-07-21.md` §3 states the strategic fact this lands on: *"We hold nine exact
reformulations and zero inequalities. Reformulations are bijections, so the count is invariant by
construction."* **This is the tenth.** It is the first that is uniform in `m`, and it is `ℓ^∞`-typed,
which is why it was worth doing — but it does not cross the line.

---

## 4. `[NEGATIVE]` fixing `O(1)` parameters buys only a constant factor

The other half of the test: does fixing a *single* ratio (the `m = 3` move) still cap at `m ⩾ 4`?
Block-free, full enumeration:

| `n` | `p` | `m` | `Ψ_m` | cap `r=−1` | cap `r=i` | cap generic |
|---|---|---|---|---|---|---|
| 32 | 1153 | 3 | 1 | 1 | 1 | 1 |
| 32 | 1153 | 4 | **2** | 2 | 2 | 2 |
| 32 | 1153 | 5 | **5** | 3 | 4 | 4 |
| 32 | 1153 | 6 | **7** | 5 | 6 | 7 |
| 64 | 4289 | 5 | **6** | 3 | 4 | 3 |
| 64 | 4481 | 5 | **7** | 3 | 4 | 4 |

`cap / Ψ ≈ 0.5–1.0`, both growing with `m`. **No separation.** The dimension count explains it: with
`w = 2` constraints, fixing one parameter leaves `m − 3` free directions, and `m = 3` is special
because that is exactly `0`. To close the system you must fix `m − 2` parameters — which is §1, with
its `n^{m−2}` strata.

---

## 5. `[BY-PRODUCT]` the blocks are visible in the raw numbers

Without block-freeness, `max_z N_m(z)` at `m = 4` is **exactly `n/4`** — `8` at `n = 32`, `16` at
`n = 64` — attained at `z = (0,0)` by the `μ_4`-cosets. Imposing block-freeness collapses it to `2`
at both. A clean numerical rediscovery of core-invisibility.

---

## 6. `[NEW MEASUREMENT — flagged as thin]` how `Ψ_m` actually grows

```text
      n = 32, p = 1153 :   Ψ_m  =  1, 2, 5, 7, 12, 32      for m = 3 … 8
      n = 64, p = 4289 :   Ψ_m  =  1, 2, 6                 for m = 3 … 5
```

`Ψ` depends mainly on `m` and only weakly on `n` (`Ψ₄ = 2` at both; `Ψ₅ = 5` vs `6`). The `m = 8`
value `32 = n` is a single rotation orbit over a fixed syndrome and is a visible jump.

> `[NOT A CLAIM]` If that growth were geometric it would bear directly on `(R★)`'s *"uniformly in
> `m`"*. **This is six points at one `(n,p)`, and `m = 8` is only `n/4` while the hard point is
> `m = n/2`.** Given how many two-scale patterns broke at the third scale this session, I record it as
> a question, not as evidence. The right follow-up is `Ψ_m` at two more primes and to `m = n/2`.

---

## 7. Status

| item | tag |
|---|---|
| **`x²(Q+R²) − 2e₁Rx + (e₁²−p₂) = 0`: degree 2 for EVERY `m`** | **[THM]** |
| ⟹ ⩽ 2 subsets per (shape, syndrome), uniformly in `m`, if `Q + R² ≠ 0` | **[THM + VERIFIED `m ⩽ 7`, `n = 32, 64`]** |
| **the degeneracy `Q + R² = 0` is exactly the BLOCK locus** (`m=4`: shape `(i,−i)`, the `n/4` `μ_4`-cosets at `(0,0)`) | **[VERIFIED at every `m` tested]** |
| ⟹ **on the block-free stratum the cap is 2, uniformly in `m`** | **[THM — the transport]** |
| ⟹ independent confirmation that the corpus's block decomposition is the right one here | **[DERIV]** |
| `m=3` degeneracy was `1+r+r²=0` (killed by C3); `m⩾4` is `Q+R²=0` (killed by block-freeness) | **[DERIV — same shape twice]** |
| **`n^{m−2}` strata, and shape-count ≡ `Ψ_m` up to `m(m−1)` ⟹ REFORMULATION, not inequality** | **[DERIV — the limitation]** |
| ⟹ **reformulation number ten** (corpus holds nine and zero inequalities) — first one uniform in `m` | **[DERIV — honest placement]** |
| fixing `O(1)` parameters at `m ⩾ 4` buys only a constant factor (`cap/Ψ ≈ 0.5–1.0`) | **[MEASURED — negative]** |
| without block-freeness `max_z N_4 = n/4` exactly, at `(0,0)`, from the `μ_4`-cosets | **[MEASURED]** |
| `Ψ_m = 1,2,5,7,12,32` (`n=32`, `m=3…8`); `1,2,6` (`n=64`) — mainly `m`-dependent | **[MEASURED — thin, a question not a claim]** |
