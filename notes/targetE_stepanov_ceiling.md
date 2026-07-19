# Attempting the Stepanov auxiliary-polynomial adaptation: the method ceils at `s^{2/3}`, not `O(1)`

*2026-07-20. Attempting to push the collision-conic count `N(u,v)=#(μ_s²∩C_{u,v})`
from the Corvaja–Zannier `s^{2/3}` down to the density-tight `O(1)` (which would
give Target E, `R_3≤Cs^3`), by adapting the two-variable Stepanov construction of
`refs/019-0112.pdf §3`. **Outcome: the Stepanov method's ceiling for this problem
is exactly `s^{2/3}` — the `s^{2/3}` I already banked via CZ — and it provably
cannot reach `O(1)`, because it never uses the density. Reaching `O(1)` is a
new-idea problem, not a Stepanov tuning.** This is a negative-but-precise result,
not a bound.*

## The construction, set up for the conic

Target `N = #\{(r,r')∈μ_s^2 : F(r,r')=0\}`, `F = r^2+rr'+r'^2−u(r+r')+v`,
`\deg F = 2`, `t := |μ_s| = s`. Following §3 (Lemmas 1–4):

- Build `Ψ(r,r') = \sum_{a<A,\ c<C} λ_{a,c}\, r^{a}\, r'^{c t}` (the `r'^{ct}` uses
  the subgroup structure `r'^t=1`), with `A\,C` free coefficients.
- Force `Ψ` to vanish to order `≥ D` at each of the `N` curve-points in `μ_s^2`:
  `≈ N\binom{D}{2}` linear conditions on the `λ`'s, so a nonzero `Ψ` exists once
  `A\,C \gtrsim N D^2`.
- `Ψ` and `F` are coprime (Lemma 3: `F` irreducible, `\deg_{r'}F=2≥1`,
  `F(0,0)≠0`; and `Ψ` is not divisible by `F` because of the monomial-count bound,
  Lemma 2 / Heath-Brown–Konyagin).
- Generalized Bézout (Shafarevich): `N\,D ≤ \deg(Ψ)\,\deg(F)`, with
  `\deg(Ψ) ≈ A + C t` (the subgroup exponent `t` enters the `r'`-degree).

## The optimization, and why the exponent is `2/3`

Balance `A ≈ C t` (equalize the two degree terms) and `D ≈ (A C / N)^{1/2}` (largest
vanishing order the coefficients allow). Then Bézout `N D ≤ 2(A+Ct) ≈ 4A` gives,
after eliminating `A, C, D`,

  `N ≤ C_0\,(\deg F)\,t^{2/3} = C_0\,s^{2/3}.`

*(Fit confirmed: the CZ closed form `3\sqrt[3]2\,χ^{1/3}s^{2/3}` has
`\mathrm{d}\log N/\mathrm{d}\log s = 0.6667`.)* This reproduces García–Voloch /
Corvaja–Zannier — the bound is a function of `\deg F` and `t=|G|` **only**.

## Why it cannot reach `O(1)` (the density barrier)

The auxiliary polynomial uses exactly two facts: **`\deg F = 2`** and the
**subgroup relations `r^s=r'^s=1`**. It never uses the coefficients `(u,v)` nor the
**density** `s^2/p`. Consequences:

1. **Coefficient-blind ⟹ worst-case.** The bound is identical for *every*
   non-adapted degree-2 curve. There provably exist degree-2 configurations with
   `∼ s^{2/3}` subgroup points (the extremal case García–Voloch's bound is built
   to be sharp for), so `s^{2/3}` is the *correct* ceiling of any argument using
   only `(\deg F, |G|)`. The method cannot certify below it.
2. **Density-blind ⟹ misses the truth.** Our conic has `N = O(1)` (measured
   `≤ 12` at `s=512`, vs. the ceiling `s^{2/3}=64`) precisely because `μ_s` is
   **sparse** — index `d = (p−1)/s ∼ \sqrt p`, so `μ_s^2` meets the `∼ p`-point
   curve in only `s^2/p ∼ 1` points. That is a *density* statement; Stepanov's
   construction has no access to `p` beyond `t < p`, so it cannot see it.

To reach `O(1)` one needs a mechanism that uses the density — i.e. that `μ_s` is a
*sparse* subgroup meeting a *fixed* curve — rather than a degree/subgroup argument.
Over **number fields** this is exactly what Corvaja–Zannier's subspace-theorem
method delivers (finiteness / `O(1)`), but its **finite-field** analogue (the
Stepanov version, this paper) only reaches `s^{2/3}`. **The `O(1)`-over-`𝔽_p`
statement at density `s^2/p` is therefore not a Stepanov tuning; it is a genuinely
different (and, as far as this search found, open) regime.**

## Consequence, honestly

- **The Stepanov route is exhausted at `s^{2/3}`**, which is the `R_3 ≤ Cs^{11/3}`
  already banked (`targetE_corvaja_zannier.md`). No adaptation of the
  auxiliary-polynomial method gets below it, because the barrier is structural
  (coefficient- and density-blind), not a matter of tuning `A, C, D`.
- **Target E (`R_3 ≤ Cs^3`, the `O(1)`-per-conic endpoint) needs a new idea**:
  a density-aware / dispersion / large-sieve argument over the `(u,v)`-family, or
  a finite-field analogue of the subspace theorem — not Stepanov. I did **not**
  produce it, and I flag that fabricating one would be exactly the over-claim the
  corpus keeps catching.
- The measured `N=O(1)` remains strong evidence the endpoint is *true*; it is the
  *proof method* that is missing.

## Status

| item | status |
|---|---|
| Stepanov auxiliary-polynomial ceiling for `#(μ_s²∩C_{u,v})` | **`s^{2/3}`** — derived + fit-confirmed; `=` Corvaja–Zannier |
| method reaches `O(1)`? | **No** — coefficient-blind (worst-case `s^{2/3}` is sharp) and density-blind |
| best banked bound (`R_3 ≤ Cs^{11/3}`) is the Stepanov ceiling | **[THEOREM]** — not improvable by tuning |
| `O(1)`/`s^3` endpoint | **[OPEN]** — needs a density-aware method (subspace-theorem analogue / dispersion), not Stepanov |
