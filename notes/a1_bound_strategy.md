# (A1) bound strategy — collision bias amplified by density

*2026-07-24. Scripts: `experiments/a1_bound_diagnostics.py`,
`a1_quadratic_axis.py`. C1 [OPEN].*

---

## 1. Pair form  [DERIV]

`r(k)=#{S:q(S)=k}`, `q=Σa²`, `C=C(n,m)`. Ordered pairs with equal quadratic sum:

    Σ_k r(k)² = C + #{S≠T: q(S)=q(T)} =: C + Off.

Define the collision bias

    κ := Off / C²,    κp := p · κ.

Independent uniform `q` on `F_p` ⇒ `κp → 1`. Exact Fano mass:

    Q = Var(r)/C = Off/(C p) + 1/p − C/p²
      = (κp − 1)·(C/p²) + 1/p.                      (☆)

For dense cells `C/p² ≫ 1`, the Poisson floor `1/p` is negligible and

    Q ≈ (κp − 1) · (C / p²).

So **Q is the microscopic collision excess `(κp−1)`, amplified by the density
factor `C/p² ≈ 2 dens log p`.**

## 2. Measured amplification

| cell | dens | C/p² | κp | (κp−1)·(C/p²) | Q |
|---|---|---|---|---|---|
| FALSE (24,12,193) | 6.9 | ~73 | **1.014** | ~1.0 | **0.99** |
| FALSE (32,8,353) | 7.2 | ~76 | **1.007** | ~0.53 | **0.59** |
| LIQUID (24,12,73) | 59 | ~620 | 1.000 | ~0 | **0.016** |
| LIQUID (32,8,193) | 27 | ~280 | 1.000 | ~0 | **0.039** |
| LIQUID⋆ (32,8,97) | 122 | ~1300 | 1.001 | ~1.3? | **0.62** |

(⋆ needs κp to ~4 decimals; maxW=1.93 shows residual coherence.)

**Weil sizes** `max_v |A(0,v)|/√(Cp)`: FALSE ~3.5–3.9; LIQUID dens≥10 ~0.26–1.93.
O(1)–O(√log) is the friendly range; FALSE is only modestly larger — the damage is
the **bias κp−1**, not a fully coherent spike.

## 3. Equivalent (A1) targets

On `{dens ≥ 10}` (so `C/p² ≥ 20 log p`), the empirical goal `Q ≤ 1/2` becomes

    κp − 1  ≤  (1/2) · (p² / C)  ≈ 1/(40 log p).           (A1′)

I.e. quadratic m-subset sums on `μ_n` are equidistributed with collision bias
`O(1/(dens log p))`. Equivalent exponential-sum form:

    (1/(p−1)) Σ_{v≠0} |A(0,v)|²  ≤  (C² / 2) · (something from (☆))
    mean_{v≠0} |A(0,v)|²  ≤  (C p)/2 + lower order.         (A1″)

A pointwise `|A(0,v)| ≤ √(C p) · L` with `L = o(√(C/p))` would suffice but is far
stronger than needed; **mean-square** cancellation (A1″) matches (☆) exactly.

## 4. Proof routes for (A1′)/(A1″)

1. **Generating function.**
   `A(0,v)=[t^m] ∏_{a∈μ_n}(1+t ψ(v a²))`. For even n, `{a²:a∈μ_n}=μ_{n/2}` with
   multiplicity 2 — reduce to a product over a shorter cyclotomic circle.
2. **Complete exponential sums / sheaves.**
   The m-subset indicator against `ψ(v Σ a²)` is a trace function of a constructible
   sheaf on `G_m` or a configuration space; Deligne gives `|A|≪ C^{1/2} p^{1/2} n^{O(1)}`
   which plugs into (A1″) with room when `C ≫ p n^{O(1)}` (true for dens≥10, n fixed).
   **This may already close (A1) for fixed n** — check the conductor carefully.
3. **Pair interpretation.**
   Bound `#{S≠T: Σa²(S)=Σa²(T)} − C²/p` by completing sums / Cauchy on the difference
   set of square-sums.

**Priority check:** whether a Weil bound on `A(0,v)` with conductor poly(n) yields
(A1″) at dens≥10 for the prize range `n≤32`. If yes, (A1) is DONE for fixed n.

## 5. Status

| item | status |
|---|---|
| Q = Var(r)/C | **[DERIV]** |
| Q ≈ (κp−1)(C/p²) | **[DERIV]** + measured |
| (A1′) collision-bias form | **[DERIV]** |
| Weil ⇒ (A1) for fixed n | **[OPEN]** — next computation/proof |
| Mixed mass M | still needed for full (A) on dens∈[6,8) |

C1 [OPEN].
