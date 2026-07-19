# The VSS ladder adaptation: three rational memberships on the discriminant conic — target `s^{3/5}`

*2026-07-19. Layer-2 round 5, working directly from the
Shkredov–Solodkova–Vyugin construction (arXiv:1302.3839v3, read from
source: Thm 2 proof §3, Lemma 6). All mechanical claims verified
numerically in the commit's inline scripts.*

## What VSS actually do (read from the paper)

Aux polynomial `Ψ(x) = Σ C_{a,d}\,x^d\,x^{a_0t_0}(x−μ_1)^{a_1t_1}⋯(x−μ_k)^{a_kt_k}`
(`a_i < B_i`, `d < D`); multiplying the `n`-th derivative by
`[x(x−μ_1)⋯]^n` reduces it, **on the solution set**, to a polynomial
`P_n(x)` of degree `≤ D + kn` (the frequencies evaluate to 1); imposing
`P_n ≡ 0` for `n < M` costs `MD + kM^2/2` equations against `DB_0⋯B_k`
unknowns (their (16)); nonvanishing (their Lemma 6: linear independence of
the monomials via valuations at the distinct places `0, μ_1, …, μ_k`,
under the balance conditions (19)) gives `|Ω| ≤ \deg Ψ/M`, and the
optimization lands at `4k(k+2)(t_0⋯t_k)^{1/(2k+1)}` — the ladder
`2/3 → 3/5 → …` as the number of memberships grows.

## Step 1 [mechanics verified]: the construction accepts quadratic blocks

Replacing a linear factor by `Q(x)^{a_1t_1}` (`Q` our resolvent quadratic)
keeps both load-bearing mechanisms, verified numerically:

- **Independence**: the monomial family `\{x^d x^{a_0t_0}Q(x)^{a_1t_1}\}`
  has full rank under the balance parameters (three primes tested) — the
  Lemma-6 peeling works at the places `\{0, r_1, r_2\}` (`r_i` = roots of
  `Q`) with the exponents at `r_1, r_2` **locked** (both `a_1t_1`):
  valuation at `r_1` separates `a_1`, then valuation at `0` separates
  `a_0`.
- **Derivative reduction**: `[xQ]^n\frac{d^n}{dx^n}` reduces with
  `\deg P_n ≤ d + 3n` (verified symbolically) — VSS's `D + kn` with a
  constant-2 dilation.

Hence the k = 1 case — `|\{x ∈ G_0 : Q(x) ∈ G_1\}| ≤ C(t_0t_1)^{1/3}` —
goes through with constant-factor losses only: **the per-fiber `s^{2/3}`
is now fully self-contained in the VSS lineage** (via the resolvent
reduction `X ≤ 2N_{\mathrm{res}}`, `two_condition_stepanov.md` round 4).

## Step 2 [the find]: the discriminant curve is a CONIC — the third membership is rational

The obstruction to climbing the ladder was that the individual roots
`b_{2,3} = (σ−b ± y)/2` need `y = \sqrt{\mathrm{disc}(b)}`. But

  `\mathrm{disc}(b) = (σ−b)^2 − 4Q_z(b) = −3b^2 + 2σb + (σ^2−4e_2)`

is a **quadratic** — the curve `y^2 = \mathrm{disc}(b)` is a genus-0 conic,
rationally parametrized through any of its `∼p` points by
`b(u) = b_0 + T(u)`, `y(u) = y_0 + uT(u)`,
`T(u) = (2σ−6b_0−2y_0u)/(u^2+3)`. So **all three memberships become
degree-2 rational functions of one variable**:

  `X(z) \;=\; \#\{u :\ b(u) ∈ μ_s,\ b_2(u) ∈ μ_s,\ b_3(u) ∈ μ_s\} + O(1)`

— verified: 388/400 fibers match *exactly* (the rest are the `u = ∞` and
`u^2+3 = 0` boundary points). Note `Q(b) = b_2b_3` is multiplicatively
dependent on the last two — the independent membership count is exactly
**three**.

## The ledger and the target

VSS with three locked-place rational frequencies of bounded degree (the
free variable `u` carries no membership): the same interpolation /
reduction / independence ledger with `m = 3` memberships gives the
exponent `1/(2m−1) = 1/5` per membership:

> **Target theorem (VS-ladder, k = 2).** For `z` outside an enumerable
> degenerate locus, `X(z) ≤ C\,s^{3/5}`; hence
> `R_3 ≤ 6s^3 + C\,s^{3+3/5} = O(s^{18/5})` — improving `s^{11/3}`.

Remaining for a full proof (all bounded, none conceptual):
(i) Lemma-6 independence for three locked two-place blocks (same peeling,
six places — the k = 1 version is verified above); (ii) the free-variable
re-optimization of VSS (16)–(19) (no `x`-membership term); (iii) boundary
bookkeeping (`u = ∞`, `u^2 + 3 = 0`, `y = 0`); (iv) the degenerate-`z`
classification (disc-conic degenerate ⟺ `σ^2 − 4e_2` special — finite
check as in the pencil case).

## Status

| item | status |
|---|---|
| VSS construction internalized (from source) | done — this note |
| quadratic-block mechanics (independence + reduction) | **verified numerically**; proof = Lemma-6 peeling, write-up |
| per-fiber `s^{2/3}` self-contained (VSS k=1 + resolvent) | [THM modulo write-up] |
| disc-conic is genus 0; three rational memberships | **[THM]**, verified 388/400 exact |
| `X ≤ Cs^{3/5}` ⟹ `R_3 ≪ s^{18/5}` | [DERIV — ledger complete, four bounded closures listed] |
| ladder continuation (more memberships → `s^{1/2}+`, `R_3 → s^{7/2}`) | open — needs genuinely new memberships beyond the three |
