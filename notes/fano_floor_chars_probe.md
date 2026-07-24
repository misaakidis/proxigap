# dens≥10 floor validated; false liquids are quadratic-axis excesses

*2026-07-24. Script: `experiments/fano_floor_and_chars.py` (FFT of G). Follow-up to
`fano_criterion_A_census.md`. C1 [OPEN].*

---

## 1. dens floor — MEASURED

| dens band | cells | F<1 rate | F range |
|---|---|---|---|
| ≥15 | 4/4 | **100%** | 0.34–0.76 |
| 10–15 | 2/2 | **100%** | 0.44–0.47 |
| 8–10 | 0 | — | empty in window |
| 6–8 | 1/3 | 33% | 0.29–2.48 |

**False liquids with dens≥10: zero.** Both known failures sit in dens∈[6,8):
`(24,12,193)` F=2.13, `(32,8,353)` F=2.48.

**Working hypothesis upgraded to measured (in-range):**

    dens ≥ 10  ⇒  F ≤ 0.76   (δ ≈ 1/4)

Caveat: dens∈[8,10) unpopulated here; dens≥10 still finite-range. Asymptotic (A)
remains OPEN, but dens≥6 alone stays refuted and dens≥10 has no counterexample yet.

## 2. Character diagnosis — false liquids are axis-v spikes

`A(u,v)=Σ_S ψ(u Σa + v Σa²)` via `FFT2(G)`. Top nontrivial `|A|²` contributors:

| cell | class | top characters | \|A\|²/C | axis |
|---|---|---|---|---|
| (24,12,193) | FALSE | `(0,v)` family (many v) | **2925** | **pure v** |
| (32,8,353) | FALSE | `(0,v)` family | **4336** | **pure v** |
| (24,12,73) | LIQUID | mixed `(u,v)` | 15 | mixed |
| (24,12,97) | LIQUID | `(0,v)` | 172 | v (mild) |
| (32,8,97) | LIQUID | `(0,v)` | 363 | v (mild) |
| (32,8,193) | LIQUID | mixed | 131 | mixed |

**Mechanism:** false-liquid Fano is an excess of mass on the **quadratic axis**
`u=0`, `v≠0` — characters of `Σ a²` alone — at `|A(0,v)|²/C ~ 10³`, vs
`~10¹–10²` in liquids. Not a single coherent spike (top1 is only 1–4% of
nontrivial mass); a **family** of quadratic frequencies is collectively large.

Random scale `|A|²/C~1`; fully coherent would be `|A|²/C~C~10⁶–10⁷`. False liquids
sit in between — partially structured quadratic correlations among m-subsets.

## 3. Sharpened criterion (A)

Split:

**(A0) Density floor (empirical).** On `{dens≥10}`, Fano headroom holds in-range.

**(A1) Quadratic-axis bound (the sheaf target).** Control

    Q := (1/(C p²)) Σ_{v≠0} |A(0,v)|²

so that `Q ≤ 1−δ` (or small enough that total F=Q+mixed ≤1−δ). False liquids fail
by Q-inflation; liquids keep Q moderate.

Since `A(0,v)=Σ_{|S|=m} ψ(v Σ_{a∈S} a²)` is a pure quadratic exponential sum over
m-subsets of `μ_n`, (A1) is a concrete analytic number theory / sheaf bound —
cleaner than the full `(u,v)` family.

## 4. Next

1. Prove or disprove (A0) asymptotically (more cells in dens∈[8,15], larger n).
2. Attack (A1): bound `Σ_v |Σ_S ψ(v Σ a²)|²` for `S⊂μ_n`, `|S|=m`.
3. Criterion (B) / κ₄ window still open on the true-liquid set.

C1 [OPEN].
