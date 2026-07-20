# The Stickelberger `k=w+1` route: set up, valuations computed — but they are the wrong (`𝔭`-adic) side

*2026-07-20. Taking the Stickelberger / `𝔭`-adic route to the excess (the one classical
route flagged unexplored, `targetE_irreducible_core.md`). **Outcome: the Gauss/Jacobi
expansion is set up and verified, and Stickelberger gives the `𝔭`-adic valuations exactly
(`v_𝔭(∏g\overline{g})=3+m`). But those valuations do NOT bound the excess: the excess is
a `𝔭`-adic *unit* (`v_p=0`) while every Gauss product has `v_𝔭≥1`, so the count is
determined by the Gauss-sum *phases* — the geometry — not the valuations. This confirms
`a2_door_digit_weights.md`'s "digit-sum shortcut REFUTED; residual = geometry", now with
the explicit valuation formula and a clean demonstration.** Scratch: `stick.py`.*

## The expansion (verified exact)

Via `a=x^d` (`μ_s=(𝔽_p^×)^d`), the additive energy is a diagonal-system count with a
Gauss-sum closed form. For the prototype `E_3^+(μ_s)` (one condition; `R_3` is the
same shape with the two-exponent phase `ξ_1x^d+ξ_2x^{2d}`):

  `E_3^+(μ_s) = d^{-6}p^{-1}\Big[(p-1)^6 + (p-1)\!\!\sum_{\prod χ_i=\prod χ'_i}\!\! \prod_{i} g(χ_i)\,\overline{g(χ'_i)}\Big]`,

sum over `6`-tuples of characters of order `∣d` (`χ=χ_0^{sj}`). **Verified exact:**
`E_3^+ = 8240` (`p=41,s=8`), `5600` (`p=73,s=8`) — matches the direct count once the
`ξ=0` main term `(p-1)^6` is included. So the Jacobi/Gauss framework is correct and
Stickelberger applies to each `g(χ)`.

## The Stickelberger valuations

For the split prime (`p≡1 (d)`), a `d`-th-order character `χ_j=ω^{-(p-1)j/d}` has
`v_𝔭(g(χ_j)) = j/d`, and `v_𝔭(\overline{g(χ_j)})=v_𝔭(g(χ_{d-j}))=(d-j)/d`. Hence for a
`6`-fold product,

  `v_𝔭\big(\textstyle\prod_i g(χ_{j_i})\overline{g(χ'_{j'_i})}\big) = \frac{\sum j_i}{d}+\sum\frac{d-j'_i}{d} = 3 + \frac{\sum j_i-\sum j'_i}{d} = 3+m,\quad m\in\mathbb Z,`

using the selection rule `\sum j_i≡\sum j'_i (d)`. Since `|\sum j_i-\sum j'_i|<3d`,
`m∈\{-2,-1,0,1,2\}`, so `v_𝔭(\prod)∈\{1,2,3,4,5\}` — the diagonal/resonant tuples
(`m=0`) sit at `v_𝔭=3`.

## Why it does not close: the excess is archimedean, not `𝔭`-adic

Every Gauss product has `v_𝔭≥1`. If the valuations controlled the excess, the excess
would be `p`-divisible. **It is not:**

| `(p,s)` | excess | `v_p(\text{excess})` |
|---|---|---|
| `(257,16)` | 144 | 0 |
| `(577,24)` | 2016 | 0 |

The excess is a `𝔭`-adic **unit**. So the `𝔭`-adic valuations (which Stickelberger gives
completely) carry **no information** about the size of the excess — the `𝔭`-adic
contributions of the `≈d^5` non-resonant Gauss products cancel to a unit, and the actual
count is set by their **archimedean phases** (the `arg g(χ)`, i.e. the *geometry* /
Gauss-angle distribution). That is precisely the monodromy/Layer-2 content: the excess is
`\sum_{\rm non\text{-}res}∏g\overline{g}` with `|∏|=p^3` and phases that must decorrelate.

## Confirms `a2_door`, and locates the gap exactly

`a2_door_digit_weights.md` refuted the "digit-sum shortcut" and found "residual = geometry
of `\mathcal G_J`". This route makes it precise: the **digit-sum = Stickelberger valuation
`v_𝔭=3+m`**, and it is refuted as a bound because the excess is a `𝔭`-adic unit — the
valuation is the wrong side. The **full `k=w+1` Newton polygon** would need the joint
`𝔭`-adic *and* archimedean (Hodge–Stickelberger) data — but the archimedean side is the
Gauss-angle / monodromy decorrelation, i.e. **Layer 2 again**. So Stickelberger does not
give an *independent* route; it is the `𝔭`-adic shadow of the same geometric statement,
and the shadow is a unit (no constraint).

## Honest status

- **Set up and verified:** the Gauss/Jacobi expansion; the Stickelberger valuation formula
  `v_𝔭=3+m`.
- **Negative, and precise:** the valuations do not bound the excess (`𝔭`-adic unit); the
  count is archimedean/geometric. The route reduces to the same Gauss-angle decorrelation
  as the monodromy face — **not** an independent handle. This confirms and sharpens
  `a2_door`.
- **What would be needed:** the moment-level Hodge–Stickelberger / Newton polygon combining
  both sides (absent from the literature, lit sweep #14) — but its archimedean half *is*
  the open Layer-2 mixing, so it does not shortcut the geometry.

## Status

| item | status |
|---|---|
| Gauss/Jacobi expansion of `E_3^+` (`R_3` prototype) | **[THEOREM]**, verified exact |
| Stickelberger valuation `v_𝔭(∏g\overline{g})=3+m` | **[THEOREM]** |
| valuations bound the excess | **REFUTED** — excess is a `𝔭`-adic unit (`v_p=0`) |
| Stickelberger is an independent route to the bound | **No** — reduces to the archimedean/geometric (Layer-2) content |
| moment `k=w+1` Newton polygon closes it | **[OPEN]** — archimedean half = Layer-2 mixing, unexplored & not a shortcut |
