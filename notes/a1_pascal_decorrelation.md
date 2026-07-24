# Pascal de-correlation for (♠′)

*2026-07-24. Script: `experiments/a1_pascal_decorrelation.py`. Parent:
`a1_subset_cancellation.md`. C1 [OPEN].*

---

## 1. Identity  [DERIV + checked]

For `Γ=Γ₀∪{g}`, `g∉Γ₀`:

    B_Γ(v,j) = B_Γ₀(v,j) + ψ(v g) B_Γ₀(v,j−1).           (P)

Checked on peels of `μ_N`: `max_v |LHS−RHS| ≲ 1e-14`.

Write `A=B_Γ₀(j)`, `C=B_Γ₀(j−1)`, `w=ψ(vg)`:

    |B_Γ|² = |A|² + |C|² + 2 Re(A conj(w C)),
    cos(v) = Re(A conj(w C)) / (|A||C|) ∈ [-1,1].

If `|cos|≤δ` and children obey `K≤K₀`, then

    K_Γ ≤ K₀ √(1 + 2δ √(λ(1−λ))),   λ = C(N−1,j−1)/C(N,j).

At `δ=0`: `K` stable. At `δ=1`, `λ=½`: up to `√2 K₀` per step.

---

## 2. Worst-case |cos| induction is dead  [EMPIR]

On **every** tested cell, including liquids:

    max_v |cos(v)| ≈ 1,    p90_v |cos(v)| ≈ 0.97–1.00.

There is always some frequency with near-perfect alignment. Plugging
`δ=max|cos|` into the inductive majorant yields `maj ≫ K` (e.g. liquid mid
`K=0.92` vs `maj≈2.0`; FALSE mid `K=4.95` vs `maj≈9`). **Uniform-in-v
de-correlation is false; cannot prove (♠′) by worst-case Pascal δ.**

---

## 3. Peak alignment discriminates FALSE  [EMPIR]

At the frequency `v*` maximizing `|B_Γ(v,j)|`:

| cell | j mid | K | cos(v*) | \|B\|/orth | 
|---|---|---|---|---|
| LIQUID (24,12,73) | 6 | 0.92 | **−0.56** | **0.66** |
| LIQUID (32,8,193) | 4 | 1.95 | **−0.68** | **0.64** |
| LIQUID (20,10,41) | 5 | 1.07 | +0.71 | 1.31 |
| LIQUID (32,8,257) | 4 | 3.03 | +0.60 | 1.26 |
| LIQ⋆ (32,8,97) | 4 | 2.94 | +0.16 | 1.07 |
| FALSE (24,12,193) | 6 | 4.95 | **+0.92** | **1.38** |
| FALSE (32,8,353) | 4 | 5.70 | **+0.67** | **1.24** |

`orth=√(|A|²+|C|²)`. Liquids that cancel well often have **destructive**
interference at the peak (`cos*<0`, `|B|<orth`). FALSE has **constructive**
peak alignment (`cos*≳0.7`, `|B|>orth`). Same mechanism as the increasing
`K(j)` profile: alignment compounds under Pascal.

Also: after peeling one point of `μ_N`, the child set is **not** a subgroup and
often has larger `K` than the full `μ_N` (liquids: `K < KA`). Full cyclicity
helps; proofs should use the subgroup structure globally, not only an
arbitrary peel.

---

## 4. Live proof routes (revised)

1. **Dead:** uniform `|cos(v)|≤δ<1` for all `v≠0`.
2. **Peak control:** bound `cos(v*)` at maximizers of `|B|` — matches the
   FALSE signature but is awkward (v* is defined by the conclusion).
3. **Preferred — L² Pascal / energy induction.** Expand
   `Σ_{v≠0}|B_Γ(v,j)|⁴ = Σ_v |A+wC|⁴` into child energies plus cross terms;
   bound cross terms in mean-square (where de-correlation can hold even if
   some v align). This targets mid-j `|B|⁴` energy for (A1★″) directly,
   without pointwise (♠′).
4. **Global subgroup methods.** Index `μ_N={ζ^k}`, write subset sums as
   `Σ_{|A|=j} ψ(v Σ_{k∈A} ζ^k)`, attack via Gauss sums / Fourier analysis on
   the boolean cube over `Z/NZ` — keep multiplicative structure intact.

---

## 5. Status

| item | status |
|---|---|
| Pascal identity (P) | **[DERIV]+checked** |
| worst-case \|cos\| induction | **[REFUTED]** |
| FALSE = constructive peak alignment | **[EMPIR]** |
| L² energy induction / global subgroup | **[OPEN]** — next |
| (A2) M, (B) κ₄ | still separate |

C1 [OPEN].
