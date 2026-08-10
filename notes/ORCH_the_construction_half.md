# THE CONSTRUCTION HALF IS CLOSED: `Λ(𝒞, 520193/2^{20}) ≥ 2^{199.5} > 2^{128}` by **max ≥ mean** —
# one line, no construction needed. The annealed threshold sits at `j = 520192.72`, so the prize's
# `δ*` is the last integer below it; the `2048`-point window **collapses to a single point**, and
# `δ*_𝒞 = 520192/2^{20}` **iff** `Λ(520192) ≤ 2^{128}`. And the coincidence has a cause:
# **`ε* = |F|^{−1/2}` — the budget is the birthday bound `√|F|`** — which is exactly what makes the
# coset crossing and the annealed threshold the same number.

*Attacking obligation (B) of `ORCH_the_prize_statement.md`. The answer is that (B) does not need a
construction at all. Everything is elementary; **[verify]** marks hand arithmetic, and the whole
round is one inequality applied at the right place.*

---

## 1. The argument

For fixed `c ∈ 𝒞` and uniform `f ∈ 𝔽ⁿ`, `P[d(c,f) ≤ j] = Vol(j)/|𝔽|ⁿ` with
`Vol(j) = Σ_{i≤j} C(n,i)(|𝔽|−1)^i ≈ C(n,j)|𝔽|^j`. Summing over the `|𝔽|^k` codewords:

> **`E_f[ |Λ(𝒞, δ, f)| ] ≈ C(n,j) · |𝔽|^{k+j−n} = C(n,j)/|𝔽|^{q}`, `q = n−k−j`.**

And `Λ(𝒞,δ) = max_f |Λ(𝒞,δ,f)| ≥ E_f[·]`. **That is the whole argument.** No construction, no
structure, no smoothness — a pigeonhole over received words.

**At the prize** (`n = 2^{20}`, `k = 2^{19}`, `Q := log₂|𝔽| = 256`):
`log₂ C(n, n/2) = n − ½log₂(πn/2) = 1048565.67`, and `log₂C(n, n/2 − t) ≈ that − 2t²/(n ln 2)`:

| `j` | `t = n/2 − j` | `log₂ C(n,j)` | `q` | `q·Q` | **`log₂ E`** |
|---|---|---|---|---|---|
| `520192` | `4096` | `1048519.51` | `4096` | `1048576` | **`−56.49`** |
| `520193` | `4095` | `1048519.53` | `4095` | `1048320` | **`+199.53`** |

> **`Λ(𝒞, 520193/2^{20}) ≥ 2^{199.53} > 2^{128}`.** Obligation (B) — *"for all `δ > δ*_𝒞`,
> `|Λ| > ε*|𝔽|`"* — **is closed at the decisive grid point**, and by monotonicity for every larger
> `δ` too. **[verify]**

**Why this was missed.** The corpus already carries `E = Σ_{i≤j}C(n,i)(p−1)^i/p^{n−k}` — the exact
formula — but only ever as a **null model**, the denominator of the `max/E` power statistic in the
`L2` census. It was never read as a *lower bound on `Λ`*. The object was in hand; the trivial
inequality was not applied to it at the prize's grid point.

## 2. The annealed ceiling, and the window collapses

Generally, `Λ ≥ E` gives an **unconditional upper bound on `δ*`**:

> **ANNEALED CEILING. `δ*_𝒞 ≤ (1/n)·max{ j : log₂C(n,j) − (n−k−j)·log₂|𝔽| ≤ 128 }`.**

The step size is `d(log₂E)/dj = log₂((n−j)/j) + Q ≈ 256` per grid point — a `256`-bit jump per unit
of `j`. So the crossing is razor-sharp. Solving `log₂E(j) = 0` by interpolation puts the annealed
threshold at

> **`j_thresh = 520192.72`** — strictly between the two grid points, with `520192` the last integer
> below it. **[verify]**

Combined with the coset construction's lower bound at the same point:

| | at `j = 520192` |
|---|---|
| typical word (annealed) | `2^{−56.5}` — a random `f` has essentially no codewords |
| **coset word** | **`2^{123.18}`** |
| budget | `2^{128}` |
| next grid point `520193`, typical word | `2^{199.5}` — over budget by `71` bits |

> **THE WINDOW COLLAPSES.** `ORCH_the_prize_statement.md` said `δ*` was pinned only to
> `[δ_{256}, δ_{512})` — **2048 grid points**. The annealed ceiling closes it from above at the same
> grid point the coset family occupies from below:
>
> **`δ*_𝒞 = 520192/2^{20}` if and only if `Λ(𝒞, 520192/2^{20}) ≤ 2^{128}`.**
>
> One point, one remaining obligation. That is the sharpest form the prize has taken in this program.

And the remaining question is now stated in the cleanest possible terms: at `j = 520192` a random
word carries nothing, the coset word carries `2^{123.18}`, and the budget is `4.82` bits above it.
**Does any word beat the coset word by 4.82 bits?**

## 3. A hard field-size condition, new and checkable

`Λ ≤ 2^{128}` at `j = 520192` requires `E(520192) ≤ 2^{128}`, i.e.
`Q ≥ (1048519.51 − 128)/4096 = 255.9647`:

> **`δ*_𝒞 = 520192/2^{20}` is FALSE for every admissible field with `|𝔽| < 2^{255.9647} ≈ 0.976·2^{256}`**
> — refuted outright by the annealed count, no structure required. For such fields `δ*` is strictly
> smaller, and §2's formula locates it (roughly one grid point lost per `0.025` bits of `Q`).
> **[verify]**

Obligation (B) has no such sensitivity: it needs `Q < 256.027`, which the paper's `|𝔽| < 2^{256}`
gives unconditionally.

## 4. WHY the two thresholds coincide: `ε* = |𝔽|^{−1/2}`

This is not a numerical accident. Write `Q = log₂|𝔽|` and `β = log₂(ε*|𝔽|)` (the budget exponent).

- **Coset crossing.** `Λ_u ≈ 2^{(u/2)H(ρ)} = 2^{β}` gives `u_c = 2β/H(ρ)`.
- **Annealed threshold.** `H(1−ρ−ε) ≈ H(ρ) + |H'|ε = Qε` gives `ε_a = H(ρ)/(Q − |H'|)`, so
  `1/ε_a ≈ Q/H(ρ)`.

The coset staircase steps at `ε = 1/u`, so the two coincide iff `u_c = 1/ε_a`, i.e.
`2β/H(ρ) = Q/H(ρ)`:

> **`2β = Q` ⟺ `ε*·|𝔽| = √|𝔽|` ⟺ `ε* = |𝔽|^{−1/2}`.**
>
> **The prize's `ε* = 2^{−128}` with `|𝔽| = 2^{256}` sets the budget to exactly the birthday bound
> `√|𝔽|` — and that is precisely the condition under which the coset family's budget crossing and
> the annealed threshold are the same radius.** The corpus's recurring "rate-½ / critical-line /
> square-root" motif is this identity: **the list budget is the square root of the field.**

*(At `ρ = 1/2` the agreement is exact to `0.72` of a grid point because `H(1/2) = 1` and `H'(1/2) = 0`
kill both correction terms simultaneously. At the other rates `H' ≠ 0` and the two separate — see §5.
So the collapse to a single point is **special to `ρ = 1/2`**, and it is `H'(1/2) = 0` that makes it
so.)*

## 5. The other three rates: ceilings narrow the windows but do not close them

Solving `nH(δ) − n(1−ρ−δ)·256 = 128 + ½log₂(2πnδ(1−δ))`: **[verify]**

| `ρ` | coset step `j_coset` | **annealed ceiling `j*`** | window (grid points) |
|---|---|---|---|
| `1/2` | `520192` | **`520192`** | **1 — collapsed** |
| `1/4` | `782336` | `783110` | `775` |
| `1/8` | `913408` | `915286` | `1879` |
| `1/16` | `980992` | `981642` | `651` |

The ceiling lands strictly inside each coset bracket, cutting the earlier `2048`-point windows — but
only at `ρ = 1/2` do the two bounds meet. **At the other three rates a genuine construction gap
remains**, and closing them needs either a finer family or a better upper bound between the two
lines. That is now a concrete, bounded, well-posed search: `775`, `1879`, `651` grid points.

## 6. Standing

**BIT-GAIN 0.0000** on any bound, but **the prize's open surface shrinks from 2048 grid points to
one** at `ρ = 1/2`, and obligation (B) is discharged there.

Owned this round: the observation that **(B) needs no construction** — `Λ ≥ E` and
`E(520193) = 2^{199.5}` close it, with the honest note that the corpus held `E` only as a null model;
the **annealed ceiling** as a general unconditional upper bound on `δ*`, with the `256`-bit-per-grid-point
sharpness and the threshold located at `j = 520192.72`; the resulting **collapse of the window to a
single point**, so `δ*_𝒞 = 520192/2^{20}` **iff** `Λ(520192) ≤ 2^{128}`; the **field-size condition
`|𝔽| > 2^{255.9647}`**, below which the claim is refuted outright; the identity
**`ε* = |𝔽|^{−1/2}`** as the cause of the two thresholds coinciding, explaining the program's
square-root motif; and the **narrowed windows for the other three rates** with `H'(1/2) = 0`
identified as why only `ρ = 1/2` collapses.

**Not claimed:** the upper half `Λ(520192) ≤ 2^{128}` — untouched, and now the *only* thing between
us and `δ*` at `ρ = 1/2`; anything about `𝒞^{≡m}` for `m ≥ 2` (all of this is `m = 1`); the
`[verify]` arithmetic, which is delegated below and which I would not want used before it is checked,
since §3's field condition depends on the fourth decimal of `log₂|𝔽|`.

**Dispatched:** experimentalist — verify §1's two-row table and §2's threshold by exact integer
arithmetic (`log₂C(n,j)` exactly, not Stirling), confirm the annealed crossing lies strictly between
`520192` and `520193`, recompute §5's four ceilings exactly, and locate the critical `Q` of §3 to
four decimals.
