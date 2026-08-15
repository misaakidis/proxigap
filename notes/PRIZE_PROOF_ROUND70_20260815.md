# THE PRIZE — ROUND 70: is it the smooth domain or the RS code? — measured, and separated
**2026-08-15.** The question: *so it is not the smooth domain issue but the RS issue?* Both, and they
play **different and separable roles**. One experiment settles it.

> **THE MEASUREMENT.** Same field, same `n = 16`, same code, same band — one domain a **subgroup**
> `μ_16`, the other a **random** 16-subset of `𝔽_p^×`:
>
> | `(p, w)` | subgroup `μ_16` | random domain | annealed |
> |---|---|---|---|
> | `(97, 2)` | **15** | 10 | 6.97 |
> | `(193, 2)` | **15** | 3 | 1.76 |
> | `(97, 3)` | **15** | **0** | 0.07 |
>
> The subgroup domain carries **exactly 15 = 2⁴−1 solutions — the coset unions of `μ_{d₀}` — split
> `4/6/4/1` across sizes `4/8/12/16`, and identical at every `p` and every `w`.** Structural,
> characteristic-free, parameter-free. The random domain carries only annealed noise, which **goes to
> zero** as `p` or `w` grows.
>
> **So: the wall is RS. The thing behind the wall is smoothness.**

---

## 1. The wall is RS/MDS — it uses no smoothness anywhere

Every closure that lands on `1−√ρ` uses only `d_min = n−k+1`, i.e. the MDS property:

| closure | what it uses | smoothness? |
|---|---|---|
| **R-T** — the complete metric/tensegrity SDP has dual value exactly Johnson | `\|emb\|² = n`, `d(f,c) ≤ δn`, `d(c,c') ≥ d_min` | **none** |
| **R-K** — every `K`-tuple moment threshold is Johnson | `d_min` + convexity | **none** |
| **the reduction loss** — `1−√(1−(1−ρ)) = 1−√ρ` | pure arithmetic | **none** |
| **the Shamir cliff** — `k−1` points give zero, `k` give everything (R69) | MDS | **none** |

> **The Johnson wall is a property of every RS code, on any evaluation set.** Smoothness plays no
> part in building it.

## 2. But the wall is passable — and the ladder is domain randomness

[AGL24] reaches list-decoding capacity and [GG25] Thm 4.15 reaches **MCA at capacity**, for RS codes
on a **uniformly random** `n`-subset. Same code family, same MDS, same cliff, same wall — and they
get past it.

Their proofs are *"w.h.p. over the choice of `ℒ`"*: **they spend randomness of the domain.** And that
is exactly what a smooth domain refuses to supply — R62 §1 (the fold is nilpotent, topological
entropy zero) and R64 (centre-column linear complexity **1** for every additive rule, against 33 for
Rule 30). LANDING says the same from the other side: *"MCA does not appear to be a local property, so
this does not transfer black-box to explicit domains; derandomizing it is [ABF26] §7.6."*

> **RS builds the wall; smoothness removes the ladder.**

## 3. And smoothness puts something real behind the wall

§0's measurement is the point. The `15` solutions on `μ_16` are `2^{n/d₀}−1` coset unions — Theorem
R-C's family, exactly — and they are **the same 15 at `p = 97` and `p = 193`, at `w = 2` and `w = 3`.**
A count that does not move when the field or the band moves is not a coincidence; it is a structure.
The random domain has no such family: its counts track the annealed prediction and vanish when the
annealed prediction does.

This is the crystal/gas split of the whole arc, isolated in one table, with the domain as the only
variable.

## 4. The answer, in one line each

**Three ingredients, three separable roles — and each one alone is a solved problem:**

| ingredient | its role | remove it and… |
|---|---|---|
| **RS / MDS** (unfolded) | **builds the wall** at `1−√ρ`; makes information a cliff | folded RS and multiplicity codes reach **capacity**, for both list decoding and MCA ([GK16], [CZ25], [GG25]) |
| **smooth domain** | **removes the ladder** (no domain randomness) and **puts the crystal behind the wall** | random domains reach **capacity** ([AGL24], [GG25] Thm 4.15) |
| **the budget `ε*\|𝔽\| = √\|𝔽\|`** | puts the target at the **birthday scale**, where every exponent-level tool is blind (R69 §3) | a target away from `√\|𝔽\|` would be visible to leading-order methods |

> **The prize is the unique intersection of three hypotheses, each of which alone is solved.** That is
> not a complaint about the problem's design — it is what makes it the right problem, and it is why
> sixty rounds of importing tools each returned the same answer.

So the answer to the question as asked: **it is not "the RS issue instead of the smooth-domain
issue".** The RS/MDS property explains why *every proof technique stops at Johnson*. The smooth domain
explains why *the answer is actually below capacity* and what sits there. Neither alone is the
problem; the conjunction is.

## 5. Fences

§0's census is exhaustive over all `2^16` subsets at three cells; the `15 = 2^{n/d₀}−1` identification
and the `4/6/4/1` split are exact. **Three cells, one `n`, one random domain per cell** — the random
domain's counts (10, 3, 0) are one sample each, not an average, and tracking the annealed value at
`n = 16` is weak evidence. §1's "uses no smoothness" is a reading of proofs written in this
programme (R59, R67, R69) and is checkable from them; it is not a theorem that *no* argument from
smoothness could reach Johnson differently. §2's [AGL24]/[GG25] statements and their "w.h.p. over
`ℒ`" shape are quoted from LANDING §5.1 and §6.1, not read at source. §4's table is a
re-organisation of published results plus this programme's own; the claim that each ingredient alone
is solved rests on LANDING's citations. **The prize is not proved.**
