# Criterion (B) on dens≥18 — unique fail is ⋆(32,8,97)

*2026-07-24. Script: `experiments/b_kappa4_dens18.py`. Follows
`a1_strategic_review.md`. C1 [OPEN].*

---

## Setup

After raising the liquid floor to dens≥18 (0 F≥1 fails in enumerable census),
windowed L4 still needs **(B)**: remainder ≤ Fano headroom on `[0,θ*]`.
Taylor surrogate at `θ*² = 2 log(p²−1)/λ`:

    |κ₄|/λ  ≤  12(1−F)/θ*².

---

## Result  [EMPIR]

On sampled dens≥18 cells with F<1 (**17** cells): Taylor-(B) holds on **16**.
**Only fail:**

| cell | dens | F | κ₄/λ | need | slack |
|---|---|---|---|---|---|
| ⋆(32,8,97) | 122 | 0.76 | **745** | 178 | **−568** |

All other dens≥18 liquids in the sample have large positive slack (κ₄/λ tens,
need hundreds–thousands). Below-floor `(32,8,257)` also holds Taylor-(B).

New dens∈[12,17] false liquids `(28,9,197)`, `(30,8,211)` have F>1 (no
headroom) — excluded by the dens≥18 floor, not a (B) issue.

---

## Reoriented target

**Dense-band L4 for enumerable prize range** reduces to:

1. Liquid predicate dens≥18 (or prove / check no F≥1 there; caveat C>1.2e7).
2. **Prove or classify (B) at ⋆(32,8,97)** — the unique Taylor-(B) obstruction
   in-sample. Either show κ₄ is atypical (exclude as Exc-like) or bound κ₄
   on ultra-dense n=32 cells.

Stop prioritizing (A1) pointwise/(♠′)/Pascal. (A1)/(A2) matter for lowering
the floor or explaining the two new mid-dens fails.

C1 [OPEN].
