# Layer-2 attack round 1: the conic route — `R₃ ≪ s^{11/3}`, and the O(1)-gas finding

*2026-07-19. First Layer-2 round after the A0 closures. One new theorem
(from an ingredient the corpus already held), and a measurement that
sharpens the seed conjecture. `experiments/layer2_conic_route.py`
(L1–L3 registered; all PASS).*

## The observation

Ordered-triple fibers of the seed are conic sections: eliminating
`b₃ = σ − b₁ − b₂`,

  `X(z) = \#\{b ∈ μ_s^3 : p_1(b) = σ,\ p_2(b) = q\} \ \hookrightarrow\
   \#\big(μ_s×μ_s \cap C_z\big)`,
  `C_z:\ 2x^2+2xy+2y^2−2σ(x+y)+(σ^2−q) = 0`

(identity verified exactly, 200 fibers × 6 domains). The quadratic part is
fixed and non-monomial, so `C_z` is **never a subtorus translate**; it
degenerates into lines through the origin **iff `σ = q = 0`** (needs cube
roots of unity — the `μ_3`-condensate fiber; verified: `X(0,0) = 2s`
*exactly* when `3 | s`, and `= 0` when `3 ∤ s`).

## Theorem (conic route)

For every non-degenerate `z`, the degree-2 toric-point bound
(Corvaja–Zannier / Makarychev–Vyugin; absolute constant at fixed degree)
gives `X(z) ≤ C·\max(s^{2/3}, s^2/p)`. Summing `R_3 = Σ_z X(z)^2 ≤
X(0,0)^2 + \max_{\mathrm{gas}} X · Σ_z X(z)`:

> `R_3 \ \le\ C\,s^{11/3}`  for `s ≤ p^{3/4}`.

`s^{11/3} = s^{3.667} < s^{4−1/9} = s^{3.889}` — **better than
Mansfield–Mudgal at the seed**, from a bound already catalogued in sweep #9
whose `R_3`-consequence had never been drawn. Verified accounting:
`(R_3 − D_3)/s^{11/3} ≤ 0.02` at all six domains.

## The stronger measurement: the gas is O(1)

The proof budget allows `X_{\mathrm{gas}} ≤ Cs^{2/3}`; the measurement says
far more: **max gas-fiber `X` = 6, 6, 12, 6, 12, 12** across
`(p,s) ∈ \{(577,24), (1009,36), (2017,48), (4093,66), (113,28),
(1289,56)\}` — flat, no growth, two orders below `s^{2/3}`. So the sharp
seed statement refines to a clean toric conjecture:

> **(Conic-gas conjecture.)** For `z ∉` the degenerate locus,
> `\#(μ_s×μ_s \cap C_z) ≤ C` **absolute** — nondegenerate conics of this
> pencil meet a square-root-size subgroup grid in `O(1)` points.

This implies the full seed (`R_3 = (6+o(1))s^3`) immediately:
`R_3 ≤ D_3 + X(0,0)^2 + C·s^3 = (6+o(1))s^3`. It is exactly the
"`E(A) ≤ C(w)` for generic `A`" entry point of `open_problem.md`, now with
the degenerate locus *fully classified* (`σ = q = 0` only) and the target
family reduced to one explicit pencil of conics. The natural tools:
two-variable Stepanov on the conic pencil, or the CZ/MV method run for the
specific family (their bounds are worst-case over all curves; this pencil
has no visible obstruction to `O(1)`).

## Round 2 (same day): the scaling law, and an honest correction

Measured with and without the third membership, across the boundary shape
and an `s`-ladder at `p = 4093` (`s = 66 … 1364`):

1. **The third condition is not load-bearing.** The bare conic-grid count
   (no `b₃ ∈ μ_s`) is also small at the boundary (max 10–15, vs 6–12 with
   the condition) — the phenomenon belongs to the conic–grid intersection
   itself; the third membership buys only a factor ≈ 2.
2. **The concentration law.** The size-biased mean tracks `R_3/s^3` on the
   nose (e.g. mean 459.1 vs `s^2/p = 454.6` at `s = 1364` — 1%), and
   `max/\max(1, s^2/p) → 2.0, 1.2` as `s` grows: the counts *concentrate*;
   the hard regime is exactly `s^2/p ∼ 1`.
3. **Honest correction to the conjecture.** At the boundary the max runs
   over `∼ p^2` fibers with Poisson(≈1)-like counts, so extreme-value
   statistics predict `max ∼ \log p/\log\log p`, **not O(1)** — and the
   measured 10–15 matches that law (`≈ 8` at `p ≈ 4000`). The right sharp
   statement is:

> **(Conic-gas conjecture, corrected.)** For `z` outside the degenerate
> locus, `\#(μ_s×μ_s ∩ C_z) ≤ \max(1, s^2/p)\cdot(\log p)^{O(1)}`.
> This still implies the full seed `R_3 = (6+o(1))s^3` up to the `poly`
> slack the master conjecture already grants.

4. **Where it sits relative to known technology.** The *line* slice of
   this statement — representations of `c = x + y` with `x, y ∈ μ_s` — is
   the classical subgroup-additive-shift problem: Stepanov/Heath-Brown–
   Konyagin give `s^{2/3}` and Shkredov-type refinements `s^{2/3−c}`;
   polylog is far beyond current tools even there. Two features our pencil
   has that the line problem lacks: a **two-parameter averaging structure**
   (the pencil covers all `z`, and second moments over it are exactly the
   `R_k` we control), and after rational parametrization of `C_z` the
   statement becomes: *`m` with `f(m)` and `g(m)` simultaneously `d`-th
   powers* for two fixed quadratics `f, g` — a **two-condition Stepanov**
   target. One-condition Stepanov gives `s^{2/3}`; whether two independent
   power conditions compound to `s^{1/2}` or below for this family is, to
   our knowledge, unexplored — the concrete question this round hands to
   the literature/experts.

## Status

| item | status |
|---|---|
| conic injection identity + degenerate-locus classification | **[THM]** (elementary; verified exact incl. `X(0,0) = 2s` iff `3\|s`) |
| `R_3 ≪ s^{11/3}` (`s ≤ p^{3/4}`) | **[THM]** modulo the standard CZ/MV citation — new best seed bound |
| scaling law (mean = size-biased `R_3/s^3`; max concentrates at large `s`) | [MEASURED, clean] |
| conic-gas conjecture, corrected (`≤ \max(1,s^2/p)·\mathrm{polylog}`) ⟹ full seed | [OPEN] — matches Poisson extreme-value statistics; third condition non-essential |
| two-condition Stepanov for the parametrized pencil | [OPEN, posed] — the concrete next question |
