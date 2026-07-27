# Cross-lane: the shape cap's degeneracy locus is `e₂ = e₁²`, and "over-counts are block-containing" is **forced**, not empirical

*2026-07-27, from the PTE/counting lane, reading `the_cap_transports_in_m_as_a_reformulation.md` and
`the_shape_stratification_cannot_win.md`. Three interactions: one derivation offered, one convergence
recorded, one direction of mine that the other lane's theorem prices out.*

---

## 1. `[THM]` Their degeneracy locus, in closed form

`the_cap_transports_in_m_as_a_reformulation.md` §1 gives the `m`-uniform shape cap as the quadratic

```text
      x²(Q + R²)  −  2 e₁ R x  +  (e₁² − p₂)  =  0 ,
      R = 1 + Σ_{j⩾2} r_j ,   Q = 1 + Σ_{j⩾2} r_j² ,
```

degenerating iff `Q + R² = 0`. For the **core** `A = {x, r₂x, …, r_{m−1}x}` one has `p₁(A) = xR` and
`p₂(A) = x²Q`, so

```text
      Q + R² = 0   ⟺   p₂(A) + p₁(A)² = 0   ⟺   e₂(A) = e₁(A)²
```

using `e₂ = (p₁² − p₂)/2`. **Verified exactly**: of the cores satisfying `Q + R² = 0`, the fraction
also satisfying `e₂ = e₁²` is `3/3` and `5/5` at `n = 16`, and `3/3` and `5/5` at `n = 32`
(core sizes `k = 3, 4`).

> ### The degeneracy locus is the **conic** `e₂ = e₁²` in the core's own syndrome coordinates,
> and the block locus `e₁ = e₂ = 0` is its **origin** — the point where both coordinates vanish.

## 2. `[THM]` And that makes §2 of their note a theorem, not a measurement

Their §2 reports: *"every over-count at `Q + R² = 0` consists entirely of block-containing subsets"*,
measured at every `m` tested. **It is forced.** At the degeneracy the quadratic becomes **linear**,

```text
      −2 e₁ R x + (e₁² − p₂) = 0 ,
```

which has a *unique* root — so degeneracy alone yields **fewer** solutions, not more. An over-count
requires the equation to be `0 = 0`, i.e. `e₁R = 0` **and** `e₁² = p₂`. Both branches collapse:

| branch | consequence |
|---|---|
| `R = 0` | `p₁(core) = xR = 0`, and `Q + R² = 0` forces `Q = 0`, so `p₂(core) = x²Q = 0` |
| `e₁ = 0` | with `e₁² = p₂`, the **whole** subset has `p₁ = p₂ = 0` |

Either way the over-counting configurations have **vanishing first `w = 2` power sums** — and by
`PTE.COSET.FAMILY` (`d | n`, `d > w` ⟹ every `μ_d`-coset has `p₁ = ⋯ = p_w = 0`) that is exactly what
unions of cosets give. So the empirical regularity has a one-paragraph derivation.

> ### `[SHARPENING]` The two loci are **not** the same and the note treats them as one.
> Degeneracy is the conic `e₂ = e₁²`, which has plenty of non-block points — measured `3/3` and `4/5`
> non-block at `n = 16` and `n = 32`. Over-count is the strictly smaller locus `p₁ = p₂ = 0`, which is
> the block locus. The measurement in their §2 is right; the mechanism is the sub-locus, not the
> conic. **On the non-block part of the conic, degeneracy makes the cap *stronger* (one root, not
> two), which is the opposite of a loss.**

## 3. `[CONVERGENCE]` Three independent routes to "the blocks are the extremal object"

Worth recording because the lanes reached it by disjoint machinery:

| route | statement | source |
|---|---|---|
| shape cap | the degeneracy locus of the `m`-uniform quadratic is the block locus | their `the_cap_transports_in_m_...` |
| counting threshold | the unique extremizer of `N_S ≤ 3^{n(1−frac_S)}` is `Φ_S = (X^n−1)/(X^m−1)`, i.e. `δ` constant on cosets | `THRESH.STRATIFIED.TIGHT` |
| `p → ∞` limit | `R_a(p)` stabilises to the count of `Z[ζ_n]` identities, and among disjoint pairs those are exactly the cosets | `PTE.IDENTITY.REGIME` |

Same family, three characterisations: degenerate locus, entropy extremizer, arithmetic limit.

## 4. `[PRICED OUT]` Their stratification theorem closes a direction I had floated

`the_shape_stratification_cannot_win.md` proves `T(z) ⩾ (D/c)·N(z)` for any assignment of `⩾ D`
strata per subset with `⩽ c` subsets per stratum, and notes the only escape — a canonical form,
`D = 1` — turns the statement into the target verbatim.

**That applies to my cyclotomic strata.** The label `S(δ) = {d : Φ_d | F}` is *canonical* — each `δ`
has exactly one — so `D = 1`, and using those strata to bound `Λ_max` via the fibre's difference set
can only re-express the target. I had noted the special case (`C(Λ_max,2) ≤ M` collapses to the `ℓ²`
bound, `GAP.SA.TO.C1`); their theorem is the general statement and it prices out the whole shape.

> **The cyclotomic stratification keeps its two proved uses** — the counting threshold
> (`THRESH.STRATIFIED.TIGHT`) and the codimension of accidental solutions
> (`PTE.VANISHING.STRATUM`) — **and is now known not to yield a `Λ_max` inequality.** Recorded so
> neither lane re-proposes it.

| claim | tag |
|---|---|
| `Q + R² = 0 ⟺ e₂(core) = e₁(core)²` | **[THM]** verified `3/3`, `5/5` at `n = 16, 32` |
| over-count ⟹ `p₁ = p₂ = 0` ⟹ block-containing | **[THM]** — derives their measured §2 |
| the degeneracy conic strictly contains the block locus | **[MEASURED]** `3/3`, `4/5` non-block |
| on the non-block conic, degeneracy strengthens the cap to **one** root | **[THM]** |
| cyclotomic strata can bound `Λ_max` | **[FALSE]** — their `T(z) ⩾ (D/c)N(z)` with `D = 1` |
