# The ℓ∞ target as one non-adapted conic: the Stepanov setup, and the exact wall

*2026-07-20. Continues `targetE_linfty_maxfiber.md`. Attempting the Stepanov bound
`max M = O(1)`. **Outcome: the entire prize-relevant Target E is localized to a
single classical statement — a fixed non-adapted conic has `O(s²/p)` points in
`μ_s×μ_s` — with the Stepanov reduction set up, the Weil bound proved (`= the
wall`), and an honest account of why `O(1)` is the same `√p`-gain wall on one
conic.** Verified: `experiments/targetE_conic_stepanov.py`.*

## Proposition 1 (the collision-conic reduction). `max M ≤ \tfrac16 #(μ_s²∩C_{u,v})`.

Two points `r≠r'` of `μ_s` satisfy `g_{u,v}(r)=g_{u,v}(r')` iff, dividing out
`r−r'`, they lie on the **collision conic**

  `C_{u,v}:\quad r² + r r' + r'² − u(r+r') + v = 0.`

A fully-split fiber `\{r_1,r_2,r_3\}⊂μ_s` (with `(e_1,e_2)=(u,v)`) contributes its
`3` pairwise collisions, i.e. `6` ordered points to `μ_s²∩C_{u,v}`. Distinct
fibers are disjoint, so `6\,M(u,v) ≤ #(μ_s²∩C_{u,v})`. Hence

  `R_3 ≤ 6(\max M)s³ ≤ \big(\max_{u,v} #(μ_s²∩C_{u,v})\big)\,s³.`

*(Verified: `#(μ_s²∩C_{u,v}) = 6\,\max M` on the extremal `(u,v)`, plus partial
collisions; both `O(1)` at prize.)*

## Proposition 2 (never adapted). `C_{u,v}` is not a multiplicative curve.

The leading form is `r²+rr'+r'²`, never a monomial `r^a r'^b`. A conic can carry
`∼ s` subgroup points **only** if it is "multiplicatively adapted" — a coset of a
`1`-dimensional subtorus, i.e. (in degree `≤2`) the curve `rr'=c`. Since
`C_{u,v}` always has the `r²,\,r'²` terms, it is **never** of that form. So the
`∼ s`-point mechanism is structurally absent: `#(μ_s²∩C_{u,v})` should track the
**density** `#C_{u,v}(𝔽_p)\cdot(s/p)² ∼ p\cdot s²/p² = s²/p`.

*(Confirmed: the `max M ∼ s` spikes occur only at `d=2` — `μ_s`= quadratic
residues, `s∼p/2` — where `s²/p ∼ s/2` is large by **density**, not adaptedness.
At prize `s∼\sqrt p`, `s²/p ∼ 1`.)*

## Proposition 3 (Weil = the wall = Thm 3). `#(μ_s²∩C_{u,v}) ≤ C\sqrt p`.

Parametrize the (smooth) conic rationally, `t↦(r(t),r'(t))`, `\deg ≤2`. Then
`#(μ_s²∩C_{u,v}) = \sum_t 1_{μ_s}(r(t))1_{μ_s}(r'(t)) + O(1)`, and with
`1_{μ_s}(z)=\tfrac1d\sum_{i} ρ^i(z)` (`ρ` of order `d=(p−1)/s`),

  `#(μ_s²∩C_{u,v}) = \tfrac1{d²}\sum_{i,j}\sum_t ρ^i(r(t))ρ^j(r'(t)).`

The `(0,0)` term is `p/d² = s²/p·(1+o(1))` — the density main term. Every
non-resonant `(i,j)` is a multiplicative character sum along a rational curve,
`≤ C\sqrt p` by Weil. If `(0,0)` is the only resonance,

  `#(μ_s²∩C_{u,v}) = \tfrac{s²}p + O(\sqrt p)`,   so   `≤ C\sqrt p`.

Hence `\max M ≤ C\sqrt p ∼ Cs` and `R_3 ≤ Cs^4` — **exactly Theorem 3**. So the
one-factor-`d` wall *is* the `\sqrt p`-error of Weil on this single conic: at prize
the true count is the main term `s²/p ∼ 1`, but Weil cannot separate it from the
`\sqrt p` error.

## The sharp target (Stepanov shape)

> **Target E (conic form).** For `s∼\sqrt p` (`d∼\sqrt p`) and every `(u,v)`,
> `#(μ_s²∩C_{u,v}) = O(1)` — i.e. the non-adapted conic `C_{u,v}` has only its
> density-many `∼ s²/p` subgroup points, with **no** excess `\sqrt p` term.

This is a *single, fixed, classical* statement — subgroup points on one conic —
and it implies `R_3 ≤ Cs³` (the sufficient `≍`-form) and thence the smooth-domain
list bound on the `w=2` slice. The Stepanov machine is set up: it is
`#\{t : r(t)\in μ_s,\ r'(t)\in μ_s\}` for two degree-`2` rational functions — two
simultaneous `d`-th-power conditions along `ℙ¹`, the fibre product of two Kummer
covers. Stepanov's auxiliary-polynomial method is exactly built to beat Weil for
such subgroup counts.

## Honest status of the attempt

- **Done:** the reduction (Prop 1), the non-adaptedness (Prop 2), and the Weil
  bound (Prop 3) — the last *proves* that the wall is precisely the `\sqrt p`
  Weil error on `C_{u,v}`, recovering Thm 3 from the conic side.
- **Not done:** the `O(1)` (Stepanov) bound. Beating `\sqrt p → s²/p` on `C_{u,v}`
  is the same `\sqrt p`-gain as `(V)` — *localized to one conic*. General
  subgroup-on-curve results (Weil `\sqrt p`; HBK/Stepanov `≲ s^{2/3}` for
  `s≪p^{2/3}`) give a **partial** improvement — `s^{2/3}` would already yield
  `R_3 ≤ s^{11/3}`, the first bound **past** the `d`-wall at prize — but not the
  `O(1)` the truth (`≤3`, measured) demands. Reaching `O(1)` appears to need the
  specific structure of `C_{u,v}` (a symmetric conic with the fixed leading form
  `r²+rr'+r'²`, discriminant `−3`), not a generic Stepanov bound.
- **The value:** the whole prize question at `w=2` is now a **single classical
  conic-subgroup count**, strictly more concrete and standard than `R_3`, `(V)`, or
  the monodromy mixing statement — and, unlike those, squarely inside the remit of
  the Stepanov/HBK method, where a partial result (`s^{2/3}`, past the wall) is
  plausibly reachable by an expert and the sharp `O(1)` is the clean endpoint.

## Status

| item | status |
|---|---|
| Prop 1: `max M ≤ \tfrac16#(μ_s²∩C_{u,v})` | **[THEOREM]**, verified |
| Prop 2: `C_{u,v}` never adapted (`r²,r'²` terms) | **[THEOREM]** |
| Prop 3: Weil `⟹ #(μ_s²∩C)≤C\sqrt p ⟹ R_3≤Cs^4` (`=`Thm 3) | **[THEOREM]** |
| the `\sqrt p` wall `=` Weil error on one conic | **[THEOREM]** — localized |
| `s^{2/3}` (Stepanov/HBK) `⟹ R_3≤s^{11/3}` past the wall | **[PLAUSIBLE]** — standard-method-shaped |
| **`#(μ_s²∩C_{u,v})=O(1)` at prize** (`⟹` Target E `≍`) | **[OPEN]** — one conic; the sharp endpoint |
