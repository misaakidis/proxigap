# Properties of (V): what the smooth-domain list research reveals about the residual

*2026-07-19. A synthesis note. (V) is the single open statement the whole
investigation converges on (`kernel_synthesis.md`, `higher_energy.md`,
`monodromy_w2_execution.md`). This note does not prove it; it characterizes the
object — what kind of statement (V) is, and the structural, quantitative, and meta
properties the research has surfaced — tagging each by epistemic status
([PROVED] / [MEASURED] / [ARGUED]).*

## The statement

> **(V).** On the moment curve `{(a, a², …, a^w) : a ∈ μ_s}` over `𝔽_p`, the joint
> `2k`-fold additive energies obey `R_k ≤ poly(s)·(D_k + N_k)` for all `k`, where
> `D_k ∼ k!\,s^k` is the multiset diagonal and `N_k = s^{2k}/p^w` the annealed main
> term. Equivalently: the Kummer-twisted exponential-sum family
> `P(ξ) = Σ_{a∈μ_s} ψ(ξ·(a,…,a^w))` has large geometric monodromy — its high
> moments concentrate at the annealed value.

## The window: one object, four lenses, converging

The research's organizing contribution is that (V) is the **same** statement reached
independently from four formalisms, with the classifications matching term for term:

| lens | (V) reads as | the split |
|---|---|---|
| additive energy | `R_k` = diagonal + annealed, no excess | diagonal `D_k` / gas `N_k` |
| algebraic geometry | large monodromy of `{P(ξ)}` | resonant `ξ` / generic `ξ` |
| coding theory | RS coset weights stay near-MDS | condensate / MDS backbone |
| anti-concentration | tilted-Halász reaches all moments | low-height dual / annealed |

`resonant character = coset condensate = diagonal energy = paired twist tuple = MDS
failure` is one object under four names. [ARGUED — the equivalences are exact where
checked (`k≤w`), conjectural as a full identity.] The convergence is itself evidence
that (V) is the right object, not a method artifact.

## Structural properties [PROVED]

1. **Localized to `k = w+1`.** Below `k = w+1`, (V) is elementary: pure twist
   orthogonality, *no geometry*. `R_k` is diagonal-exact for `k ≤ w` — `w` power
   sums pin `w` points. Machine-checked at `k=2` (`Proxigap/DiagonalEnergy.lean`,
   `R₂ = 2s²−s`); general `w` via Newton/Vieta (`Proxigap/PowerSumRigidity.lean`).
   So the entire difficulty is one stratum deep — the induction seed is `k=w+1`.

2. **Twist interference, not one sheaf.** The trivial-twist trace
   `T_0(ξ) = χ_2(ξ_2)g_ψψ(−ξ_1²/4ξ_2) − 1` is **rank 1 / abelian**
   (`monodromy_w2_execution.md §1`). The Gaussian law of `P` therefore cannot come
   from any single `T_j`; it is **interference** across the trace-function family
   `{T_j}` (FKM joint independence). The monodromy is *distributed* over the twist
   family — a subtler structure than one large-monodromy sheaf.

3. **The `√q` wall is the RH exponent.** Term-by-term Weil (`|P(ξ)| ≤ w√p`)
   overshoots the truth by exactly `p^{w/2}` (`lens_ag_combinatorial.md §1.2`). So
   (V) is intrinsically about **cancellation across ξ**, never the size of a single
   sum — which is *why* it is a monodromy statement and not an estimate, and why no
   single-sum bound of any flavor (power-sum, energy, Weil–Deligne) can reach it.

## Quantitative properties [MEASURED]

*(All corroborated independently in `experiments/verify_monodromy_w2_crosscheck.py`
and `monodromy_exponent_*.py`; `experiments/subgroup_vinogradov.py`,
`gaussian_law.py`.)*

4. **Tight, with the right constant.** `R_k = D_k + N_k` to ~1% across `k`; `P/√s`
   is a standard complex Gaussian (excess kurtosis ≈ 0, `R_k/s^k → k!`). (V) holds
   *tightly* — the "structured code = random code" (Katz) signature. It is not a
   slack inequality with room to spare; the poly is `O(1)`.

5. **One √ below Weil at the first stratum.** The generic (`d ≥ 3`) `k = w+1 = 3`
   cohomological weight sits at `~p^{5/2}` — strictly between naive `p²` and
   pointwise-Weil `p³`. One genuine square root of cancellation, real and
   measurable. (Log-log regression: `d=3` rms slope `2.34 → 2.52` toward `5/2` as
   `p` grows; paired class `4.05 ≈ 4`, validating the method.)

6. **Twist-order-sensitive; the quadratic twist is degenerate.** `d = 2` (Legendre
   → **Salié** sums) has *smaller* monodromy and *extra* cancellation
   (`~p^{1.7}`, erratic), not the generic `p^{5/2}`. So (V)'s generic law needs
   `d ≥ 3`; the quadratic case must be excluded from any generic fit. (V) is **not
   uniform in the twist order.**

7. **Dense-supported.** At the prize shape `s ≈ √p`, ~93–97% of `R_k − N_k` lives on
   the dense stratum (all `ξ_j ≠ 0`), flat in `k ≤ 6`; sparse/fold strata are
   cheaply priceable (OSV). So (V) cannot be reduced to the fold/sparse structure —
   the hard part is the generic dense sum.

## Meta properties [ARGUED]

8. **Factorization-blind energy, factorization-sensitive condensate.** The energies
   and the Halász assembler depend only on `|μ_s|` (blind to how `s` factors), but
   the diagonal/condensate `D_k` it must subtract is factorization-dependent
   (odd-prime `μ_q` cosets give cheap joint vanishing). Consequence: factorization-
   blind tools alone cannot be the whole proof — the 2-power / Lam–Leung–Sivek
   structure must enter through `D_k`, not through the analytic assembler.

9. **Universal wall.** (V) is not only the prize (`w = Θ(s)`) residual — it is also
   the floor on sharpening the fixed-`w` bound. The `~s²` gap between the proved
   fixed-`w` bound and the annealed truth (`fixed_w_constants.md`) is the *same*
   object: the near-maximal-`ξ` count = low-height dual codewords = `μ_d`-coset
   condensate = higher `R_k` (`k > w`). So (V) obstructs *every* improvement at
   *every* `w` — one wall, not a family of separate hard cases.

10. **Falsifiable and located.** (V) is no longer "[NOT FOUND] accidental count." It
    is a specific finite observable — the `k = w+1` twist-isotypic `H_c` weights —
    with a sharp criterion: **if any component sits at `p³` (not `p^{5/2}`), (V)
    fails and there is an accidental family.** A decidable computation, which is the
    content of "located."

## One-line characterization

(V) asserts the **structured** subgroup moment-curve exponential-sum family has as
much monodromy as a **random** one — equivalently, develops **no accidental
cancellation-deficit** beyond the diagonal at any order. The research shows it is
*elementary below `k=w+1`*, *tight and one-√-below-Weil at the first stratum*,
*interference-driven*, *dense-supported*, *degenerate for quadratic twists*, and the
**single wall** behind both the prize and every constant that cannot be sharpened.
What remains is a posed Katz-monodromy computation with a numerical falsification
test — not an amorphous conjecture.

## Status of the properties

| # | property | status |
|---|---|---|
| 1 | localized to `k=w+1` (diagonal-exact `k≤w`) | **[PROVED]**, Lean at `k=2` |
| 2 | twist interference, `T_0` rank 1 | **[PROVED]** (orthogonality) |
| 3 | `√q` wall = RH exponent | **[PROVED]** (dimension count) |
| 4 | tight, `O(1)` constant, Gaussian law | [MEASURED] |
| 5 | first stratum `~p^{5/2}` (generic) | [MEASURED], cross-checked |
| 6 | quadratic twist (`d=2`) degenerate | [MEASURED], cross-checked |
| 7 | dense-supported | [MEASURED] |
| 8 | blind energy / sensitive condensate | [ARGUED] |
| 9 | universal wall (prize = fixed-`w` floor) | [ARGUED] |
| 10 | falsifiable & located | [ARGUED] / by construction |
