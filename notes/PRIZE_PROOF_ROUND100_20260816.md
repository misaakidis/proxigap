# THE PRIZE — ROUND 100: the additive-combinatorial transfer — the first route whose parameters land *inside* a theorem
**2026-08-16.** Asked about Tao-style geometry and transferring to another domain. Unlike the MMP
check, this one lands: the binding quantity sits **inside** the hypotheses of the inverse
Littlewood–Offord theorems, and the resulting dichotomy is an end-to-end chain for the attack side's
remaining conditionality — with every step a named theorem.

> **THE CHAIN.**
> 1. Breaking row `b` of the allowance table requires the signed sums of `{α^i}_{i<128}` to
>    concentrate: `max_λ T_b(λ) ≥ A_b`, i.e. concentration probability `ρ ≥ A_b / (C(128,b)2^b)`.
> 2. **Computed, per row** — and the answer is the point:
>
> | `b` | `#` ternary of weight `b` | allowance `A_b` | needed `ρ` | **`ρ = p^{−1+δ}` with `δ =`** |
> |---|---|---|---|---|
> | 2 | `2^{15.0}` | `2^{4.84}` | `2^{−10.15}` | 0.960 |
> | 32 | `2^{132.2}` | `2^{34.65}` | `2^{−97.57}` | 0.617 |
> | **64** ← binding | `2^{188.2}` | `2^{66.38}` | `2^{−121.80}` | **0.522** |
> | 100 | `2^{193.5}` | `2^{101.84}` | `2^{−91.61}` | 0.641 |
>
> **Every row needs `δ ≥ 0.52`.** The `𝔽_p` inverse Littlewood–Offord theorems (Tao–Vu; Nguyen–Vu)
> apply for **fixed `δ > 0`** — so `δ ≈ 0.52` is comfortably inside, not marginally outside.
> 3. **Inverse LO** then forces `{α^i}_{i<128}` into a **generalized arithmetic progression** of
>    bounded rank and controlled size.
> 4. **But `{α^i}` is half a multiplicative subgroup**, and sum-product theory
>    (Bourgain–Katz–Tao; Bourgain–Konyagin) says multiplicative subgroups are additively
>    unstructured.
> 5. **Contradiction ⟹ no row breaks ⟹ the crystal is the max ⟹ R87 unconditional at `q = 1`
>    ⟹ `δ* ≤ 0.4921875` pinned against every coset-structured attack.**
>
> **This is the first end-to-end chain the programme has for the ternary criterion**, and the first
> time an analytic route's numbers fall inside a theorem's hypotheses rather than outside it by
> 100+ bits.

---

## 1. Why this is different from every previous analytic attempt

The session's record on analytic routes has been uniform: the numbers land far outside.

| route | gap |
|---|---|
| Delsarte LP | overshoots by `0.9669·n` bits |
| P-M1 union bound | fails by `4×10³`–`4×10⁴` |
| annealed count | wrong by `10^6` bits |
| Weil (R99 correction) | **vacuous by 119.5 bits** |
| Heath-Brown–Konyagin at `b=2` | short by a factor 5.6 |
| **inverse Littlewood–Offord** | **`δ ≈ 0.52` needed; theorems hold for any fixed `δ > 0`** |

The reason is structural. Inverse LO is a **dichotomy**, not an estimate: it does not have to beat
a threshold numerically, it has to be *applicable*, and applicability is a fixed-`δ` condition. Our
`δ` is not small.

## 2. The two gaps, named

**Gap 1 — the quantitative form.** I need the `𝔽_p` inverse Littlewood–Offord theorem's exact
statement at `δ ≈ 0.52`: what rank and size of GAP is forced, and with what dependence on `δ`. The
theorems exist (Tao–Vu's inverse theory; Nguyen–Vu's optimal versions, with `𝔽_p` analogues), but
the constants decide whether step 4 can then bite.

**Gap 2 — the weak link.** Step 4 must exclude `{α^i}` from a bounded-rank GAP, and
`|μ_n| = 256 = p^{0.0314}` — a **very** small subgroup. Sum-product theorems require `|A| > p^{δ'}`
for fixed `δ' > 0`, which `0.0314` satisfies, but the gain degrades as `δ' → 0`. What is actually
needed is narrower than full sum-product:

> **does `μ_{256} ⊂ 𝔽_p` lie in a generalized arithmetic progression of bounded rank and size
> `p^{o(1)}`?**

For a *specific* `p` that is a far more checkable condition than the original criterion — and it is
the same shape as the known "multiplicative subgroups in short intervals" results (Konyagin;
Bourgain–Glibichuk–Konyagin).

## 3. What this does to R91's standing item

R91 §3 flagged inverse LO as *"named, not applied"*, with the specific worry that *"the `𝔽_p`
inverse theorems are typically stated for concentration `≫ p^{−1+δ}`, which may not cover the
regime we need."* **That worry is now resolved in our favour**: the regime we need is `δ ≥ 0.52` at
every row, so the theorems' hypothesis is met with room. The item moves from *"named, not applied,
possibly out of range"* to **"in range; two quantitative gaps."**

## 4. And what it does not do

This chain, even if completed, closes the **attack** side — it would make R87's law unconditional at
`q = 1` and pin `δ* ≤ 0.4921875` against coset-structured attacks. **It says nothing about safety.**
The window `[0.2929, 0.4922]` would remain exactly as open as it is now; what would change is that
the upper endpoint becomes unconditional rather than conditional on the ternary criterion.

Given that, the honest ranking of this against the rest: it is the **best-supported open direction
in the programme**, and it is still on the half of the problem that was never the hard half.

## 5. Fences

Step 2's table is arithmetic and exact given the allowance definition (R92), which carries R83 §4's
one-index ambiguity. Steps 3 and 4 **cite theorems I have not read at the level of their constants**
— the `δ ≈ 0.52` landing establishes that the *hypothesis* is satisfiable, not that the *conclusion*
suffices; Gap 1 is exactly that question. Step 4's exclusion is stated for `{α^i}_{i<128}`, half of
`μ_{256}`, and the sum-product literature speaks about full subgroups — the restriction to half may
matter and I have not checked it. The concentration `ρ` is computed against the uniform measure on
weight-`b` ternary vectors; inverse-LO theorems are usually stated for `±1` (Rademacher) or
`{0,±1}` vectors with a fixed sparsity, and the translation should be checked. **Nothing is proved
here; a chain is proposed with its two gaps located. The prize is not proved.**
