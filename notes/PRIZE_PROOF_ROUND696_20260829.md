# THE PRIZE — ROUND 696 (2026-08-29): **ARCS ARE A WEIGHT, AND DEPTH CANNOT BOUND THEM** — completeness is a sparsity statement about one product

**Symbolic round — no computations run.** Pushes R695's open half (an upper bound on the arc count
`r`). Result: one exact identity, one no-go closing the depth route, and a reformulation.

---

## 1. THE ARC COUNT IS EXACTLY HALF A WEIGHT `[P]`

Entries lie in `S` and exits outside it, so the `2r` boundary points are distinct and

> ### `wt(c(f)) = 2r`, equivalently `r = m − |S ∩ 3S|`.

Bounding arcs **is** bounding the weight of `c(f) = f·G`, `G = 1+f²+e₂`.

## 2. DEPTH CANNOT BOUND `r` `[P — a no-go]`

The depth–weight bound (R678) runs **one way**: deep ⟹ heavy. It gives no upper bound on the weight
of a *shallow* element, and `f·G` sits at depth `α + β'`, on the shallow side. Hence

> ### no valuation argument, however refined, can cap `r`.

This closes R695 §3's route (which produced only the lower bound `r ≥ h/2(h−α−β')`) and says the
upper bound must come from **positions**, not depths. Recorded so the depth route is not re-tried.

## 3. THE EQUATION, SPLIT BY ORBIT TYPE `[P]`

Write `S = U ⊔ A` — full orbits and partial ones. `U` is ⟨3⟩-invariant, so `c(u) = 0`, and

> ### `c(a) = f·G` — the coboundary of the **arc part alone** must reproduce the whole configuration's product.

A few arcs must therefore generate the entire deep structure of `S`. Two immediate readings:

- **`r = 0`** (no partial orbits) gives `f·G = 0`, i.e. `α + v(G) ≥ h` — the invariant stratum and
  its precision window (R664), recovered as the extreme case.
- In general `wt(f) = m` may be large while `wt(f·G) = 2r` must be small.

## 4. COMPLETENESS AS SPARSITY `[C]`

> ### For every phase member, the product `f·(1 + f² + e₂)` is **sparse** (weight `2r`, `r` bounded).

Generic products in this ring are dense, so phase members are exactly the configurations at which a
product collapses — which is why they are rare and structured, and why the invariant stratum is the
extreme (total collapse). The open link is now a **sparse-product** question, of the same species as
the classical "when is a product of cyclotomic-type polynomials sparse", rather than a valuation
question.

## 5. WHAT TO TRY NEXT `[C]`

Positions, not depths. The arc terms are `x^{a_i}(1+x^{g_i})` with `g_i = (3^{ℓ_i}−1)a_i`; the
left-hand side of §3 is determined by the arc data alone, the right-hand side by all of `S`. So the
equation is a **closed condition on (which orbits are full) × (arc entries and lengths)**, with both
sides explicit. The cascade analysis of `SYNTHESIS_THE_EXCHANGE` — matched pairs collapse
multiplicatively into one pair times transparent factors — applies to the arc terms verbatim and is
the natural instrument.

## 6. STATUS

`[P]` §§1–3; `[C]` §§4–5. Asserts owed: `wt(c(f)) = 2r` on the censuses; `c(a) = f·G` after the
orbit split; and the measured weights of `f·G` (the sparsity claim's data).

**Safety(3) is not proved; the prize is not proved.**
