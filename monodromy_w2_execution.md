# Executing the w=2 template, step 1: the twist-interference mechanism is exact below the cohomological threshold

*2026-07-19. First move of [`monodromy_w2_problem.md`](monodromy_w2_problem.md) /
[`monodromy_setup.md`](monodromy_setup.md), per plan: "compute the trivial-twist
base case, reproduce `R_2 = 2s²−s` through the twist decomposition, locate where
Deligne must enter." All claims verified exactly in
`notes/verify_monodromy_w2_twist.py` ((p,s) = (41,20) d=2, (97,32) d=3;
Q1–Q4 PASS to 1e-12, Q5 measured).*

*Fit with the parallel track (commits 2f7fec7–a4743ea, same day): they confirm
the **endpoint law** (`experiments/gaussian_law.py`: `P/\sqrt s` standard complex
Gaussian, excess kurtosis ≈ 0, `R_k/s^k → k!`) and machine-check the untwisted
`R_2 = 2s²−s` (`Proxigap/MomentEnergy.lean`, `DiagonalEnergy.lean`); the refined
problem note recasts the mechanism as **joint independence of the trace-function
family `{T_j}` (FKM)**. This note supplies exactly that object's data: §2 is the
joint law of `{T_j}` at orders `2k ≤ 2w` (exact), §4 is its first measured
deviation (`k = w+1`). The two are complementary halves of the same step.*

## 1. Base case j = 0 [THEOREM, verified Q1]

For `ξ_2 ≠ 0`,

  `T_0(ξ) = χ_2(ξ_2)\,g_ψ\,ψ\!\big(-ξ_1^2/(4ξ_2)\big) − 1`,

`χ_2` the Legendre character, `g_ψ` the quadratic Gauss sum. The trivial-twist
sheaf is **rank 1** (Artin–Schreier–Kummer): its monodromy is abelian and its
ξ-equidistribution is elementary. So nothing about the Gaussian law of `P` can
come from any single `T_j` — as the problem note's subtlety (2) says, it must
come from interference.

## 2. Interference is exact bookkeeping for k ≤ w [THEOREM, verified Q2–Q3]

Pair correlation (k=1): two power sums pin two field points, so orthogonality in
both `ξ` and `j` gives

  `\frac1{p^2}\sum_ξ T_j\overline{T_{j'}} = (p−1)\,δ_{j≡j'}\quad⟹\quad R_1 = \frac{p−1}{d} = s.`

Fourth order (k=2): with `δ(x,y) := 1_{x≡y (d)}`,

  `\frac1{p^2}\sum_ξ T_{j_1}T_{j_2}\overline{T_{j_1'}T_{j_2'}} = (p−1)^2\big[δ(j_1,j_1')δ(j_2,j_2') + δ(j_1,j_2')δ(j_2,j_1')\big] − (p−1)\,δ(j_1{+}j_2,\,j_1'{+}j_2')`,

verified exactly for every tuple, and averaging over the `d^4` tuples assembles
**`R_2 = 2s^2 − s` exactly** (pairings → `2s²`, sum-resonance overcount → `−s`).
This is the twist-resolved refinement of the Lean'd untwisted count
(`card_momentPairs = 2|G|²−|G|`, `Proxigap/DiagonalEnergy.lean`): setting all
`j ≡ 0` recovers it, and the `δ`-structure shows *which* twist patterns carry it.

**Structural content.** The subgroup multiset-diagonal `D_k` *is* twist-pairing
resonance; the problem's two subtleties (0-dimensional subgroup sum; the `Σ_j`
interference) are completely resolved by orthogonality alone for `k ≤ w`. No
geometry is involved below `k = w+1` — which is exactly why `R_2` is elementary
and why it can serve as the falsifiable template check for any proposed
monodromy computation.

## 3. Torus selection rule [THEOREM, verified Q4]

Simultaneous scaling `(a,b) → (ta,tb)` preserves the matching variety and
multiplies the twist by `ρ^{Σj−Σj'}(t)`; hence every joint moment
`F_{2k}(j;j')` **vanishes unless `Σj ≡ Σj' (mod d)`**. Verified for k = 1,2,3,
all tuples. This cuts the twist-tuple space by a factor `d` and organizes the
k=3 spectrum below.

## 4. The first cohomological stratum k = w+1 = 3 [MEASURED, one surprise]

For `k=3` the matching variety `V ⊂ (𝔽_p^×)^6` has dim 4 and the pairing loci
are dim-3 subvarieties; the twisted sums over the non-paired sum-resonant
tuples are the first objects orthogonality cannot compute — the entry point for
Weil II / monodromy. Measured spectrum (all `d^6` tuples):

| class | count (p=41 / 97) | max \|F_3\| | scale |
|---|---|---|---|
| non-sum-resonant | — | 0 (machine) | selection rule |
| paired | 20 / 93 | 2.5e6 / 8.4e7 | ≈ `p^4` (the ξ=0 / untwisted top component) |
| **non-paired sum-resonant** | 12 / 150 | 8.1e3 / 1.7e5 | ≈ `p^{2.4}` / `p^{2.6}` |

- Pointwise Weil (`|T_j| ≤ 2\sqrt p`) budgets `|F_3| ≤ 64\,p^3`; the non-paired
  classes sit a full factor `≈\sqrt p` below it — **one square root of
  cancellation across ξ is real and measurable** at the first stratum.
- **Prediction Q5 FAILED as registered**: the naive `p^{\dim/2} = p^2` guess is
  wrong — the measured exponent is `≈ 5/2` and the ratio max/`p²` grows
  (4.8 → 18.3). Refined reading: the non-paired sums exhibit square-root
  cancellation **relative to the dim-3 pairing strata** (`p^3 → p^{5/2}`), not
  relative to the naive point count. The object a monodromy theorem must
  compute is the **weight of the twist-isotypic components of `H_c^*(V)`** —
  and the measured answer to reproduce is `p^{5/2}`, not `p^2`.
- Budget check: the non-paired classes contribute ≈ 2% (p=41) and ≈ 5% (p=97)
  of `R_3` — comfortably inside `poly(s)(D_k+N_k)`, consistent with (V).

## 5. Next target, sharpened

In the refined (FKM joint-independence) framing: §2 proves the family `{T_j}`
is *exactly* pairwise-and-fourth-order independent up to the two named
resonances, and §4 measures its first genuine dependence — the non-paired k=3
correlations at `≈ p^{5/2}`. The step-2 computation is now concrete: identify
the geometric monodromy of the completed-square family (shifted-Kummer-twisted
quadratic Gauss/Salié sheaves, rank ≤ 2, Katz GKM/ESDE) **jointly in `(j, ξ)`**,
and show its `H_c` weights reproduce the measured `p^{5/2}` at the non-paired
k=3 tuples. That single
computation, if it matches, validates the mechanism end-to-end at w=2 and
becomes the induction template for w ≥ 3. The falsifiable check is no longer
just `R_2` (elementary, §2) but the *measured k=3 twist spectrum* above —
a sharper target than the problem note shipped with.

## Companion measurement: where the (V) burden lives

`experiments/sparsity_strata.py` (predictions registered in-file): at the prize
shape `s ≈ \sqrt p` (μ_18/𝔽_163, w=2; μ_24/𝔽_73, w=3), the **dense stratum
(all ξ_j ≠ 0) carries ≈ 93–97% of `R_k − N_k` flat in k ≤ 6, and the global
max |P| is dense** — the fold-axis crossover (sparse dominance at k ≥ 3–4)
occurs only at inflated `s/\sqrt p ≥ 3`. With OSV Remark 1.3 (sparsity-priced
pointwise savings, sweep #13 §V), this localizes the (V) burden to dense ξ,
where the monodromy computation above is exactly the missing ingredient. The
two measurements point at the same object from both sides.
