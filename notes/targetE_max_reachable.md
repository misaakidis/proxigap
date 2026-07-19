# "Get to max": the max reachable is `R_3 ≤ s^{11/3}`; the sharp `s^3` is open

*2026-07-20. "Try to get to max" — push `R_3 = J_{3,2}(μ_s)` toward the true `s^3`
(`≍`-form Target E). **Outcome, honest: the maximum *reachable* by all available
methods is `R_3 ≤ C s^{11/3}` (our conic + Corvaja–Zannier), which already beats
the published quadratic Vinogradov bound for the subgroup. The sharp `s^3` (the
true value, measured) is not reached by any method tried — it is Target E, open.
Recorded so no one re-runs the same dead ends.*

## Where `s^{11/3}` sits in the literature (search-confirmed)

- **Published quadratic Vinogradov (Mansfield–Mudgal, *Quart. J. Math.* 2024 =
  arXiv:2310.02950):** for a *general* set `A ⊂ 𝔽_p`, `|A| ≪ p^{1/2}`,
  `J_{3,2}(A) ≪ |A|^{2·3−2−1/9} = |A|^{4−1/9} = s^{3.889}`. No subgroup-specific
  improvement; the bound requires `|A| ≪ \sqrt p` (strict — **marginal/fails at
  the prize edge** `s ≍ \sqrt p`).
- **Ours (`targetE_corvaja_zannier.md`):** for the *subgroup* `μ_s`,
  `R_3 = J_{3,2}(μ_s) ≤ C s^{11/3} = s^{3.667}` — **a better exponent, valid up to
  `s ≲ p^{3/4}` including `s ≍ \sqrt p`**, via the collision-conic reduction plus
  the subgroup-curve bound. This is the best available for the subgroup; the search
  found no published `J_{3,2}(\text{subgroup}) ≤ s^{3+o(1)}`.

So on the exponent, `s^{11/3}` is already past the state of the art for this
quantity. The gap that remains is `s^{11/3} → s^3` — a factor `s^{2/3}`.

## Every method tried ceils at `s^{11/3}` (or worse)

| method | bound | why it stops |
|---|---|---|
| Weil / exponential sums | `s^4` | `\max|P|≤2\sqrt p` lossy `= (V)` |
| our second-order energy (`R_2`, `E_2^+`, `\sum N^2`) | `s^4`/`s^{11/3}` | second-order; `R_3` is third-order (`targetE_own_objects.md`) |
| moment ladder `R_3≤\sqrt{R_2R_4}` | `s^4` | needs `R_4` diagonal (harder) |
| per-conic Stepanov + `ℓ∞·ℓ¹` (= CZ) | **`s^{11/3}`** | Stepanov ceiling `s^{2/3}` per conic, proven density-blind |
| two-tier dispersion (CZ + exact `\sum N^2`) | `s^{34/9}=s^{3.78}` | `\sum N^2` trivial-term-dominated |
| self-similar `R_3^{\rm off}=\sum_{a_3≠b_3}C(δ,ε)` | circular | the diagonal reappears as `C∼s` |
| MM incidence (general-set) | `s^{4−1/9}` | subgroup mult. structure *hurts* incidence |

**All roads stop at `s^{11/3}`.** The obstruction is identical across them: the
last factor `s^{2/3}` is the **third-order / density content** — the fact that the
collision conic has only its density-many `s^2/p ≈ 1` subgroup points, which no
degree/subgroup/second-moment argument certifies (only the true value `O(1)`,
measured, would give `s^3`).

## What "max" would require

`R_3 ≤ C s^3` (`≍`-form Target E, the prize's sufficient statement) `⟺`
`\max_{u,v} #(μ_s^2∩C_{u,v}) = O(1)` `⟺` a **density-aware** subgroup-curve bound:
a finite-field analogue of the Corvaja–Zannier/subspace-theorem `O(1)` (which holds
over number fields but degrades to `s^{2/3}` over `𝔽_p` via Stepanov). As far as
this search reached, that statement is **open** — it is not in the literature for
subgroup points on a fixed conic at density `s^2/p`, and it is exactly the endpoint
packaged in `conic_subgroup_problem.md`.

## Honest bottom line

- **Max reachable now: `R_3 ≤ C s^{11/3}`** — rigorous, banked, beats the published
  general-set `s^{4−1/9}`, valid at the prize edge. This *is* the max the available
  toolkit gives, confirmed from six independent directions.
- **Max true: `R_3 ≍ s^3`** (measured `max M = O(1)`) — **open**; not reachable
  without a genuinely new density-aware method. I did not produce it, and every
  attempt to force it with existing tools returns `s^{11/3}` (or worse).
- The one-line advance from "get to max": the exponent for `J_{3,2}(\text{subgroup})`
  is now `11/3`, ahead of the published `4−1/9`; the remaining `s^{2/3}` is a single,
  precisely-characterised open problem, not a diffuse gap.

## Status

| item | status |
|---|---|
| `R_3 ≤ s^{11/3}` (subgroup) beats published `s^{4−1/9}` (general) | **[THEOREM]** + search-confirmed |
| `s^{11/3}` is the ceiling of all available methods | **[ESTABLISHED]** — six directions converge |
| sharp `R_3 ≍ s^3` (`= O(1)` per conic) | **[OPEN]** — density-aware / subspace-theorem-over-`𝔽_p`, not in literature |
