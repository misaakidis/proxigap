# The Littlewood–Offord sweep: **closed, negatively** — the entire theory is vacuous at fixed `k`, and `Exc ⩽ 64·A(n/2)` is exactly the trivial bound

*2026-07-26. Executes the `[ACTION]` from `fold_descent_identity_and_the_math_to_invent.md` §4. The
verdict is negative on both halves, for two independent and decisive reasons. **This downgrades my
own ranking from the previous turn**, where I called the LO target "the first target of the right
type with slack". It is the right *type*; it has no *content*. Two salvage items survive, one of them
new and worth banking.*

---

## 1. Reason one: LO theory is asymptotic in `k`, and our `k` is 6 `[DERIV — decisive]`

The Littlewood–Offord problem bounds the **concentration probability**
`ρ(v) = sup_a Pr[ Σ_{i=1}^{k} η_i v_i = a ]` for random signs `η_i`. Everything in the literature —
Erdős's `\binom{k}{⌊k/2⌋}2^{-k} ≈ k^{-1/2}`, Halász, and the inverse theorems (Tao–Vu, *Annals* 169
(2009); Nguyen–Vu, *Optimal inverse Littlewood–Offord theorems*, arXiv:1004.3967) — is a statement
about **`k → ∞`**. The inverse theorems' hypothesis is `ρ ≫ k^{-C}`, and their conclusion is that
most `v_i` lie in a GAP of bounded rank and volume.

> ### Our `k` is **6**, and it is 6 forever `[DERIV]`
> `κ ⩽ 2⁶ = 64` is a *hard, deterministic* bound already. Erdős's theorem would give
> `κ ⩽ 2·\binom{6}{3} = 40` over `ℝ` — **a worse constant than counting, and it does not hold over
> `F_p` anyway** (over `F_p` there is no order, and all 64 signings can vanish, e.g. all `v_i = 0`).
> The inverse theory's hypothesis "`ρ` is large" is not even expressible: with `k = 6` there is no
> asymptotic regime. **The theory is vacuous here, not merely inapplicable.**

This is the same failure mode as `crypto_sweep_verdict.md` §1's Carter–Wegman diagnosis
(a one-element key space means the degree bound has nothing to vary over): **the machinery needs a
parameter to go to infinity, and ours is frozen at the word length `w = 3`.**

---

## 2. Reason two: the bound it would give is the trivial bound `[DERIV — decisive]`

`fold_descent_identity_and_the_math_to_invent.md` §3 offered `Exc ⩽ 64·A(n/2)` as "unconditional,
too weak by exactly one factor of `n`". Comparing against the trivial bound shows it is **not weak by
one factor — it is not an improvement at all.**

**The trivial pointwise bound, stated properly.** `(e₁, p₂)` is equivalent to `(e₁, e₂)`, and a
3-element multiset of `μ_n` is the root set of `T³ − e₁T² + e₂T − e₃` with `e₃ = x₁x₂x₃ ∈ μ_n`. So
the fibre is indexed by `e₃`, giving

```text
     h(z)  ⩽  n        for every syndrome z ,        hence   R₃ ⩽ 6n·n³ = 6n⁴ ,   Exc = O(n⁴) .
```

And `A(m) = E₃(μ_m) − D₃(m) ≈ m⁶/p`, so with `m = n/2`, `p ≍ n²`:

```text
     64·A(n/2)  ≈  64 · n⁶/(64·n²)  =  n⁴ .
```

> **`Exc ⩽ 64·A(n/2)` and the trivial `Exc ⩽ 6n⁴` are the same bound.** The fold-descent route
> recovers the trivial bound and nothing more, and closing the remaining factor `n` is the entire
> problem — unchanged, not reduced. `[MY §3 CLAIM CORRECTED]`

**And the union bound over the 64 sign patterns is a partition, not a saving.** For fixed `(ε,δ)`,
`ε_j√z_j` ranges over the sector `ε·R ⊂ μ_n`, so the 64 counts **partition** `R₃` — they sum to it by
construction. Nothing is gained by splitting and nothing by reassembling. `[The "honest residue"
flagged in §4 of that note is fatal, not cosmetic.]`

---

## 3. What the sweep did turn up, and why none of it bites

| line | verdict |
|---|---|
| Erdős–Littlewood–Offord, Halász | asymptotic in `k`; at `k=6` weaker than the trivial `2^k` |
| Tao–Vu inverse ILO (*Annals* 2009); Nguyen–Vu optimal ILO | hypothesis `ρ ≫ k^{-C}` inexpressible at `k=6` |
| ILO **over `F_p`** (a small literature exists) | same `k → ∞` structure; nothing at fixed small `k` |
| bilinear/quadratic LO variants (Costello) | about quadratic *forms* in many variables — again `k → ∞` |
| **Shkredov**: `\|3Γ\| ≫ \|Γ\|²/log\|Γ\|` for `\|Γ\| < √p` | a **lower** bound on the sumset ⟹ a **lower** bound on `E₃` via Cauchy–Schwarz. Wrong direction |
| Murphy–Rudnev–Shkredov–Shteinikov `E(A) ≲ \|A\|^{49/20}` | second-order energy for small-multiplicative-doubling sets; our `A(m) ≈ m⁴` is the *random* term, already understood |
| Heath-Brown–Konyagin `E(Γ) ≪ m^{5/2}` | second-order; the third-order excess `A(m) ≈ m⁶/p` is not the bottleneck |

`[CLEAN UNKNOWN]` Nothing anywhere bounds the number of tuples in a multiplicative subgroup admitting
a vanishing `±1` signing of their **square roots**. Fourth independent sweep (crypto, gcd,
vanishing-sums, LO) returning the same absence.

---

## 4. Salvage — two items, one new

### 4a. `h(z) ⩽ n` unconditionally, and it is **essentially attained** `[NEW — worth banking]`

The `e₃`-indexing argument above is elementary and, as far as this corpus goes, unstated. What makes
it worth recording is that **it is nearly tight**:

```text
     3 │ n :   h_max  =  n/3     (the ω-construction, measured exactly at n = 12, 24, 48, 96)
     bound  :   h_max  ⩽  n
```
— within a factor 3.

> **So `h_max = O(1)` at `n = 2^v` is not a soft consequence of anything.** The general bound is `n`,
> it is attained to within a factor 3 when `3 │ n`, and the measured `h_max = 2` at `n = 2^v` is a
> genuinely different regime that no `n`-uniform argument can reach. This sharpens
> `hmax_matching_reformulation.md` §2's reconciliation from "no `n`-uniform theorem gives `θ = 0`" to
> the quantitative "**the `n`-uniform truth is `θ = 1`, and it is attained**".

### 4b. What survives of the fold-descent identity

Unaffected by this sweep, because they are structural rather than quantitative:

1. `R₃ = Σ_{E₃(μ_{n/2})} κ` — exact, two derivations, verified numerically. **[STANDS]**
2. **The diagonal of the folded energy variety is exactly `D₃`.** `D₃` is not a separate
   combinatorial object. **[STANDS — the most durable thing from this line]**
3. **The level-1 condition folds *signlessly*** — all its arithmetic lives in `μ_{n/2}`, and the top
   level of the tower enters only through the level-0 condition. **[STANDS]**
4. The `κ` model calibrated to 6 %. **[STANDS]**

None of these gives a bound. They say where the difficulty is, not how to remove it.

---

## 5. Status

| item | tag |
|---|---|
| LO/ILO theory is asymptotic in `k`; our `k = 6` is frozen ⟹ **vacuous** | **[DERIV — decisive]** |
| Erdős's bound at `k=6` is weaker than the trivial `2^k`, and fails over `F_p` anyway | **[DERIV]** |
| `h(z) ⩽ n` via `e₃`-indexing; `R₃ ⩽ 6n⁴` | **[DERIV — new, elementary]** |
| `h_max = n/3` when `3 │ n` ⟹ the `n`-uniform bound is **attained to within 3** | **[MEASURED + DERIV]** |
| **`Exc ⩽ 64·A(n/2)` *is* the trivial bound `O(n⁴)` — no improvement** | **[DERIV — corrects my own §3]** |
| the 64 sign patterns **partition** `R₃`; splitting and reassembling gains nothing | **[DERIV — the residue was fatal]** |
| Shkredov `\|3Γ\| ≫ \|Γ\|²/log\|Γ\|` — a lower bound, wrong direction | **[VERIFIED src]** |
| no result anywhere on vanishing `±1` signings of square roots in a subgroup | **[CLEAN UNKNOWN — fourth sweep, same absence]** |
| fold-descent identity, diagonal `= D₃`, signless folding, calibrated `κ` | **[STAND — structural, not quantitative]** |
| **my previous ranking of the LO target** | **[DOWNGRADED — right type, no content]** |
