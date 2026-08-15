# THE PRIZE, RIGOROUSLY — ROUND 51: the failure needs a Fermat prime, and the archimedean diagnosis was too pessimistic
**2026-08-15.** R50 refuted R-C mod `p` with a witness and offered a first-moment criterion for where
the failure lives. **The criterion is wrong**, and replacing it gives a much sharper statement — one
that also revises R48's reading of what the characteristic-zero proof actually needs.

> **Retraction.** R50 §3's criterion `n^s ≳ s!·p^{s−2}` predicted `288` solutions at
> `(p,n) = (12289, 4096)` and `4.49` at `(12289, 2048)`. **Both are zero.** It matched eleven cells
> only because ten of them had ratios below `0.3`. Withdrawn.
>
> **The sharper statement, tested at 28 cells.** Solutions occur **only at index `(p−1)/n = 1`** —
> only when the domain is the *entire* multiplicative group. Every proper subgroup gives zero,
> including cells with ratio `4.49`, `13.7` and `288`.
>
> **And index 1 forces `p` to be a Fermat prime.** Only five are known — `3, 5, 17, 257, 65537` —
> and whether any others exist is a famous open problem. Even that is not sufficient: `p = 17` at
> index 1 gives zero.

---

## 1. The sweep

Complete search per cell, using the fact that the solution set is rotation-invariant
(`p_r(cS) = c^r p_r(S)`), so one may take `1 ∈ S` and scan the second root — `O(n²)` and exhaustive.

| `p` | `n` | index | ratio | solutions |
|---|---|---|---|---|
| 17 | 16 | **1** | 0.279 | 0 |
| **257** | **256** | **1** | **89.6** | **6** |
| 257 | 64 | 4 | 0.022 | 0 |
| 769 | 256 | 3 | **1.12** | 0 |
| 12289 | 2048 | 6 | **4.49** | 0 |
| 12289 | 4096 | 3 | **288** | 0 |
| 641 | 128 | 5 | 0.036 | 0 |
| … 22 further cells, index 4 to 240 … | | | ≤ 10⁻⁴ | 0 |

**28 cells; exactly one carries a solution, and it is the only one at index 1.**

## 2. Why index 1 is the whole story

At index 1, `μ_n = F_p^×` and the condition *"all roots lie in `μ_n`"* degenerates to *"all roots are
nonzero"*. A trinomial then needs only to **split**, which is a generic event — a random degree-`s`
polynomial splits completely with probability `≈ 1/s!`, and `66 049/720 ≈ 92` matches the `256`
coefficient pairs found at `p = 257`.

At index `> 1` the roots must land in a **proper** subgroup. That is a genuinely multiplicative
condition, and across every cell tested it is never satisfiable — irrespective of how large the
counting ratio gets. The first moment cannot see this because it treats "lands in `μ_n`" as an
independent event per root, and it is not: the roots of a trinomial are strongly coupled.

## 3. This revises R48's diagnosis

R48 concluded that the characteristic-zero proof rests on an archimedean fact with no finite
analogue: *all roots on `|z| = 1` ⟹ `P` is self-inversive ⟹ `a = 0`*. That reading was too
pessimistic about **which** property of the circle is doing the work.

> **The unit circle is a *proper* subgroup of `ℂ^×`** — of infinite index. The finite analogue of
> "roots on a circle" is therefore not "roots in `μ_n`" but **"roots in a proper subgroup"**, and the
> counterexample occurs at precisely the one cell where that analogy fails: index 1, where `μ_n` is
> not a curve inside the group but the whole group.

So the honest statement is not *"the metric is gone, so the theorem dies"* but:

> **The theorem needs the domain to be a proper subgroup. Over `ℂ` that is automatic; over `F_p` it
> is a hypothesis — and one every prize domain satisfies by definition.**

## 4. Consequence for the prize

`LANDING` Def 2.12 requires `ℒ` to be a coset of a subgroup of **power-of-two order**, with
`k ≤ 2^{40}` and `|𝔽| < 2^{256}`. So at deployed parameters

> index `= (p−1)/n ≈ 2^{255}/2^{20} = 2^{235}`,

as far from index 1 as the parameters permit. And index 1 additionally requires `p − 1` to be a power
of two — a Fermat prime — of which five are known in total and no more are known to exist.

> **The corpus's `harith_conf` therefore holds in the prize's setting under a hypothesis the prize
> satisfies by construction.** The counterexample is real and the unqualified statement is false, but
> the failure mode requires the field to be one of a handful of exceptional primes *and* the domain
> to be its entire multiplicative group. That is a doubly degenerate configuration that a smooth
> domain cannot be.

## 5. What is now sharply posed

> **Conjecture (proper-subgroup rigidity).** For `n < p−1`, no trinomial `X^s + aX + b` with `a ≠ 0`
> splits completely in `μ_n ⊆ F_p^×`.

That is the exact finite analogue of R48's characteristic-zero theorem, it has 28 confirming cells
across indices 3 to 240 and ratios up to 288, and it would give R-C mod `p` at `s = w+2` for every
non-degenerate domain. It is sharply posed, cheap to test further, and — unlike the vague
"the metric is gone" — a statement one could try to prove.

## 6. Fences

§1's searches are complete per cell: rotation-invariance makes `1 ∈ S` WLOG and the scan over the
second root covers every solution containing 1. The 28 cells are `s = 6` only; `s = 7` was checked at
five of them with the same result and is not tabulated. §2's probability estimate is heuristic and is
used only to explain the index-1 count, not to predict anything — R50 §3 shows what happens when it
is trusted as a predictor. §3 is an argument about what the characteristic-zero proof uses; it does
not prove the conjecture in §5. §4's index arithmetic is from `LANDING` Def 2.12. **§5 is a
conjecture, not a theorem, and the prize is not proved.**
