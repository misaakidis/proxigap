# THE PRIZE — ROUND 215 (analytic): **the phantom conditions removed** — D8's count redone by direct parametrization; **Theorem 215-A** (budget-critical fibers have *constant* `τ ≡ −y₀`), **Theorem 215-B** (the `G`-polynomial planting law: one exotic free, two ⟺ two degree-31 polynomials share 16 roots), **Theorem 215-C** (negation pairs excluded by coprimality) — the downstairs residue in its cleanest form yet

**2026-08-17.** Auditing the freshly-derived D8 before building on it — and it needed it: the
`(U, ε, k)`-parametrization of R212–214 counted the norm identity as constraints, but the
identity is *automatic* for any actual configuration `K`. The direct count is cleaner and lands
on a small, explicit residue.

## 0. Correction 215-0 — the phantom conditions

For a genuine skeleton `K`, the pair `(k₀, k₁)` is *defined* as the fold decomposition of
`P_K`, so `k₀² − u·k₁² = R_U` holds identically — it is not a constraint on anything. The only
fiber conditions on a skeleton are the `π = 16` pinnings. R212–R214's residual-condition
bookkeeping (32, then 48/64) counted this phantom; D8's "overdetermined at multiplicity 2" was
right in conclusion but wrong in derivation. The correct derivation follows.

## 1. Theorem 215-A (proved) — budget-critical fibers have constant `τ`

The crystal-type cluster's skeleton is the marked point alone: `P_{\{y₀\}} = x − y₀`, fold
coordinates `(k₀, k₁) = (−y₀, 1)`, so its pinning reads `τ_j = k₀(σ_j)/k₁(σ_j) = −y₀` for every
`j`:

> ### a fiber contains the crystal cluster **iff `τ ≡ −y₀` is constant.** Fibers with non-constant `τ` contain no crystal-sized cluster, so their total is exotic-only (`≤` a few `× 2^{58.8}`) and never approaches the budget. **Only constant-`τ` fibers are budget-critical.** ∎

## 2. Theorem 215-B (proved) — the `G`-polynomial planting law

For a `±`-free skeleton `K` with fold coordinates `(k₀, k₁)` define its **`y₀`-section**

`G_K(u) := k₀(u) + y₀·k₁(u)`, `deg G_K ≤ (ς−1)/2 ≤ 31` — note `G_K(y²) = P_K(y)`-structure at
`y = y₀`, and `G_K` is explicit and `ℤ[ζ]`-integral once `K, y₀` are fixed.

`K` lies in the constant-`τ` fiber iff `k₀(σ_j) = −y₀k₁(σ_j)` for all `j`, i.e.:

> ### **iff the 16 node-squares `σ_j` are roots of `G_K`.** Hence: **one** exotic is always plantable (choose 16 of `G_{K*}`'s `≤ 31` roots as the node-squares — the adversary's full remaining freedom, spent); **two** exotics require
> ### `deg gcd(G_{K*}, G_{K**}) ≥ 16` — two explicit degree-`≤31` polynomials sharing 16 roots. ∎

## 3. Theorem 215-C (proved) — negation pairs cannot double-plant

`±`-freeness of `K` is equivalent to `gcd(k₀, k₁) = 1` (a common root `u₀` that is a domain
square would give a `±`-pair in `K`; conversely). Since `G_{−K} = k₀ − y₀k₁`:

`gcd(G_K, G_{−K})` divides `gcd(2k₀, 2y₀k₁) = 1` — **`K` and `−K` can never be co-planted.** ∎
(The chirality polarization of 206-B, now at gcd level.)

## 4. The downstairs residue — final form

> **The gcd gate (multiplicity 2).** For every marked point `y₀` and every admissible pair of
> far-apart `±`-free skeletons `K*, K**`: `deg gcd(G_{K*}, G_{K**}) ≤ 15` over `ℚ(ζ)` — with
> subresultant witnesses in `ℤ[ζ]` for the finitely many exceptions mod `p`.

Given the gate: every budget-critical fiber holds the crystal plus **at most one** exotic
cluster; total `≤ 2^{125} + 2^{58.8}` against the ceiling `2^{127}` — **the sharp list bound
with the one-loop margin nearly untouched.** The gate is the smallest object the downstairs half
has ever rested on: a gcd bound between two explicit degree-31 polynomials, with the negation
case already closed (215-C) and the generic case heuristically immediate (two unrelated
degree-31 polynomials share no roots); what remains is the structured-pair analysis — the same
species as 177-B's finite classification, on a two-variable family.

## 5. Status

```
DOWNSTAIRS:  twenty-one proved links → [the gcd gate: deg gcd(G_{K*}, G_{K**}) ≤ 15]
             → 183 → sharp list bound with one loop
UPSTAIRS:    unchanged (given field closes Hecke-typically; uniform at the knife edge)
```

Residue trajectory, updated: … → witness independence (mult. 3, R213) → (mult. 2, R214) →
**the gcd gate** (R215) — with each of the last three steps also *removing* a phantom layer of
its predecessor's bookkeeping. The object is now small enough to attack head-on: `G_K` is the
`y₀`-section of the fold decomposition, and the gate says *two far-apart `±`-free configurations
cannot have deeply-entangled sections* — fold rigidity, one last time.

## Fences

215-0's correction is definitive (the identity is tautological given `K`). 215-A/B/C are
complete proofs; 215-B's "one exotic always plantable" assumes `G_{K*}` has `≥ 16` roots in
`𝔽_p` (else even one is impossible — the bound only improves). The gcd gate is **open**; its
"heuristically immediate" generic case is not a proof, and structured pairs (e.g. algebraically
related `K*, K**` other than negation) are exactly the open content. The budget arithmetic
inherits R214's corrected constants. **No bound moved. The prize is not proved — downstairs now
rests on one gcd bound between two explicit polynomials; upstairs on one unit-theta
evaluation.**
