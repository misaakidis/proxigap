# The two-condition Stepanov problem (the seed's sharpest tool-level form)

*2026-07-19. Layer-2 round 3. The conic-gas conjecture
(`layer2_conic_route.md`, corrected form) reduced to a one-variable
counting problem, the Stepanov frequency analysis worked honestly (including
why the naive method plateaus at `s^{2/3}` regardless of the number of
membership conditions), and the posed question for the literature/experts.*

## The reduction [verified exactly, 300 fibers]

Every nondegenerate conic `C_z` of the pencil has `p+1` projective points;
parametrizing by lines of slope `m` through a rational point `P_0` gives
`(x, y) = (x_0 + T(m),\ y_0 + mT(m))`, `T(m) = −(Q_x + mQ_y)/(2+2m+2m^2)` —
degree-2 rational functions. The conic-grid count becomes

> **(2-condition count.)** `N(z) = \#\{m ∈ 𝔽_p :\ F_1(m) ∈ μ_s\ \text{and}\
> F_2(m) ∈ μ_s\}` for two explicit degree-2 rational functions `F_1, F_2`
> (a common quadratic denominator `2+2m+2m^2`); with the third membership,
> add `F_3 = σ − F_1 − F_2`. Target (corrected conjecture):
> `N(z) ≤ \max(1, s^2/p)\cdot(\log p)^{O(1)}`.

Verified: the parametrized count equals the direct conic-grid count on
every tested fiber.

## The frequency analysis (why naive Stepanov stalls at `s^{2/3}`)

Membership `F_i(m) ∈ μ_s` ⟺ `A_i(m)^s = C(m)^s` (numerator/denominator).
A Stepanov auxiliary polynomial uses the frequencies
`m,\ u_1 = A_1^s/C^s,\ u_2 = A_2^s/C^s`:
`P(m, u_1, u_2)` of degrees `(a, b, b)`. The ledger:

- coefficients: `∼ a b^2`;
- specialized degree in `m`: `∼ a + 4bs` (each `u_i` costs `2s`);
- vanishing to order `M` on the `N` solutions: possible when
  `a b^2 ≳ MN` (interpolation), and nonvanishing forces `MN ≲ a + 4bs`.

Optimizing (`a ∼ M`, `b^2 ∼ N`): `MN ≲ M + 4s\sqrt N` ⟹ `N ≲ s^{2/3}` —
**independent of how many membership conditions one adds**: a third
condition changes `b^2 → b^3` (helping interpolation) but adds `+2bs` to
the specialized degree, and the optimum stays at exponent `2/3`. The
bottleneck is the `s`-degree of *each* frequency, not the number of
conditions. This is the same wall as Heath-Brown–Konyagin's `s^{2/3}` for
`\#(μ_s ∩ (μ_s + c))` — which is *literally the line slice* of our pencil.
So:

- `N(z) ≤ C\,s^{2/3}` should follow by a direct HBK adaptation
  (self-contained, replacing the CZ/MV citation — a writing task);
- going below `2/3` for a *single* fiber is the classical open frontier
  (Shkredov-type `s^{2/3−c}` refinements use additive energy on top).

## What the pencil has that the line problem lacks

1. **Averaging over `z` is controlled**: second moments of `N(z)` across
   the pencil are exactly the `R_k`-type quantities of this program (two
   points determine the conic), and `R_3 ≪ s^{11/3}` is now a theorem. A
   proof needs only *almost-all-`z`* bounds plus the classified degenerate
   locus — strictly weaker than per-fiber maxima. Question: can the
   Stepanov construction be run **on average over the pencil** (one
   auxiliary polynomial in `(m, σ, q)` vanishing on the incidence variety),
   trading per-fiber `s^{2/3}` for a bound on `\#\{z : N(z) > T\}`?
2. **Three memberships with one relation**: the full fiber has
   `F_1, F_2, F_3 ∈ μ_s` with `F_1 + F_2 + F_3 = σ` — the additive relation
   among the three arguments is exactly the structure Shkredov's
   energy-based improvements exploit for the line case. Whether they
   transfer to quadratic arguments is unexplored.

## Posed problem (for sweep #17 / experts)

> Let `F_1, F_2` be fixed degree-2 rational functions over `𝔽_p` (no
> multiplicative relation between them), `μ_s` the order-`s` subgroup,
> `s ≈ \sqrt p`. Bound `N = \#\{m : F_1(m), F_2(m) ∈ μ_s\}`. Naive
> Stepanov gives `s^{2/3}`. Is anything below `2/3` known for **two**
> simultaneous conditions — or for the average of `N` over a pencil of
> such pairs? (Truth, measured: `N ≤ \log p`-scale.)

## Status

| item | status |
|---|---|
| parametrized 2-condition reduction | **[THM]**, verified exact |
| frequency analysis: naive plateau at `s^{2/3}` ∀#conditions | [DERIV, ledger above] |
| `N(z) ≤ Cs^{2/3}` by direct HBK adaptation | [claimed; write-up task] |
| below `2/3` per fiber, or pencil-averaged Stepanov | **[OPEN — posed]** |
